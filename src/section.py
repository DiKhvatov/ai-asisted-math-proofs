"""Offline analysis of the public panel. No provider, database or Lean dependencies."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

SNAPSHOT = Path(__file__).resolve().parents[1] / "reports" / "snapshot"
SECTIONS = {"probability": ("P", 25), "discrete": ("D", 25),
            "algebra": ("G", 50), "analysis": ("t", 40), "topology": ("T", 15)}
PANEL = ("qwen3-1.7b", "qwen3-8b", "qwen3-14b", "gemma4-31b",
         "gpt-oss-120b", "mimo-v2.6-flash", "ergo")
EXTRA = ("gpt-5.6-luna", "gpt-6.2-sol")
TOPOLOGY_PANEL = tuple(m for m in PANEL if m != "mimo-v2.6-flash")
VARIANTS = ("canonical", "paraphrased", "shuffled", "renamed", "distractors")
TECHNICAL = {"provider_error", "verifier_infra_error", "name_collision"}
MISSING = {"interrupted", "unsent"}
OUTCOMES = {"accepted", "type_error", "unsolved_goals", "disallowed_proof", "resource_timeout"}


def load_section(section):
    with (SNAPSHOT / (section + ".csv")).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


def common(rows, models):
    """Match on the exact formulation, not just the base theorem."""
    eligible = defaultdict(set)
    for r in rows:
        if r["success"] != "":
            eligible[r["task_id"]].add(r["model"])
    ids = {key for key, seen in eligible.items() if seen.issuperset(models)}
    return [r for r in rows if r["model"] in models and r["task_id"] in ids]


def summarize(rows):
    counts = Counter(r["status"] for r in rows)
    valid = [r for r in rows if r["success"] != ""]
    times = [float(r["generation_s"]) for r in valid if r["generation_s"]]
    n, wins = len(valid), counts["accepted"]
    return (len(rows), counts["unsent"], counts["interrupted"],
            sum(counts[s] for s in TECHNICAL), n, wins,
            f"{100*wins/n:.1f}%" if n else "NA", f"{median(times):.2f}" if times else "NA")


def pairs(rows, variant):
    values = {(r["base_task_id"], r["variant"]): r["success"]
              for r in rows if r["success"] != ""}
    transitions = Counter((a, values[k, variant]) for (k, v), a in values.items()
                          if v == "canonical" and (k, variant) in values)
    n = sum(transitions.values())
    losses, gains = transitions["1", "0"], transitions["0", "1"]
    return n, losses, gains, f"{100*(gains-losses)/n:+.1f}" if n else "NA"


def table(section, models=None, group=None, paired=False, matched=False, split=None):
    if models is None:
        models = TOPOLOGY_PANEL if section == "topology" else PANEL
    rows = load_section(section)
    if split:
        rows = [r for r in rows if r["split"] == split]
    groups = sorted({r[group] or "unrated" for r in rows}) if group else ["all"]
    if matched:
        rows = common(rows, models)
    if paired:
        yield ("Model", "Variant", "Pairs", "Lost", "Gained", "Delta pp")
    else:
        yield ("Model", group or "Group", "Rows", "Unsent", "Interrupted", "Technical",
               "Eligible", "Accepted", "Rate", "Median s")
    for model in models:
        subset = [r for r in rows if r["model"] == model]
        if paired:
            for variant in VARIANTS[1:]:
                yield (model, variant, *pairs(subset, variant))
        else:
            for key in groups:
                part = [r for r in subset if not group or (r[group] or "unrated") == key]
                if part or not group:
                    yield (model, key, *summarize(part))


def markdown(rows):
    header, *body = rows
    for row in [header, ["---"]*len(header), *body]:
        yield "| " + " | ".join(map(str, row)) + " |"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("section", choices=SECTIONS)
    parser.add_argument("--model", action="append", choices=PANEL+EXTRA, help="repeat to compare models")
    parser.add_argument("--split", choices=["pilot", "holdout"])
    parser.add_argument("--common", action="store_true", help="intersect eligible task IDs first")
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--group", choices=["variant", "level", "topic", "status", "regime", "split"])
    view.add_argument("--paired", action="store_true", help="compare variants with canonical")
    args = parser.parse_args()
    models = args.model
    if args.section == "topology":
        if args.split:
            parser.error("Topology was run without a pilot/holdout split")
        if set(models or ()) - set(TOPOLOGY_PANEL):
            parser.error("Topology models: " + ", ".join(TOPOLOGY_PANEL))
    elif args.section in ("algebra", "analysis") and set(models or ()).intersection(EXTRA):
        parser.error("Luna and Sol ran on finite1 only")
    print("\n".join(markdown(table(args.section, models, args.group, args.paired,
                                   args.common, args.split))))
