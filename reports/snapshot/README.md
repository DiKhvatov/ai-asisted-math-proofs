# Single-shot results by subject

Rate = accepted / eligible. Median generation time in seconds over eligible rows.
Rows include all planned assignments. MiMo was stopped early on algebra and analysis.
See the [analysis guide](../../AGENTS.md) for matched comparisons and limitations.

## [Probability](probability.csv)

| Model | Group | Rows | Unsent | Interrupted | Technical | Eligible | Accepted | Rate | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b | all | 125 | 0 | 0 | 0 | 125 | 2 | 1.6% | 0.69 |
| qwen3-8b | all | 125 | 0 | 0 | 0 | 125 | 18 | 14.4% | 0.43 |
| qwen3-14b | all | 125 | 0 | 0 | 0 | 125 | 32 | 25.6% | 0.54 |
| gemma4-31b | all | 125 | 0 | 0 | 0 | 125 | 52 | 41.6% | 0.83 |
| gpt-oss-120b | all | 125 | 0 | 0 | 0 | 125 | 110 | 88.0% | 2.31 |
| mimo-v2.6-flash | all | 125 | 0 | 0 | 0 | 125 | 124 | 99.2% | 1.74 |
| ergo | all | 125 | 0 | 0 | 1 | 124 | 123 | 99.2% | 2.70 |
| gpt-5.6-luna | all | 125 | 0 | 0 | 0 | 125 | 121 | 96.8% | 3.62 |
| gpt-6.2-sol | all | 125 | 0 | 0 | 0 | 125 | 125 | 100.0% | 2.09 |

## [Discrete](discrete.csv)

| Model | Group | Rows | Unsent | Interrupted | Technical | Eligible | Accepted | Rate | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b | all | 125 | 0 | 0 | 0 | 125 | 5 | 4.0% | 0.60 |
| qwen3-8b | all | 125 | 0 | 0 | 0 | 125 | 20 | 16.0% | 0.42 |
| qwen3-14b | all | 125 | 0 | 0 | 0 | 125 | 42 | 33.6% | 0.52 |
| gemma4-31b | all | 125 | 0 | 0 | 0 | 125 | 60 | 48.0% | 0.78 |
| gpt-oss-120b | all | 125 | 0 | 0 | 0 | 125 | 112 | 89.6% | 2.11 |
| mimo-v2.6-flash | all | 125 | 0 | 0 | 0 | 125 | 125 | 100.0% | 1.44 |
| ergo | all | 125 | 0 | 0 | 0 | 125 | 125 | 100.0% | 2.55 |
| gpt-5.6-luna | all | 125 | 0 | 0 | 0 | 125 | 125 | 100.0% | 3.32 |
| gpt-6.2-sol | all | 125 | 0 | 0 | 0 | 125 | 125 | 100.0% | 1.97 |

## [Algebra](algebra.csv)

| Model | Group | Rows | Unsent | Interrupted | Technical | Eligible | Accepted | Rate | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b | all | 250 | 0 | 0 | 0 | 250 | 0 | 0.0% | 7.42 |
| qwen3-8b | all | 250 | 0 | 0 | 0 | 250 | 5 | 2.0% | 1.13 |
| qwen3-14b | all | 250 | 0 | 0 | 0 | 250 | 7 | 2.8% | 6.38 |
| gemma4-31b | all | 250 | 0 | 0 | 11 | 239 | 22 | 9.2% | 1.48 |
| gpt-oss-120b | all | 250 | 0 | 0 | 1 | 249 | 83 | 33.3% | 3.52 |
| mimo-v2.6-flash | all | 250 | 90 | 0 | 15 | 145 | 25 | 17.2% | 1.57 |
| ergo | all | 250 | 0 | 0 | 13 | 237 | 143 | 60.3% | 8.05 |

## [Analysis](analysis.csv)

| Model | Group | Rows | Unsent | Interrupted | Technical | Eligible | Accepted | Rate | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b | all | 200 | 0 | 0 | 0 | 200 | 0 | 0.0% | 7.52 |
| qwen3-8b | all | 200 | 0 | 0 | 0 | 200 | 0 | 0.0% | 14.86 |
| qwen3-14b | all | 200 | 0 | 0 | 0 | 200 | 0 | 0.0% | 26.70 |
| gemma4-31b | all | 200 | 0 | 0 | 17 | 183 | 0 | 0.0% | 2.79 |
| gpt-oss-120b | all | 200 | 0 | 0 | 3 | 197 | 10 | 5.1% | 8.06 |
| mimo-v2.6-flash | all | 200 | 68 | 2 | 27 | 103 | 0 | 0.0% | 2.87 |
| ergo | all | 200 | 0 | 0 | 13 | 187 | 28 | 15.0% | 43.34 |

## [Topology](topology.csv)

| Model | Group | Rows | Unsent | Interrupted | Technical | Eligible | Accepted | Rate | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-1.7b | all | 75 | 0 | 0 | 0 | 75 | 0 | 0.0% | 7.09 |
| qwen3-8b | all | 75 | 0 | 0 | 0 | 75 | 0 | 0.0% | 1.60 |
| qwen3-14b | all | 75 | 0 | 0 | 0 | 75 | 0 | 0.0% | 3.59 |
| gemma4-31b | all | 75 | 0 | 0 | 1 | 74 | 0 | 0.0% | 1.12 |
| gpt-oss-120b | all | 75 | 0 | 0 | 0 | 75 | 29 | 38.7% | 3.63 |
| ergo | all | 75 | 0 | 0 | 0 | 75 | 41 | 54.7% | 5.21 |
