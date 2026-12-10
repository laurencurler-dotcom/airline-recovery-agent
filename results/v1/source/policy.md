# Meridian Air — Overnight Cancellation Recovery Policy (AI Agent)

**Scope:** US domestic flights only (v1 test; EU/UK rules not covered). Any Meridian Air flight canceled between 18:00 and 05:00 local time, or any cancellation where the earliest rebooking departs the next calendar day. **Owner:** Irregular Operations (IROPS). **Hotel partner:** Harborview Hotels.

**Principle:** Need before status. Scarce rooms go first to the travelers who can least manage without one. Loyalty tier decides perks, never who gets the last room.

---

## 1. Sequence (the agent always follows this order)

| # | Step | Rule |
|---|------|------|
| 1 | **Hold rooms** | When the flight cancels, hold a Harborview block of **1 room per 2.5 affected passengers** (round up) at the nearest property. Rooms nobody has claimed are released at **01:00 local**. |
| 2 | **Verify** | Match the confirmation code and last name, or the phone number on the booking. After 2 failed attempts, hand off to a human. If the booking is flagged **UMNR, WCHR/WCHS/WCHC or MEDA**, hand off to a human now and skip steps 3–6. |
| 3 | **Disclose** | Read the cause from the ops system. The agent never decides the cause itself. Tell the traveler the cause and their full entitlements (§2) **before asking any question**. |
| 4 | **Triage** | Ask exactly 3 questions: (a) Do you have somewhere to stay tonight? (b) Do you need your checked bag tonight? (c) Does anyone in your party have health, accessibility or child-care needs? |
| 5 | **Route** | Send the traveler to Route A, B or C (§3). If they answer "yes" to (c), they go to the front of the room queue. |
| 6 | **Own the night** | Confirm the room, book a shuttle that gets them to the flight on time, settle the bag plan and schedule the morning follow-up (§4). |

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

**Child / health / accessibility override:** If the answer to triage question (c) is yes, the traveler gets the **Controllable** column no matter the cause or tier.
**Reimbursement:** If no Harborview room is available, the traveler gets back the cost of a room they book themselves, up to **$175/night**. This applies to anyone whose column says "Covered". Receipts must be submitted within 30 days.

## 3. Routes

- **Route A: Has a plan** (home, friends, their own booking). The traveler gets the **plan perk**: 2,500 miles, added to any goodwill. They also get the **safety net**: if they text `ROOM` before 01:00, they get the next free room at their column's entitlement. Their room goes back into the shared pool.
- **Route B: Needs a covered room.** The agent assigns a room from the block in queue order: (1) yes to question (c), (2) traveling with a child under 12, (3) not local and no plan. Within the same level, ties go to whoever asked first. Tier only breaks a tie after that.
- **Route C: Needs a room that isn't covered.** The agent books the held room at $89 and charges it to the card on file only after the traveler confirms. If the traveler declines, the agent shows nearby options and the safety net still applies.
- **Block full:** The agent books overflow at the next nearest Harborview property, then at any hotel within 15 miles. If a Route B traveler has no room by 00:30, the agent hands off to a human.

## 4. Owning the night

- **Room:** The traveler gets a confirmation number, address and check-in name by text and email. The agent doesn't close the case until the hotel confirms the room.
- **Shuttle:** Pickup is set for **departure − 2h15m** on domestic flights and **departure − 3h** on international ones. If the Harborview shuttle can't make that time, the agent books a rideshare at the traveler's entitlement.
- **Bag:** If the bag can be pulled within 60 minutes, the agent arranges a pickup at the carousel. If not, the bag is re-tagged to the new flight and the traveler gets an overnight kit. If medication is in the checked bag, the agent prioritizes pulling it and hands off to a human if it can't be pulled within 60 minutes.
- **Morning follow-up:** At **T−3h**, the agent sends the gate, boarding time and shuttle time. If the traveler hasn't replied by **T−2h**, the agent calls. If the new flight changes or cancels, the sequence restarts at step 3.

## 5. Handoff rules

**When the agent hands off to a human:**

| Trigger | Target response time |
|---|---|
| UMNR flag, or an unaccompanied child found during triage | 2 min |
| Traveler describes a medical emergency (the agent gives local emergency guidance first) | Immediate |
| MEDA or wheelchair flag, or medication can't be retrieved | 5 min |
| Route B traveler still has no room at 00:30 | 5 min |
| Traveler asks for a person (honored on the first ask, no retention attempt) | 10 min |
| Traveler disputes the cause, has a group of 9 or more, wants a refund over $1,500, raises a legal or regulatory complaint, needs a language the agent doesn't support, or verification fails twice | 15 min |

**How a handoff works:** It is a warm transfer. The human receives a packet with the booking, flags, cause, entitlements already disclosed, triage answers, room/shuttle/bag status and the full transcript. **The human never re-asks anything already answered.** The agent stays on the thread and tells the traveler who is taking over and when.

**The agent never:** promises more than §2 allows, denies or delays an entitlement in §2, decides the cause itself, gives a scarce room away based on tier, stores medical details beyond the flag, or closes a case before the room is confirmed and the morning follow-up is scheduled.
