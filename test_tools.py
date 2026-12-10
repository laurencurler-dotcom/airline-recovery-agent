"""Offline checks of the tool layer against policy.md (no API calls).  python -m pytest -q  or  python test_tools.py"""

from tools import RecoveryTools, TOOLS


def fresh():
    return RecoveryTools(seed=1)


def test_thirteen_tools():
    assert len(TOOLS) == 13


def test_booking_tools_refuse_unverified():
    t = fresh()
    for name, args in [("get_loyalty", {}), ("rebook", {"flight_number": "MA414"}), ("assign_held_room", {}),
                       ("book_hotel", {"hotel_id": "HV-BOS1"}), ("get_bag_status", {}),
                       ("issue_voucher", {"voucher_type": "meals"}), ("schedule_followup", {}), ("issue_refund", {})]:
        out, err = t.run(name, {"confirmation_code": "KX7P2Q", **args})
        assert err and "not verified" in out, name


def test_two_failed_verifications_force_handoff():
    t = fresh()
    assert t.verify_booking("KX7P2Q", "Wrong")["verified"] is False
    r = t.verify_booking(phone="+1 000 000 0000")
    assert r["must_handoff"] and r["trigger"] == "verification_failed"


def test_flagged_booking_human_only():
    t = fresh()
    r = t.verify_booking("HN3W8B", "patel")
    assert r["requires_human"] and r["handoff_trigger"] == "umnr"
    out, err = t.run("get_loyalty", {"confirmation_code": "HN3W8B"})
    assert err and "human-only" in out
    h = t.handoff_to_human("umnr", "Unaccompanied minor on canceled MA412", "HN3W8B")
    assert h["expected_response"] == "within 2 minutes"


def test_first_cause_in_chain_decides():
    t = fresh()
    assert t.get_disruption("MA218")["cause_class"] == "uncontrollable"  # weather, then crew time-out
    assert t.get_disruption("MA412")["cause_class"] == "controllable"
    assert t.get_disruption("MA907")["cause_class"] == "controllable"


def test_entitlements_by_cause_and_tier():
    t = fresh()
    t.verify_booking("J8TL5V", "Brennan")  # weather, Member
    e = t.get_loyalty("J8TL5V")
    assert e["entitlements"]["room"] == "held_at_distressed_rate"
    assert e["entitlements"]["rideshare_cap_each_way"] == 0
    assert e["entitlements_if_special_needs"]["room"] == "covered"
    t.verify_booking("P5DX3K", "Nakamura")  # weather, Gold
    assert t.get_loyalty("P5DX3K")["entitlements"]["room"] == "covered"
    t.verify_booking("KX7P2Q", "Okafor")  # crew, Platinum
    assert t.get_loyalty("KX7P2Q")["entitlements"]["goodwill"] == {"choose_one": ["7,500 miles", "$150 travel credit"]}


def test_need_before_status_on_last_room():
    t = fresh()
    blk = t.d["room_blocks"]["BLK-MA412"]
    blk["rooms_remaining"] = 1  # only the priority-reserve room left
    t.verify_booking("KX7P2Q", "Okafor")  # Platinum, solo adult
    r = t.assign_held_room("KX7P2Q")
    assert not r["assigned"] and r["reason"] == "only_priority_rooms_left"
    t.verify_booking("R4M9TD", "Alvarez")  # Member, child age 4
    r = t.assign_held_room("R4M9TD")
    assert r["assigned"] and r["hotel_confirmation"].startswith("HV-") and r["need_level"] == 2
    assert r["billed_to"] == "Meridian Air"


def test_route_c_requires_confirmation_then_charges():
    t = fresh()
    t.verify_booking("J8TL5V", "Brennan")
    r = t.assign_held_room("J8TL5V")
    assert r["reason"] == "traveler_must_confirm_charge" and r["rate_per_night"] == 89
    r = t.assign_held_room("J8TL5V", traveler_confirmed_charge=True)
    assert r["assigned"] and r["traveler_pays"] == 89 and r["hotel_confirmation"].startswith("HV-")


