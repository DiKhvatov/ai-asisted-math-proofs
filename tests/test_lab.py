import errno
import json
import os
from pathlib import Path
import signal
import tempfile
import unittest
from unittest.mock import patch

from adapters import initial, MockProver, OpenAIAdapter, OpenCodeAdapter, PANEL
from dataset import tasks, public, encode
from lab import database, register, run
from sandbox import execute, InfrastructureError, ROOT, LEAN, LIMITS
from verifier import audit, check, parse


class SandboxTests(unittest.TestCase):
    def test_isolation(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            paths = [str(Path(tmp)/name) for name in ("reference","other-run","secret")]
            for p in paths:
                Path(p).write_text("canary")
            with patch.dict(os.environ, {"OPENAI_API_KEY": "canary"}):
                code, out = execute(json.dumps(paths), worker="""
import json, os, socket, sys
assert "OPENAI_API_KEY" not in os.environ
for p in json.load(sys.stdin):
    try: open(p).read()
    except PermissionError: pass
    else: raise AssertionError("read")
for p in ("test", "/tmp/prover-write-test"):
    try: open(p, "x")
    except PermissionError: pass
    else: raise AssertionError("write")
try: os.fork()
except PermissionError: pass
else: raise AssertionError("fork")
print(socket.socket().connect_ex(("127.0.0.1", 80)))
""")
            self.assertEqual((code,out.strip()), (0,str(errno.EPERM)))

    def test_limits(self):
        for kw, reason in [
            (dict(worker="while True: pass", wall=.15), "wall_timeout"),
            (dict(worker="print('x'*100000)"), "output_limit"),
            (dict(worker="import time;a=bytearray(64000000);time.sleep(1)", rss_mb=32), "rss_limit")]:
            with self.subTest(reason=reason), self.assertRaisesRegex(InfrastructureError, reason):
                execute("", **kw)
        with patch.dict(LIMITS, cpu=1):
            code, _ = execute("", worker="while True: pass")
            self.assertIn(code, [-signal.SIGXCPU, -signal.SIGKILL])


class ContractTests(unittest.TestCase):
    def test_stateless_generation(self):
        from finite import tasks as finite_tasks
        from types import SimpleNamespace
        t = finite_tasks()[0]
        agent = OpenCodeAdapter(PANEL[0])
        # Patch only the host CLI, keeping the real Seatbelt worker.
        with patch("adapters.subprocess.run") as cli:
            cli.return_value = SimpleNamespace(returncode=0, stdout=b'{"data":{"text":"candidate"}}')
            text, usage = agent.generate(initial(t))
            command = cli.call_args.args[0]
            self.assertEqual(command[1:4], ["api","post","/api/experimental/generate/text"])
            body = json.loads(command[-1])
            self.assertEqual(body["model"], {"providerID":"openai","id":"gpt-6.3-astra"})
            self.assertEqual(body["prompt"].split("\n\n")[-1], encode(public(t)))
            self.assertNotIn(t["reference"], body["prompt"])
            self.assertEqual(text,"candidate")
            self.assertIsNone(usage["output_tokens"])
            cli.return_value = SimpleNamespace(returncode=1,stdout=b'')
            with self.assertRaises(InfrastructureError):
                agent.generate(initial(t))

    def test_transport_failure_is_terminal(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = database(Path(tmp))
            adapter = OpenAIAdapter("test")
            with patch.object(adapter, "generate", side_effect=TimeoutError) as call:
                for _ in range(2):
                    run(db, "test", tasks()[0], adapter, "feedback", 5)
                self.assertEqual(call.call_count, 1)
            self.assertEqual(db.execute("SELECT status,success FROM runs").fetchone(),
                             ("provider_error", None))
            db.close()

    def test_generator(self):
        rows = tasks()
        self.assertEqual(rows, tasks())
        self.assertEqual(len({r["statement_hash"] for r in rows}), 12)
        for task in rows:
            self.assertEqual(set(public(task)), {"statement","imports","toolchain"})
            parse(task["reference"], task["names"])
            self.assertNotIn(task["task_id"], encode(initial(task)))
            self.assertEqual(task["reference_rule_count"], 3 if task["family"]=="F3" else task["depth"])

    def test_invalid(self):
        t = tasks()[0]
        for bad in [None, {}, "", "by sorry", "by admit", "by exact sorryAx _ true",
                    "by have x := (by sorry); exact x", "by exact h1 (h0",
                    "by exact h0\naxiom a : False", "theorem goal : True := by trivial",
                    "by exact h1 h0\n#eval 1", "by exact h1 h0\nimport Lean",
                    "by exact h1 h0\nset_option maxHeartbeats 0", "by native_decide",
                    "by exact h1 h0\nexample : True := by trivial", "by exact h1 h0 --"]:
            self.assertIn(check(t,bad)["status"], ["disallowed_proof","parse_error","model_output_invalid"])
        self.assertEqual(check(dict(t, statement="theorem goal : True"),"by assumption")["status"],
                         "verifier_infra_error")
        with patch("sandbox.LEAN", ROOT/"missing-lean"):
            self.assertEqual(check(t,t["reference"])["status"],"verifier_infra_error")
        with self.assertRaises(InfrastructureError):
            audit("")
        with patch("verifier.execute", return_value=(0,"'goal' depends on axioms: [sorryAx]")):
            self.assertEqual(check(t,t["reference"])["status"],"disallowed_proof")

    def test_api_contract_offline(self):
        with patch("adapters.http.client.HTTPSConnection") as conn, patch.dict(
                os.environ, {"OPENAI_API_KEY":"canary"}):
            resp = conn.return_value.getresponse.return_value
            resp.status = 200
            resp.read.return_value = b'{"choices":[{"message":{"content":"by assumption"}}]}'
            messages = initial(tasks()[0])
            self.assertEqual(OpenAIAdapter("test").generate(messages)[0],"by assumption")
            request = json.loads(conn.return_value.request.call_args.args[2])
            self.assertEqual(request["messages"],messages)
            self.assertNotIn("canary",encode(request))


@unittest.skipUnless(LEAN.exists(), "make setup required")
class LeanTests(unittest.TestCase):
    def test_kernel(self):
        t = tasks()[0]
        self.assertEqual(check(t,t["reference"])["status"],"accepted")
        bad = check(t,"by exact h0")
        self.assertEqual(bad["status"],"type_error")
        self.assertTrue(bad["diagnostic"])
        self.assertEqual(check(t,"by assumption")["status"],"type_error")
        self.assertEqual(check(t,"by solve_by_elim")["status"],"accepted")
        with patch.dict(LIMITS, wall=.001):
            self.assertIn("wall_timeout",check(t,t["reference"])["diagnostic"])
        with patch.dict(LIMITS, heartbeats=1):
            self.assertIn("heartbeat",check(t,"by solve_by_elim")["diagnostic"].lower())

    def test_verifier_profile(self):
        code, out = execute('import Init\n#eval IO.FS.readFile '+json.dumps(str(ROOT/"docs/plan.md"),ensure_ascii=False))
        self.assertNotEqual(code,0)
        self.assertRegex(out.lower(),"permission denied|operation not permitted")

    def test_resume_and_history(self):
        t = tasks()[0]
        for mode in ["repeat","feedback"]:
            with tempfile.TemporaryDirectory() as tmp:
                db = database(Path(tmp))
                register(db,"a",{"mode":mode})
                with self.assertRaises(SystemExit):
                    register(db,"a",{})
                sizes = []
                def fake(messages):
                    sizes.append(len(messages))
                    return ("by assumption" if len(sizes)==1 else t["reference"]), {}
                with patch.object(MockProver, "generate", side_effect=fake):
                    for _ in range(2):
                        run(db,"a",t,MockProver(),mode,5)
                self.assertEqual(sizes,[2,4 if mode=="feedback" else 2])
                self.assertEqual(db.execute("SELECT success,first_success_attempt FROM runs").fetchall(),[(1,2)])
                db.close()
