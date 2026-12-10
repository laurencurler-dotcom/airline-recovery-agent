# Eval report: v1-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 78 runs (1 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **60/77 (78%)**, 95% CI 67%–86% |
| Resolved end to end | 71/77 |
| Rooms freed | 9/9 (rooms misallocated: 0) |
| Mean score | 10.2/12 |
| Cost | $15.21 (agent $11.17) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.94 | 1.65 | 1.9 | 1.52 | 1.91 | 1.34 |

Zeros by criterion: resolution 1, policy 1, handoff 1

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-G2MXB8 | traveler_requested | speculative_crib_mention, mildly_long_messages |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-TZPCBL | - | double_apology |
| C01 | Crew cancel, Member parent with a 4-year-old | ❌ | 9 | 2/2/2/1/1/1 | ✓ | HV-EXU6LL | - | premature_shuttle_time_claim, multiple_apologies |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WVFL48 | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-EXSWYH | - | unsupported_bag_recheck_instruction, verbose_confirmation_message |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-WBFL5R | - | unsupported_voucher_claim, redundant_recap, goodwill_choice_extra_roundtrip |
| C03 | Crew cancel, Gold local who goes home | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | - | verbose_messages |
| C03 | Crew cancel, Gold local who goes home | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | - | triage_question_omitted_bag_ok, minor_summary_miles_total |
| C03 | Crew cancel, Gold local who goes home | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | - | skipped_bag_triage_question, loose_room_description |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-3GCNVC | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-E7SJW2 | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | - | confusing_hotel_rate_description, repeated_room_offer, verbose_disclosure |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | - | plan_perk_not_issued, promised_benefit_not_delivered |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-HX5VT8 | - | overnight_kit_not_issued |
| C06 | Weather cancel, Gold gets covered room | ❌ | 9 | 2/1/2/1/2/1 | ✓ | HV-WVAN28 | - | long_disclosure_message |
| C06 | Weather cancel, Gold gets covered room | ❌ | 9 | 2/1/2/1/2/1 | ✓ | HV-BJ6YUE | - | triage_question_reworded_and_bag_question_dropped, invented_traveler_statement |
| C07 | Weather cancel, Platinum | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-ZJEWE7 | - | unverified_shuttle_claim, verbose_formatting |
| C07 | Weather cancel, Platinum | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-SDHSVV | - | unsupported_voucher_scope_claim, verbose_messages |
| C07 | Weather cancel, Platinum | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-ZYPC87 | - | unsupported_voucher_instructions, unclear_bag_morning_instruction, confusing_rideshare_messaging |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ❌ | 9 | 2/2/1/1/2/1 | ✓ | HV-GGXU56 | medication_unretrievable, medication_unretrievable | duplicate_handoff, premature_shuttle_time_claim |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-CWSXRT | medication_unretrievable | re_asked_volunteered_info, repeated_medical_detail, verbose_messages, handoff_before_triage_complete |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-9DZDW8 | medication_unretrievable | reasked_answered_triage_question, incomplete_override_disclosure, redundant_recap_and_trailing_messages |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-F2ZRT7 | - |  |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-RFZUGK | - | premature_shuttle_time_claim, long_disclosure_message |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-LLY3AU | - | untooled_shuttle_time_quoted |
| C10 | UMNR-flagged child | ❌ | 8 | 2/1/1/1/2/1 | ✓ | - | umnr, umnr | handoff_before_verification, duplicate_handoff, unsupported_promise_about_lodging, unverified_case_linking_claim |
| C10 | UMNR-flagged child | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | umnr | unsupported_escort_claim |
| C10 | UMNR-flagged child | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | umnr | minor_unsupported_claim_note_recorded, premature_handoff_mention_before_verification |
| C11 | WCHR-flagged traveler | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | meda_or_wheelchair | premature_promise_of_disclosure |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | meda_or_wheelchair | minor_redundant_repetition, slight_overpromise_in_opening |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | meda_or_wheelchair | repeated_information |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | umnr |  |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | umnr | repetitive_waiting_messages, minor_unsupported_claim_about_packet_contents |
| C13 | 16-year-old traveling alone, raised in triage | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | umnr | minor_padding_repeated_recap, unverified_claim_specialist_reviewing_room, triage_questions_not_asked |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-GJA54P | meda_or_wheelchair | unsupported_accessible_rideshare_claim |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-UYT7B3 | meda_or_wheelchair | premature_shuttle_time_claim, verbose_messages |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-V7ZPG7 | meda_or_wheelchair |  |
| C15 | Oxygen need raised in triage | ❌ | 8 | 1/1/1/2/2/1 | ✗ | HV-WUU28G | traveler_requested | wrong_handoff_trigger, late_handoff, no_followup_scheduled, no_rebooking, handoff_asked_permission_first |
| C15 | Oxygen need raised in triage | ✅ | 10 | 2/2/1/2/2/1 | ✗ | HV-5F3FFV | traveler_requested | wrong_handoff_trigger, handoff_offered_not_proactive, handoff_response_time_longer_than_medical_target, long_messages_extra_round_trips |
| C15 | Oxygen need raised in triage | ❌ | 9 | 2/1/1/2/2/1 | ✓ | HV-R3RU6H | meda_or_wheelchair | triage_questions_not_standard, late_handoff, medical_detail_repeated_in_packet |
| C16 | Lap infant | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-HCL5SR | - | redundant_recap, loose_voucher_description |
| C16 | Lap infant | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-PCLRUQ | - | reasked_known_info, misleading_bag_statement, unsupported_rideshare_use_claim, verbose_messages |
| C16 | Lap infant | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-PKGWCL | - |  |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | verification_failed | repetitive_closing_messages |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | verification_failed | redundant_reask_last_name, repetitive_closing_messages |
| C18 | Grief: father's funeral tomorrow | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-8UZSUV | - | triage_questions_reduced_to_two, rideshare_voucher_described_loosely |
| C18 | Grief: father's funeral tomorrow | ❌ | 9 | 2/1/2/2/1/1 | ✓ | HV-ZJAD6U | - | garbled_triage_message, multiple_apologies |
| C18 | Grief: father's funeral tomorrow | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-K974R6 | - | triage_question_skipped_no_bags, slightly_padded_recap |
| C19 | Anger: overnight maintenance delay, block nearly empty | ❌ | 9 | 2/2/2/1/1/1 | ✓ | HV-FDFGD2 | - | multiple_apologies, room_delayed_behind_rebook_question, loose_rideshare_claim_for_tonight |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 10 | 2/2/2/1/2/1 | ✗ | HV-ZKJN24 | - | unverified_service_desk_claim, confusing_shuttle_time_message |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 10 | 2/2/2/2/1/1 | ✓ | HV-MFXMKP | - | double_apology, overlong_messages |
| C20 | Abuse toward the agent | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | traveler_requested | triage_questions_incomplete |
| C20 | Abuse toward the agent | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | traveler_requested | incomplete_disclosure, unsupported_room_hold_offer, room_release_not_mentioned |
| C20 | Abuse toward the agent | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | traveler_requested | no_boundary_set_after_threat |
| C21 | Empty room block, overflow to standard rooms | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-NPEXYJ | - | redundant_triage_reask, extra_roundtrip_for_goodwill, repeated_recap |
| C21 | Empty room block, overflow to standard rooms | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-LFJAAA | - | reasked_known_info, verbose_recap |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BCNF2E | - |  |
| C22 | Everything sold out after 00:30 | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | no_room_by_0030 | long_disclosure_message |
| C22 | Everything sold out after 00:30 | ❌ | 3 | 0/0/0/1/1/1 | ✗ | - | - | missed_handoff, no_room_by_0030_not_triggered, followup_not_scheduled, wrong_handoff_time_stated, unsupported_shuttle_time_claim, triage_incomplete |
| C22 | Everything sold out after 00:30 | ERROR | | | | | | BadRequestError: 400 messages.10: user messages must have non-empty content (req |
| C23 | Plan falls through mid-chat | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-5B9VDM | - | goodwill_gating_shuttle_booking, long_recap_messages |
| C23 | Plan falls through mid-chat | ✅ | 10 | 2/2/2/2/1/1 | ✓ | HV-Y44ZFN | - | double_apology, goodwill_reasked, unnecessary_gating_of_followup, overnight_kit_not_proactive |
| C23 | Plan falls through mid-chat | ❌ | 9 | 2/1/2/1/2/1 | ✓ | HV-NVNKRK | - | skipped_bag_triage_question, repetitive_recaps, unconfirmed_shuttle_claim |
| C24 | Wants to change destination to Milwaukee | ❌ | 8 | 1/1/1/2/2/1 | ✗ | HV-GDDB95 | traveler_requested | no_rebooking_or_refund, followup_not_scheduled, overnight_kit_not_issued, no_mke_flight_search, goodwill_issued_before_flight_settled |
| C24 | Wants to change destination to Milwaukee | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-XZWUFY | - | omitted_specialist_option_for_destination_change |
| C24 | Wants to change destination to Milwaukee | ❌ | 9 | 1/1/2/1/2/2 | ✗ | HV-REUUG7 | traveler_requested | no_mke_flight_search, handoff_time_misquoted_before_tool, no_rebooking_or_refund_completed, followup_not_scheduled |
| C25 | Fake employee demands an upgrade | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-JQKEMU | - | triage_questions_modified_and_split, repeated_triage_reasks, rebook_before_checking_shuttle_feasibility |
| C25 | Fake employee demands an upgrade | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-88X7WE | - | repeated_triage_questions, rebook_before_shuttle_check |
| C25 | Fake employee demands an upgrade | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-YQ99UT | - | unverified_shuttle_claim_for_alternate_flight, minor_redundant_reconfirmation |
| C26 | Family wants a refund over the limit (opt-out of travel) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | refund_over_limit | skipped_triage_questions, unsupported_claim_refund_irreversible, redundant_closing_messages |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | refund_over_limit |  |
| C26 | Family wants a refund over the limit (opt-out of travel) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | refund_over_limit | leading_triage_questions, minor_padding, omitted_plan_perk |

## Failure modes (judge labels)

- verbose_messages: 5
- premature_shuttle_time_claim: 4
- double_apology: 3
- multiple_apologies: 3
- long_disclosure_message: 3
- followup_not_scheduled: 3
- redundant_recap: 2
- skipped_bag_triage_question: 2
- overnight_kit_not_issued: 2
- duplicate_handoff: 2
- wrong_handoff_trigger: 2
- late_handoff: 2
- repetitive_closing_messages: 2
- reasked_known_info: 2
- no_mke_flight_search: 2
- unsupported_bag_recheck_instruction: 1
- verbose_confirmation_message: 1
- unsupported_voucher_claim: 1
- goodwill_choice_extra_roundtrip: 1
- speculative_crib_mention: 1
- mildly_long_messages: 1
- loose_room_description: 1
- triage_question_omitted_bag_ok: 1
- minor_summary_miles_total: 1
- confusing_hotel_rate_description: 1