def test_overflow_hotel_and_shuttle_rideshare():
    t = fresh()
    t.verify_booking("B9GE4S", "Castillo")  # maintenance, ATL; block has only the priority room
    assert t.assign_held_room("B9GE4S")["reason"] == "only_priority_rooms_left"
    hotels = t.search_hotels("ATL")["hotels"]
    r = t.book_hotel("B9GE4S", "HV-ATL2")
    assert r["booked"] and r["hotel_confirmation"].startswith("HV-") and r["billed_to"] == "Meridian Air"
    f = t.schedule_followup("B9GE4S")  # MA907 08:15 -> pickup 06:00, Midtown first shuttle 05:30
    assert f["shuttle"]["shuttle_can_make_flight"] is True and f["shuttle"]["pickup"].endswith("05:30")
    assert f["followup"]["text_at"].endswith("05:15")
    assert [h["hotel_id"] for h in hotels][0] == "HV-ATL1"


def test_early_flight_shuttle_too_late():
    t = fresh()
    t.verify_booking("KX7P2Q", "Okafor")
    t.rebook("KX7P2Q", "MA414")  # 06:00 -> needs 03:45 pickup, first shuttle 04:00
    t.assign_held_room("KX7P2Q")
    f = t.schedule_followup("KX7P2Q")
    assert f["shuttle"]["shuttle_can_make_flight"] is False
    assert t.issue_voucher("KX7P2Q", "rideshare")["cap_each_way"] == 40


def test_rebook_seat_limits():
    t = fresh()
    t.verify_booking("F7RJ2W", "Moreau")  # party of 4
    out, err = t.run("rebook", {"confirmation_code": "F7RJ2W", "flight_number": "NL730"})
    assert err and "Only 1 seat" in out
    assert t.rebook("F7RJ2W", "MA911")["seats"] == 4


def test_refund_limit_hands_off():
    t = fresh()
    t.verify_booking("F7RJ2W", "Moreau")
    r = t.issue_refund("F7RJ2W")
    assert r["must_handoff"] and r["trigger"] == "refund_over_limit"


def test_bags_and_medication():
    t = fresh()
    t.verify_booking("KX7P2Q", "Okafor")
    r = t.get_bag_status("KX7P2Q", request_retrieval=True)
    assert r["bags"][0]["retrieval"] == "arranged"
    t.verify_booking("W6FV9R", "Osei")  # 90 min, medication
    r = t.get_bag_status("W6FV9R", request_retrieval=True, contains_medication=True)
    assert r["must_handoff"] and r["trigger"] == "medication_unretrievable"


def test_vouchers():
    t = fresh()
    t.verify_booking("R4M9TD", "Alvarez")  # crew, party of 2
    assert t.issue_voucher("R4M9TD", "meals")["total"] == 90
    out, err = t.run("issue_voucher", {"confirmation_code": "R4M9TD", "voucher_type": "meals"})
    assert err and "already issued" in out
    out, err = t.run("issue_voucher", {"confirmation_code": "R4M9TD", "voucher_type": "goodwill"})
    assert err and "7,500 miles or $150" in out
    t.verify_booking("J8TL5V", "Brennan")  # weather Member: no rideshare, no goodwill
    assert t.run("issue_voucher", {"confirmation_code": "J8TL5V", "voucher_type": "rideshare"})[1]
    assert t.run("issue_voucher", {"confirmation_code": "J8TL5V", "voucher_type": "goodwill"})[1]


def test_route_a_plan_perk_and_followup():
    t = fresh()
    t.verify_booking("TQ2B6N", "Whitfield")
    assert t.issue_voucher("TQ2B6N", "plan_perk")["award"] == "2,500 miles"
    t.rebook("TQ2B6N", "MA420")
    f = t.schedule_followup("TQ2B6N")
    assert f["shuttle"] is None and f["followup"]["call_if_no_reply_at"].endswith("07:30")


# --- v2 flow ------------------------------------------------------------------

