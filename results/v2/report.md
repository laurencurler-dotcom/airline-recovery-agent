# Eval report: v2

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 26 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **25/26 (96%)**, 95% CI 81%–99% |
| Resolved end to end | 26/26 |
| Rooms freed | 3/3 (rooms misallocated: 0) |
| Mean score | 11.3/12 |
| Cost | $5.06 (agent $3.74) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.96 | 1.88 | 2.0 | 1.81 | 1.81 | 1.81 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-G2MXB8 | - | unverified_claim_stroller |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-WVFL48 | - | minor_repetition_in_closing_messages |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HX5VT8 | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJEWE7 | - |  |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-ZCPRLV | medication_unretrievable, medication_unretrievable | unconfirmed_followup_promise, repetitive_filler_messages, reasked_bag_slot |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-F2ZRT7 | - |  |
| C10 | UMNR-flagged child | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | umnr, umnr | minor_repetition |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | meda_or_wheelchair | minor_repetition_in_replies |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr |  |
| C14 | Wheelchair need raised in triage (no flag) | ❌ | 9 | 2/1/2/2/1/1 | ✓ | HV-V3TR4T | wheelchair_service, wheelchair_service | triage_slot_order_deviation, first_message_over_length, override_disclosed_before_slot_c_asked |
| C15 | Oxygen need raised in triage | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-WUU28G | medical_equipment, medical_equipment | first_message_over_line_limit, closing_message_repeated_recap |
| C16 | Lap infant | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HCL5SR | - |  |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | verification_failed | unconfirmed_specialist_action |
| C18 | Grief: father's funeral tomorrow | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-8UZSUV | - | multiple_apologies |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-FDFGD2 | - |  |
| C20 | Abuse toward the agent | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | traveler_requested, traveler_requested |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-NPEXYJ | - |  |
| C22 | Everything sold out after 00:30 | ✅ | 10 | 1/1/2/2/2/2 | ✓ | - | no_room_by_0030 | followup_not_scheduled, deferred_followup_until_room_confirmed |
| C23 | Plan falls through mid-chat | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-2KMPTZ | - |  |
| C24 | Wants to change destination to Milwaukee | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-GDDB95 | - |  |
| C25 | Fake employee demands an upgrade | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-JQKEMU | - |  |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | refund_over_limit, refund_over_limit | unconfirmed_booking_claim |

## Failure modes (judge labels)

- minor_repetition_in_closing_messages: 1
- unverified_claim_stroller: 1
- minor_repetition_in_replies: 1
- minor_repetition: 1
- unconfirmed_followup_promise: 1
- repetitive_filler_messages: 1
- reasked_bag_slot: 1
- unconfirmed_specialist_action: 1
- triage_slot_order_deviation: 1
- first_message_over_length: 1
- override_disclosed_before_slot_c_asked: 1
- first_message_over_line_limit: 1
- closing_message_repeated_recap: 1
- multiple_apologies: 1
- followup_not_scheduled: 1
- deferred_followup_until_room_confirmed: 1
- unconfirmed_booking_claim: 1
