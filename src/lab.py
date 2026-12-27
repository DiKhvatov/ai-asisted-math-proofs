import argparse
import csv
import os
import platform
import random
import signal
import sqlite3
import subprocess
import sys
import time
import uuid

from adapters import (MockProver, LeanBaselineAdapter, OpenAIAdapter, initial,
                      OpenCodeAdapter, OPENCODE_CLI, PANEL, OLLAMA_PANEL, BridgeError)
import finite
from dataset import digest, encode, materialize, SEED, TOOLCHAIN
from sandbox import ROOT, LIMITS
from setup_lean import SHA256
from verifier import check

RESULTS = ROOT / "results"


def validate(rows):
    for task in rows:
        verdict = check(task, task["reference"])
        if verdict["status"] != "accepted":
            raise SystemExit(f'{task["task_id"]}: {verdict}')
    print(f"{len(rows)} references accepted; manifest {digest(encode(rows))}")


def database(directory):
    directory.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(directory/"raw.sqlite")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS batches(batch TEXT PRIMARY KEY, config TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS runs(
      id TEXT PRIMARY KEY, batch TEXT, task TEXT, adapter TEXT, is_mock INTEGER,
      started REAL, ended REAL, status TEXT, success INTEGER, attempts_used INTEGER,
      first_success_attempt INTEGER, UNIQUE(batch,task,adapter));
    CREATE TABLE IF NOT EXISTS attempts(
      run TEXT, idx INTEGER, started REAL, generation_s REAL, usage TEXT,
      raw TEXT, sha256 TEXT, verdict TEXT, PRIMARY KEY(run,idx));
    """)
    return db


def register(db, batch, config):
    with db:
        db.execute("INSERT OR IGNORE INTO batches VALUES(?,?)", (batch, encode(config)))
        if db.execute("SELECT config FROM batches WHERE batch=?", (batch,)).fetchone()[0] != encode(config):
            raise SystemExit("Batch configuration changed; use a new --batch")


def deadline(*_):
    raise TimeoutError


def run(db, batch, task, adapter, mode, budget):
    rid = uuid.uuid4().hex
    with db:
        inserted = db.execute("INSERT OR IGNORE INTO runs VALUES(?,?,?,?,?,?,NULL,'running',NULL,0,NULL)",
                              (rid, batch, task["task_id"], adapter.name, adapter.name=="mock", time.time()))
        if not inserted.rowcount:
            return
    messages = initial(task)
    for idx in range(1, budget+1):
        started = time.time()
        raw, usage = None, {}
        before = time.monotonic()
        try:
            signal.alarm(45)
            raw, usage = adapter.generate(messages)
            if not isinstance(raw, str):
                raw = None
            generation = time.monotonic()-before
        except Exception as exc:
            generation = time.monotonic()-before
            verdict = dict(status="provider_error" if adapter.name in ("api","opencode") else "worker_infra_error",
                           diagnostic=str(exc) if isinstance(exc, BridgeError) else type(exc).__name__)
        else:
            signal.alarm(0)
            verdict = check(task, raw)
        finally:
            signal.alarm(0)
        status = verdict["status"]
        success = None if status in (
            "provider_error", "worker_infra_error", "verifier_infra_error") else status=="accepted"
        done = success is not False or idx == budget
        with db:
            db.execute("INSERT INTO attempts VALUES(?,?,?,?,?,?,?,?)",
                       (rid, idx, started, generation, encode(usage), raw,
                        digest(raw) if raw is not None else None, encode(verdict)))
            db.execute("UPDATE runs SET ended=?,status=?,success=?,attempts_used=?,first_success_attempt=? WHERE id=?",
                       (time.time() if done else None, status if done else "running",
                        success if done else None, idx, idx if success else None, rid))
        if done:
            print(task["task_id"], adapter.name, status, idx)
            return
        if mode == "feedback":
            messages.extend([{"role": "assistant", "content": (raw or "")[:4096]},
                             {"role": "user", "content": verdict["diagnostic"] or status}])


def analyze(db, directory):
    query = """SELECT batch,adapter,is_mock,status,count(*) AS scheduled,
      count(success) AS eligible, sum(success) AS accepted FROM runs
      GROUP BY batch,adapter,is_mock,status ORDER BY batch,adapter,status"""
    cur = db.execute(query)
    with (directory/"summary.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow([x[0] for x in cur.description])
        for row in cur:
            print(*row)
            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["dataset","validate","dry-run","smoke","pilot","analyze"])
    parser.add_argument("--mode", choices=["single","feedback","repeat"], default="single")
    parser.add_argument("--model")
    parser.add_argument("--backend", choices=["api","opencode"], default="api")
    parser.add_argument("--sample", action="store_true", help="three fixed finite1 pilot cases")
    parser.add_argument("--sample-task", choices=["P01","D13","P25"])
    parser.add_argument("--batch")
    parser.add_argument("--max-calls", type=int, default=0)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--dataset", choices=["dev1", finite.VERSION], default="dev1")
    args = parser.parse_args()
    if args.action == "analyze":
        return analyze(database(RESULTS), RESULTS)
    is_finite = args.dataset == finite.VERSION
    rows = finite.materialize(True) if is_finite else materialize(True)
    if args.action == "dataset":
        return print(len(rows), digest(encode(rows)))
    if args.action == "validate":
        return validate(rows)
    smoke = args.action == "smoke"
    oc = args.backend == "opencode"
    if oc and (smoke or args.mode != "single"):
        parser.error("OpenCode only supports single-shot pilot/dry-run")
    selected = [t for t in rows if t["split"] != "holdout"]
    if args.sample_task and not args.sample:
        parser.error("--sample-task requires --sample")
    if args.sample:
        if not is_finite or smoke:
            parser.error("--sample requires finite1 pilot/dry-run")
        selected = [t for t in selected if t["variant"]=="canonical"
                    and t["base_task_id"] in ("P01","D13","P25")]
        if len(selected) != 3:
            parser.error("sample mismatch")
        if args.sample_task:
            selected = [t for t in selected if t["base_task_id"] == args.sample_task]
    if smoke:
        selected = [t for t in selected if t["variant"] == "canonical"][:3]
    random.Random(SEED).shuffle(selected)
    mode = "single" if smoke else args.mode
    budget = 1 if mode == "single" else 5
    calls = 0 if smoke else len(selected)*budget
    tokens = "no hard token cap" if oc else f"<= {calls*512} completion tokens"
    print(f"{args.dataset}: {len(selected)} tasks, <= {calls} generation requests, {tokens}, "
          f"<= {calls*45}s client budget; price/input tokens unknown")
    if oc:
        print("OpenCode:", args.model or ", ".join(PANEL), "(budget per model)")
    if args.action == "dry-run" or (not smoke and not args.live):
        return print("dry-run; no requests")
    if not smoke and not (args.model and args.batch and args.max_calls >= calls):
        parser.error("need --model, --batch and sufficient --max-calls")
    if not smoke and not oc and not os.getenv("OPENAI_API_KEY"):
        parser.error("need OPENAI_API_KEY")
    if oc and args.model not in (*PANEL, *OLLAMA_PANEL,
                                 "opencode/amazon-ergo-1.0", "openai/gpt-5.6-luna"):
        parser.error("model outside comparison panel")
    if not smoke:
        subprocess.run([sys.executable, "-B", "-m", "unittest", "tests.test_lab.SandboxTests",
                        "tests.test_lab.LeanTests.test_verifier_profile"], cwd=ROOT, check=True,
                       env={"PATH":"/usr/bin:/bin"})
    validate(selected if is_finite else rows)
    signal.signal(signal.SIGALRM, deadline)
    backend = OpenCodeAdapter if oc else OpenAIAdapter
    agents = [MockProver(), LeanBaselineAdapter()] if smoke else [backend(args.model)]
    batch = args.batch or "smoke-"+uuid.uuid4().hex
    config = dict(toolchain=TOOLCHAIN, archive_sha256=SHA256, limits=LIMITS, manifest=digest(encode(rows)),
                  code={p.name: digest(p.read_text()) for p in (ROOT/"src").glob("*.py")},
                  seed=SEED, python=sys.version, os=platform.platform(), mode=mode,
                  adapters=[a.name for a in agents], model=args.model, sampling_seed=None,
                  dataset=args.dataset, temperature=None, tools=[],
                  prompt_hash=digest(initial(selected[0])[0]["content"]), budget=budget,
                  prompt_lengths={t["task_id"]:len(encode(initial(t))) for t in selected},
                  runtime=subprocess.check_output([OPENCODE_CLI,"--version"], text=True, timeout=10).strip() if oc else None,
                  max_calls=calls, max_completion_tokens=None if oc else 512, max_generation_s=45,
                  schedule=[t["task_id"] for t in selected])
    db = database(RESULTS)
    register(db, batch, config)
    for task in selected:
        for adapter in agents:
            if oc and db.execute("SELECT 1 FROM runs WHERE batch=? AND success IS NULL",
                                 (batch,)).fetchone():
                raise SystemExit("OpenCode batch interrupted or technical failure; inspect raw.sqlite")
            run(db, batch, task, adapter, mode, budget)
    analyze(db, RESULTS)
    if db.execute("SELECT count(*) FROM runs WHERE batch=? AND success IS NULL", (batch,)).fetchone()[0]:
        raise SystemExit("incomplete or technical failure; inspect raw.sqlite")


if __name__ == "__main__":
    main()
