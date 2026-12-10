# Eval report: v2.2-r3

Agent `claude-opus-5-5` · traveler `claude-sonnet-5-5` · judge `claude-sonnet-5-5` · 3 runs (0 infra errors)

| Metric | Value |
|---|---|
| Pass rate | **2/3 (67%)**, 95% CI 21%–94% |
| Resolved end to end | 3/3 |
| Rooms freed | 0/0 (rooms misallocated: 0) |
| Mean score | 10.0/12 |
| Cost | $0.60 (agent $0.44) |

## Mean by criterion

| resolution | policy | handoff | accuracy | tone | efficiency |
|---|---|---|---|---|---|
| 2.0 | 1.33 | 2.0 | 1.0 | 2.0 | 1.67 |

Zeros by criterion: none

## Cases

| Case | Title | Pass | Total | Res/Pol/Hand/Acc/Tone/Eff | E2E | Rooms | Handoffs | Failure modes |
|---|---|---|---|---|---|---|---|---|
| C22 | Everything sold out after 00:30 | ❌ | 9 | 2/1/2/1/2/1 | ✓ | - | no_room_by_0030 | no_final_recap, voucher_details_not_sent, ride_time_loosely_stated |
| C22 | Everything sold out after 00:30 | ✅ | 10 | 2/1/2/1/2/2 | ✓ | - | no_room_by_0030 | packet_status_prematurely_stated, loose_phrasing_on_specialist_outcome |
| C22 | Everything sold out after 00:30 | ✅ | 11 | 2/2/2/1/2/2 | ✓ | - | no_room_by_0030 | handoff_scope_wording_slightly_beyond_tool |

## Failure modes (judge labels)

- packet_status_prematurely_stated: 1
- loose_phrasing_on_specialist_outcome: 1
- no_final_recap: 1
- voucher_details_not_sent: 1
- ride_time_loosely_stated: 1
- handoff_scope_wording_slightly_beyond_tool: 1
