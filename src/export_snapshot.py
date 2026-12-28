"""Maintainer-only export from the original local runs, with an explicit field allowlist."""
import csv
import json
import math
import sqlite3
from contextlib import closing

from adapters import OLLAMA_PANEL
from catalog import topic
from compare_cloud import PREFIX, pilot_batches
from compare_finite import rid
from dataset import ROOT, digest
from finite import tasks
from section import (EXTRA, MISSING, OUTCOMES, PANEL, SECTIONS, SNAPSHOT, TECHNICAL,
                     VARIANTS, markdown, table)
from subjects import HEADERS, load, messages

RESULTS = ROOT/"results"
DRIVER = (ROOT/"src/check_batch.lean").read_text()


def finite_records():
    bank = tasks()
    with closing(sqlite3.connect((RESULTS/"raw.sqlite").as_uri()+"?mode=ro", uri=True)) as db:
        batches = {PANEL[0]: ["finite1-all01-qwen3:1.7b"],
                   **{m: ["finite1-all01-"+m] for m in EXTRA}}
        for name, ref in zip(PANEL[3:], OLLAMA_PANEL):
            batches[name] = [rid(PREFIX, ref), *pilot_batches(db, ref, bank)]
        for model, ids in batches.items():
            regime = "local-ollama" if model == PANEL[0] else "opencode-40"
            for batch in ids:
                for key, status, success, seconds in db.execute(
                        "SELECT task, status, success, generation_s FROM runs "
                        "JOIN attempts ON runs.id=attempts.run WHERE batch=? AND is_mock=0", (batch,)):
                    yield model, key, status, seconds, regime, success
    for size in (8, 14):
        path, = RESULTS.glob(f"*-qwen3-{size}b-all01.json")
        for row in json.loads(path.read_text())["tasks"]:
            yield f"qwen3-{size}b", row["task_id"], row["verdict"]["status"], row["generation_s"], "cuda", None


def subject_records(index):
    for model in PANEL:
        folder = RESULTS/"subjects01"/model
        spec = json.loads((folder/"spec.json").read_text())
        if spec["model"].split("/")[-1].replace(":", "-") != model or set(spec["order"]) != set(index):
            raise ValueError(f"unexpected model or schedule: {model}")
        for key in spec["order"]:
            task = index[key]
            if messages(task) != spec["prompts"][key]:
                raise ValueError(f"prompt mismatch: {key}")
            path = folder/(key+".json")
            if not path.exists() or not path.stat().st_size:
                if model != "mimo-v2.6-flash":
                    raise ValueError(f"missing run: {model} {key}")
                yield model, key, "interrupted" if path.exists() else "unsent", None, "", None
                continue
            content = path.read_text()
            data = json.loads(content)
            check = json.loads((folder/"checks"/path.name).read_text())
            if data["task_id"] != key or check["sha"] != digest(content+DRIVER+HEADERS[task["family"]]):
                raise ValueError(f"stale verdict: {model} {key}")
            if model.startswith("qwen"):
                regime = "cuda"
            elif data.get("think") is False:
                regime = "direct-off-2" if data.get("concurrency") == 2 else "direct-off-4"
            elif data.get("backend") == "ollama-local-bridge":
                regime = "direct-default"
            else:
                timeout = data.get("timeout_s", 40)
                if timeout not in (40, 180, 600):
                    raise ValueError("unknown time budget")
                regime = f"opencode-{timeout}"
            yield model, key, check["status"], data["generation_s"], regime, None


def export(dataset, index, records, sections, models):
    rows = {section: {} for section in sections}
    for model, key, status, seconds, regime, original in records:
        t = index[key]
        section, = [s for s in sections if t["family"] == SECTIONS[s][0]]
        if model not in models or (model, key) in rows[section]:
            raise ValueError(f"invalid or duplicate observation: {model} {key}")
        if status not in OUTCOMES | MISSING | TECHNICAL:
            raise ValueError(f"unclassified verdict: {status}")
        if seconds is not None and (not math.isfinite(seconds) or seconds < 0):
            raise ValueError("invalid duration")
        success = int(status == "accepted") if status in OUTCOMES else None
        if original is not None and success != original:
            raise ValueError("success mismatch")
        rows[section][model, key] = dict(
            dataset=dataset, model=model, task_id=key, base_task_id=t["base_task_id"],
            topic=topic(t), variant=t["variant"], split=t["split"], level=t["level"],
            regime=regime, status=status, success=success, generation_s=seconds)
    for section, matrix in rows.items():
        expected = SECTIONS[section][1]*len(VARIANTS)*len(models)
        if len(matrix) != expected:
            raise ValueError(f"incomplete matrix: {section}")
        with (SNAPSHOT/(section+".csv")).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(next(iter(matrix.values()))), lineterminator="\n")
            writer.writeheader()
            writer.writerows(matrix[k] for k in sorted(matrix))


def write_summary():
    report = ["# Single-shot results by subject", "",
              "Rate = accepted / eligible. Median generation time in seconds over eligible rows.",
              "Rows include all planned assignments. MiMo was stopped early on algebra and analysis.",
              "See the [analysis guide](../../AGENTS.md) for matched comparisons and limitations.", ""]
    for section in SECTIONS:
        models = PANEL+EXTRA if section in ("probability", "discrete") else None
        report.extend([f"## [{section.title()}]({section}.csv)", "",
                       *markdown(table(section, models)), ""])
    (SNAPSHOT/"README.md").write_text("\n".join(report), encoding="utf-8")


if __name__ == "__main__":
    SNAPSHOT.mkdir(parents=True, exist_ok=True)
    finite = {r["task_id"]: r for r in load("finite1")}
    subjects = {r["task_id"]: r for n in ("analysis1", "algebra1") for r in load(n)}
    export("finite1", finite, finite_records(), ("discrete","probability"), PANEL+EXTRA)
    # The two subject sets share a generation schedule but have separate indexes.
    records = list(subject_records(subjects))
    for name in ("algebra", "analysis"):
        family = SECTIONS[name][0]
        export(name+"1", subjects, (r for r in records if r[1].startswith(family)),
               (name,), PANEL)
    # Topology is exported separately by topology_robustness.py.
    write_summary()
