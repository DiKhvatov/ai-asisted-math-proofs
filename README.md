# Lean proof lab

How do problem structure and wording affect a model's ability to produce a proof
accepted by Lean 4? This repository contains 140 base problems, five formulations
of each, and a public snapshot of single-shot experiments.

**Start here:** [team and agent guide](AGENTS.md) · [results by subject](reports/snapshot/README.md)
· [research questions](docs/plan.md)

| Choose your subject | Base problems | All formulations | Results |
|---|---:|---|---|
| Probability | 25 | [P01–P25](data/finite1/catalog.md) | [CSV](reports/snapshot/probability.csv) |
| Discrete mathematics | 25 | [D01–D25](data/finite1/catalog.md) | [CSV](reports/snapshot/discrete.csv) |
| Algebra | 50 | [Group theory](data/algebra1/catalog.md) | [CSV](reports/snapshot/algebra.csv) |
| Analysis | 40 | [Real and functional analysis](data/analysis1/catalog.md) | [CSV](reports/snapshot/analysis.csv) |

## Analyze a subject offline

Use Python 3.9+ from the repository root. No packages, inference or Lean setup needed.

```sh
python3 src/section.py analysis
python3 src/section.py analysis --group topic
python3 src/section.py analysis --paired --model ergo
python3 src/section.py analysis --common --model ergo --model gpt-oss-120b
python3 -m unittest tests.test_snapshot
```

Replace `analysis` with `probability`, `discrete` or `algebra`. Save new work in
`reports/<subject>/`. Each CSV row is a planned assignment. Empty `success` means
excluded, not zero. MiMo stopped early on algebra and analysis. In the example
above, Ergo and gpt-oss share 184 eligible analysis formulations; they scored
27/184 and 10/184 on that intersection.

## Repository map

- `reports/snapshot/`: reviewed, response-free data and summary. Existing plots
  cover [finite1 by variant](reports/finite1-performance-by-variant.svg) and
  [model size](reports/finite1-model-performance-log.svg); check their denominators.
- `data/`: English reading aids and immutable task indexes. The original Russian
  stimuli for finite1 and algebra are preserved in JSON/JSONL. Translated summaries
  are not substitutes for the prompts used in the runs.
- `src/`, `tests/`: Python orchestration, Lean driver, export, analysis and checks.
- `docs/`: [finite1](docs/finite1.md), [subjects01](docs/subjects.md),
  [model settings and reproduction](docs/models.md), [verification](docs/decisions.md).
- `results/`, `private/`, `.tools/` and generated private manifests are local only.
  The public snapshot can reproduce the statistics, not replay private proof text.
