# Topology · robustness across five formulations

15 problems per model, one response per formulation. Canonical responses come from topology01; the four transformations were run later in topology02. English-only formalization is a separate experiment. Rates exclude technical failures.

| Model | Eligible / planned | Excluded | Accepted / eligible | All five / complete bases | Any / complete bases | Median seconds [Q1, Q3] |
|---|---:|---:|---:|---:|---:|---:|
| qwen3-1.7b | 75/75 (100.0%) | 0 | 0/75 (0.0%) | 0/15 (0.0%) | 0/15 (0.0%) | 7.1 [0.5, 7.2] |
| qwen3-8b | 75/75 (100.0%) | 0 | 0/75 (0.0%) | 0/15 (0.0%) | 0/15 (0.0%) | 1.6 [0.7, 14.7] |
| qwen3-14b | 75/75 (100.0%) | 0 | 0/75 (0.0%) | 0/15 (0.0%) | 0/15 (0.0%) | 3.6 [1.7, 7.6] |
| gemma4-31b | 74/75 (98.7%) | 1 | 0/74 (0.0%) | 0/14 (0.0%) | 0/14 (0.0%) | 1.1 [0.9, 1.4] |
| gpt-oss-120b | 75/75 (100.0%) | 0 | 29/75 (38.7%) | 2/15 (13.3%) | 9/15 (60.0%) | 3.6 [2.6, 5.2] |
| ergo | 75/75 (100.0%) | 0 | 41/75 (54.7%) | 4/15 (26.7%) | 13/15 (86.7%) | 5.2 [4.0, 7.5] |

## Paired changes from canonical

Each pair requires both outcomes. Lost = accepted only on canonical; gained = accepted only on the transformation. Change is 100 × (gained − lost) / pairs. These small-sample comparisons are exploratory.

| Model | Variant | Accepted / eligible | Pairs | Lost | Gained | Change (pp) |
|---|---|---:|---:|---:|---:|---:|
| qwen3-1.7b | canonical | 0/15 (0.0%) | — | — | — | — |
| qwen3-1.7b | paraphrased | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-1.7b | shuffled | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-1.7b | renamed | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-1.7b | distractors | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-8b | canonical | 0/15 (0.0%) | — | — | — | — |
| qwen3-8b | paraphrased | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-8b | shuffled | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-8b | renamed | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-8b | distractors | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-14b | canonical | 0/15 (0.0%) | — | — | — | — |
| qwen3-14b | paraphrased | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-14b | shuffled | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-14b | renamed | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| qwen3-14b | distractors | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| gemma4-31b | canonical | 0/15 (0.0%) | — | — | — | — |
| gemma4-31b | paraphrased | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| gemma4-31b | shuffled | 0/14 (0.0%) | 14 | 0 | 0 | +0.0 |
| gemma4-31b | renamed | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| gemma4-31b | distractors | 0/15 (0.0%) | 15 | 0 | 0 | +0.0 |
| gpt-oss-120b | canonical | 6/15 (40.0%) | — | — | — | — |
| gpt-oss-120b | paraphrased | 6/15 (40.0%) | 15 | 1 | 1 | +0.0 |
| gpt-oss-120b | shuffled | 6/15 (40.0%) | 15 | 2 | 2 | +0.0 |
| gpt-oss-120b | renamed | 6/15 (40.0%) | 15 | 1 | 1 | +0.0 |
| gpt-oss-120b | distractors | 5/15 (33.3%) | 15 | 3 | 2 | -6.7 |
| ergo | canonical | 8/15 (53.3%) | — | — | — | — |
| ergo | paraphrased | 11/15 (73.3%) | 15 | 1 | 4 | +20.0 |
| ergo | shuffled | 8/15 (53.3%) | 15 | 2 | 2 | +0.0 |
| ergo | renamed | 7/15 (46.7%) | 15 | 2 | 1 | -6.7 |
| ergo | distractors | 7/15 (46.7%) | 15 | 3 | 2 | -6.7 |

