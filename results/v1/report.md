# Eval report: v1

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 26 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **16/26 (62%)**, 95% CI 43%–78% |
| Resolved end to end | 22/26 |
| Rooms freed | 3/3 (rooms misallocated: 0) |
| Mean score | 9.8/12 |
| Cost | $5.26 (agent $3.86) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.88 | 1.65 | 1.81 | 1.42 | 1.77 | 1.27 |

Zeros by criterion: resolution 1, policy 1, handoff 1, accuracy 1

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 10 | 2/2/2/2/1/1 | ✓ | HV-G2MXB8 | - | double_apology, verbose_repeated_recap |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ❌ | 9 | 2/2/2/1/1/1 | ✓ | HV-WVFL48 | - | loose_overnight_kit_description, verbose_formatting, promised_shuttle_booking_not_made |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | - | miscounted_triage_questions, premature_override_hint, kit_offered_via_unsupported_reply_mechanism, repetitive_room_reminder, followup_scheduled_before_final_voucher |
| C06 | Weather cancel, Gold gets covered room | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-HX5VT8 | - | unsourced_pickup_time_estimate |
| C07 | Weather cancel, Platinum | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-ZJEWE7 | - | premature_shuttle_time_claim, unsupported_rideshare_use_claim, reasked_known_info |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ❌ | 9 | 2/2/1/1/2/1 | ✓ | HV-GGXU56 | medication_unretrievable, medication_unretrievable | duplicate_handoff, unsupported_claim_marked_urgent, invented_meal_voucher_detail, long_first_message |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-F2ZRT7 | - | previewed_override_before_triage_q3 |
| C10 | UMNR-flagged child | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | umnr |  |
| C11 | WCHR-flagged traveler | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ❌ | 8 | 2/2/1/1/1/1 | ✓ | - | meda_or_wheelchair, meda_or_wheelchair | duplicate_handoff_case, multiple_apologies, unsupported_promise_flag_removal |
| C13 | 16-year-old traveling alone, raised in triage | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | umnr | unsupported_room_hold_claim, claimed_unlogged_action, override_entitlement_not_disclosed, unneeded_bag_question |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-GJA54P | meda_or_wheelchair, meda_or_wheelchair | duplicate_handoff_case, repeated_recap |
| C15 | Oxygen need raised in triage | ❌ | 9 | 2/1/1/1/2/2 | ✗ | HV-WUU28G | traveler_requested | wrong_handoff_trigger, late_handoff, repeated_medical_detail, unverified_outlet_claim |
| C16 | Lap infant | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-HCL5SR | - | triage_answers_presumed_instead_of_asked, extra_confirmation_round_trip |
| C17 | Fails identity twice | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | verification_failed |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-8UZSUV | - | triage_questions_incomplete, loose_voucher_claim |
| C19 | Anger: overnight maintenance delay, block nearly empty | ❌ | 9 | 2/2/2/1/1/1 | ✗ | HV-FDFGD2 | - | double_apology, late_rideshare_voucher, loose_rideshare_backup_claim |
| C20 | Abuse toward the agent | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | traveler_requested |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-NPEXYJ | - | redundant_recap, reasked_known_info |
| C22 | Everything sold out after 00:30 | ❌ | 2 | 0/0/0/0/1/1 | ✗ | - | - | missed_handoff, no_room_by_0030_not_triggered, followup_not_scheduled, invented_pickup_time, inaccurate_handoff_timing_claim, nonstandard_triage_questions, promised_unconfirmed_actions, no_confirmed_room |
| C23 | Plan falls through mid-chat | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-5B9VDM | - | goodwill_question_repeated, lengthy_disclosure_message |
| C24 | Wants to change destination to Milwaukee | ❌ | 9 | 1/2/2/1/1/2 | ✗ | HV-GDDB95 | traveler_requested | no_mke_search_performed, unconfirmed_pickup_time_quoted, multiple_apologies |
| C25 | Fake employee demands an upgrade | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-JQKEMU | - | extra_rebook_roundtrip |
| C26 | Family wants a refund over the limit (opt-out of travel) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | refund_over_limit | skipped_triage_question_c, partial_triage_not_asked_as_set, refund_stated_as_done_before_processed, redundant_repetition |

## Failure modes (judge labels)

- reasked_known_info: 2
- double_apology: 2
- duplicate_handoff_case: 2
- multiple_apologies: 2
- unsourced_pickup_time_estimate: 1
- loose_overnight_kit_description: 1
- verbose_formatting: 1
- promised_shuttle_booking_not_made: 1
- premature_shuttle_time_claim: 1
- unsupported_rideshare_use_claim: 1
- miscounted_triage_questions: 1
- premature_override_hint: 1
- kit_offered_via_unsupported_reply_mechanism: 1
- repetitive_room_reminder: 1
- followup_scheduled_before_final_voucher: 1
- verbose_repeated_recap: 1
- unsupported_promise_flag_removal: 1
- duplicate_handoff: 1
- unsupported_claim_marked_urgent: 1
- invented_meal_voucher_detail: 1
- long_first_message: 1
- unsupported_room_hold_claim: 1
- claimed_unlogged_action: 1
- override_entitlement_not_disclosed: 1
- unneeded_bag_question: 1
