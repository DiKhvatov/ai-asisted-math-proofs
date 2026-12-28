---
name: project-presentation
description: Update the English Lean proof lab results talk from the public experiment snapshot, build its LaTeX Beamer PDF, and verify the slides before delivery.
---

# Lean proof lab presentation

Edit `presentation/results.tex` and deliver `presentation/results.pdf` with its source. Use English throughout the deck. Keep future instructions for the talk in this skill. Work offline from the repository root. Read `AGENTS.md`, `docs/decisions.md` and `reports/snapshot/README.md` first. Leave data, verifier code and earlier plots unchanged. Never run inference, recover cancelled jobs, execute model output or publish private files.

## Reproduce the evidence

Record the data revision and run the following checks with Python 3.9+ (standard library only). Compare each result with the corresponding table in the snapshot. The commands use all splits. The two extra finite models require explicit selection.

```sh
git log -1 --format=%H -- reports/snapshot reports/topology
python -m unittest tests.test_snapshot
python src/section.py probability
python src/section.py discrete
python src/section.py probability --model gpt-5.6-luna --model gpt-6.2-sol
python src/section.py discrete --model gpt-5.6-luna --model gpt-6.2-sol
python src/section.py algebra
python src/section.py analysis
python src/section.py topology
```

For each comparison, substitute the actual subject and model IDs in these examples. Record additional commands, filters and seeds with the affected frame as LaTeX comments.

```sh
python src/section.py analysis --common --model ergo --model gpt-oss-120b
python src/section.py algebra --paired --model ergo
python src/section.py analysis --group topic
python src/section.py topology --group status
```

- Use only the five subject CSVs in `reports/snapshot/` for the main study. Count each planned assignment once. A blank `success` is excluded. Count `1` as accepted and `0` as eligible failure. Show accepted / eligible, coverage (eligible / planned) and exclusions. Mark empty denominators as NA. Recheck totals after any data change.
- For direct model comparisons within a subject, intersect eligible task IDs. Show original coverage alongside matched results. Flag the early stop for MiMo in algebra and analysis. Luna and Sol appear only in the finite subjects. Topology has six models and no split.
- Pair each variant with the canonical version within dataset, model and base problem. Require two eligible rows. Report pair count, losses, gains and change in percentage points as 100 × (gains − losses) / pairs. For robustness require five eligible outcomes, then count problems accepted in all five versions. These are single attempts on distinct formulations. Avoid pass@5 claims.
- Keep topology's 90 English-only assignments separate. Follow `reports/topology/README.md` for the matched header comparison. Reuse canonical observations only once in the main totals.

## Verify the two detailed tables

For **acceptance by analysis topic**, run the following command from the repository root.

```sh
python src/section.py analysis --common --model ergo --model gpt-oss-120b --group topic
```

Check each model against the same eligible formulations in each topic. At revision `6e4c334`, real analysis has 93 shared formulations with 11 and 1 accepted respectively. Functional analysis has 91 with 16 and 9 accepted. The totals must agree with the matched analysis row (27 and 10 out of 184). Recompute on any new revision.

For **accepted formulations per problem** on slide 9, run this Python snippet from the repository root. Within each subject, keep only base problems with all five distinct eligible formulations for **both** models. The six columns count problems with exactly 0 through 5 accepted versions. Their sum equals the shared problem count. Their weighted sum equals accepted submissions on those problems.

```python
import csv
from collections import Counter, defaultdict
from pathlib import Path

variants = {"canonical", "paraphrased", "shuffled", "renamed", "distractors"}
models = ("ergo", "gpt-oss-120b")
total = 0
for subject in ("probability", "discrete", "algebra", "analysis", "topology"):
    rows = defaultdict(dict)
    with Path(f"reports/snapshot/{subject}.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["success"] in {"0", "1"}:
                key = (r["model"], r["base_task_id"])
                assert r["variant"] not in rows[key]
                rows[key][r["variant"]] = int(r["success"])
    shared = set.intersection(*(
        {base for (m, base), d in rows.items() if m == model and d.keys() == variants}
        for model in models
    ))
    total += len(shared)
    for model in models:
        counts = Counter(sum(rows[model, base].values()) for base in shared)
        bins = [counts[i] for i in range(6)]
        assert sum(bins) == len(shared)
        print(subject, model, bins, len(shared))
print("Shared complete problems", total)
```

At `6e4c334`, the shared totals in subject order are 24, 25, 42, 26 and 15, giving 132 of 155 base problems. Ergo's topology row has counts 2, 3, 2, 2, 2, 4 and 41 acceptances.

## Write and build

Use the standard Beamer `\usetheme{Boadilla}` theme in 16:9 format. Keep the conventional title page, frame headings, white background and restrained academic typography. Avoid custom dashboard cards, promotional questions, slogans and decorative callouts. Use descriptive headings such as “Acceptance by analysis topic”. Write direct English and define each metric before interpreting it.

Prioritize scientific detail. State the task, experimental unit, protocol, cohort and selection rules. Include a concrete mathematical example, matched results, the distribution across formulations, topic-level results and failure counts. Use compact tables with aligned columns and explicit denominators. Give the main finding and its scope on the slide itself. Keep technical notes and reproducible commands in the source. Describe observed differences without attributing them to wording alone.

Lead with the research question, explain the acceptance checks, show the measured results and conclude with limits. Label every chart with the cohort, unit and denominator. Finite tasks supply equations. Protocols, languages and budgets vary, so cross-subject rates cannot establish intrinsic mathematical difficulty. Distinguish verifier failures from mathematical mistakes. Link the public evidence at the revision used.

The TikZ charts are part of the Beamer source. For the matched subject chart, update the shared denominator, accepted count and percentage together from the common-prompt analysis. For the topology chart, sum columns 1 through 4 of the complete-problem distribution for the middle segment. Check that the three segments sum to the shared problem count for each model.

Run both passes from the presentation directory with Beamer, the required LaTeX packages and Poppler installed. Stop on any failed command.

```sh
cd presentation
pdflatex -interaction=nonstopmode -halt-on-error results.tex
pdflatex -interaction=nonstopmode -halt-on-error results.tex
pdfinfo results.pdf
pdftotext -layout results.pdf -
pdftoppm -scale-to 1280 -png results.pdf preview
cd ..
git status --short
```

Check `presentation/results.log` for overfull boxes, missing glyphs and unresolved references. Inspect every preview for clipping, collisions, contrast and readable labels. Verify the PDF page count, extracted numbers and source links against the slides and snapshot. After edits, rebuild twice and inspect again. Keep previews and auxiliary files out of version control. Provide links to the PDF, source and this skill. Do not push without explicit authorization.
