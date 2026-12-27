"""One local inference against D13, then the existing sandboxed Lean check."""
import hashlib
import http.client
import json
from contextlib import contextmanager
from pathlib import Path
import subprocess
import tempfile
import time

from adapters import initial
from finite import tasks
from sandbox import ROOT
from verifier import check

VERSION = "0.40.25"
MODEL = "qwen3:1.7b"
INSTALL = ROOT / ".tools" / f"ollama-{VERSION}"
MODELS = ROOT / ".tools" / "ollama-models"
PORT = 11435


def request(path, payload=None, timeout=3):
    connection = http.client.HTTPConnection("127.0.0.1", PORT, timeout=timeout)
    try:
        connection.request("GET" if payload is None else "POST", path,
                           None if payload is None else json.dumps(payload),
                           {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise RuntimeError(f"Ollama {path}: HTTP {response.status}")
        return json.loads(response.read(131072))
    finally:
        connection.close()


@contextmanager
def server_running():
    try:
        request("/api/version")
    except ConnectionRefusedError:
        pass
    else:
        raise SystemExit(f"port {PORT} already serves Ollama")
    env = {"HOME": str(Path.home()), "PATH": "/usr/bin:/bin",
           "OLLAMA_HOST": f"127.0.0.1:{PORT}", "OLLAMA_NO_CLOUD": "1",
           "OLLAMA_MODELS": str(MODELS), "OLLAMA_MAX_LOADED_MODELS": "1",
           "OLLAMA_NUM_PARALLEL": "1"}
    binary = INSTALL / "ollama"
    with tempfile.TemporaryDirectory() as tmp, (Path(tmp) / "ollama.log").open("w+") as log:
        server = subprocess.Popen([binary, "serve"], env=env, stdout=log, stderr=log)
        try:
            deadline = time.monotonic()+15
            while True:
                if server.poll() is not None or time.monotonic() >= deadline:
                    log.seek(0)
                    raise SystemExit(log.read()[-2000:])
                try:
                    version = request("/api/version")["version"]
                except OSError:
                    time.sleep(.2)
                else:
                    if version != VERSION or server.poll() is not None:
                        raise SystemExit("unexpected Ollama server")
                    break
            yield binary, env
        finally:
            if server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()


def model_digest():
    manifest = MODELS/"manifests/registry.ollama.ai/library/qwen3/1.7b"
    return hashlib.sha256(manifest.read_bytes()).hexdigest()


def main():
    with server_running() as (binary, env):
        subprocess.run([binary, "pull", MODEL], env=env, check=True, timeout=600)
        task = next(t for t in tasks() if t["task_id"]=="D13-canonical")
        start = time.monotonic()
        data = request("/api/chat", dict(model=MODEL, messages=initial(task), stream=False,
                                        think=False, keep_alive=0,
                                        options=dict(temperature=0, num_ctx=2048, num_predict=128)),
                       timeout=120)
        wall = time.monotonic()-start
        raw = data["message"]["content"]
        result = dict(model=MODEL, manifest_sha256=model_digest(), version=VERSION, task=task["task_id"],
                      generation_s=wall, raw=raw, output_tokens=data.get("eval_count"),
                      verdict=check(task, raw))
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
