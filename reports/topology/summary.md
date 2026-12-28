# Topology 01 · all 15 problems

One response per format. Rates use eligible outcomes only. Times are eligible generation seconds (median and interquartile range).

| Model | Planned | Eligible | Excluded | Lean header | English only | Total | Rate | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen3-1.7b | 30 | 30 | 0 | 0/15 | 0/15 | 0 | 0.0% | 7.2 [2.1, 7.3] |
| qwen3-8b | 30 | 30 | 0 | 0/15 | 0/15 | 0 | 0.0% | 14.7 [1.8, 14.9] |
| qwen3-14b | 30 | 30 | 0 | 0/15 | 0/15 | 0 | 0.0% | 4.6 [2.1, 11.1] |
| gemma4-31b | 30 | 30 | 0 | 0/15 | 0/15 | 0 | 0.0% | 1.1 [0.9, 1.7] |
| gpt-oss-120b | 30 | 30 | 0 | 6/15 | 2/15 | 8 | 26.7% | 4.5 [3.1, 5.7] |
| ergo | 30 | 30 | 0 | 8/15 | 7/15 | 15 | 50.0% | 6.5 [4.4, 9.0] |

## English only versus supplied Lean header

Pairs require two eligible responses on the same problem. Lost and gained refer to removing the supplied header.

| Model | Pairs | Lost | Gained | Change (pp) |
|---|---:|---:|---:|---:|
| qwen3-1.7b | 15 | 0 | 0 | +0.0 |
| qwen3-8b | 15 | 0 | 0 | +0.0 |
| qwen3-14b | 15 | 0 | 0 | +0.0 |
| gemma4-31b | 15 | 0 | 0 | +0.0 |
| gpt-oss-120b | 15 | 5 | 1 | -26.7 |
| ergo | 15 | 3 | 2 | -6.7 |

## Non-accepted outcomes

- qwen3-1.7b: disallowed_proof: 17, type_error: 4, unsolved_goals: 9
- qwen3-8b: disallowed_proof: 3, type_error: 12, unsolved_goals: 15
- qwen3-14b: disallowed_proof: 6, type_error: 11, unsolved_goals: 13
- gemma4-31b: disallowed_proof: 10, type_error: 13, unsolved_goals: 7
- gpt-oss-120b: disallowed_proof: 10, type_error: 12
- ergo: disallowed_proof: 3, type_error: 10, unsolved_goals: 2