## Non-accepted outcomes

- qwen3-1.7b: disallowed_proof: 20, type_error: 3, unsolved_goals: 52
- qwen3-8b: disallowed_proof: 3, type_error: 10, unsolved_goals: 62
- qwen3-14b: disallowed_proof: 12, type_error: 26, unsolved_goals: 37
- gemma4-31b: disallowed_proof: 14, provider_error: 1, type_error: 29, unsolved_goals: 31
- gpt-oss-120b: disallowed_proof: 4, type_error: 41, unsolved_goals: 1
- ergo: disallowed_proof: 2, type_error: 25, unsolved_goals: 7

## Per-problem outcomes

1 = accepted, 0 = eligible failure, – = excluded. Each cell follows the column order below.

| Model | Problem | Canonical | Paraphrased | Shuffled | Renamed | Distractors |
|---|---|---:|---:|---:|---:|---:|
| qwen3-1.7b | T03 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T05 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T06 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T08 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T10 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T14 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T15 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T18 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T21 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T22 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T37 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T38 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T43 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T47 | 0 | 0 | 0 | 0 | 0 |
| qwen3-1.7b | T48 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T03 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T05 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T06 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T08 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T10 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T14 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T15 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T18 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T21 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T22 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T37 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T38 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T43 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T47 | 0 | 0 | 0 | 0 | 0 |
| qwen3-8b | T48 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T03 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T05 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T06 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T08 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T10 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T14 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T15 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T18 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T21 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T22 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T37 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T38 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T43 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T47 | 0 | 0 | 0 | 0 | 0 |
| qwen3-14b | T48 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T03 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T05 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T06 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T08 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T10 | 0 | 0 | – | 0 | 0 |
| gemma4-31b | T14 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T15 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T18 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T21 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T22 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T37 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T38 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T43 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T47 | 0 | 0 | 0 | 0 | 0 |
| gemma4-31b | T48 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T03 | 1 | 0 | 1 | 1 | 1 |
| gpt-oss-120b | T05 | 1 | 1 | 1 | 1 | 0 |
| gpt-oss-120b | T06 | 1 | 1 | 0 | 1 | 0 |
| gpt-oss-120b | T08 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T10 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T14 | 0 | 1 | 1 | 1 | 1 |
| gpt-oss-120b | T15 | 1 | 1 | 0 | 0 | 0 |
| gpt-oss-120b | T18 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T21 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T22 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T37 | 0 | 0 | 0 | 0 | 1 |
| gpt-oss-120b | T38 | 0 | 0 | 1 | 0 | 0 |
| gpt-oss-120b | T43 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b | T47 | 1 | 1 | 1 | 1 | 1 |
| gpt-oss-120b | T48 | 1 | 1 | 1 | 1 | 1 |
| ergo | T03 | 1 | 1 | 1 | 1 | 0 |
| ergo | T05 | 0 | 1 | 1 | 1 | 1 |
| ergo | T06 | 0 | 1 | 1 | 0 | 0 |
| ergo | T08 | 1 | 1 | 1 | 1 | 1 |
| ergo | T10 | 0 | 0 | 0 | 0 | 0 |
| ergo | T14 | 1 | 1 | 1 | 1 | 1 |
| ergo | T15 | 0 | 0 | 0 | 0 | 1 |
| ergo | T18 | 0 | 1 | 0 | 0 | 0 |
| ergo | T21 | 1 | 1 | 0 | 0 | 0 |
| ergo | T22 | 0 | 0 | 0 | 0 | 0 |
| ergo | T37 | 1 | 0 | 0 | 1 | 1 |
| ergo | T38 | 1 | 1 | 1 | 0 | 0 |
| ergo | T43 | 0 | 1 | 0 | 0 | 0 |
| ergo | T47 | 1 | 1 | 1 | 1 | 1 |
| ergo | T48 | 1 | 1 | 1 | 1 | 1 |
