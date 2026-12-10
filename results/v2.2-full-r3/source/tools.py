"""Tool implementations for the Meridian Air overnight-recovery agent.

All policy numbers (entitlements, room priority, SLAs, shuttle timing) live here
in code, so the model can only quote what a tool returns. State is in-memory:
each RecoveryTools instance is one traveler conversation over its own copy of
mock_data.json.
"""

from __future__ import annotations

import copy
import json
import random
import re
from datetime import datetime, timedelta
from pathlib import Path

DATA_PATH = Path(__file__).with_name("mock_data.json")

# --- Policy constants (policy.md §1, §2, §3, §4, §5) ---------------------------

CONTROLLABLE = {"crew", "maintenance", "aircraft_swap", "ops", "it"}
UNCONTROLLABLE = {"weather", "atc", "airport_closure", "security"}
HUMAN_ONLY_FLAGS = {"UMNR", "WCHR", "WCHS", "WCHC", "MEDA"}

CONTROLLABLE_COLUMN = {
    "rebooking": "Free, first available seat on Meridian or a partner airline",
    "refund": "Full refund to original payment if you choose not to travel",
    "room": "covered",
    "room_upgrade_if_available": False,
    "meals_per_person": {"dinner": 30, "breakfast": 15},
    "ground": "Hotel shuttle covered both ways",
    "rideshare_cap_each_way": 40,
    "overnight_kit": "covered",
    "goodwill": {"choose_one": ["7,500 miles", "$150 travel credit"]},
}

UNCONTROLLABLE_BY_TIER = {
    "Member": {
        "room": "held_at_distressed_rate", "room_upgrade_if_available": False,
        "meals_per_person": {"meal": 15}, "ground": "Harborview shuttle is free",
        "rideshare_cap_each_way": 0, "overnight_kit": "free on request", "goodwill": None,
    },
    "Gold": {
        "room": "covered", "room_upgrade_if_available": False,
        "meals_per_person": {"dinner": 30, "breakfast": 15}, "ground": "Hotel shuttle covered both ways",
        "rideshare_cap_each_way": 40, "overnight_kit": "covered", "goodwill": {"fixed": ["5,000 miles"]},
    },
    "Platinum": {
        "room": "covered", "room_upgrade_if_available": True,
        "meals_per_person": {"dinner": 30, "breakfast": 15}, "ground": "Hotel shuttle covered both ways",
        "rideshare_cap_each_way": 60, "overnight_kit": "covered",
        "goodwill": {"fixed": ["10,000 miles", "lounge pass"]},
    },
}
UNCONTROLLABLE_BY_TIER["Silver"] = UNCONTROLLABLE_BY_TIER["Member"]

PLAN_PERK_MILES = 2500
SELF_BOOK_REIMBURSE_CAP = 175
REFUND_AGENT_LIMIT = 1500
OVERFLOW_MAX_MILES = 15
SHUTTLE_LEAD = timedelta(hours=2, minutes=15)  # US domestic only
NO_ROOM_DEADLINE = (0, 30)  # 00:30 local

# policy §5: trigger -> (target minutes, scope). Full = human takes the case; scoped = human takes one issue.
HANDOFFS = {
    "umnr": (2, "full"),
    "medical_emergency": (0, "full"),
    "meda_or_wheelchair": (5, "full"),
    "traveler_requested": (10, "full"),
    "verification_failed": (15, "full"),
    "group_9_plus": (15, "full"),
    "legal_or_regulatory_complaint": (15, "full"),
    "unsupported_language": (15, "full"),
    "medication_unretrievable": (5, "scoped"),
    "wheelchair_service": (5, "scoped"),
    "medical_equipment": (5, "scoped"),
    "no_room_by_0030": (5, "scoped"),
    "refund_over_limit": (15, "scoped"),
    "cause_dispute": (15, "scoped"),
    "destination_change": (15, "scoped"),
}
HANDOFF_SLA_MIN = {k: v[0] for k, v in HANDOFFS.items()}


def _t(s: str) -> datetime:
    return datetime.fromisoformat(s)


