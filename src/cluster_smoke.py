"""Generate the remote Beleriand job and verify its captured responses locally."""
import argparse
from collections import Counter
import inspect
import json
from pathlib import Path
import random

from adapters import initial
from compare_finite import latency, numeric
from dataset import SEED
from finite import materialize
from sandbox import ROOT
from verifier import check

SAMPLE = ("P01-canonical", "D13-canonical", "P25-canonical")
TAG = "CLUSTER_JSON "


def remote(tasks, size, study=False):
    import http.client
    import json
    import os
    from pathlib import Path
    import secrets
    import signal
    import socket
    import subprocess
    import tempfile
    import threading
    import time

    def interrupted(*_):
        raise SystemExit("SSH session interrupted")

    signal.signal(signal.SIGHUP, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    base = Path.home()/"lean-proof-lab-gpu"
    quant = "Q8_0" if size == 1.7 else "Q4_K_M"
    model = base/f"Qwen3-{size}B-{quant}.gguf"
    binary, = (base/"b13569").rglob("llama-server")
    if not model.exists():
        raise SystemExit("missing verified GGUF")

    def gpu_query(fields, selector=None):
        args = ["nvidia-smi"]
        if selector is not None:
            args += ["-i", selector]
        args += ["--query-gpu="+fields, "--format=csv,noheader,nounits"]
        return [list(map(str.strip, line.split(","))) for line in
                subprocess.check_output(args, text=True, timeout=4).splitlines()]

    # Use a quiet card with ample headroom; the cluster permits sharing.
    # Decline if this account already has a CUDA job, since its limit is aggregate.
    apps = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid",
                                    "--format=csv,noheader,nounits"], text=True, timeout=4)
    for line in apps.splitlines():
        _, pid = map(str.strip, line.split(","))
        owner = subprocess.run(["ps", "-o", "uid=", "-p", pid], text=True,
                               capture_output=True, check=False).stdout.strip()
        if owner == str(os.getuid()):
            raise SystemExit("account already has an active GPU process")
    inventory = gpu_query("index,uuid,name,memory.used,memory.free,utilization.gpu")
    time.sleep(2)
    current = gpu_query("index,uuid,name,memory.used,memory.free,utilization.gpu")
    required = {1.7: 4000, 8: 7200, 14: 12000}[size] if study else 12000
    cap = {1.7: 3500, 8: 7500, 14: 11000}[size] if study else 11000
    def quiet(g):
        return g[5] == "0" and int(g[4]) >= required and int(g[3]) <= (4000 if study else 512)
    idle = {g[1] for g in inventory if quiet(g)}
    eligible = [g for g in current if g[1] in idle and quiet(g)]
    if not eligible:
        raise SystemExit("no quiet GPU with required VRAM")
    index, uuid, gpu_name, before, _, _ = min(eligible, key=lambda g: int(g[3]))
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    def request(path, data=None, timeout=3):
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
        try:
            conn.request("GET" if data is None else "POST", path,
                         None if data is None else json.dumps(data),
                         {"Content-Type": "application/json", "Authorization": "Bearer "+key})
            reply = conn.getresponse()
            if reply.status != 200:
                raise RuntimeError(f"{path} returned HTTP {reply.status}")
            return json.loads(reply.read(65536))
        finally:
            conn.close()

    cudart, = (base/"b13569").rglob("libcudart.so.12")
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=uuid, OPENBLAS_NUM_THREADS="1",
               OMP_NUM_THREADS="2", LD_LIBRARY_PATH=f"{binary.parent}:{cudart.parent}")
    devices = subprocess.check_output([binary, "--list-devices"], env=env, text=True, timeout=15)
    if "CUDA0" not in devices:
        raise SystemExit("llama.cpp cannot see a CUDA device")
    with tempfile.TemporaryDirectory(prefix="lean-gpu-") as tmp:
        key = secrets.token_urlsafe()
        keyfile = Path(tmp)/"key"
        keyfile.write_text(key+"\n")
        with (Path(tmp)/"server.log").open("w+") as log:
            server = subprocess.Popen(
                [binary, "-m", model, "--host", "127.0.0.1", "--port", str(port),
                 "--api-key-file", keyfile, "--ctx-size", "4096" if study else "2048", "--parallel", "1",
                 "--threads", "2", "--device", "CUDA0", "--gpu-layers", "all", "--jinja",
                 "--reasoning", "off"],
                env=env, stdout=log, stderr=log)
            stop = threading.Event()
            samples = [int(before)]

            def monitor():
                while not stop.wait(.4):
                    try:
                        used = int(gpu_query("memory.used", uuid)[0][0])
                    except (OSError, ValueError, IndexError, subprocess.SubprocessError):
                        server.terminate()
                        return
                    samples.append(used)
                    if used > cap + (int(before) if study else 0):
                        server.terminate()
                        return

            monitor_thread = threading.Thread(target=monitor, daemon=True)
            monitor_thread.start()
            try:
                until = time.monotonic()+90
                while time.monotonic() < until and server.poll() is None:
                    try:
                        request("/health")
                    except (OSError, RuntimeError):
                        time.sleep(.25)
                    else:
                        break
                else:
                    log.seek(0)
                    raise SystemExit(log.read()[-3500:])
                log.seek(0)
                offload = [line.strip() for line in log if "offloaded" in line.lower()]
                processes = subprocess.check_output([
                    "nvidia-smi", "-i", uuid, "--query-compute-apps=pid,used_gpu_memory",
                    "--format=csv,noheader,nounits"], text=True, timeout=4)
                gpu_memory = sum(int(mib) for pid, mib in
                                 (map(str.strip, line.split(",")) for line in processes.splitlines())
                                 if int(pid) == server.pid)
                if not {1.7: 1400, 8: 4000, 14: 8000}[size] <= gpu_memory <= cap:
                    raise SystemExit(f"CUDA model allocation not confirmed: {gpu_memory} MiB")
                for task_id, messages in tasks:
                    if study:
                        print("START "+task_id, flush=True)
                    start = time.monotonic()
                    data = request("/v1/chat/completions", dict(messages=messages,
                                   temperature=0, max_tokens=1024 if study else 512, stream=False), timeout=120)
                    choice, = data["choices"]
                    print("CLUSTER_JSON "+json.dumps(dict(
                        task_id=task_id, generation_s=time.monotonic()-start,
                        raw=choice["message"]["content"], finish_reason=choice["finish_reason"],
                        usage=data.get("usage"))), flush=True)
                print("CLUSTER_JSON "+json.dumps(dict(
                    size=size, gpu=gpu_name, gpu_index=index, gpu_memory_before_mib=int(before),
                    peak_card_memory_mib=max(samples), model_process_memory_mib=gpu_memory,
                    offload=offload)), flush=True)
            finally:
                stop.set()
                if server.poll() is None:
                    server.terminate()
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()
                monitor_thread.join(timeout=5)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", type=Path, help="verify responses in a captured SSH transcript")
    parser.add_argument("--all", action="store_true", help="all 250 finite1 formulations")
    parser.add_argument("--size", type=int, choices=[8,14], default=8)
    args = parser.parse_args()
    tasks = {t["task_id"]: t for t in materialize() if args.all or t["task_id"] in SAMPLE}
    schedule = list(tasks) if args.all else list(SAMPLE)
    if args.all:
        random.Random(SEED).shuffle(schedule)
    if args.check is None:
        print(inspect.getsource(remote))
        print(f"remote({[(task_id, initial(tasks[task_id])) for task_id in schedule]!r}, {args.size})")
        return
    records = [json.loads(line[len(TAG):]) for line in args.check.read_text().splitlines()
               if line.startswith(TAG)]
    if (tuple(r.get("task_id") for r in records) != (*schedule, None)
            or records[-1].get("size", 8) != args.size
            or records[-1].get("model_process_memory_mib", 0) < (4000 if args.size == 8 else 8000)):
        raise SystemExit("incomplete cluster run; inspect SSH transcript")
    for r in records[:-1]:
        r["verdict"] = check(tasks[r["task_id"]], r["raw"])
    result = dict(model=f"Qwen3-{args.size}B-Q4_K_M", llama_cpp="b13569", gpu=records[-1], tasks=records[:-1])
    name = f"beleriand-qwen3-{args.size}b-" + ("all01" if args.all else "smoke")
    path = ROOT/"results"/(name+".json")
    with path.open("x") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
        out.write("\n")
    print(path)
    if args.all:
        summary(path.with_suffix(".md"), tasks, records[:-1], records[-1])
    else:
        for row in records[:-1]:
            print(row["task_id"], row["verdict"]["status"], round(row["generation_s"], 3))


