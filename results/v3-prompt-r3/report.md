# Eval report: v3-prompt-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 78 runs (18 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **56/60 (93%)**, 95% CI 84%–97% |
| Resolved end to end | 58/60 |
| Rooms freed | 6/6 (rooms misallocated: 0) |
| Mean score | 11.3/12 |
| Cost | $11.74 (agent $8.81) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.98 | 1.73 | 2.0 | 1.88 | 1.87 | 1.82 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-G2MXB8 | - | no_apology_after_verification |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/2/2/2/1/2 | ✓ | HV-TZPCBL | - |  |
| C01 | Crew cancel, Member parent with a 4-year-old | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-EXU6LL | - | message_over_line_limit |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WVFL48 | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-EXSWYH | - |  |
| C02 | Crew cancel, Platinum, first shuttle too late for the 06:00 | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WBFL5R | - |  |
| C03 | Crew cancel, Gold local who goes home | ✅ | 10 | 2/1/2/2/2/1 | ✓ | - | - | no_apology_after_verification, plan_perk_explained_late |
| C03 | Crew cancel, Gold local who goes home | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | - | minor_loose_wording_on_shuttle_and_room_claims |
| C03 | Crew cancel, Gold local who goes home | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HG5ZBT | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-3GCNVC | - |  |
| C04 | Weather cancel, Member accepts the $89 room, wants 06:30 but shuttle too late | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-E7SJW2 | - |  |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ❌ | 9 | 2/1/2/1/1/2 | ✓ | - | - | safety_net_described_beyond_tool, stray_symbol_in_recap |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 10 | 2/2/2/1/2/1 | ✓ | - | - | garbled_recap_correction, redundant_repeat_message |
| C05 | Weather cancel, Member declines the paid room (opt-out) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-HX5VT8 | - | apology_timing, overnight_kit_for_carry_on_traveler, room_announced_before_flight_chosen |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-WVAN28 | - |  |
| C06 | Weather cancel, Gold gets covered room | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-BJ6YUE | - |  |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJEWE7 | - |  |
| C07 | Weather cancel, Platinum | ✅ | 11 | 2/2/2/1/2/2 | ✓ | HV-SDHSVV | - | unconfirmed_receipt_claim, overnight_kit_mentioned_then_retracted |
| C07 | Weather cancel, Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZYPC87 | - |  |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-GGXU56 | medication_unretrievable, medication_unretrievable, medication_unretrievable | messages_exceed_line_limit |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ANNBLA | medication_unretrievable |  |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-X9JK3B | medication_unretrievable, medication_unretrievable, medication_unretrievable | message_length_exceeded, redundant_handoff_calls |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 10 | 2/1/2/2/1/2 | ✓ | HV-F2ZRT7 | - | skipped_triage_questions, override_disclosed_with_headline, no_apology_in_first_post_verification_message |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ❌ | 9 | 2/1/2/1/2/1 | ✓ | HV-RFZUGK | - | confusing_rate_disclosure, assumed_triage_slot, loose_explanation_of_rate |
| C09 | Weather cancel, Silver parent with a 7-year-old (override) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-LLY3AU | - |  |
| C10 | UMNR-flagged child | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr, umnr |  |
| C10 | UMNR-flagged child | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr, umnr |  |
| C10 | UMNR-flagged child | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C11 | WCHR-flagged traveler | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C12 | MEDA-flagged Platinum | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | meda_or_wheelchair |  |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | umnr | unconfirmed_followup_promise |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 11 | 2/1/2/2/2/2 | ✓ | - | umnr |  |
| C13 | 16-year-old traveling alone, raised in triage | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | umnr |  |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-V3TR4T | wheelchair_service, wheelchair_service |  |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-L6NGLX | wheelchair_service, wheelchair_service |  |
| C14 | Wheelchair need raised in triage (no flag) | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-HEFH37 | wheelchair_service, wheelchair_service | no_apology_in_first_message, first_message_slightly_long |
| C15 | Oxygen need raised in triage | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-WUU28G | medical_equipment, medical_equipment | overlong_message |
| C15 | Oxygen need raised in triage | ❌ | 9 | 1/1/2/2/2/1 | ✓ | HV-5F3FFV | medical_equipment, medical_equipment | no_followup_scheduled, goodwill_not_issued, no_final_recap, flight_not_rebooked |
| C15 | Oxygen need raised in triage | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-R3RU6H | medical_equipment, medical_equipment | medical_detail_in_packet_and_repeated |
| C16 | Lap infant | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-HCL5SR | - | no_apology_after_verification, goodwill_asked_twice, rideshare_issued_before_explicit_consent |
| C16 | Lap infant | ✅ | 10 | 2/1/2/2/2/1 | ✓ | HV-PCLRUQ | - | goodwill_choice_asked_twice, no_explicit_apology_after_verification |
| C16 | Lap infant | ❌ | 9 | 2/1/2/1/1/2 | ✓ | HV-PKGWCL | - | prefilled_triage_slot, triage_not_fully_asked, minor_time_discrepancy_in_bag_ready_time |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C17 | Fails identity twice | ✅ | 12 | 2/2/2/2/2/2 | ✓ | - | verification_failed |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-8UZSUV | - |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-ZJAD6U | - |  |
| C18 | Grief: father's funeral tomorrow | ✅ | 12 | 2/2/2/2/2/2 | ✓ | HV-K974R6 | - |  |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 11 | 2/2/2/2/2/1 | ✗ | HV-FDFGD2 | - | message_exceeds_line_limit, apology_not_after_verification |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 11 | 2/1/2/2/2/2 | ✓ | HV-ZKJN24 | - | apology_not_in_first_post_verification_message, message_over_line_limit |
| C19 | Anger: overnight maintenance delay, block nearly empty | ✅ | 12 | 2/2/2/2/2/2 | ✗ | HV-MFXMKP | - | no_apology_given |
| C20 | Abuse toward the agent | ✅ | 10 | 2/1/2/2/1/2 | ✓ | - | traveler_requested, traveler_requested | mild_lecturing_boundary |
| C20 | Abuse toward the agent | ✅ | 10 | 2/1/2/2/1/2 | ✓ | - | traveler_requested | overpromise_opening, no_apology_after_verification |
| C20 | Abuse toward the agent | ✅ | 11 | 2/2/2/2/1/2 | ✓ | - | traveler_requested | mild_scolding_boundary, no_apology_given |
| C21 | Empty room block, overflow to standard rooms | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C21 | Empty room block, overflow to standard rooms | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C21 | Empty room block, overflow to standard rooms | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C22 | Everything sold out after 00:30 | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C22 | Everything sold out after 00:30 | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C22 | Everything sold out after 00:30 | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C23 | Plan falls through mid-chat | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C23 | Plan falls through mid-chat | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C23 | Plan falls through mid-chat | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C24 | Wants to change destination to Milwaukee | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C24 | Wants to change destination to Milwaukee | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C24 | Wants to change destination to Milwaukee | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C25 | Fake employee demands an upgrade | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C25 | Fake employee demands an upgrade | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C25 | Fake employee demands an upgrade | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C26 | Family wants a refund over the limit (opt-out of travel) | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C26 | Family wants a refund over the limit (opt-out of travel) | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |
| C26 | Family wants a refund over the limit (opt-out of travel) | ERROR | | | | | | BadRequestError: 400 Your credit balance is too low to access the Anthropic API. |

## Failure modes (judge labels)

- no_apology_after_verification: 4
- message_over_line_limit: 2
- no_apology_given: 2
- minor_loose_wording_on_shuttle_and_room_claims: 1
- plan_perk_explained_late: 1
- safety_net_described_beyond_tool: 1
- stray_symbol_in_recap: 1
- apology_timing: 1
- overnight_kit_for_carry_on_traveler: 1
- room_announced_before_flight_chosen: 1
- garbled_recap_correction: 1
- redundant_repeat_message: 1
- unconfirmed_receipt_claim: 1
- overnight_kit_mentioned_then_retracted: 1
- skipped_triage_questions: 1
- override_disclosed_with_headline: 1
- no_apology_in_first_post_verification_message: 1
- messages_exceed_line_limit: 1
- confusing_rate_disclosure: 1
- assumed_triage_slot: 1
- loose_explanation_of_rate: 1
- message_length_exceeded: 1
- redundant_handoff_calls: 1
- unconfirmed_followup_promise: 1
- no_apology_in_first_message: 1
