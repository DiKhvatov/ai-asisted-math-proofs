"""Complete the four-model Ollama Cloud panel without rerunning the smoke tasks."""
import argparse
import json
import random
import re
import signal
import subprocess
import time

from adapters import OLLAMA_PANEL, OPENCODE_CLI, OpenCodeAdapter, initial
from compare_finite import report, rid
from dataset import SEED, digest, encode
from finite import materialize
from lab import RESULTS, database, deadline, register, run, validate
from sandbox import LIMITS, ROOT

PREFIX = "cloud-finite1-all01"
SMOKE = ("P01", "D13", "P25")


def pilot_batches(db, model, tasks):
    batches = []
    for base in SMOKE:
        batch = f"cloud-check01-{model.split('/')[-1].replace(':','-')}-{base}"
        row = db.execute("""
            SELECT config, task, success FROM runs JOIN batches USING(batch) WHERE batch=?
            """, (batch,)).fetchone()
        task = next(t for t in tasks if t["task_id"] == base+"-canonical")
        if (row is None or row[1] != task["task_id"] or row[2] is None
                or json.loads(row[0]).get("model") != model
                or json.loads(row[0]).get("manifest") != digest(encode(tasks))
                or json.loads(row[0]).get("prompt_hash") != digest(initial(task)[0]["content"])):
            raise SystemExit(f"missing or incompatible pilot record: {batch}")
        batches.append(batch)
    return batches


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    tasks = materialize()
    eligible = [t for t in tasks if t["task_id"] not in {base+"-canonical" for base in SMOKE}]
    random.Random(SEED).shuffle(eligible)
    print(f"{len(eligible)} remaining per model, at most {len(eligible)*len(OLLAMA_PANEL)} calls", flush=True)
    if not args.live:
        return
    db = database(RESULTS)
    earlier = {m: pilot_batches(db, m, tasks) for m in OLLAMA_PANEL}
    subprocess.run(["/usr/bin/python3","-B","-m","unittest","tests.test_lab.SandboxTests",
                    "tests.test_lab.LeanTests.test_verifier_profile"], cwd=ROOT, check=True)
    validate(tasks)
    version = subprocess.check_output([OPENCODE_CLI,"--version"], text=True, timeout=10).strip()
    agents = {}
    for index, model in enumerate(OLLAMA_PANEL):
        selection = eligible[index:]+eligible[:index]
        agents[model] = (OpenCodeAdapter(model), selection)
        register(db, rid(PREFIX, model), dict(
            model=model, backend="opencode", runtime=version, seed=SEED, limits=LIMITS,
            manifest=digest(encode(tasks)), prompt_hash=digest(initial(eligible[0])[0]["content"]),
            mode="single", tools=[], max_calls=len(eligible), max_completion_tokens=None,
            earlier=earlier[model], schedule=[t["task_id"] for t in selection]))
    signal.signal(signal.SIGALRM, deadline)
    paused = set()
    try:
        for idx in range(len(eligible)):
            for model, (agent, selection) in agents.items():
                if model in paused:
                    continue
                batch = rid(PREFIX, model)
                task = selection[idx]
                run(db,batch,task,agent,"single",1)
                row = db.execute("""SELECT verdict FROM attempts JOIN runs ON run=id
                                    WHERE batch=? AND task=?""", (batch,task["task_id"])).fetchone()
                if not row:
                    paused.add(model)
                    print(f"Paused {model}: interrupted attempt",flush=True)
                    continue
                status = json.loads(row[0])
                diagnostic = status.get("diagnostic","")
                if status["status"] == "provider_error" and re.search(r"\b(?:401|403|429)\b", diagnostic):
                    paused.add(model)
                    print(f"Paused {model}: provider access or rate limit",flush=True)
                # Avoid bursts across models sharing the same provider.
                time.sleep(.25)
            if len(paused) == len(agents):
                break
    finally:
        report(db, tasks, PREFIX, OLLAMA_PANEL, earlier)


if __name__ == "__main__":
    main()
