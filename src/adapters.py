import http.client
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
from typing import Protocol

from dataset import encode, public
from sandbox import ROOT, execute, InfrastructureError

PROMPT = (ROOT / "src/prover.txt").read_text()
FINITE_PROMPT = """Solve the given finite counting problem and prove the Lean 4 theorem.
Return only the proof body in the exact format: by exact ⟨N, by intros; omega⟩
Replace N with your nonnegative integer answer for k (at most six decimal digits).
No other commands, explanation, tools or external sources. One submission per request,
at most 512 output tokens. Verification: 200000 heartbeats, 5 CPU seconds, 10 seconds wall time."""
WORKER = (ROOT / "src/worker.py").read_text()


def initial(task):
    return [{"role": "system", "content": FINITE_PROMPT if "problem" in task else PROMPT},
            {"role": "user", "content": encode(public(task))}]


class ProverAdapter(Protocol):
    def generate(self, messages): ...


class MockProver:
    name = "mock"

    def package(self, messages):
        code, out = execute(encode(dict(adapter=self.name, messages=messages)), worker=WORKER)
        if code:
            raise InfrastructureError("worker failed")
        return json.loads(out)

    def generate(self, messages):
        return self.package(messages)["candidate"], {}


class LeanBaselineAdapter(MockProver):
    name = "baseline"


OPENCODE_CLI = shutil.which("opencode") or "/Applications/OpenCode.app/Contents/Resources/opencode-cli"
PANEL = ("openai/gpt-6.3-astra", "openai/gpt-6.2-sol",
         "opencode/deepseek-v4.1-flash-free", "opencode/nemotron-3.5-lightning-free")
OLLAMA_PANEL = ("ollama-cloud/gemma4:31b", "ollama-cloud/gpt-oss:120b",
                "ollama-cloud/mimo-v2.6-flash", "ollama-cloud/ergo")


class BridgeError(InfrastructureError):
    """Only bounded codes, never provider messages or credentials."""


class OpenCodeAdapter(MockProver):
    """Trusted bridge to OpenCode's stateless generation endpoint, no agent session."""
    name = "opencode"

    def __init__(self, model):
        provider, sep, mid = model.partition("/")
        if not sep or not provider or not mid or "/" in mid:
            raise ValueError("expected provider/model")
        self.ref = {"providerID": provider, "id": mid}

    def generate(self, messages, *, timeout=40):
        if len(messages) != 2 or self.package(messages) != {"messages": messages}:
            raise InfrastructureError("expected one fresh request")
        request = {"model": self.ref, "prompt": "\n\n".join(m["content"] for m in messages)}
        payload = encode(request)
        if len(payload.encode()) > 32768:
            raise InfrastructureError("request too large")
        # Only public task data goes to the CLI. No session, cwd attachment or shell.
        proc = subprocess.run([OPENCODE_CLI, "api", "post", "/api/experimental/generate/text",
                               "--data", payload], cwd=Path.home(), stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        if len(proc.stdout) > 131072:
            raise BridgeError("response_too_large")
        try:
            data = json.loads(proc.stdout)
        except ValueError:
            data = {}
        if proc.returncode or "data" not in data:
            status = re.search(rb"HTTP (\d{3})", getattr(proc, "stderr", b""))
            tag = data.get("_tag","") if isinstance(data,dict) else ""
            kind = tag if isinstance(tag,str) and re.fullmatch("[A-Za-z]{2,50}Error",tag) else "unknown"
            codes = re.findall(rb"\b(?:400|401|403|404|422|429|500|502|503|504)\b",proc.stdout)
            raise BridgeError(f"exit={proc.returncode} http={int(status[1]) if status else None} "
                              f"tag={kind} upstream_codes={[int(x) for x in codes[:3]]}")
        text = data["data"]["text"]
        return text, dict(model=None, input_tokens=None, output_tokens=None)


class OpenAIAdapter(MockProver):
    name = "api"

    def __init__(self, model):
        self.model = model

    def generate(self, messages):
        if self.package(messages) != {"messages": messages}:
            raise InfrastructureError("worker changed request")
        body = encode(dict(model=self.model, messages=messages, max_completion_tokens=512,
                           store=False)).encode()
        if len(body) > 32768:
            raise InfrastructureError("request too large")
        connection = http.client.HTTPSConnection("api.openai.com", timeout=30)
        try:
            connection.request("POST", "/v1/chat/completions", body,
                               {"Content-Type": "application/json",
                                "Authorization": "Bearer "+os.environ["OPENAI_API_KEY"]})
            response = connection.getresponse()
            if response.status != 200:
                raise InfrastructureError("provider HTTP error")
            data = json.loads(response.read(131072))
            usage = data.get("usage") or {}
            return data["choices"][0]["message"].get("content"), dict(
                model=data.get("model"), input_tokens=usage.get("prompt_tokens"),
                output_tokens=usage.get("completion_tokens"))
        finally:
            connection.close()
