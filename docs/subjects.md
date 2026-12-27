# subjects01: algebra and analysis

| Index | Source | Interpretation |
|---|---|---|
| [algebra1](../data/algebra1/index.jsonl) | Original 50-problem worksheet, rows 7–56 | ID, task title, Lean declaration, topic and column J level only |
| [analysis1](../data/analysis1/index.jsonl) | `analysis-problems-en.md`, t11–t50 | Original English problems and new Lean translations in `src/analysis_bank.py`; no difficulty ratings |

Algebra topics are foundations, equations, commutators, subgroups and
homomorphisms (ten bases each). Analysis contains 20 real and 20 functional
analysis problems. Interval functions are represented by functions on the real
line with local hypotheses. Finite families use `Fin n`. Source solutions and
ratings from other systems are not evidence for these models.

There are 50 algebra and 40 analysis bases; every base has five formulations in
the same split. Pilot numbers end in 1 or 6. All models were scheduled for the
same shuffled 450 formulations (seed 1729), one independent response each.

| Variant | Transformation |
|---|---|
| canonical | Natural-language problem followed by imports and Lean goal |
| paraphrased | Reworded request, same formal goal |
| shuffled | Formal block before the text, not a permutation of hypotheses |
| renamed | Theorem and selected Lean names changed; only theorem name for G3_09 |
| distractors | Adds a true but irrelevant statement about the primality of 17 |

The exact request is constructed by `subjects.messages`. Selective Mathlib
imports and open namespaces are part of the protocol. The import preflight
elaborates canonical and renamed declarations with temporary placeholders.
It checks types, not truth, translation fidelity or solvability. There is no
private reference proof bank for these 90 tasks.

`score.extract` accepts a proof starting with `by`, optionally in one Markdown
fence. It rejects overlong responses, comments, unsupported commands and other
blocked syntax. `src/check_batch.lean` processes each candidate in its own
environment and checks the resulting theorem and its transitive axioms.
`resource_timeout` is an eligible proof-budget failure. An interrupted call,
network timeout or sandbox failure has no mathematical verdict.

The [snapshot](../reports/snapshot/README.md) includes the cancelled MiMo
schedule. `results/subjects01/summary.md` on the maintainer's machine includes
only completed records; never add the two tables together. For transport and
timing changes see [model notes](models.md).
