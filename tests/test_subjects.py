import unittest

from sandbox import ROOT
from score import batch, extract
from subjects import load, SETS, messages, encode, digest


class SubjectTests(unittest.TestCase):
    def test_public_panel(self):
        for name, count in zip(SETS, (50, 40)):
            rows = load(name)
            groups = {}
            for t in rows:
                groups.setdefault(t["base_task_id"], []).append(t)
                self.assertEqual(digest(t["statement"]), t["statement_hash"])
                self.assertEqual(digest(t["problem"]), t["problem_hash"])
                self.assertFalse({"answer", "reference", "solution", "raw"} & t.keys())
            self.assertEqual(len(groups), count)
            for group in groups.values():
                self.assertEqual(len({r["split"] for r in group}), 1)
                self.assertEqual(len({encode(messages(r)) for r in group}), 5)
                self.assertEqual(len(group), 5)

    def test_response_boundary(self):
        self.assertEqual(extract("```lean\nby rfl\n```"), "by rfl")
        for text in ("by sorry", "by admit", "by native_decide", "by run_tac x",
                     "by trivial\n#eval foo", "by trivial\naxiom newFact : False"):
            self.assertIsNone(extract(text))

    @unittest.skipUnless((ROOT/".tools/mathlib/.lake/build/lib/lean/Mathlib.olean").exists(),
                         "requires Mathlib v4.19.0")
    def test_independence_and_axiom_policy(self):
        for family in "Gt":
            statuses = batch(family, [
                ("theorem freshTest : True", "by trivial"),
                ("theorem secondTest : True", "by exact freshTest"),
                ("theorem freshTest : False", "by sorry"),
                ("theorem freshTest : False", "by trivial")])
            self.assertEqual(statuses, ["accepted", "type_error", "disallowed_proof", "type_error"])
