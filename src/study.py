"""Single-shot subject study. Persist reservations before generation."""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import fcntl
import http.client
import inspect
import json
import random
import re
import subprocess
import time
from email.utils import parsedate_to_datetime

from adapters import OLLAMA_PANEL, OpenCodeAdapter, BridgeError
from cluster_smoke import remote, TAG
from subjects import ROOT, SETS, SEED, digest, encode, load, messages

OUT = ROOT/"results/subjects01"
CLOUD_TIMEOUT = 180
ORIGINAL_BRIDGE = "6308f9a902a852dded81185cbf3c346ce458dc5c3cc4de44f5d0c112fd164519"


def jobs():
    rows = [t for name in SETS for t in load(name)]
    random.Random(SEED).shuffle(rows)
    return {t["task_id"]: messages(t) for t in rows}


def write(path, obj):
    tmp = path.with_suffix(".part")
    tmp.write_text(encode(obj)+"\n")
    tmp.replace(path)


def prepare(model, tasks):
    folder = OUT/model.split("/")[-1].replace(":", "-")
    folder.mkdir(parents=True, exist_ok=True)
    spec = dict(model=model, seed=SEED, order=list(tasks), prompts=tasks,
                backend="opencode" if "/" in model else "llama.cpp-b13569",
                runner=digest(inspect.getsource(OpenCodeAdapter if "/" in model else remote)))
    meta = folder/"spec.json"
    if not meta.exists():
        write(meta,spec)
    stored = json.loads(meta.read_text())
    if "/" in model and stored == dict(spec, runner=ORIGINAL_BRIDGE):
        # Keep the initial 40 s segment immutable, pin the continuation separately.
        segment = folder/"continuation.json"
        if not segment.exists():
            write(segment, dict(runner=spec["runner"], timeout=CLOUD_TIMEOUT,
                                remaining=[k for k in tasks if not (folder/(k+".json")).exists()]))
        saved = json.loads(segment.read_text())
        if saved["runner"] != spec["runner"] or saved["timeout"] != CLOUD_TIMEOUT:
            raise ValueError("continuation changed")
    elif stored != spec:
        raise ValueError("run definition changed")
    return folder, [(k,v) for k,v in tasks.items() if not (folder/(k+".json")).exists()]


class RateLimited(BridgeError):
    def __init__(self, header):
        super().__init__("http=429")
        try:
            self.delay = int(header) if header and header.isdigit() else (
                parsedate_to_datetime(header).timestamp()-time.time() if header else 0)
        except (TypeError, ValueError, OverflowError):
            self.delay = 0


class DirectMiMo:
    name = "ollama-local-bridge"
    model = "mimo-v2.6-flash:cloud"

    def generate(self, messages, *, timeout):
        # Match the original single text prompt. Authentication stays in Ollama.
        text = "\n\n".join(m["content"] for m in messages)
        payload = encode(dict(model=self.model, stream=False, think=False,
                              messages=[dict(role="user", content=text)])).encode()
        conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=timeout)
        try:
            conn.request("POST", "/api/chat", payload, {"Content-Type":"application/json"})
            reply = conn.getresponse()
            if reply.status == 429:
                raise RateLimited(reply.getheader("Retry-After"))
            if reply.status != 200:
                raise BridgeError(f"http={reply.status}")
            data = json.loads(reply.read(4*1024*1024))
            if data.get("model") not in (self.model, "mimo-v2.6-flash") or not data.get("done"):
                raise BridgeError("unexpected_model_or_incomplete")
            raw = data["message"]["content"]
            if not isinstance(raw, str):
                raise BridgeError("invalid_content")
            return raw, dict(model=data["model"], thinking_present=bool(data["message"].get("thinking")),
                             input_tokens=data.get("prompt_eval_count"),
                             output_tokens=data.get("eval_count"), finish_reason=data.get("done_reason"))
        except (http.client.HTTPException, ValueError, AttributeError, KeyError, TypeError) as exc:
            raise BridgeError("invalid_response") from exc
        finally:
            conn.close()


