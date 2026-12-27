# Research design: AI for mathematical theorem proving

**Question.** How do mathematical complexity and formulation affect a model's
ability to generate formally verified proofs in Lean 4? Measure success under a
specified protocol, not general intelligence or a theorem's inherent difficulty.

This is the English working specification for the team. Distinguish the original
research proposals below from the actual [observations](../reports/snapshot/README.md).

## Hypotheses and scope

1. Success may decline as inference depth or required work increases. Test with
   a defensible, prespecified structural proxy. Branching and depth in synthetic
   logic tasks are not the same as equation count or a curator's rating.
2. Reordering or renaming may affect success for the same underlying problem.
3. Irrelevant facts may reduce success. Added length is a possible confounder.
4. Feedback from Lean may improve cumulative success. A future test must compare
   feedback with fresh independent attempts under the same budgets.
5. Automated tactics and AI may respond differently to complexity, branching,
   available proof paths or context length. This needs matched baselines.

The published panel tests single-shot behavior. It cannot identify a feedback
effect or replace a controlled baseline study. Report null, ceiling and floor
effects honestly. Never fill gaps with examples, mock outputs or your own proofs.

## Experimental roles

The maintainer freezes datasets, creates schedules, isolates calls and records
verdicts. The prover receives only its public problem and fixed instructions.
Lean verifies the submitted proof against the original declaration. Analysts
use the recorded verdict, not a retrospective judgment of intent.

The development set `dev1` uses synthetic propositional implication problems,
local hypotheses and restricted proof syntax. `finite1` uses finite probability
and discrete counting systems. `subjects01` runs group theory and analysis
together. Read the two protocol documents before comparing transformations.

## Reproducible workflow

1. Freeze stable base IDs, mathematical statements, variants, toolchain and
   generation seed. Check equivalence and satisfiability where possible. Keep
   references private. Split by base so no variant crosses pilot/holdout.
2. Validate the sandbox with positive and negative controls. Use the pilot to
   size budgets and uncover protocol failures before analyzing held-out tasks.
   Record post-pilot changes. The existing all-task summaries include pilot rows.
3. For a new study agree on model identifiers, versions, prompt hashes, tools,
   context and output limits, temperatures, wall/CPU/memory limits and cost cap.
   Reserve each assignment before sending. Use independent calls, no shared
   conversation or cross-model output. Separate transport failures from verdicts.
4. Store raw responses, timing, task IDs, model configuration, hashes, verification
   outputs and any available usage locally. Do not log secrets or hidden reasoning.
   If verification policy changes, version the analysis rather than replacing a
   published verdict. Never silently retry a possibly billed request.
5. Export only allowlisted fields. Check coverage, keys, paired IDs and agreement
   with local summaries. Report exclusions explicitly. Provide commands for each
   figure and table and label synthetic diagnostics separately.

## Statistical interpretation

Use the [analysis guide](../AGENTS.md) for denominators, paired changes and
clustering. Report success by model, variant and relevant complexity or topic,
with counts, uncertainty and failure categories. A paired McNemar test can
compare discordant pairs for one contrast with one pair per independent base.
For multiple dependent contrasts, use a cluster-aware method and report any
multiple-testing adjustment. Do not fit unstable models to tiny or separated cells.

Report generation and verification times separately when available. Distinguish
successful-only timing from all eligible responses, document censoring, and
never substitute zero for missing token counts or duration. Timing differences
include backend and hardware effects. The public panel has no joint cost model.

Future extensions should record attempts to first success and cumulative
success at fixed budgets, alongside independent repeat and tactic controls.
Course deliverables should explain the underlying mathematics, one checked
example, limitations, reproducibility and negative findings.

Resources: [Theorem Proving in Lean](https://lean-lang.org/theorem_proving_in_lean4/),
[Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/),
[Lean reference](https://lean-lang.org/doc/reference/latest/),
[Mathlib](https://github.com/leanprover-community/mathlib4),
[Aesop](https://github.com/leanprover-community/aesop).
