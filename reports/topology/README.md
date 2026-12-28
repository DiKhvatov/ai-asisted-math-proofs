# Topology · offline analysis

[Base problems](../../data/topology1/base.md) · [Catalog](../../data/topology1/catalog.md) · [Index](../../data/topology1/index.jsonl)

| Question | Data | Report |
|---|---|---|
| How stable are proofs over five formulations? | [450 assignments](../snapshot/topology.csv) | [Paired comparisons](robustness.md) |
| What changes when the model writes the theorem header? | [90 English-only assignments](english.csv) plus the 90 canonical rows above | [Format comparison](summary.md) |

```sh
python3 src/section.py topology
python3 src/section.py topology --group variant
python3 src/section.py topology --paired --model ergo
python3 src/section.py topology --common
```

Join the main CSV to the index on `task_id`. For the format comparison,
filter the main CSV to `variant=canonical` and pair with `english.csv` on
`(model, base_task_id)`. The English-only IDs do not appear in the formal
index. No level or split was assigned. The one excluded observation is a
Gemma timeout on `T10-shuffled`, leaving 74 formulations common to all six models.

## Initial experiment (topology01)

Source: `Topology15.xlsx`, rows 9–23, columns A–B. SHA-256:
`429a488384bd223eba515d12ab6cc68565a069d2890ce73ebf60a8747ec10863`.
`src/topology_run.py` contains the English translations and newly written Lean declarations.
The workbook contains no Lean declarations. Its existing grades used Lean 4.24;
this experiment uses the project's Lean and Mathlib 4.19.0. Previous grades
are neither inputs to the models nor included in the results.

All 15 problems, no split. Each model gets the same 30 independent prompts,
shuffled with seed 1729. `lean` supplies the English problem and a preflighted
theorem header; `english` supplies the English problem and environment only.
Each model must write its own statement in the second condition. Cloud requests
use the stateless bridge (180 s); CUDA runs use the subject settings in
[`docs/models.md`](../../docs/models.md). Raw records stay in `results/topology01/`.

`src/topology_check.py` applies the project's syntax filter and sandboxed Lean proof and
axiom checks. For `english` it first separates the single `theorem goal`
declaration from the proof. A compiling declaration still requires semantic
review against the English problem. `review.json` keys identify the task and
SHA-256 of the declaration. Binder names, implicit arguments, and explicit
nonemptiness alongside `IsConnected` are allowed. The latter already entails
nonemptiness. Format rejection counts as failure; technical failures have
blank `success`. `generation_s` excludes verification.

From the repository root, with the maintainer environment configured:

```sh
/usr/bin/python3 -Bu src/topology_run.py ~/Downloads/Topology15.xlsx --gpu "$SMALL" "$MEDIUM" "$LARGE" --cloud
/usr/bin/python3 -Bu src/topology_run.py ~/Downloads/Topology15.xlsx --gpu "$SMALL" "$MEDIUM" "$LARGE" --small-device 2
/usr/bin/python3 -Bu src/topology_run.py ~/Downloads/Topology15.xlsx --recover-cloud
/usr/bin/python3 -B src/topology_check.py
python3 -m unittest tests.test_snapshot
```

The second command is specific to the CUDA initialization failure before any
1.7B prompt was sent. Its original unused `spec.json` was archived locally as
`pre-cuda-failure.json`. The routing recovery uses a separate schedule limited
to the initial model lookup errors (HTTP 404, `ModelNotFoundError`), retaining
the original errors. Only one outcome per model and formulation is counted.

## Robustness extension (topology02)

The original `Tnn-lean` requests are reused as `Tnn-canonical` after exact
prompt comparison. The other 60 requests per model are shuffled with seed 1729.
All 15 problems are included. The 90 English-only attempts are kept separate.
The two experiments together schedule 540 distinct attempts, 450 of which
belong to the five-formulation analysis.

- `paraphrased`: a new English formulation of the same problem.
- `shuffled`: formal block first, English text second.
- `renamed`: change the Lean theorem name and selected identifiers.
- `distractors`: append the unrelated fact that 17 is prime.

The checker uses the original Lean headers except for the renamed variant,
whose declarations are preflighted separately. All-five robustness requires
acceptance on all five formulations of a base problem with five eligible
outcomes. This is not pass@5. Canonical and transformed prompts ran in
different batches, so provider changes and generation variability can also
affect differences. With one sample per prompt, observed changes do not
isolate the effect of wording.

```sh
/usr/bin/python3 -B src/topology_variants.py
/usr/bin/python3 -Bu src/topology_variants.py --cloud --gpu "$SMALL" "$MEDIUM" "$LARGE" --small-device 2
/usr/bin/python3 -B src/topology_robustness.py
```

The first command validates the declarations and writes the index and catalogs.
The second uses the live model backends. The last scores saved responses and
exports the main topology snapshot. Set the three host variables to local SSH aliases.