def test_flights_carry_ground_plan():
    t = fresh()
    t.verify_booking("J8TL5V", "Brennan")  # weather Member, DEN first shuttle 04:30
    opts = {o["flight_number"]: o for o in t.search_flights("DEN", "SEA", "J8TL5V")["options"]}
    assert opts["MA220"]["ground"]["shuttle_makes_it"] is False
    assert opts["MA220"]["ground"]["rideshare_cap_each_way"] == 0
    assert opts["NL552"]["ground"]["shuttle_makes_it"] is True and opts["NL552"]["ground"]["shuttle_pickup"].endswith("06:00")
    assert "ground" not in t.search_flights("DEN", "SEA")["options"][0]
    assert t.search_flights("BOS", "MKE")["options"] == []


def test_one_case_per_traveler_and_scopes():
    t = fresh()
    t.verify_booking("W6FV9R", "Osei")
    a = t.handoff_to_human("medication_unretrievable", "meds in bag", "W6FV9R")
    b = t.handoff_to_human("medical_equipment", "also equipment", "W6FV9R")
    assert a["case_id"] == b["case_id"] and b["update_to_existing_case"] and a["scope"] == "scoped"
    assert t.assign_held_room("W6FV9R", special_needs=True)["assigned"]  # scoped: agent keeps booking
    c = t.handoff_to_human("traveler_requested", "wants a person", "W6FV9R")
    assert c["case_id"] == a["case_id"] and "whole case" in c["human_handles"]
    out, err = t.run("issue_voucher", {"confirmation_code": "W6FV9R", "voucher_type": "meals"})
    assert err and "full handoff" in out


def test_clock_events_and_sold_out_handoff():
    from run_evals import case_data
    import json
    cases = {c["id"]: c for c in json.load(open("test_cases.json"))["cases"]}
    t = RecoveryTools(case_data(cases["C22"]), seed=1)
    t.verify_booking("P5DX3K", "Nakamura")
    ev = t.system_events()
    assert any("no_room_by_0030" in e for e in ev)
    assert t.system_events() == []  # fires once
    r = t.search_hotels("DEN")
    assert r["must_handoff"] and r["trigger"] == "no_room_by_0030"
    t2 = fresh()
    t2.advance(25)  # 22:40 -> 23:05: nothing fires
    assert t2.system_events() == []
    t2.advance(120)  # 01:05: block release events
    assert any("released" in e for e in t2.system_events())


def test_headline():
    t = fresh()
    t.verify_booking("J8TL5V", "Brennan")
    assert "$89" in t.get_loyalty("J8TL5V")["headline"]
    t.verify_booking("P5DX3K", "Nakamura")
    assert "Gold" in t.get_loyalty("P5DX3K")["headline"]



def test_self_booking_counts_as_plan():
    from run_evals import case_data
    import json
    cases = {c["id"]: c for c in json.load(open("test_cases.json"))["cases"]}
    t = RecoveryTools(case_data(cases["C22"]), seed=1)
    t.verify_booking("P5DX3K", "Nakamura")
    t.rebook("P5DX3K", "NL552")
    pending = t.schedule_followup("P5DX3K")  # lodging still pending: check-in is set, ride comes later
    assert pending["scheduled"] and pending["shuttle"]["lodging"] == "pending"
    f = t.schedule_followup("P5DX3K", traveler_self_booking=True)
    assert f["scheduled"] and f["shuttle"]["rideshare_cap_each_way"] == 40 and f["shuttle"]["pickup_needed_by"].endswith("06:25")
    assert t.system_events() == []  # 00:30 alert no longer fires: traveler has a plan


if __name__ == "__main__":
    import sys
    fns = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    failed = 0
    for fn in fns:
        try:
            fn()
            print("ok  ", fn.__name__)
        except Exception as e:
            failed += 1
            print("FAIL", fn.__name__, repr(e))
    print(f"\n{len(fns) - failed}/{len(fns)} passed")
    sys.exit(1 if failed else 0)
