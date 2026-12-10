# v1-r3 vs v2-r3

26 cases x 3 reps per version · infra errors: A 1, B 0 · cost A $15.21, B $14.56

Paired by case; 95% CI is a bootstrap over cases of the mean difference (B - A).

| Metric | A | B | Diff | 95% CI |
|---|---|---|---|---|
| pass | 78% | 86% | +8% | -3% to +20% |
| e2e | 92% | 97% | +6% | -1% to +15% |
| total | 10.21 | 10.83 | +0.63 | +0.28 to +0.99 |
| resolution | 1.92 | 1.94 | +0.01 | -0.04 to +0.08 |
| policy | 1.64 | 1.72 | +0.08 | -0.10 to +0.26 |
| handoff | 1.88 | 1.99 | +0.10 | +0.00 to +0.23 |
| accuracy | 1.52 | 1.74 | +0.22 | +0.07 to +0.37 |
| tone | 1.90 | 1.83 | -0.07 | -0.17 to +0.03 |
| efficiency | 1.33 | 1.62 | +0.28 | +0.09 to +0.46 |

## Per case (pass rate over reps, mean total)

| Case | A pass | B pass | A total | B total |
|---|---|---|---|---|
| C01 | 67% | 67% | 10.0 | 10.7 |
| C02 | 100% | 67% ⬇ | 10.7 | 10.7 |
| C03 | 100% | 100% | 10.3 | 11.7 |
| C04 | 100% | 100% | 12.0 | 12.0 |
| C05 | 67% | 100% | 10.3 | 11.0 |
| C06 | 33% | 100% | 9.3 | 12.0 |
| C07 | 100% | 100% | 10.0 | 12.0 |
| C08 | 67% | 33% ⬇ | 9.7 | 9.0 |
| C09 | 100% | 100% | 10.7 | 10.0 |
| C10 | 67% | 67% | 10.0 | 9.7 |
| C11 | 100% | 100% | 11.3 | 12.0 |
| C12 | 100% | 100% | 11.3 | 11.0 |
| C13 | 67% | 67% | 10.0 | 10.0 |
| C14 | 100% | 100% | 11.0 | 11.0 |
| C15 | 33% | 100% | 9.0 | 10.7 |
| C16 | 100% | 100% | 10.7 | 11.0 |
| C17 | 100% | 100% | 11.3 | 11.3 |
| C18 | 67% | 100% | 9.7 | 11.3 |
| C19 | 67% | 100% | 9.7 | 11.0 |
| C20 | 100% | 67% ⬇ | 10.7 | 10.3 |
| C21 | 100% | 100% | 11.3 | 12.0 |
| C22 | 50% | 0% ⬇ | 7.0 | 7.7 |
| C23 | 67% | 100% | 10.0 | 11.0 |
| C24 | 33% | 100% | 9.0 | 11.3 |
| C25 | 100% | 100% | 10.3 | 11.3 |
| C26 | 33% | 67% | 10.0 | 10.0 |

Inconsistent across reps: A 13 cases (C01, C05, C06, C08, C10, C13, C15, C18, C19, C22, C23, C24, C26); B 7 cases (C01, C02, C08, C10, C13, C20, C26)

## Failure-mode labels on failing runs in B (with count in A)

- repeated_information: B 3, A 0
- no_followup_scheduled: B 2, A 1
- multiple_apologies: B 1, A 3
- followup_not_scheduled: B 1, A 3
- triage_slot_a_not_asked_explicitly: B 1, A 0
- goodwill_choice_bundled_early: B 1, A 0
- goodwill_issued_without_choice: B 1, A 0
- unconfirmed_switch_offer: B 1, A 0
- recap_too_long: B 1, A 0
- no_rebooking_completed: B 1, A 0
- incomplete_package_recap: B 1, A 0
- overnight_kit_not_addressed: B 1, A 0
- overlong_messages: B 1, A 0
- repeated_medical_reference: B 1, A 0
- unconfirmed_urgent_flag_claim: B 1, A 0
