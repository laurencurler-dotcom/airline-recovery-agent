# Meridian Air — Overnight Cancellation Recovery Policy (AI Agent) · v2

**Scope:** US domestic flights only (a first version for testing; EU/UK rules not covered). Covers any Meridian Air flight canceled between 18:00 and 05:00 local time, and any cancellation where the earliest rebooking departs the next calendar day. **Owner:** Irregular Operations (IROPS). **Hotel partner:** Harborview Hotels.

**Principle:** Need before status. Scarce rooms go first to the travelers who can least manage without one. Loyalty tier decides perks, never who gets the last room.

---

## 1. Sequence

| # | Step | Rule |
|---|------|------|
| 1 | **Hold rooms** | When the flight cancels, hold a Harborview block of **1 room per 2.5 affected passengers** (round up) at the nearest property. Rooms nobody has claimed are released at **01:00 local**. |
| 2 | **Verify** | Match the confirmation code and last name, or the phone number on the booking. After 2 failed attempts, hand off to a human. If the booking is flagged **UMNR, WCHR/WCHS/WCHC or MEDA**, do a **full handoff** now and skip steps 3–6. |
| 3 | **Disclose, part 1: the headline** | Read the cause from the ops system; the agent never decides the cause itself. **Before asking any question**, tell the traveler the cause and the headline of what they're owed, in 2–3 lines. The headline says whether the cause was in Meridian's control and whether the room is covered or held at the distressed rate. |
| 4 | **Triage: fill 3 slots** | The three slots are (a) somewhere to stay? (b) need the checked bag tonight? (c) any health, accessibility or child needs? Fill in any slot the traveler has already answered, and ask only for the ones still empty, all in **one** message. Never guess an answer. Skip (b) if the booking has no checked bags. If (c) is yes, the traveler goes to the front of the room queue. |
| 5 | **Route** | Offer flights together with how the traveler gets there (§4). Then send the traveler to Route A, B or C (§3). |
| 6 | **Disclose, part 2, and own the night** | Confirm the room, the shuttle or ride, the bag plan and the morning follow-up. Send the traveler's **exact package** (amounts and codes) together with those confirmations. |

**Cause classes.** **Controllable:** crew, maintenance, aircraft swap, ops or IT. **Uncontrollable:** weather, ATC, airport closure, security. If several causes contributed, the **first cause in the chain** counts. A crew time-out after a weather delay is weather. A weather miss after a maintenance delay is controllable.

## 2. Entitlements by cause and tier

| Entitlement | Controllable (all tiers) | Uncontrollable: Member / Silver | Uncontrollable: Gold | Uncontrollable: Platinum |
|---|---|---|---|---|
| Rebook (Meridian or partner) | Free, first available | Free, first available | Free, first available | Free, first available, partners included |
| Refund instead of travel | Full, to original payment | Full, to original payment | Full, to original payment | Full, to original payment |
| Harborview room | **Covered** | Held at **$89 distressed rate** (traveler pays) | **Covered** | **Covered**, room upgrade if one is free |
| Meals | $30 dinner + $15 breakfast per person | $15 per person | $30 + $15 per person | $30 + $15 per person |
| Shuttle / ground | Covered both ways; rideshare up to $40 each way if the shuttle can't make the flight | Harborview shuttle free | Covered, rideshare up to $40 | Covered, rideshare up to $60 |
| Overnight kit (no bag) | Covered | On request, $0 | Covered | Covered |
| Goodwill | 7,500 miles **or** $150 credit | — | 5,000 miles | 10,000 miles + lounge pass |

**Child / health / accessibility override:** If the answer to triage question (c) is yes, the traveler gets **at least** the Controllable column, whatever the cause or tier. They keep any tier benefit that is better. Don't mention the override before question (c) has been answered.
**Reimbursement:** If no Harborview room is available, the traveler gets back the cost of a room they book themselves, up to **$175/night**. This applies to anyone whose column says "Covered". Receipts must be submitted within 30 days.

## 3. Routes

