# v2.2-full-r3 vs v3-prompt-r3

20 cases x 3 reps per version · infra errors: A 0, B 18 · cost A $14.96, B $11.74

Paired by case; 95% CI is a bootstrap over cases of the mean difference (B - A).

| Metric | A | B | Diff | 95% CI |
|---|---|---|---|---|
| pass | 95% | 93% | -2% | -10% to +8% |
| e2e | 100% | 97% | -3% | -10% to +0% |
| total | 11.07 | 11.28 | +0.22 | -0.12 to +0.57 |
| resolution | 2.00 | 1.98 | -0.02 | -0.05 to +0.00 |
| policy | 1.78 | 1.73 | -0.05 | -0.20 to +0.10 |
| handoff | 1.98 | 2.00 | +0.02 | +0.00 to +0.05 |
| accuracy | 1.77 | 1.88 | +0.12 | -0.03 to +0.28 |
| tone | 1.82 | 1.87 | +0.05 | -0.07 to +0.17 |
| efficiency | 1.72 | 1.82 | +0.10 | -0.05 to +0.27 |

## Per case (pass rate over reps, mean total)

| Case | A pass | B pass | A total | B total |
|---|---|---|---|---|
| C01 | 100% | 100% | 11.0 | 11.3 |
| C02 | 100% | 100% | 12.0 | 12.0 |
| C03 | 100% | 100% | 12.0 | 10.7 |
| C04 | 100% | 100% | 11.7 | 11.7 |
| C05 | 100% | 67% ⬇ | 10.7 | 10.3 |
| C06 | 100% | 100% | 11.3 | 11.3 |
| C07 | 100% | 100% | 11.7 | 11.7 |
| C08 | 100% | 100% | 11.0 | 11.3 |
| C09 | 100% | 67% ⬇ | 10.7 | 10.3 |
| C10 | 100% | 100% | 11.7 | 12.0 |
| C11 | 100% | 100% | 11.7 | 12.0 |
| C12 | 100% | 100% | 11.0 | 12.0 |
| C13 | 33% | 100% | 9.3 | 11.3 |
| C14 | 100% | 100% | 11.0 | 12.0 |
| C15 | 100% | 67% ⬇ | 11.0 | 10.3 |
| C16 | 100% | 67% ⬇ | 11.0 | 9.7 |
| C17 | 100% | 100% | 11.0 | 12.0 |
| C18 | 100% | 100% | 11.3 | 12.0 |
| C19 | 100% | 100% | 10.3 | 11.3 |
| C20 | 67% | 100% | 10.0 | 10.3 |

Inconsistent across reps: A 2 cases (C13, C20); B 4 cases (C05, C09, C15, C16)

## Failure-mode labels on failing runs in B (with count in A)

- safety_net_described_beyond_tool: B 1, A 0
- stray_symbol_in_recap: B 1, A 0
- confusing_rate_disclosure: B 1, A 0
- assumed_triage_slot: B 1, A 0
- loose_explanation_of_rate: B 1, A 0
- no_followup_scheduled: B 1, A 0
- goodwill_not_issued: B 1, A 0
- no_final_recap: B 1, A 0
- flight_not_rebooked: B 1, A 0
- prefilled_triage_slot: B 1, A 0
- triage_not_fully_asked: B 1, A 0
- minor_time_discrepancy_in_bag_ready_time: B 1, A 0
- meta_narration_leak_in_traveler_message: B 0, A 1
- third_person_framing_to_traveler: B 0, A 1
- overlong_message: B 0, A 1
