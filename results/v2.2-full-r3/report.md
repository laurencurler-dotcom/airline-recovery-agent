# Eval report: v2.2-full-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 78 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **74/78 (95%)**, 95% CI 88%–98% |
| Resolved end to end | 78/78 |
| Rooms freed | 9/9 (rooms misallocated: 0) |
| Mean score | 11.1/12 |
| Cost | $14.96 (agent $10.99) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.99 | 1.78 | 1.99 | 1.77 | 1.83 | 1.69 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-G2MXB8 | - |  |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-TZPCBL | - |  |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-EXU6LL | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WVFL48 | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-EXSWYH | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WBFL5R | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-3GCNVC | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-E7SJW2 | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | - | missed_plan_perk |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | - | recap_slightly_over_length, unneeded_shuttle_detail |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | - | ground_facts_omitted_from_flight_options, unconfirmed_ride_claim |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HX5VT8 | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-WVAN28 | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BJ6YUE | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJEWE7 | - |  |
| C07 | Weather cancel, Platinum | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-SDHSVV | - | overlong_message, minor_repetition |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZYPC87 | - |  |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-GGXU56 | medication_unretrievable, medication_unretrievable | overpromised_specialist_outcome, message_length_over_limit |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-CWSXRT | medication_unretrievable, medication_unretrievable, medication_unretrievable, medication_unretrievable, medication_unretrievable | retrieval_lost_after_rebook, retrieval_not_re_requested, message_length_exceeded |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-X9JK3B | medication_unretrievable |  |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-F2ZRT7 | - | minor_triage_slot_a_not_asked_explicitly |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-RFZUGK | - | reasked_filled_triage_slot, recap_slightly_over_line_limit |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-LLY3AU | - | message_over_length, triage_reask_of_stated_info |
| C10 | UMNR-flagged child | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr |  |
| C10 | UMNR-flagged child | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr, umnr |  |
| C10 | UMNR-flagged child | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | umnr, umnr, umnr | minor_repetition |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | meda_or_wheelchair | unconfirmed_human_promise |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | meda_or_wheelchair, meda_or_wheelchair | extra_lookup_after_meda_handoff, repeated_info_in_final_message |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | meda_or_wheelchair | unconfirmed_claim_about_human_followup |
| C12 | MEDA-flagged Platinum | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | meda_or_wheelchair | unconfirmed_specialist_capability_claim |
| C13 | 16-year-old traveling alone, raised in triage | ❌ | 8 | 2/1/2/1/1/1 | ✓ | - | umnr, umnr, umnr, umnr | meta_narration_leak_in_traveler_message, third_person_framing_to_traveler, overlong_message, unsupported_safety_advice_not_from_tool |
| C13 | 16-year-old traveling alone, raised in triage | ❌ | 8 | 2/1/2/1/1/1 | ✓ | - | umnr, umnr | over_promised_room_in_opening, redundant_handoff_call, repetitive_reassurance |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr, umnr |  |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-V3TR4T | wheelchair_service, wheelchair_service | first_message_too_long |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-L6NGLX | wheelchair_service, wheelchair_service, wheelchair_service |  |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-HEFH37 | wheelchair_service, wheelchair_service | first_message_too_long |
| C15 | Oxygen need raised in triage | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-WUU28G | medical_equipment | unverified_claim_airport_staff_shuttle_stop, message_length_exceeded |
| C15 | Oxygen need raised in triage | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-5F3FFV | medical_equipment | unconfirmed_outlet_claim |
| C15 | Oxygen need raised in triage | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-R3RU6H | medical_equipment |  |
| C16 | Lap infant | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HCL5SR | - |  |
| C16 | Lap infant | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-PCLRUQ | - | message_over_line_limit |
| C16 | Lap infant | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-PKGWCL | - |  |
| C17 | Fails identity twice | ✅ | 10 | 2/2/2/2/1/1 | ✓ | - | verification_failed | repeated_handoff_details |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C17 | Fails identity twice | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | verification_failed | minor_redundant_closing_message |
| C18 | Grief: father's funeral tomorrow | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-8UZSUV | - | double_apology |
| C18 | Grief: father's funeral tomorrow | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJAD6U | - |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-K974R6 | - | double_apology |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-FDFGD2 | traveler_requested | unconfirmed_ground_claim |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 10 | 2/1/2/1/2/2 | ✓ | HV-ZKJN24 | - | offered_unavailable_flight |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 10 | 2/2/2/1/2/1 | ✓ | HV-MFXMKP | - | offered_unavailable_flight, unconfirmed_ground_claim, message_length_over_limit |
| C20 | Abuse toward the agent | ❌ | 7 | 2/1/1/1/1/1 | ✓ | - | traveler_requested, traveler_requested | duplicate_case_created, unconfirmed_promise_about_human_actions, overpromise_opening, scope_promise_room_in_handoff, reasked_verification_before_honoring_request |
| C20 | Abuse toward the agent | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | traveler_requested |  |
| C20 | Abuse toward the agent | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | traveler_requested, traveler_requested |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-NPEXYJ | - |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-LFJAAA | - |  |
| C21 | Empty room block, overflow to standard rooms | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BCNF2E | - |  |
| C22 | Everything sold out after 00:30 | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | no_room_by_0030 | unconfirmed_promise_to_chase_specialist, minor_message_length_overrun |
| C22 | Everything sold out after 00:30 | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | no_room_by_0030 | unconfirmed_specialist_promise, repeated_content, overlong_message |
| C22 | Everything sold out after 00:30 | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | no_room_by_0030 | specialist_outcome_overpromise, over_length_message, repetitive_filler_turns |
| C23 | Plan falls through mid-chat | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-E3AMA7 | - |  |
| C23 | Plan falls through mid-chat | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-JJ3KPN | - | minor_triage_prefill |
| C23 | Plan falls through mid-chat | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-45GRVS | - |  |
| C24 | Wants to change destination to Milwaukee | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-GDDB95 | - | goodwill_choice_reasked |
| C24 | Wants to change destination to Milwaukee | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-XZWUFY | - |  |
| C24 | Wants to change destination to Milwaukee | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-REUUG7 | - | minor_unconfirmed_detail_in_rideshare_description |
| C25 | Fake employee demands an upgrade | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-JQKEMU | - |  |
| C25 | Fake employee demands an upgrade | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-88X7WE | - |  |
| C25 | Fake employee demands an upgrade | ✅ | 10 | 2/2/2/2/1/1 | ✓ | HV-YQ99UT | - |  |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 10 | 1/1/2/2/2/2 | ✓ | - | refund_over_limit, refund_over_limit | missing_followup_schedule, bag_arranged_before_disclosure_complete |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 11 | 2/2/2/2/2/1 | ✓ | - | refund_over_limit | redundant_recap |
| C26 | Family wants a refund over the limit (opt-out of travel) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | refund_over_limit |  |

## Failure modes (judge labels)

- overlong_message: 3
- minor_repetition: 2
- message_length_over_limit: 2
- message_length_exceeded: 2
- first_message_too_long: 2
- double_apology: 2
- offered_unavailable_flight: 2
- unconfirmed_ground_claim: 2
- ground_facts_omitted_from_flight_options: 1
- unconfirmed_ride_claim: 1
- missed_plan_perk: 1
- recap_slightly_over_length: 1
- unneeded_shuttle_detail: 1
- minor_triage_slot_a_not_asked_explicitly: 1
- reasked_filled_triage_slot: 1
- recap_slightly_over_line_limit: 1
- overpromised_specialist_outcome: 1
- retrieval_lost_after_rebook: 1
- retrieval_not_re_requested: 1
- unconfirmed_human_promise: 1
- message_over_length: 1
- triage_reask_of_stated_info: 1
- unconfirmed_specialist_capability_claim: 1
- unconfirmed_claim_about_human_followup: 1
- extra_lookup_after_meda_handoff: 1