- **Route A: Has a plan.** The traveler gets the **plan perk**: 2,500 miles, on top of any goodwill. They also get the **safety net**: if they text `ROOM` before 01:00, they get the next free room at their entitlement. Their room goes back into the shared pool. If the plan falls through, switch them to Route B straight away, without re-verifying or re-asking triage.
- **Route B: Needs a covered room.** The agent assigns a room from the block in queue order: (1) yes to question (c), (2) traveling with a child under 12, (3) not local and no plan. Within the same level, ties go to whoever asked first. Tier only breaks a tie after that.
- **Route C: Needs a room that isn't covered.** The agent books the held room at $89 and charges it to the card on file only after the traveler confirms. If the traveler declines, the agent shows nearby options and the safety net still applies.
- **Block full:** The agent books overflow at the next nearest Harborview property, then at any hotel within 15 miles. If nothing is available after 00:30, it's a scoped handoff (`no_room_by_0030`). A traveler who books their own room for reimbursement has a plan: schedule the follow-up and cover the ride straight away, without waiting for the hotel name.

## 4. Owning the night

- **Flights and ground transport are offered together.** Each flight option comes with its pickup time (departure − 2h15m) and whether the hotel shuttle makes it. Where the shuttle doesn't, the option shows the traveler's rideshare entitlement. The agent quotes these figures as given and never works out a time itself.
- **Room:** The traveler gets a confirmation number, address and check-in name. The agent doesn't close the case until the hotel confirms the room.
- **Bag:** If the bag can be pulled within 60 minutes, the agent arranges a pickup at the carousel. If not, the bag is re-tagged to the new flight and the traveler gets an overnight kit. If medication is in the checked bag, the agent prioritizes pulling it. If it can't be pulled within 60 minutes, that's a scoped handoff.
- **Morning follow-up:** Schedule it as soon as the flight is set, whether or not lodging is settled. Add the ride once there's a room or plan. At **T−3h**, the agent sends the gate, boarding time and shuttle time. If the traveler hasn't replied by **T−2h**, the agent calls. If the new flight changes or cancels, the sequence restarts at step 3.
- **Clock and timers belong to the system, not the agent.** Every turn includes the current local time. At **00:30**, the system alerts the agent about any traveler who still has no room or plan. At **01:00**, the system releases unclaimed block rooms.

## 5. Handoff rules

**One case per traveler.** The first handoff opens the case. Every later handoff updates the same case, so the traveler only ever has one case number.

**Full handoff.** A human takes over the whole case, and the agent stops booking.

| Trigger | Target response time |
|---|---|
| UMNR flag, or a child (under 18) found during triage to be traveling alone | 2 min |
| Traveler describes a medical emergency (the agent gives local emergency guidance first) | Immediate |
| MEDA or wheelchair flag on the booking | 5 min |
| Traveler asks for a person (honored on the first ask, no retention attempt) | 10 min |
| Verification fails twice, the party has 9 or more people, the traveler raises a legal or regulatory complaint, or needs a language the agent doesn't support | 15 min |

**Scoped handoff.** A human takes one issue, and the agent keeps owning everything else: room, flight, vouchers and follow-up.

| Trigger | Target response time |
|---|---|
| Medication in a bag that can't be pulled within 60 minutes | 5 min |
| Wheelchair or mobility assistance raised in triage | 5 min |
| Oxygen or other medical equipment that needs clearance to fly | 5 min |
| No room available after 00:30 | 5 min |
| Refund over $1,500, a disputed cause, or a request to change destination | 15 min |

**How a handoff works:** The human receives a packet with the booking, flags, cause, what was disclosed, the filled triage slots, room/shuttle/bag status and the transcript. No medical detail goes in beyond the flag. The human never re-asks anything already answered. The agent tells the traveler who is taking over, what part they're handling, and when.

**The agent never:**
- promises more than §2 allows, or denies or delays an entitlement;
- decides the cause itself;
- gives a scarce room away based on tier;
- stores or repeats medical details;
- says something a tool didn't confirm, including what a human will do;
- closes a case before the room is confirmed (or the traveler's plan is noted) and the morning follow-up is scheduled.
