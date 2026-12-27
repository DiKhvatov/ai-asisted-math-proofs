import itertools
import unittest
from collections import Counter

from adapters import initial
from dataset import public
from finite import VARIANTS, coefficients, solve, tasks
from sandbox import LEAN
from verifier import check


def shape(task):
    """Ignore variable names, equation order and additive constants."""
    letters = "abcdef"[:task["level"]+1]
    equations = task["statement"].split(" : Nat, ")[-1].split(" → ")
    rows = []
    for equation in equations[:-1]:
        a,b = [coefficients(s,letters) for s in equation.split("=")]
        rows.append([x-y for x,y in zip(a,b)][:-1])
    target = coefficients(equations[-1].split("=")[0],letters)

    def key(order):
        def vec(row):
            return tuple(row[i] for i in order)
        return vec(target),tuple(sorted(min(vec(r),vec([-x for x in r])) for r in rows))
    return min(map(key,itertools.permutations(range(len(letters)))))


class FiniteTests(unittest.TestCase):
    def test_balance_and_separation(self):
        rows = tasks()
        self.assertEqual(rows, tasks())
        self.assertEqual(len(rows), 250)
        self.assertEqual(len({t["problem_hash"] for t in rows}), 250)
        base = rows[::5]
        self.assertEqual(len({shape(t) for t in base}), 50)
        self.assertEqual(Counter((t["level"], t["family"], t["split"]) for t in base),
                         {(l,f,s):n for l in range(1,6) for f in "PD"
                          for s,n in [("pilot",1),("holdout",4)]})

    def test_variants(self):
        rows = tasks()
        for i in range(0,len(rows),5):
            group = rows[i:i+5]
            base, para, shuffled, renamed, extra = group
            self.assertEqual(tuple(t["variant"] for t in group), VARIANTS)
            for key in ("answer","split","base_task_id","reference_hash"):
                self.assertEqual(len({t[key] for t in group}), 1)
            self.assertEqual(base["statement"], para["statement"])
            self.assertNotEqual(base["statement"], shuffled["statement"])
            def parts(t):
                return t["statement"].split(" : Nat, ")[-1].split(" → ")
            self.assertCountEqual(parts(base)[:-1], parts(shuffled)[:-1])
            self.assertEqual(parts(base)[-1], parts(shuffled)[-1])
            self.assertEqual(parts(base), [x for x in parts(extra) if x != "r=48"])
            table = str.maketrans(renamed["mapping"])
            self.assertEqual([x.translate(table) for x in parts(base)], parts(renamed))
            for t in group:
                self.assertEqual(set(public(t)), {"statement","problem","toolchain","imports"})
                self.assertIn(t["problem"],initial(t)[1]["content"])

    def test_bad_models(self):
        for conditions in [["a+b=5","a+b=4"],["a=1","2*b=5"],["a=2","b=3"]]:
            with self.assertRaises(ValueError):
                solve("ab",conditions,"b")

    @unittest.skipUnless(LEAN.exists(), "make setup required")
    def test_witness(self):
        t = next(t for t in tasks() if t["conditional"])
        self.assertEqual(check(t,t["reference"])["status"],"accepted")
        wrong = check(t,"by exact ⟨0, by intros; omega⟩")
        self.assertEqual(wrong["status"], "type_error")
        self.assertEqual(check(t,t["reference"]+"\n#eval 1")["status"],"disallowed_proof")
