"""Single-shot comparison over all finite1 tasks and paired formulations."""
import argparse
from collections import Counter
import json
import random
import signal
import statistics
import subprocess

from adapters import OPENCODE_CLI, MockProver, OpenCodeAdapter, initial
from dataset import SEED, digest, encode
import finite
from lab import RESULTS, database, deadline, register, run, validate
import ollama_smoke as ollama
from sandbox import ROOT, LIMITS, InfrastructureError
from setup_lean import SHA256

MODELS = ("openai/gpt-5.6-luna", "openai/gpt-6.2-sol", ollama.MODEL)
OPTIONS = dict(temperature=0, num_ctx=2048, num_predict=512)


class LocalProver(MockProver):
    name = "ollama"

    def generate(self, messages):
        if self.package(messages) != {"messages": messages}:
            raise InfrastructureError("worker changed request")
        response = ollama.request("/api/chat", dict(
            model=ollama.MODEL, messages=messages, stream=False, think=False,
            keep_alive="5m", options=OPTIONS), timeout=40)
        return response["message"]["content"], {
            "model": response.get("model"), "input_tokens": response.get("prompt_eval_count"),
            "output_tokens": response.get("eval_count"), "load_ns": response.get("load_duration"),
            "eval_ns": response.get("eval_duration"), "done_reason": response.get("done_reason"),
        }


def rid(prefix, model):
    return prefix + "-" + model.split("/")[-1]


def compare(db, tasks, prefix):
    subprocess.run(["/usr/bin/python3", "-B", "-m", "unittest", "tests.test_lab.SandboxTests",
                    "tests.test_lab.LeanTests.test_verifier_profile"], cwd=ROOT, check=True)
    validate(tasks)
    selection = tasks.copy()
    random.Random(SEED).shuffle(selection)
    version = subprocess.check_output([OPENCODE_CLI, "--version"], text=True, timeout=10).strip()
    common = dict(dataset=finite.VERSION, manifest=digest(encode(tasks)), seed=SEED,
                  code={p.name: digest(p.read_text()) for p in (ROOT/"src").glob("*.py")},
                  mode="single", max_calls=len(selection), attempts_per_task=1,
                  toolchain=finite.TOOLCHAIN, archive_sha256=SHA256, limits=LIMITS,
                  prompt_hash=digest(initial(selection[0])[0]["content"]),
                  schedule=[t["task_id"] for t in selection], tools=[], client_wall_s=45)
    agents = [OpenCodeAdapter(model) for model in MODELS[:-1]] + [LocalProver()]
    for model, agent in zip(MODELS, agents):
        runtime = dict(version=version, max_completion_tokens=None)
        if agent.name == "ollama":
            runtime = dict(version=ollama.VERSION, model_manifest=ollama.model_digest(),
                           options=OPTIONS, think=False, keep_alive="5m")
        register(db, rid(prefix, model), dict(common, model=model, backend=agent.name, runtime=runtime))
    signal.signal(signal.SIGALRM, deadline)
    with ollama.server_running():
        for task in selection:
            for model, agent in zip(MODELS, agents):
                run(db, rid(prefix, model), task, agent, "single", 1)


def numeric(numerator, denominator):
    return f"{numerator}/{denominator} ({100*numerator/denominator:.1f}%)" if denominator else "—"


def latency(values):
    if not values:
        return "—"
    median = statistics.median(values)
    if len(values) < 2:
        return f"{median:.2f} s"
    q1, _, q3 = statistics.quantiles(values, n=4, method="inclusive")
    return f"{median:.2f} s [{q1:.2f}; {q3:.2f}]"


