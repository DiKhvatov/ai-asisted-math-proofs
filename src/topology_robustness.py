"""Score the extension and pair each transformation with its original response."""
from collections import Counter
import csv
import fcntl
from statistics import quantiles
import topology_check as check
import topology_run as run
from topology_run import HERE
from topology_variants import OUT, jobs, rows, subjects
from export_snapshot import export, write_summary
from section import TOPOLOGY_PANEL


def fraction(n, d):
    return f"{n}/{d} ({100*n/d:.1f}%)" if d else "NA"


def report(records):
    lines = ["# Topology · robustness across five formulations", "",
             "15 problems per model, one response per formulation. Canonical responses "
             "come from topology01; the four transformations were run later in topology02. "
             "English-only formalization is a separate experiment. Rates exclude technical failures.",
             "", "| Model | Eligible / planned | Excluded | Accepted / eligible | All five / complete bases | Any / complete bases | Median seconds [Q1, Q3] |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    pairs = ["", "## Paired changes from canonical", "",
             "Each pair requires both outcomes. Lost = accepted only on canonical; gained = "
             "accepted only on the transformation. Change is 100 × (gained − lost) / pairs. "
             "These small-sample comparisons are exploratory.", "",
             "| Model | Variant | Accepted / eligible | Pairs | Lost | Gained | Change (pp) |",
             "|---|---|---:|---:|---:|---:|---:|"]
    details = ["", "## Per-problem outcomes", "",
               "1 = accepted, 0 = eligible failure, – = excluded. Each cell follows the column order below.", "",
               "| Model | Problem | Canonical | Paraphrased | Shuffled | Renamed | Distractors |",
               "|---|---|---:|---:|---:|---:|---:|"]
    failures = ["", "## Non-accepted outcomes", ""]
    for model in dict.fromkeys(r["model"] for r in records):
        group = [r for r in records if r["model"] == model]
        data = {(r["base_task_id"], r["variant"]): r["success"] for r in group}
        bases = sorted({k for k,v in data})
        if len(group) != 75 or len(data) != 75 or len(bases) != 15:
            raise ValueError("Incomplete or duplicate schedule")
        complete = []
        for key in bases:
            outcomes = [data[key,v] for v in subjects.VARIANTS]
            if "" not in outcomes:
                complete.append(sum(outcomes))
            details.append(f"| {model} | {key} | "+" | ".join(str(x) if x != "" else "–" for x in outcomes)+" |")
        times = [r["generation_s"] for r in group if r["success"] != ""]
        timing = "NA"
        if len(times) > 1:
            a,b,c = quantiles(times, method="inclusive")
            timing = f"{b:.1f} [{a:.1f}, {c:.1f}]"
        lines.append(f"| {model} | {fraction(len(times),75)} | {75-len(times)} | "
                     f"{fraction(sum(x == 1 for x in data.values()),len(times))} | "
                     f"{fraction(complete.count(5),len(complete))} | "
                     f"{fraction(sum(x > 0 for x in complete),len(complete))} | {timing} |")
        for v in subjects.VARIANTS:
            valid = [k for k in bases if data[k,v] != ""]
            diffs = [data[k,v]-data[k,"canonical"] for k in valid if data[k,"canonical"] != ""]
            rate = fraction(sum(data[k,v] for k in valid), len(valid))
            change = f"{100*sum(diffs)/len(diffs):+.1f}" if diffs else "NA"
            metrics = "— | — | — | —" if v == "canonical" else (
                f"{len(diffs)} | {diffs.count(-1)} | {diffs.count(1)} | {change}")
            pairs.append(f"| {model} | {v} | {rate} | {metrics} |")
        counts = Counter(r["status"] for r in group if r["status"] != "accepted")
        failures.append(f"- {model}: "+", ".join(f"{k}: {v}" for k,v in sorted(counts.items())))
    (HERE/"robustness.md").write_text("\n".join(lines+pairs+failures+details)+"\n")


def main():
    tasks = list(rows())
    if tasks != subjects.load("topology1"):
        raise ValueError("Rebuild the topology index before exporting")
    original = check.collect(run.OUT, run.jobs(), [t for t in run.rows() if t["variant"] == "lean"])
    for rec in original:
        rec["variant"] = "canonical"
        rec["task_id"] = rec["task_id"].replace("-lean", "-canonical")
    extra = check.collect(OUT, jobs(), [t for t in tasks if t["variant"] != "canonical"])
    records = original+extra
    print(Counter(r["status"] for r in records))
    complete = all(r["status"] not in ("unsent", "interrupted") for r in records)
    if not complete:
        with (OUT/"robustness.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(records)
        return
    observations = ((r["model"], r["task_id"], r["status"], r["generation_s"], r["regime"],
                     None if r["success"] == "" else r["success"]) for r in records)
    export("topology1", {t["task_id"]: t for t in tasks}, observations,
           ("topology",), TOPOLOGY_PANEL)
    write_summary()
    report(records)


if __name__ == "__main__":
    with (OUT/"check.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main()