def summary(path, tasks, records, gpu):
    outcomes = {r["task_id"]: r["verdict"]["status"] for r in records}
    counts = Counter(outcomes.values())
    technical = counts["verifier_infra_error"]
    eligible = len(tasks)-technical
    lines = [f"# Qwen3 {gpu.get('size', 8)}B Q4_K_M — all finite1 formulations", "",
             f"Accepted: **{numeric(counts['accepted'], eligible)}** among eligible, "
             f"**{numeric(counts['accepted'], len(tasks))}** overall. Technical failures: {technical}.",
             f"Server-side generation time (median [Q1; Q3]): "
             f"{latency([r['generation_s'] for r in records])}.",
             f"GPU: {gpu['gpu']}, device {gpu['gpu_index']}; "
             f"peak whole-card usage: {gpu['peak_card_memory_mib']} MiB.",
             "llama.cpp b13569, CUDA, single request, temperature 0, context 2048, "
             "up to 512 output tokens, thinking off. Timing excludes SSH and server startup.", "",
             "Statuses: " + ", ".join(f"`{k}`: {v}" for k,v in sorted(counts.items())), "",
             "| Dimension | Group | Accepted / eligible |", "|---|---|---:|"]
    for key, title in [("level","Level"), ("family","Topic"), ("variant","Variant"), ("split","Split")]:
        for value in sorted({t[key] for t in tasks.values()}):
            statuses = [outcomes[t["task_id"]] for t in tasks.values() if t[key] == value]
            lines.append(f"| {title} | {value} | "
                         f"{numeric(statuses.count('accepted'),len(statuses)-statuses.count('verifier_infra_error'))} |")
    lines += ["", "## Paired comparison with canonical", "",
              "| Variant | Complete pairs | Lost | Gained | Delta, pp |",
              "|---|---:|---:|---:|---:|"]
    for variant in ("paraphrased", "shuffled", "renamed", "distractors"):
        pairs = [(outcomes[t["base_task_id"]+"-canonical"], outcomes[t["task_id"]])
                 for t in tasks.values() if t["variant"] == variant]
        pairs = [(a == "accepted", b == "accepted") for a,b in pairs
                 if "verifier_infra_error" not in (a,b)]
        down, up = pairs.count((True, False)), pairs.count((False, True))
        delta = f"{100*(up-down)/len(pairs):+.1f}" if pairs else "—"
        lines.append(f"| {variant} | {len(pairs)} | {down} | {up} | {delta} |")
    path.write_text("\n".join(lines)+"\n")
    print(path)


if __name__ == "__main__":
    main()
