"""Audit saved topology responses and export only reviewed outcomes."""
import collections
import csv
import fcntl
import json
import re
import statistics
from topology_run import CLOUD, HEADER, HERE, OUT, jobs, rows, subjects
import score

MODELS = ["qwen3-1.7b", "qwen3-8b", "qwen3-14b", *CLOUD]


def summarize(records):
    lines = ["# Topology 01 · all 15 problems", "",
             "One response per format. Rates use eligible outcomes only. "
             "Times are eligible generation seconds (median and interquartile range).", "",
             "| Model | Planned | Eligible | Excluded | Lean header | English only | Total | Rate | Seconds |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    paired = ["", "## English only versus supplied Lean header", "",
              "Pairs require two eligible responses on the same problem. Lost and gained "
              "refer to removing the supplied header.", "",
              "| Model | Pairs | Lost | Gained | Change (pp) |",
              "|---|---:|---:|---:|---:|"]
    failures = ["", "## Non-accepted outcomes", ""]
    for model in dict.fromkeys(r["model"] for r in records):
        group = [r for r in records if r["model"] == model]
        eligible = [r for r in group if r["success"] != ""]
        lean, english = [{r["task_id"].split("-")[0]: r["success"] for r in eligible
                          if r["variant"] == variant} for variant in ("lean", "english")]
        n = len(eligible)
        total = sum(r["success"] for r in eligible)
        rate = f"{100*total/n:.1f}%" if n else "NA"
        timing = "NA"
        if n > 1:
            q1, med, q3 = statistics.quantiles([r["generation_s"] for r in eligible],
                                              method="inclusive")
            timing = f"{med:.1f} [{q1:.1f}, {q3:.1f}]"
        lines.append(f"| {model} | {len(group)} | {n} | {len(group)-n} | "
                     f"{sum(lean.values())}/{len(lean)} | {sum(english.values())}/{len(english)} | "
                     f"{total} | {rate} | {timing} |")
        diffs = [english[k]-lean[k] for k in lean.keys() & english.keys()]
        change = f"{100*sum(diffs)/len(diffs):+.1f}" if diffs else "NA"
        paired.append(f"| {model} | {len(diffs)} | {diffs.count(-1)} | {diffs.count(1)} | {change} |")
        counts = collections.Counter(r["status"] for r in group if r["status"] != "accepted")
        failures.append(f"- {model}: "+", ".join(f"{k}: {v}" for k,v in sorted(counts.items())))
    (HERE/"summary.md").write_text("\n".join(lines+paired+failures)+"\n")


def extract(t, raw):
    if not isinstance(raw, str) or len(raw) > 16000:
        return None
    if t["variant"] != "english":
        body = score.extract(raw)
        return (t["statement"], body) if body else None
    text = raw.strip()
    fence = re.fullmatch(r"```(?:lean4?)?\s*\n(.*?)\n```", text, re.S | re.I)
    if fence:
        text = fence[1].strip()
    match = re.fullmatch(r"theorem\s+goal\b(.+?)\s*:=\s*(by\s+.+)", text, re.S)
    if not match or score.BLOCK.search(match[1]) or any(
            ord(c) < 32 and c not in "\n\t\r" for c in text):
        return None
    body = score.extract(match[2])
    if body:
        return "theorem goal"+match[1], body


def collect(out, prompts, tasks):
    queue, records = [], []
    for model in MODELS:
        label = model.split("/")[-1].replace(":", "-")
        folder = out/label
        spec = folder/"spec.json"
        if spec.exists():
            saved = json.loads(spec.read_text())
            if saved["model"] != model or saved["prompts"] != prompts:
                raise ValueError("Schedule mismatch")
            (folder/"checks").mkdir(exist_ok=True)
        for t in tasks:
            key = t["task_id"]
            path = folder/(key+".json")
            rec = dict(dataset="topology1", model=label, task_id=key, base_task_id=t["base_task_id"],
                       topic="Topology", variant=t["variant"], split="", level="", regime="",
                       status="unsent", success="", generation_s="")
            records.append(rec)
            if not path.exists():
                continue
            content = path.read_text()
            if not content:
                rec["status"] = "interrupted"
                continue
            obj = json.loads(content)
            if obj["task_id"] != key or not spec.exists():
                raise ValueError("Response mismatch")
            recovery = out/"routing-recovery"/label
            replacement = recovery/path.name
            if replacement.exists() and replacement.stat().st_size:
                retry = json.loads((recovery/"spec.json").read_text())
                if (obj.get("error") != "exit=1 http=404 tag=ModelNotFoundError upstream_codes=[]"
                        or retry["model"] != model or retry["prompts"][key] != prompts[key]):
                    raise ValueError("Unexpected recovery")
                content = replacement.read_text()
                obj = json.loads(content)
                if obj["task_id"] != key:
                    raise ValueError("Recovery mismatch")
            rec["regime"] = "cuda" if "/" not in model else f"opencode-{obj['timeout_s']}"
            rec["generation_s"] = round(obj["generation_s"], 3)
            candidate = extract(t, obj.get("raw"))
            if not candidate:
                rec["status"] = "provider_error" if "error" in obj else "disallowed_proof"
                continue
            statement, body = candidate
            dest = folder/"checks"/path.name
            sha = subjects.digest(content+score.DRIVER+HEADER+statement+body)
            rec["status"] = (dest, sha, statement)
            if not dest.exists():
                queue.append((dest, dict(t, statement=statement), body, sha))
    for i in range(0, len(queue), 20):
        score.audit("T", queue[i:i+20])
    reviews = HERE/"review.json"
    reviewed = json.loads(reviews.read_text()) if reviews.exists() else {}
    pending = {}
    for rec in records:
        if isinstance(rec["status"], tuple):
            dest, sha, statement = rec["status"]
            verdict = json.loads(dest.read_text())
            if verdict["sha"] != sha:
                raise ValueError("Stale verification")
            rec["status"] = verdict["status"]
            if rec["status"] == "accepted" and rec["variant"] == "english":
                key = rec["task_id"]+":"+subjects.digest(statement)
                rec["status"] = reviewed.get(key, "needs_review")
                if rec["status"] == "needs_review":
                    pending[key] = statement
        if rec["status"] not in ("unsent", "interrupted", "provider_error", "name_collision",
                                 "verifier_infra_error", "needs_review"):
            rec["success"] = int(rec["status"] == "accepted")
    for key, statement in sorted(pending.items()):
        print(key, " ".join(statement.split()))
    return records


def check():
    records = collect(OUT, jobs(), list(rows()))
    for model in dict.fromkeys(r["model"] for r in records):
        print(model, collections.Counter(r["status"] for r in records if r["model"] == model))
    complete = all(r["status"] not in ("needs_review", "unsent", "interrupted") for r in records)
    with ((HERE if complete else OUT)/"english.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(r for r in records if r["variant"] == "english")
    if complete:
        summarize(records)


if __name__ == "__main__":
    with (OUT/"check.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        check()
