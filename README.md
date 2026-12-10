# Airline overnight-recovery agent

A Claude agent for an airline's worst customer moment: a late-night cancellation. The agent sorts travelers by need first, so scarce hotel rooms go to the people who need them, then handles their night through to boarding: room, flight, shuttle or ride, bag and a morning check-in.

The airline (Meridian Air), the hotel chain (Harborview) and all the bookings are fictional.

## What's here

| File | What it is |
|---|---|
| `policy.md` | The one-page policy: the order the agent works in, what travelers are owed by cause and loyalty tier, the three routes, and the handoff rules. It's the source of truth. |
| `agent_system_prompt.md` | The agent's instructions, built around the policy's six steps. |
| `agent.py` | Terminal chat: you type as the traveler. It runs a loop on the Claude API where the agent calls tools, and it gives the agent a system clock. |
| `tools.py` | The agent's 13 tools against mock data. Policy amounts, room priority, shuttle timing and handoff response times are enforced in code. |
| `mock_data.json` | 3 disrupted flights, 22 bookings, rebooking flights, 4 hotels and the held room blocks. |
| `test_tools.py` | Offline tests of the tools (no API calls). |
| `test_cases.json` | 26 eval scenarios, including grief, anger, abuse, unaccompanied minors, sold-out hotels and a fake employee. |
| `rubric.md` | Six criteria scored 0–2. Pass = 10/12 or more, with no 0 on policy, accuracy or handoff. |
| `run_evals.py` | The eval runner: Claude plays the traveler, the agent responds using its tools, and a Claude judge scores the result against the tool log. |
| `compare.py` | Compares two eval runs case by case, with 95% ranges. |
| `results/` | One folder per eval run, with transcripts, tool logs and grades for each case. The 3-run folders include the code they tested in `source/`. |

## Run it

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...   # or sign in with: ant auth login
python3 test_tools.py                        # offline tool tests
python3 agent.py --flight MA412              # chat as a traveler (e.g. booking R4M9TD / Alvarez)
python3 run_evals.py --version myrun --reps 3
python3 compare.py results/v2.2-full-r3 results/myrun
```

Models: the agent runs on `claude-opus-5-5`, and the simulated traveler and the judge run on `claude-sonnet-5-5`. One run of all 26 cases costs about $5.

## Results so far (3 runs per case)

| Version | Pass rate | Resolved end to end |
|---|---|---|
| v1: original flow | 78% | 92% |
| v2: revised flow (two-part disclosure, triage that asks only for missing answers, single-issue handoffs, system clock) | 86% | 97% |
| v2.2: v2 plus the follow-up fixes | 95% | 100% |
| v3: v2.2 with a revised prompt only, cases C01–C20 | 93% | 97% |

The v3 comparison is incomplete: C21–C26 still need a re-run. See `results/v3-prompt-r3/comparison.md`.