def report(db, tasks, prefix, models=MODELS, earlier=None):
    results = {}
    for model in models:
        batches = [rid(prefix, model), *((earlier or {}).get(model, ()))]
        placeholders = ",".join("?" for _ in batches)
        results[model] = {task: (value, gen, json.loads(verdict or "{}"))
                          for task, value, gen, verdict in db.execute(f"""
            SELECT task, success, generation_s, verdict FROM runs LEFT JOIN attempts
            ON runs.id=attempts.run WHERE batch IN ({placeholders})""", batches)}
    lines = ["# Model comparison on finite1", "",
             f"Batch: `{prefix}`. One request per formulation and model.",
             "Eligible success rates exclude technical failures.",
             "Times are medians [Q1; Q3]. Response time includes transport overhead.",
             ("Includes three earlier control tasks per model." if earlier else
              "Qwen weights may stay in memory. Weights and generation settings vary."), "",
             "| Model | Recorded / planned | Technical / incomplete | Eligible rate | Overall rate | Response | Lean |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    groups = [("Level", "level"), ("Family", "family"),
              ("Variant", "variant"), ("Split", "split")]
    details = ["", "## Breakdown: accepted / eligible", "",
               "| Group | Value | " + " | ".join(models) + " |",
               "|---|---|" + "---:|"*len(models)]
    for title, key in groups:
        for value in sorted({t[key] for t in tasks}):
            stats = []
            for rows in results.values():
                eligible = [rows[t["task_id"]][0] for t in tasks if t[key] == value
                            and t["task_id"] in rows and rows[t["task_id"]][0] is not None]
                stats.append(numeric(sum(eligible),len(eligible)))
            details.append(f"| {title} | {value} | " + " | ".join(stats) + " |")
    pairs = ["", "## Robustness relative to canonical", "",
             "| Model | Variant | Complete pairs / 50 | Agreement | Lost | Gained | Delta, pp |",
             "|---|---|---:|---:|---:|---:|---:|"]
    failures = ["", "## Outcomes by category", ""]
    for model, rows in results.items():
        eligible = [r for r in rows.values() if r[0] is not None]
        success = sum(r[0] for r in eligible)
        latency_infer = latency([r[1] for r in eligible if r[1] is not None])
        latency_lean = latency([r[2]["verify_s"] for r in eligible if r[2].get("body") is not None])
        lines.append(f"| {model} | {len(rows)}/{len(tasks)} | {len(rows)-len(eligible)} | "
                     f"{numeric(success,len(eligible))} | {numeric(success,len(tasks))} | "
                     f"{latency_infer} | {latency_lean} |")
        counts = Counter(r[2].get("status", "interrupted") for r in rows.values())
        failures.append(f"- **{model}:** " + ", ".join(f"`{k}` {n}" for k,n in sorted(counts.items())))
        for variant in finite.VARIANTS[1:]:
            group = []
            for task in tasks:
                if task["variant"] != variant:
                    continue
                a = rows.get(task["base_task_id"]+"-canonical", (None,))[0]
                b = rows.get(task["task_id"], (None,))[0]
                if a is not None and b is not None:
                    group.append((a,b))
            down, up = group.count((1,0)), group.count((0,1))
            n = len(group)
            change = f"{100*(up-down)/n:+.1f}" if n else "—"
            pairs.append(f"| {model} | {variant} | {n}/50 | {numeric(n-down-up,n)} | {down} | {up} | {change} |")
    path = RESULTS/(prefix + ".md")
    path.write_text("\n".join(lines+details+pairs+failures)+"\n")
    print(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", default="finite1-all01")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--report-only", action="store_true")
    args = parser.parse_args()
    if not args.batch.replace("-", "").isalnum():
        parser.error("invalid batch name")
    tasks = finite.materialize()
    if not (args.live or args.report_only):
        return print(f"{len(tasks)} tasks × {len(MODELS)} models = {len(tasks)*len(MODELS)} requests")
    db = database(RESULTS)
    if args.live:
        try:
            compare(db, tasks, args.batch)
        finally:
            report(db, tasks, args.batch)
    else:
        report(db, tasks, args.batch)


if __name__ == "__main__":
    main()