def parallel_mimo(folder, todo, timeout, workers=2):
    adapter = DirectMiMo()
    config = dict(backend=adapter.name, model=adapter.model, timeout=timeout, think=False,
                  concurrency=workers, runner=digest(inspect.getsource(DirectMiMo)))
    segment = folder/"paced.json"
    if not segment.exists():
        write(segment, dict(config, remaining=[k for k,_ in todo]))
    saved = json.loads(segment.read_text())
    remaining = saved.pop("remaining")
    if saved != config or not {k for k,_ in todo} <= set(remaining):
        raise ValueError("parallel MiMo segment changed")

    def send(key, prompt, path):
        start = time.monotonic()
        try:
            raw, usage = adapter.generate(prompt, timeout=timeout)
            record = dict(raw=raw, usage=usage)
        except RateLimited as exc:
            record = dict(error=str(exc), retry_after_s=max(0,exc.delay))
        except (BridgeError, OSError) as exc:
            record = dict(error=str(exc) if isinstance(exc, BridgeError) else type(exc).__name__)
        write(path, dict(record, task_id=key, backend=adapter.name, timeout_s=timeout,
                         think=False, concurrency=workers, generation_s=time.monotonic()-start))
        return record.get("error"), record.get("retry_after_s",0)

    pending = set()
    queue = iter(todo)
    failures = 0
    cooldown = 0
    limits = 0
    with ThreadPoolExecutor(workers) as pool:
        while True:
            if not pending and cooldown > time.monotonic():
                time.sleep(cooldown-time.monotonic())
            while len(pending) < workers and time.monotonic() >= cooldown:
                item = next(queue, None)
                if item is None:
                    break
                key, prompt = item
                path = folder/(key+".json")
                try:
                    path.touch(exist_ok=False)
                except FileExistsError:
                    continue
                pending.add(pool.submit(send, key, prompt, path))
            if not pending:
                print(adapter.model, "segment complete")
                return
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                error, delay = future.result()
                if error == "http=429":
                    limits += 1
                    if limits >= 4 or delay > 3600:
                        print(adapter.model, "paused", error, "retry after", delay)
                        return
                    cooldown = max(cooldown,time.monotonic()+max(delay,120*2**(limits-1)))
                    print(adapter.model, "rate limited; waiting before new tasks")
                    continue
                failures = failures+1 if error else 0
                if failures >= 3 or re.search(r"\b(401|403)\b",error or ""):
                    print(adapter.model, "paused", error)
                    return


def cloud(model):
    folder, todo = prepare(model,jobs())
    timeout = CLOUD_TIMEOUT
    adapter = OpenCodeAdapter(model)
    if model == "ollama-cloud/mimo-v2.6-flash" and todo:
        segment = folder/"extended.json"
        if not segment.exists():
            write(segment, dict(timeout=600, remaining=[k for k,_ in todo]))
        saved = json.loads(segment.read_text())
        if saved["timeout"] != 600 or not {k for k,_ in todo} <= set(saved["remaining"]):
            raise ValueError("MiMo segment changed")
        timeout = saved["timeout"]
        return parallel_mimo(folder, todo, timeout)
    failures = 0
    for key, prompt in todo:
        path = folder/(key+".json")
        path.touch(exist_ok=False)
        start = time.monotonic()
        try:
            raw, usage = adapter.generate(prompt,timeout=timeout)
            record = dict(raw=raw, usage=usage)
            failures = 0
        except (BridgeError, subprocess.TimeoutExpired, OSError) as exc:
            failures += 1
            record = dict(error=str(exc) if isinstance(exc,BridgeError) else type(exc).__name__)
        write(path,dict(record, task_id=key, backend=adapter.name, timeout_s=timeout,
                        generation_s=time.monotonic()-start))
        if failures >= 3 or re.search(r"\b(401|403|429)\b",record.get("error","")):
            print(model, "paused", record["error"])
            return
    print(model, "complete")


def gpu(host,size):
    folder, todo = prepare("qwen3-"+str(size)+"b",jobs())
    if not todo:
        return
    program = inspect.getsource(remote)+f"\nremote({todo!r},{size},True)\n"
    with subprocess.Popen(["ssh","-oBatchMode=yes","-oServerAliveInterval=20",host,
                           "python3 -u -"], stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                          text=True) as proc:
        proc.stdin.write(program)
        proc.stdin.close()
        pending = None
        done = 0
        for line in proc.stdout:
            if line.startswith("START "):
                pending = line.split()[1]
                assert pending == todo[done][0]
                (folder/(pending+".json")).touch(exist_ok=False)
            if not line.startswith(TAG):
                continue
            data = json.loads(line[len(TAG):])
            if "task_id" not in data:
                write(folder/f"device-{time.time_ns()}.json",data)
                print(size, done, "responses, peak MiB",data["peak_card_memory_mib"])
            else:
                assert pending == data["task_id"]
                write(folder/(pending+".json"),data)
                pending = None
                done += 1
        if proc.wait() or done != len(todo):
            raise RuntimeError(f"GPU run {size} interrupted after {done} responses")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("backend",choices=["gpu","cloud"])
    p.add_argument("--small",help="SSH alias with 1.7B")
    p.add_argument("--medium",help="SSH alias with 8B")
    p.add_argument("--large",help="SSH alias with 14B")
    args = p.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/(args.backend+".lock")).open("w") as lock, ThreadPoolExecutor(4) as pool:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        if args.backend=="cloud":
            list(pool.map(cloud,OLLAMA_PANEL))
        else:
            first = [pool.submit(gpu,h,s) for h,s in [(args.small,1.7),(args.medium,8)] if h]
            for f in first:
                f.result()
            if args.large:
                gpu(args.large,14)