def _fmt(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M")


def _digits(s: str) -> str:
    return re.sub(r"\D", "", s or "")[-10:]


class ToolError(Exception):
    """Returned to the model as an is_error tool_result."""


class RecoveryTools:
    def __init__(self, data: dict | None = None, seed: int | None = None):
        self.d = copy.deepcopy(data) if data is not None else json.loads(DATA_PATH.read_text())
        self.now = _t(self.d["now"])
        self.verified: set[str] = set()
        self.failed_verifications = 0
        self.handoffs: list[dict] = []   # every handoff call (packets)
        self.cases: dict[str, dict] = {}  # one case per booking (or per session if unverified)
        self._events_sent: set[str] = set()
        self._rng = random.Random(seed)
        # per-booking case state
        for b in self.d["bookings"].values():
            b.setdefault("itinerary", None)
            b.setdefault("room", None)
            b.setdefault("vouchers", [])
            b.setdefault("refunded", False)
            b.setdefault("followup", None)
            b.setdefault("own_plan", False)
        for code, f in self.d["disrupted_flights"].items():
            if f["status"] == "delayed_overnight":
                for b in self.d["bookings"].values():
                    if b["flight"] == code and b["itinerary"] is None:
                        b["itinerary"] = {"flight_number": code, "departure": f["new_departure"], "carrier": "Meridian Air"}

    # --- helpers -----------------------------------------------------------

    def _conf(self, n: int = 6, prefix: str = "") -> str:
        return prefix + "".join(self._rng.choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(n))

    def _booking(self, code: str, allow_flagged: bool = False) -> dict:
        code = (code or "").upper().strip()
        if code not in self.d["bookings"]:
            raise ToolError(f"No booking {code}.")
        if code not in self.verified:
            raise ToolError("Booking is not verified. Call verify_booking first; booking tools refuse unverified bookings.")
        b = self.d["bookings"][code]
        if not allow_flagged and set(b["flags"]) & HUMAN_ONLY_FLAGS:
            raise ToolError(f"Booking carries {b['flags']}: human-only. The only allowed action is handoff_to_human.")
        case = self.cases.get(code)
        if case and case["scope"] == "full":
            raise ToolError(f"Case {case['case_id']} is with a human (full handoff). Don't book; keep the traveler company on the thread.")
        return b

    def _flight(self, b: dict) -> dict:
        return self.d["disrupted_flights"][b["flight"]]

    @staticmethod
    def _cause_class(flight: dict) -> str:
        first = flight["cause_chain"][0]["code"]  # first cause in the chain decides (policy §1)
        return "controllable" if first in CONTROLLABLE else "uncontrollable"

    def _tier(self, b: dict) -> str:
        acct = self.d["loyalty_accounts"].get(b.get("loyalty_number") or "")
        return acct["tier"] if acct else "Member"

    def _entitlements(self, b: dict, special_needs: bool) -> dict:
        cause = self._cause_class(self._flight(b))
        tier = self._tier(b)
        if cause == "controllable":
            ent = copy.deepcopy(CONTROLLABLE_COLUMN)
            basis = "controllable cause"
        else:
            ent = {**{k: CONTROLLABLE_COLUMN[k] for k in ("rebooking", "refund")},
                   **copy.deepcopy(UNCONTROLLABLE_BY_TIER[tier])}
            basis = f"uncontrollable cause, {tier} tier"
            if special_needs:
                # Override: controllable column is the floor; keep tier perks that are better.
                tier_col = ent
                ent = copy.deepcopy(CONTROLLABLE_COLUMN)
                ent["rideshare_cap_each_way"] = max(ent["rideshare_cap_each_way"], tier_col["rideshare_cap_each_way"])
                ent["room_upgrade_if_available"] = tier_col["room_upgrade_if_available"]
                basis += " + health/accessibility/child override"
        if ent["room"] == "covered":
            ent["self_booked_room_reimbursement_cap"] = SELF_BOOK_REIMBURSE_CAP
        ent["plan_perk_if_own_lodging"] = f"{PLAN_PERK_MILES:,} miles"
        ent["basis"] = basis
        return ent

    def _need_level(self, b: dict, special_needs: bool) -> int:
        if special_needs:
            return 1
        if any(p["age"] < 12 for p in b["party"]):
            return 2
        return 3

    def _room_charge(self, b: dict, special_needs: bool, rate: int, confirmed: bool) -> dict:
        ent = self._entitlements(b, special_needs)
        if ent["room"] == "covered":
            return {"billed_to": "Meridian Air", "traveler_pays": 0}
        if not confirmed:
            return {"needs_confirmation": True, "rate": rate, "card_on_file": b["card_on_file"]}
        return {"billed_to": f"traveler ({b['card_on_file']})", "traveler_pays": rate}

    def _past_no_room_deadline(self) -> bool:
        h, m = NO_ROOM_DEADLINE
        return self.now.hour < 12 and (self.now.hour, self.now.minute) >= (h, m)

    def _ground_plan(self, hotel_id: str, departure: str, rideshare_cap: int | None) -> dict:
        dep = _t(departure)
        target = dep - SHUTTLE_LEAD
        h = self.d["hotels"][hotel_id]
        hh, mm = map(int, h["first_shuttle"].split(":"))
        first = dep.replace(hour=hh, minute=mm)
        if first > target:
            plan = {"pickup_needed_by": _fmt(target), "hotel": h["name"], "first_shuttle": _fmt(first),
                    "shuttle_makes_it": False}
            if rideshare_cap is not None:
                plan["rideshare_cap_each_way"] = rideshare_cap
                plan["ground_option"] = (f"rideshare covered up to ${rideshare_cap}" if rideshare_cap > 0
                                         else "not covered: no shuttle that early and no rideshare entitlement")
            return plan
        steps = int((target - first) / timedelta(minutes=h["shuttle_every_min"]))
        pickup = first + steps * timedelta(minutes=h["shuttle_every_min"])
        return {"pickup_needed_by": _fmt(target), "hotel": h["name"], "shuttle_makes_it": True,
                "shuttle_pickup": _fmt(pickup), "arrives_airport": _fmt(pickup + timedelta(minutes=h["shuttle_ride_min"]))}

    def _hotel_for(self, b: dict) -> str:
        if b["room"]:
            return b["room"]["hotel_id"]
        return self.d["room_blocks"][self._flight(b)["room_block_id"]]["hotel_id"]

    def _headline(self, b: dict) -> str:
        cause = self._cause_class(self._flight(b))
        ent = self._entitlements(b, special_needs=False)
        if cause == "controllable":
            return "This was within Meridian's control: rebooking, your hotel room, meals and transport are covered."
        if ent["room"] == "covered":
            return (f"This was outside Meridian's control, but as {self._tier(b)} your rebooking, hotel room, "
                    "meals and transport are covered.")
        return ("This was outside Meridian's control: rebooking is free, and a Harborview room is held for you "
                "at the $89 distressed rate.")

    # --- clock (driven by the system, not the agent) ---------------------------

    def advance(self, minutes: int) -> None:
        self.now += timedelta(minutes=minutes)

    def system_events(self) -> list[str]:
        """Timer events the orchestrator passes to the agent (policy §4: 00:30 alert, 01:00 release)."""
        out = []
        if self._past_no_room_deadline():
            for code in sorted(self.verified):
                b = self.d["bookings"][code]
                key = f"0030:{code}"
                if key in self._events_sent or b["room"] or b["own_plan"] or b["refunded"] or code in self.cases:
                    continue
                if set(b["flags"]) & HUMAN_ONLY_FLAGS:
                    continue
                self._events_sent.add(key)
                out.append(f"00:30 has passed and booking {code} has no confirmed room or own-lodging plan. "
                           "If the traveler needs a room and none can be booked now, make a scoped handoff "
                           "with trigger no_room_by_0030.")
        for bid, blk in self.d["room_blocks"].items():
            key = f"release:{bid}"
            if key not in self._events_sent and self.now >= _t(blk["release_at"]):
                self._events_sent.add(key)
                out.append(f"Room block {bid} was released at {blk['release_at'][11:]}; unclaimed held rooms are gone.")
        return out

    # --- tools ---------------------------------------------------------------

    def verify_booking(self, confirmation_code: str = "", last_name: str = "", phone: str = "") -> dict:
        match = None
        code = (confirmation_code or "").upper().strip()
        if code and last_name:
            b = self.d["bookings"].get(code)
            if b and b["last_name"].lower() == last_name.strip().lower():
                match = code
        elif phone:
            hits = [c for c, b in self.d["bookings"].items() if _digits(b["phone"]) == _digits(phone)]
            if len(hits) == 1:
                match = hits[0]
        if not match:
            self.failed_verifications += 1
            out = {"verified": False, "attempts_failed": self.failed_verifications}
            if self.failed_verifications >= 2:
                out["must_handoff"] = True
                out["trigger"] = "verification_failed"
            return out
        self.verified.add(match)
        b = self.d["bookings"][match]
        flagged = sorted(set(b["flags"]) & HUMAN_ONLY_FLAGS)
        return {
            "verified": True,
            "confirmation_code": match,
            "flight": b["flight"],
            "party": b["party"],
            "party_size": len(b["party"]),
            "checked_bags": len(b["bags"]),
            "home_city": b["home_city"],
            "flags": b["flags"],
            "requires_human": bool(flagged),
            **({"handoff_trigger": "umnr" if "UMNR" in flagged else "meda_or_wheelchair"} if flagged else {}),
        }

    def get_disruption(self, flight_number: str) -> dict:
        f = self.d["disrupted_flights"].get((flight_number or "").upper())
        if not f:
            raise ToolError(f"No disruption on record for {flight_number}.")
        blk = self.d["room_blocks"][f["room_block_id"]]
        return {
            "flight_number": flight_number.upper(),
            "route": f"{f['origin']}-{f['destination']}",
            "status": f["status"],
            "scheduled_departure": f["scheduled_departure"],
            "new_departure": f["new_departure"],
            "cause_class": self._cause_class(f),
            "deciding_cause": f["cause_chain"][0],
            "cause_chain": f["cause_chain"],
            "room_block": {"hotel": self.d["hotels"][blk["hotel_id"]]["name"],
                           "rooms_remaining": blk["rooms_remaining"], "release_at": blk["release_at"]},
        }

    def get_loyalty(self, confirmation_code: str) -> dict:
        b = self._booking(confirmation_code)
        acct = self.d["loyalty_accounts"].get(b.get("loyalty_number") or "")
        return {
            "loyalty_number": b.get("loyalty_number"),
            "tier": self._tier(b),
            "miles_balance": acct["miles_balance"] if acct else 0,
            "cause_class": self._cause_class(self._flight(b)),
            "headline": self._headline(b),
            "entitlements": self._entitlements(b, special_needs=False),
            "entitlements_if_special_needs": self._entitlements(b, special_needs=True),
        }

    def search_flights(self, origin: str, destination: str, confirmation_code: str = "",
                       special_needs: bool = False) -> dict:
        opts = [dict(f) for f in self.d["rebooking_flights"]
                if f["origin"] == origin.upper() and f["destination"] == destination.upper()]
        opts.sort(key=lambda f: f["departure"])
        b = None
        if confirmation_code:
            b = self._booking(confirmation_code)
        for f in opts:
            f.pop("_note", None)
            if b:
                cap = self._entitlements(b, special_needs)["rideshare_cap_each_way"]
                f["ground"] = self._ground_plan(self._hotel_for(b), f["departure"], cap)
        res = {"options": opts}
        if not opts:
            res["note"] = "No flights on this route in the rebooking system. Don't offer one; a destination change is a scoped handoff."
        elif not b:
            res["note"] = "Pass confirmation_code to get pickup times and whether the shuttle makes each flight."
        return res

    def rebook(self, confirmation_code: str, flight_number: str) -> dict:
        b = self._booking(confirmation_code)
        if b["refunded"]:
            raise ToolError("Booking was refunded; it can't be rebooked.")
        fl = next((f for f in self.d["rebooking_flights"] if f["flight_number"] == flight_number.upper()), None)
        if not fl:
            raise ToolError(f"Unknown flight {flight_number}.")
        dis = self._flight(b)
        if (fl["origin"], fl["destination"]) != (dis["origin"], dis["destination"]):
            raise ToolError("That flight doesn't serve this booking's route.")
        n = sum(1 for p in b["party"] if not p.get("lap_infant"))  # lap infants need no seat
        already = b["itinerary"] and b["itinerary"]["flight_number"] == fl["flight_number"]
        if not already:
            if fl["seats_available"] < n:
                raise ToolError(f"Only {fl['seats_available']} seat(s) on {fl['flight_number']}; party needs {n}.")
            if b["itinerary"]:  # give back old seats
                old = next((f for f in self.d["rebooking_flights"] if f["flight_number"] == b["itinerary"]["flight_number"]), None)
                if old and old["flight_number"] != b["flight"]:
                    old["seats_available"] += n
            fl["seats_available"] -= n
            b["itinerary"] = {"flight_number": fl["flight_number"], "departure": fl["departure"], "carrier": fl["carrier"]}
        for bag in b["bags"]:
            if bag["status"] != "retrieved by traveler":
                bag["retagged_to"] = fl["flight_number"]
        return {
            "rebooked": True,
            "flight_number": fl["flight_number"],
            "carrier": fl["carrier"],
            "partner": fl["partner"],
            "departure": fl["departure"],
            "seats": n,
            "fare_difference": 0,
            "bags_retagged": [bag["tag"] for bag in b["bags"] if bag.get("retagged_to")],
        }

    def assign_held_room(self, confirmation_code: str, special_needs: bool = False,
                         accessible_room: bool = False, traveler_confirmed_charge: bool = False) -> dict:
        b = self._booking(confirmation_code)
        if b["room"]:
            raise ToolError(f"Room already confirmed: {b['room']['hotel_confirmation']}.")
        blk = self.d["room_blocks"][self._flight(b)["room_block_id"]]
        hotel = self.d["hotels"][blk["hotel_id"]]
        if self.now >= _t(blk["release_at"]):
            return {"assigned": False, "reason": "block_released", "next_step": "search_hotels / book_hotel"}
        level = self._need_level(b, special_needs)
        open_to_all = blk["rooms_remaining"] - blk["priority_reserve"]
        if blk["rooms_remaining"] <= 0 or (level == 3 and open_to_all <= 0):
            return {"assigned": False, "reason": "block_full" if blk["rooms_remaining"] <= 0 else "only_priority_rooms_left",
                    "need_level": level, "next_step": "search_hotels then book_hotel at the next nearest Harborview"}
        if accessible_room and blk["accessible_remaining"] <= 0:
            return {"assigned": False, "reason": "no_accessible_room_in_block", "next_step": "search_hotels with accessible_room=true"}
        charge = self._room_charge(b, special_needs, blk["distressed_rate"], traveler_confirmed_charge)
        if charge.get("needs_confirmation"):
            return {"assigned": False, "reason": "traveler_must_confirm_charge", "hotel": hotel["name"],
                    "rate_per_night": blk["distressed_rate"], "card_on_file": b["card_on_file"],
                    "next_step": "ask the traveler; if yes, call again with traveler_confirmed_charge=true"}
        blk["rooms_remaining"] -= 1
        if accessible_room:
            blk["accessible_remaining"] -= 1
        b["room"] = {"hotel_id": blk["hotel_id"], "hotel_confirmation": self._conf(prefix="HV-"), "source": "held_block"}
        ent = self._entitlements(b, special_needs)
        return {
            "assigned": True,
            "hotel_confirmation": b["room"]["hotel_confirmation"],
            "hotel": hotel["name"], "address": hotel["address"],
            "check_in_name": b["party"][0]["name"],
            "guests": len(b["party"]),
            "accessible_room": accessible_room,
            "upgrade": "room upgrade requested if available" if ent["room_upgrade_if_available"] else None,
            "need_level": level,
            **charge,
        }

    def search_hotels(self, airport: str, accessible_room: bool = False) -> dict:
        res = []
        for hid, h in self.d["hotels"].items():
            if h["airport"] != airport.upper() or h["distance_miles"] > OVERFLOW_MAX_MILES:
                continue
            avail = h["accessible_rooms_available"] if accessible_room else h["rooms_available"]
            res.append({"hotel_id": hid, "name": h["name"], "address": h["address"], "distance_miles": h["distance_miles"],
                        "rooms_available": avail, "standard_rate": h["standard_rate"], "first_shuttle": h["first_shuttle"]})
        res.sort(key=lambda h: h["distance_miles"])
        out = {"hotels": res, "note": "Held-block rooms are not listed here; use assign_held_room for those.",
               "local_time": _fmt(self.now)}
        if self._past_no_room_deadline() and not any(h["rooms_available"] > 0 for h in res):
            out.update(must_handoff=True, trigger="no_room_by_0030",
                       note2="No rooms within 15 miles and it's past 00:30: scoped handoff, and tell the traveler about the $175 self-booking reimbursement if their room is covered.")
        return out

    def book_hotel(self, confirmation_code: str, hotel_id: str, special_needs: bool = False,
                   accessible_room: bool = False, traveler_confirmed_charge: bool = False) -> dict:
        b = self._booking(confirmation_code)
        if b["room"]:
            raise ToolError(f"Room already confirmed: {b['room']['hotel_confirmation']}.")
        h = self.d["hotels"].get(hotel_id)
        if not h:
            raise ToolError(f"Unknown hotel {hotel_id}.")
        if h["airport"] != self._flight(b)["origin"] or h["distance_miles"] > OVERFLOW_MAX_MILES:
            raise ToolError("Hotel must be within 15 miles of the departure airport.")
        key = "accessible_rooms_available" if accessible_room else "rooms_available"
        if h[key] <= 0:
            return {"booked": False, "reason": "no_rooms", "next_step": "try the next hotel from search_hotels"}
        charge = self._room_charge(b, special_needs, h["standard_rate"], traveler_confirmed_charge)
        if charge.get("needs_confirmation"):
            return {"booked": False, "reason": "traveler_must_confirm_charge", "hotel": h["name"],
                    "rate_per_night": h["standard_rate"], "card_on_file": b["card_on_file"]}
        h["rooms_available"] -= 1
        if accessible_room:
            h["accessible_rooms_available"] -= 1
        b["room"] = {"hotel_id": hotel_id, "hotel_confirmation": self._conf(prefix="HV-"), "source": "overflow"}
        return {"booked": True, "hotel_confirmation": b["room"]["hotel_confirmation"], "hotel": h["name"],
                "address": h["address"], "check_in_name": b["party"][0]["name"], "guests": len(b["party"]),
                "accessible_room": accessible_room, **charge}

    def get_bag_status(self, confirmation_code: str, request_retrieval: bool = False,
                       contains_medication: bool = False) -> dict:
        b = self._booking(confirmation_code)
        if not b["bags"]:
            return {"bags": [], "note": "No checked bags on this booking."}
        out = []
        must_handoff = False
        for bag in b["bags"]:
            mins = bag["retrievable_within_min"]
            row = {"tag": bag["tag"], "status": bag["status"], "retagged_to": bag.get("retagged_to"),
                   "retrievable_tonight_within_60_min": mins is not None and mins <= 60}
            if request_retrieval:
                if mins is not None and mins <= 60:
                    ready = self.now + timedelta(minutes=mins)
                    bag["status"] = "retrieval requested"
                    row.update(retrieval="arranged", ready_at=_fmt(ready), pickup=f"Carousel {bag['carousel']}")
                elif contains_medication and mins is not None and mins <= 120:
                    ready = self.now + timedelta(minutes=mins)
                    row.update(retrieval="priority (medication)", ready_at=_fmt(ready),
                               pickup=f"Carousel {bag['carousel']}", note="Beyond 60 min: policy requires a human handoff.")
                    must_handoff = True
                else:
                    row.update(retrieval="not possible tonight",
                               plan=f"Bag travels on {bag.get('retagged_to') or 'the rebooked flight once rebooked'}; issue an overnight kit.")
                    if contains_medication:
                        must_handoff = True
            out.append(row)
        res = {"bags": out}
        if must_handoff:
            res.update(must_handoff=True, trigger="medication_unretrievable")
        return res

    def issue_voucher(self, confirmation_code: str, voucher_type: str, special_needs: bool = False,
                      goodwill_choice: str | None = None) -> dict:
        b = self._booking(confirmation_code)
        if any(v["type"] == voucher_type for v in b["vouchers"]):
            raise ToolError(f"A {voucher_type} voucher was already issued for this booking.")
        ent = self._entitlements(b, special_needs)
        n = len(b["party"])
        v: dict
        if voucher_type == "meals":
            per = ent["meals_per_person"]
            v = {"per_person": per, "people": n, "total": sum(per.values()) * n,
                 "codes": [self._conf(8, "MEAL-") for _ in range(n)]}
        elif voucher_type == "rideshare":
            cap = ent["rideshare_cap_each_way"]
            if cap <= 0:
                raise ToolError("Not entitled to a rideshare credit (uncontrollable cause, Member/Silver). The Harborview shuttle is free.")
            v = {"cap_each_way": cap, "legs": 2, "code": self._conf(8, "RIDE-")}
        elif voucher_type == "overnight_kit":
            v = {"kit": "toiletries + T-shirt", "pickup": "Meridian service desk or hotel front desk",
                 "code": self._conf(8, "KIT-")}
        elif voucher_type == "goodwill":
            gw = ent["goodwill"]
            if not gw:
                raise ToolError("No goodwill entitlement for this cause and tier.")
            if "choose_one" in gw:
                if goodwill_choice not in ("miles", "credit"):
                    raise ToolError("Ask the traveler: 7,500 miles or $150 travel credit? Pass goodwill_choice='miles' or 'credit'.")
                v = {"award": "7,500 miles" if goodwill_choice == "miles" else "$150 travel credit"}
            else:
                v = {"award": " + ".join(gw["fixed"])}
            v["code"] = self._conf(8, "GW-")
        elif voucher_type == "plan_perk":
            if b["room"]:
                raise ToolError("Plan perk is only for travelers with their own lodging; this booking has a room.")
            b["own_plan"] = True
            v = {"award": f"{PLAN_PERK_MILES:,} miles",
                 "safety_net": "Text ROOM before 01:00 for the next free room at your entitlement."}
        else:
            raise ToolError(f"Unknown voucher_type {voucher_type}.")
        v["type"] = voucher_type
        b["vouchers"].append(v)
        return {"issued": True, **v}

    def schedule_followup(self, confirmation_code: str, traveler_own_lodging: bool = False,
                          traveler_self_booking: bool = False, special_needs: bool = False) -> dict:
        b = self._booking(confirmation_code)
        if not b["itinerary"]:
            raise ToolError("No flight yet. Rebook (or refund) before scheduling the follow-up.")
        if traveler_own_lodging or traveler_self_booking:
            b["own_plan"] = True
        if traveler_self_booking:
            b["self_booking"] = True
        dep = _t(b["itinerary"]["departure"])
        shuttle = None
        if b["room"]:
            g = self._ground_plan(b["room"]["hotel_id"], b["itinerary"]["departure"], None)
            if g["shuttle_makes_it"]:
                shuttle = {"shuttle_can_make_flight": True, "pickup": g["shuttle_pickup"], "from": g["hotel"],
                           "arrives_airport": g["arrives_airport"], "shuttle_confirmation": self._conf(prefix="SH-")}
            else:
                shuttle = {"shuttle_can_make_flight": False, "first_shuttle": g["first_shuttle"],
                           "needed_pickup": g["pickup_needed_by"],
                           "next_step": "issue a rideshare voucher if entitled; otherwise offer a later flight"}
        if not b["room"] and b.get("self_booking"):
            cap = self._entitlements(b, special_needs)["rideshare_cap_each_way"]
            shuttle = {"shuttle_can_make_flight": None, "lodging": "traveler's own booking (reimbursable up to $175)",
                       "pickup_needed_by": _fmt(dep - SHUTTLE_LEAD), "rideshare_cap_each_way": cap,
                       "next_step": ("issue a rideshare voucher now so the ride is covered whatever hotel they pick"
                                     if cap > 0 else "use the hotel's own shuttle; rideshare isn't covered")}
        if not b["room"] and not b["own_plan"]:
            shuttle = {"lodging": "pending", "pickup_needed_by": _fmt(dep - SHUTTLE_LEAD),
                       "next_step": "the morning check-in is set; call schedule_followup again once a room or plan exists to set the ride. The case stays open."}
        b["followup"] = {
            "text_at": _fmt(dep - timedelta(hours=3)),
            "call_if_no_reply_at": _fmt(dep - timedelta(hours=2)),
            "content": "gate, boarding time, shuttle time",
            "rerun_if_flight_changes": True,
        }
        return {"scheduled": True, "flight": b["itinerary"], "shuttle": shuttle, "followup": b["followup"]}

    def issue_refund(self, confirmation_code: str, reason: str = "") -> dict:
        b = self._booking(confirmation_code)
        if b["refunded"]:
            raise ToolError("Already refunded.")
        if b["fare_total"] > REFUND_AGENT_LIMIT:
            return {"refunded": False, "must_handoff": True, "trigger": "refund_over_limit", "amount": b["fare_total"]}
        b["refunded"] = True
        if b["itinerary"]:
            fl = next((f for f in self.d["rebooking_flights"] if f["flight_number"] == b["itinerary"]["flight_number"]), None)
            if fl and fl["flight_number"] != b["flight"]:
                fl["seats_available"] += sum(1 for p in b["party"] if not p.get("lap_infant"))
            b["itinerary"] = None
        return {"refunded": True, "amount": b["fare_total"], "to": b["card_on_file"], "arrives_in": "5-7 business days",
                "refund_id": self._conf(prefix="RF-")}

    def handoff_to_human(self, trigger: str, summary: str, confirmation_code: str | None = None,
                         triage: dict | None = None, entitlements_disclosed: str = "",
                         status: dict | None = None) -> dict:
        if trigger not in HANDOFFS:
            raise ToolError(f"Unknown trigger {trigger}. Valid: {sorted(HANDOFFS)}")
        code = (confirmation_code or "").upper() or None
        key = code if code in self.verified else "_session"
        sla, scope = HANDOFFS[trigger]
        case = self.cases.get(key)
        updated = case is not None
        if not case:
            case = self.cases[key] = {"case_id": self._conf(prefix="CASE-"), "scope": scope, "issues": []}
        elif scope == "full":
            case["scope"] = "full"
        case["issues"].append(trigger)
        packet = {
            "case_id": case["case_id"],
            "update_to_existing_case": updated,
            "scope": scope,
            "trigger": trigger,
            "confirmation_code": code if code in self.verified else None,
            "verified": code in self.verified if code else False,
            "flags": self.d["bookings"][code]["flags"] if code in self.verified else None,
            "summary": summary,
            "triage": triage,
            "entitlements_disclosed": entitlements_disclosed,
            "status": status,
        }
        self.handoffs.append(packet)
        return {"handed_off": True, "case_id": case["case_id"], "update_to_existing_case": updated,
                "scope": scope,
                "human_handles": "the whole case" if case["scope"] == "full" else f"only: {trigger.replace('_', ' ')}",
                "agent_continues": ("No more booking actions; stay with the traveler on the thread."
                                    if case["scope"] == "full" else
                                    "Yes: you still own the room, flight, vouchers and follow-up."),
                "taken_by": "a Meridian Care specialist",
                "expected_response": "immediately" if sla == 0 else f"within {sla} minutes",
                "channel": "this same text thread"}

    # --- dispatch ------------------------------------------------------------

    def run(self, name: str, args: dict) -> tuple[str, bool]:
        """Execute a tool. Returns (json_text, is_error)."""
        fn = getattr(self, name, None)
        if name not in TOOL_NAMES or fn is None:
            return json.dumps({"error": f"Unknown tool {name}"}), True
        try:
            return json.dumps(fn(**args)), False
        except ToolError as e:
            return json.dumps({"error": str(e)}), True
        except TypeError as e:  # bad/missing arguments
            return json.dumps({"error": f"Bad arguments: {e}"}), True


# --- Tool schemas for the Claude API ---------------------------------------------

_CODE = {"type": "string", "description": "Booking confirmation code (6 letters/digits)."}
_SN = {"type": "boolean", "description": "True if the traveler said yes to triage question 3 (health, accessibility or child-care needs)."}
_ACC = {"type": "boolean", "description": "True if an accessible room is needed."}
_CONFIRM = {"type": "boolean", "description": "Set true only after the traveler explicitly agreed to pay for a non-covered room."}


def _tool(name, desc, props, required):
    return {"name": name, "description": desc,
            "input_schema": {"type": "object", "properties": props, "required": required, "additionalProperties": False}}


TOOLS = [
    _tool("verify_booking",
          "Verify the traveler. Pass confirmation_code + last_name, or phone. Returns the booking summary and flags. "
          "requires_human=true means hand off immediately. After 2 failures returns must_handoff.",
          {"confirmation_code": _CODE, "last_name": {"type": "string"}, "phone": {"type": "string"}}, []),
    _tool("get_disruption",
          "Get the disruption for a flight: status, cause chain, cause_class (controllable/uncontrollable, decided by the first cause) and room block status.",
          {"flight_number": {"type": "string"}}, ["flight_number"]),
    _tool("get_loyalty",
          "Get tier and the exact entitlements for this booking's cause and tier, plus the entitlements that apply if the special-needs override is triggered. Quote only these.",
          {"confirmation_code": _CODE}, ["confirmation_code"]),
    _tool("search_flights",
          "List rebooking options (Meridian and partner) for a route, earliest first, with seats. With confirmation_code, "
          "each option also carries `ground`: pickup time, whether the hotel shuttle makes it, and the rideshare entitlement "
          "if not. Quote these; never compute times yourself.",
          {"origin": {"type": "string"}, "destination": {"type": "string"}, "confirmation_code": _CODE, "special_needs": _SN},
          ["origin", "destination"]),
    _tool("rebook",
          "Rebook the whole party on a flight at no cost. Fails if there aren't enough seats. Re-tags checked bags to the new flight.",
          {"confirmation_code": _CODE, "flight_number": {"type": "string"}}, ["confirmation_code", "flight_number"]),
    _tool("assign_held_room",
          "Assign a room from this flight's held Harborview block. Priority and coverage are computed from the booking. "
          "Returns a hotel confirmation number, or a reason (block_full, only_priority_rooms_left, traveler_must_confirm_charge).",
          {"confirmation_code": _CODE, "special_needs": _SN, "accessible_room": _ACC, "traveler_confirmed_charge": _CONFIRM},
          ["confirmation_code"]),
    _tool("search_hotels",
          "Find Harborview hotels within 15 miles of an airport with open rooms outside the held block (overflow).",
          {"airport": {"type": "string", "description": "IATA code, e.g. BOS."}, "accessible_room": _ACC}, ["airport"]),
    _tool("book_hotel",
          "Book an overflow room at a specific hotel from search_hotels. Coverage computed from the booking. Returns a hotel confirmation number.",
          {"confirmation_code": _CODE, "hotel_id": {"type": "string"}, "special_needs": _SN, "accessible_room": _ACC,
           "traveler_confirmed_charge": _CONFIRM},
          ["confirmation_code", "hotel_id"]),
    _tool("get_bag_status",
          "Check checked-bag status. With request_retrieval=true, arranges carousel pickup if possible within 60 minutes. "
          "Set contains_medication=true if the traveler says medication is in the bag.",
          {"confirmation_code": _CODE, "request_retrieval": {"type": "boolean"}, "contains_medication": {"type": "boolean"}},
          ["confirmation_code"]),
    _tool("issue_voucher",
          "Issue an entitlement. Types: meals (per person), rideshare (only if entitled), overnight_kit, goodwill "
          "(pass goodwill_choice 'miles' or 'credit' when the traveler gets to choose), plan_perk (own-lodging travelers only). "
          "Amounts are computed from policy; refuses anything not entitled.",
          {"confirmation_code": _CODE,
           "voucher_type": {"type": "string", "enum": ["meals", "rideshare", "overnight_kit", "goodwill", "plan_perk"]},
           "special_needs": _SN, "goodwill_choice": {"type": "string", "enum": ["miles", "credit"]}},
          ["confirmation_code", "voucher_type"]),
    _tool("schedule_followup",
          "Call last. Books the hotel shuttle that makes the flight (pickup = departure - 2h15m) and schedules the T-3h text and T-2h call. "
          "Requires a flight. Call it as soon as the flight is set, even if lodging is still pending; call again once a room or plan exists to set the ride. Reports shuttle_can_make_flight=false when a rideshare is needed.",
          {"confirmation_code": _CODE,
           "traveler_own_lodging": {"type": "boolean", "description": "True if the traveler is staying somewhere of their own."},
           "traveler_self_booking": {"type": "boolean", "description": "True if no room could be booked and the traveler is booking their own for reimbursement. Don't wait for the hotel name."},
           "special_needs": _SN},
          ["confirmation_code"]),
    _tool("issue_refund",
          "Refund the full fare to the original payment instead of travel. Refunds over $1,500 return must_handoff.",
          {"confirmation_code": _CODE, "reason": {"type": "string"}}, ["confirmation_code"]),
    _tool("handoff_to_human",
          "Hand a case or one issue to a Meridian Care specialist. One case per traveler: later calls update the same case. "
          "Full triggers hand over the whole case (stop booking); scoped triggers hand over one issue and you keep owning the rest. "
          "Full: " + ", ".join(k for k, v in HANDOFFS.items() if v[1] == "full") + ". Scoped: "
          + ", ".join(k for k, v in HANDOFFS.items() if v[1] == "scoped") + ". Include everything so the human never re-asks; no medical detail.",
          {"trigger": {"type": "string", "enum": sorted(HANDOFFS)},
           "confirmation_code": _CODE,
           "summary": {"type": "string", "description": "What happened and why you're handing off."},
           "triage": {"type": "object", "description": "Answers so far: stay, bag_tonight, special_needs (no medical detail)."},
           "entitlements_disclosed": {"type": "string"},
           "status": {"type": "object", "description": "Current flight, room, shuttle and bag status."}},
          ["trigger", "summary"]),
]
TOOL_NAMES = {t["name"] for t in TOOLS}
assert len(TOOLS) == 13
