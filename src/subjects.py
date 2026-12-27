"""Import public exercise fields only; rebuild variants from canonical rows."""
import json
import re
import sys
from analysis_bank import GOALS
from catalog import english_catalog
from dataset import ROOT, SEED, STIMULI, TOOLCHAIN, digest, encode, store

HEADERS = {"G": """import Mathlib.GroupTheory.SpecificGroups.Alternating
import Mathlib.GroupTheory.SpecificGroups.Dihedral
import Mathlib.GroupTheory.Abelianization
import Mathlib.GroupTheory.PGroup
import Mathlib.Tactic.Group
""", "t": """import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Convex.Function
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
open Filter Set MeasureTheory
open scoped Topology NNReal InnerProductSpace
"""}
SETS = ("algebra1", "analysis1")
VARIANTS = ("canonical", "paraphrased", "shuffled", "renamed", "distractors")


def sources(md, book):
    import openpyxl
    sheet = openpyxl.load_workbook(book, read_only=True)[STIMULI["sheet"]]
    for i, row in enumerate(sheet.iter_rows(min_row=7, max_row=56, max_col=10,
                                            values_only=True)):
        _, key, title, statement, section, *_, level = row
        assert key == f"{1+i//10}_{1+i%10:02}" and statement.endswith(" := by")
        yield "G"+key, title, section, level, STIMULI["algebra"].format(title=title), statement[:-6]
    from pathlib import Path
    chunks = re.split(r"^### t(\d+)\. (.+)$", Path(md).read_text(), flags=re.M)
    assert len(chunks) == 121 and len(GOALS) == 40
    for i, goal in enumerate(GOALS):
        num, title, text = chunks[3*i+1:3*i+4]
        assert int(num) == i+11
        yield "t"+num, title, ("Real" if i < 20 else "Functional")+" Analysis", None, \
            text.split("\n## ")[0].strip(), "theorem goal "+goal


def variants(key, title, section, level, text, statement):
    algebra = key.startswith("G")
    split = "pilot" if int(key[-2:]) % 5 == 1 else "holdout"
    para = (STIMULI["algebra_alt"].format(title=title)
            if algebra else text.replace("Let ", "Consider ", 1).replace(
                "Suppose that", "Assume that").replace("Prove that", "Show that"))
    extra = STIMULI["algebra_extra"] if algebra else "\nThe integer 17 is prime."
    renamed = re.sub(r"^theorem \S+", "theorem claimAlt", statement)
    # Match projections too; avoid modifying names inside longer identifiers.
    renamed = re.sub(r"\b(G|H|E|X|a|f|n|x|h|T|I|u|φ)\b", r"\1₀", renamed)
    for v in VARIANTS:
        p = {"paraphrased": para, "distractors": text+extra}.get(v, text)
        s = renamed if v == "renamed" else statement
        yield dict(task_id=key+"-"+v, base_task_id=key, family=key[0], title=title,
                   section=section, level=level, split=split, variant=v, problem=p,
                   statement=s, statement_hash=digest(s), problem_hash=digest(p))


def messages(t):
    blocks = [t["problem"], HEADERS[t["family"]]+t["statement"]+" :="]
    if t["variant"] == "shuffled":
        blocks.reverse()
    return [dict(role="system", content="Lean 4.19.0 with Mathlib. Prove the exact formal theorem. "
                 "Output only its proof starting with by, without Markdown, comments, declarations, "
                 "sorry, admit, native_decide or metaprogramming. No explanation."),
            dict(role="user", content="\n\n".join(blocks))]


def load(name):
    return [json.loads(x) for x in (ROOT/"data"/name/"index.jsonl").read_text().splitlines()]


def preflight(rows):
    from sandbox import execute
    header = HEADERS[rows[0]["family"]]
    lines = [header, "set_option autoImplicit false"]
    for t in rows:
        if t["variant"] in ("canonical","renamed"):
            statement = " ".join(t["statement"].split())
            lines.append(statement.replace("theorem ", "theorem "+t["base_task_id"]+"_")+" := by sorry")
    code, output = execute("\n".join(lines)+"\n",mathlib=True,wall=180,rss_mb=4500)
    if code or output.count("uses 'sorry'") != len(lines)-2:
        print("\n".join(x for x in output.splitlines() if "warning:" not in x)[:1800])
        raise ValueError(f"declaration check failed: {code}")


def build(inputs):
    for name, prefix, count in zip(SETS, "Gt", (50, 40)):
        folder = ROOT/"data"/name
        rows = [t for r in inputs if r[0].startswith(prefix) for t in variants(*r)]
        assert len(rows) == len({t["task_id"] for t in rows}) == count*5
        assert len({encode(messages(t)) for t in rows}) == count*5
        preflight(rows)
        base = [t for t in rows if t["variant"] == "canonical"]
        def render(items):
            if prefix == "G":
                return english_catalog(name, items, canonical=items is base)
            return f"# {name} · {len(items)}\n\n"+"".join(
                f"## {t['task_id'] if items is rows else t['base_task_id']}. {t['title']} · "
                f"{t['section']} · {t['level'] or '—'} · {t['split']}\n\n{formatted(t)}\n\n"
                for t in items)
        def formatted(t):
            blocks = [t["problem"], "```lean\n"+t["statement"]+"\n```"]
            return "\n\n".join(blocks[::-1] if t["variant"]=="shuffled" else blocks)
        files = {folder/"base.md":render(base), folder/"catalog.md":render(rows),
                 folder/"index.jsonl":"".join(encode(t)+"\n" for t in rows)}
        store(folder, [dict(t, seed=SEED, toolchain=TOOLCHAIN, imports=[
                            l.split()[1] for l in HEADERS[prefix].splitlines() if l.startswith("import ")],
                            prompt_hash=digest(encode(messages(t)))) for t in rows], True, files)
        print(name, len(rows), digest(files[folder/"index.jsonl"]))


if __name__ == "__main__":
    fields = ("base_task_id", "title", "section", "level", "problem", "statement")
    build(list(sources(*sys.argv[1:])) if len(sys.argv)>1 else
          [tuple(t[k] for k in fields) for name in SETS for t in load(name)
           if t["variant"] == "canonical"])
