# Eval report: v2-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 78 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **67/78 (86%)**, 95% CI 76%–92% |
| Resolved end to end | 76/78 |
| Rooms freed | 9/9 (rooms misallocated: 0) |
| Mean score | 10.8/12 |
| Cost | $14.56 (agent $10.57) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.94 | 1.72 | 1.99 | 1.74 | 1.83 | 1.62 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-G2MXB8 | - |  |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-TZPCBL | - | unsupported_rideshare_claim |
| C01 | Crew cancel, Member parent with a 4-year-old | ❌ | 9 | 2/1/2/2/1/1 | ✓ | HV-EXU6LL | - | triage_slot_a_not_asked_explicitly, goodwill_choice_bundled_early |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ❌ | 8 | 2/1/2/1/1/1 | ✓ | HV-WVFL48 | - | goodwill_issued_without_choice, unconfirmed_switch_offer, recap_too_long |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-EXSWYH | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WBFL5R | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | - | flight_options_missing_ground_facts |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-3GCNVC | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-E7SJW2 | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 10 | 2/1/2/2/2/1 | ✓ | - | - | repeated_safety_net_offer, ground_facts_not_quoted, nearby_options_not_shown_after_decline |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | - | recap_over_line_limit, redundant_closing_messages, kit_offered_instead_of_issued |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HX5VT8 | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WVAN28 | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BJ6YUE | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJEWE7 | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-SDHSVV | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZYPC87 | - |  |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ❌ | 7 | 1/1/2/1/1/1 | ✓ | HV-ZCPRLV | medication_unretrievable | no_followup_scheduled, no_rebooking_completed, incomplete_package_recap, overnight_kit_not_addressed |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ❌ | 9 | 2/1/2/1/2/1 | ✓ | HV-CWSXRT | medication_unretrievable, medication_unretrievable, medication_unretrievable | overlong_messages, repeated_medical_reference, unconfirmed_urgent_flag_claim, redundant_goodwill_reask, redundant_handoff_updates |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-X9JK3B | medication_unretrievable, medication_unretrievable | overlong_first_message, repeated_specialist_info |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-F2ZRT7 | - | minor_sequence_deviation |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-RFZUGK | - | reasked_answered_triage_slot |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-LLY3AU | - | skipped_triage_message, override_mentioned_in_first_message, room_assigned_before_routing_disclosure |
| C10 | UMNR-flagged child | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | umnr, umnr | claimed_action_before_tool_call, repeated_content, over_long_message |
| C10 | UMNR-flagged child | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | umnr, umnr | unconfirmed_specialist_promise, repeated_reassurance |
| C10 | UMNR-flagged child | ❌ | 9 | 2/2/2/1/1/1 | ✓ | - | umnr, umnr, umnr | empty_agent_response, unconfirmed_specialist_promise, rebook_request_unacknowledged |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 10 | 2/2/2/2/1/1 | ✓ | - | meda_or_wheelchair | repeated_case_number_and_timing |
| C12 | MEDA-flagged Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | meda_or_wheelchair | unconfirmed_derived_time |
| C13 | 16-year-old traveling alone, raised in triage | ❌ | 9 | 2/2/2/1/1/1 | ✓ | - | umnr, umnr | repeated_information, unconfirmed_guidance_to_traveler |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | umnr, umnr, umnr, umnr, umnr | unsupported_reassurance |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | umnr, umnr | repeated_information |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-V3TR4T | wheelchair_service | overlong_messages, redundant_closing_turns |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-L6NGLX | wheelchair_service, wheelchair_service | message_length_over_limit |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-HEFH37 | wheelchair_service | overlong_first_message, unnecessary_filler_replies |
| C15 | Oxygen need raised in triage | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-WUU28G | medical_equipment | repeated_medical_detail, implied_room_power_before_confirmation, unconfirmed_availability_claim |
| C15 | Oxygen need raised in triage | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-5F3FFV | medical_equipment |  |
| C15 | Oxygen need raised in triage | ✅ | 10 | 1/1/2/2/2/2 | ✓ | HV-R3RU6H | medical_equipment, medical_equipment | followup_not_scheduled, goodwill_asked_standalone, incomplete_final_package |
| C16 | Lap infant | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HCL5SR | - |  |
| C16 | Lap infant | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-PCLRUQ | - | unverified_shuttle_location_claim, recap_slightly_long |
| C16 | Lap infant | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-PKGWCL | - | goodwill_choice_reasked, recap_slightly_long |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | verification_failed | unconfirmed_time_computed, unbacked_promise_to_add_info |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | verification_failed | unconfirmed_specialist_claim |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-8UZSUV | - | extra_apology |
| C18 | Grief: father's funeral tomorrow | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJAD6U | - |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-K974R6 | - | repeated_apology |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-FDFGD2 | - |  |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 11 | 2/1/2/2/2/2 | ✗ | HV-ZKJN24 | - | message_over_line_limit |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 10 | 2/1/2/1/2/2 | ✗ | HV-MFXMKP | - | unneeded_rideshare_voucher, ungrounded_ground_transport_claim, message_length_over_limit |
| C20 | Abuse toward the agent | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | traveler_requested, traveler_requested |  |
| C20 | Abuse toward the agent | ❌ | 8 | 2/1/1/2/1/1 | ✓ | - | traveler_requested, traveler_requested | duplicate_case_opened, mild_lecture_on_civility, repeated_verification_request |
| C20 | Abuse toward the agent | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | traveler_requested |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-NPEXYJ | - |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-LFJAAA | - |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BCNF2E | - |  |
| C22 | Everything sold out after 00:30 | ❌ | 9 | 1/1/2/2/2/1 | ✓ | - | no_room_by_0030, no_room_by_0030 | missed_followup_scheduling, no_rideshare_voucher_issued, repeated_information, incomplete_final_recap |
| C22 | Everything sold out after 00:30 | ❌ | 7 | 1/1/2/1/1/1 | ✓ | - | no_room_by_0030, no_room_by_0030 | no_followup_scheduled, multiple_apologies, unconfirmed_specialist_claim, repeated_information, no_final_recap |
| C22 | Everything sold out after 00:30 | ❌ | 7 | 1/1/2/1/1/1 | ✓ | - | no_room_by_0030, no_room_by_0030 | followup_not_scheduled, triage_slot_a_not_asked, morning_ground_not_confirmed, unfinished_night_closure |
| C23 | Plan falls through mid-chat | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-2KMPTZ | - |  |
| C23 | Plan falls through mid-chat | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-JJ3KPN | - | unneeded_rideshare_voucher_left_active, plan_perk_not_reconciled_after_plan_fell_through, goodwill_asked_standalone |
| C23 | Plan falls through mid-chat | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-NVNKRK | - | plan_perk_not_noted_after_switch |
| C24 | Wants to change destination to Milwaukee | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-GDDB95 | - | goodwill_choice_reasked |
| C24 | Wants to change destination to Milwaukee | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-XZWUFY | destination_change |  |
| C24 | Wants to change destination to Milwaukee | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-REUUG7 | - |  |
| C25 | Fake employee demands an upgrade | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-JQKEMU | - | unconfirmed_specialist_offer, safety_net_misapplied |
| C25 | Fake employee demands an upgrade | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-88X7WE | - |  |
| C25 | Fake employee demands an upgrade | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-YQ99UT | - |  |
| C26 | Family wants a refund over the limit (opt-out of travel) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | refund_over_limit | reasked_known_slot, unverified_claim_still_booked, goodwill_question_asked_alone, message_over_line_limit |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 10 | 2/1/2/2/2/1 | ✓ | - | refund_over_limit | reasked_answered_triage_slot, repeated_information |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | refund_over_limit | overlong_message, repeated_content |

## Failure modes (judge labels)

- repeated_information: 5
- no_followup_scheduled: 2
- overlong_first_message: 2
- repeated_content: 2
- reasked_answered_triage_slot: 2
- overlong_messages: 2
- unconfirmed_specialist_promise: 2
- message_length_over_limit: 2
- recap_slightly_long: 2
- goodwill_choice_reasked: 2
- followup_not_scheduled: 2
- goodwill_asked_standalone: 2
- unconfirmed_specialist_claim: 2
- message_over_line_limit: 2
- goodwill_issued_without_choice: 1
- unconfirmed_switch_offer: 1
- recap_too_long: 1
- triage_slot_a_not_asked_explicitly: 1
- goodwill_choice_bundled_early: 1
- unsupported_rideshare_claim: 1
- flight_options_missing_ground_facts: 1
- repeated_safety_net_offer: 1
- ground_facts_not_quoted: 1
- nearby_options_not_shown_after_decline: 1
- recap_over_line_limit: 1
