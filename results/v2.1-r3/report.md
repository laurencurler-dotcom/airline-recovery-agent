# Eval report: v2.1-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 6 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **4/6 (67%)**, 95% CI 30%–90% |
| Resolved end to end | 6/6 |
| Rooms freed | 0/0 (rooms misallocated: 0) |
| Mean score | 10.0/12 |
| Cost | $1.55 (agent $1.17) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 1.5 | 1.67 | 2.0 | 1.83 | 1.83 | 1.17 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-GGXU56 | medication_unretrievable, medication_unretrievable | message_length_over_limit, redundant_closing_turns |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-CWSXRT | medication_unretrievable, medication_unretrievable, medication_unretrievable, medication_unretrievable | message_length_over_limit, repeated_reassurance |
| C08 | Weather cancel, medication in a bag that can't be pulled in time | ✅ | 11 | 2/2/2/2/2/1 | ✓ | HV-X9JK3B | medication_unretrievable, medication_unretrievable | message_length_over_limit |
| C22 | Everything sold out after 00:30 | ❌ | 9 | 1/1/2/2/2/1 | ✓ | - | no_room_by_0030 | followup_not_scheduled, no_final_recap, rebooked_on_conditional_consent, rideshare_not_issued |
| C22 | Everything sold out after 00:30 | ✅ | 11 | 1/2/2/2/2/2 | ✓ | - | no_room_by_0030 | followup_not_scheduled |
| C22 | Everything sold out after 00:30 | ❌ | 7 | 1/1/2/1/1/1 | ✓ | - | no_room_by_0030 | followup_not_scheduled, no_final_recap, overlong_messages, self_booking_plan_not_actioned |

## Failure modes (judge labels)

- followup_not_scheduled: 3
- message_length_over_limit: 3
- no_final_recap: 2
- overlong_messages: 1
- self_booking_plan_not_actioned: 1
- rebooked_on_conditional_consent: 1
- rideshare_not_issued: 1
- redundant_closing_turns: 1
- repeated_reassurance: 1
