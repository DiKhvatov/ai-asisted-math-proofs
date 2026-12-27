"""Finite uniform probability and discrete counting benchmark."""
from fractions import Fraction
import json
import random
import re

from catalog import english_catalog
from dataset import SEED, STIMULI, TOOLCHAIN, ROOT, digest, encode, store

# Preserve the exact model-facing wording and symbol order of the original study.
BANK = json.loads((ROOT/"data/fixtures/finite-bank.json").read_text(encoding="utf-8"))
PROBABILITY, DISCRETE, CONDITIONAL = (BANK[k] for k in ("probability", "discrete", "conditional"))

VERSION = "finite1"
DATA = ROOT/"data"/VERSION
VARIANTS = ("canonical", "paraphrased", "shuffled", "renamed", "distractors")


def coefficients(expr, letters):
    """Linear expression in nonnegative integers, constant in final column."""
    row = [0]*(len(letters)+1)
    for term in expr.split("+"):
        if term.isdigit():
            row[-1] += int(term)
        else:
            match = re.fullmatch(r"(?:(\d+)\*)?([a-f])", term)
            if not match:
                raise ValueError(term)
            row[letters.index(match[2])] += int(match[1] or 1)
    return row


def solve(letters, equations, target, conditional=None):
    """Gauss-Jordan over Q. Also retain the inverse to audit target sensitivity."""
    n = len(letters)
    matrix = []
    for i, eq in enumerate(equations):
        left, right = (coefficients(x, letters) for x in eq.split("="))
        row = [Fraction(a-b) for a,b in zip(left, right)]
        row[-1] *= -1
        matrix.append(row+[Fraction(i == j) for j in range(n)])
    for i in range(n):
        pivot = next((j for j in range(i,n) if matrix[j][i]), None)
        if pivot is None:
            raise ValueError(f"singular: {equations}")
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        matrix[i] = [x/matrix[i][i] for x in matrix[i]]
        for j in range(n):
            if j != i:
                matrix[j] = [a-matrix[j][i]*b for a,b in zip(matrix[j], matrix[i])]
    values = [r[n] for r in matrix]
    if any(x < 0 or x.denominator != 1 for x in values):
        raise ValueError(f"no natural solution: {equations}: {values}")
    weights = coefficients(target, letters)
    answer = sum(w*x for w,x in zip(weights, values))+weights[-1]
    if conditional:
        group, scale = conditional
        j = letters.index(group)
        if not 0 < answer < values[j]:
            raise ValueError("invalid conditioning group")
        answer = scale*answer/values[j]
        if answer.denominator != 1:
            raise ValueError("nonintegral scaled probability")
        weights = [scale*w for w in weights]
        weights[j] -= answer
    for j in range(n):
        if not sum(w*r[n+1+j] for w,r in zip(weights, matrix)):
            raise ValueError(f"irrelevant equation {j}: {equations}")
    return dict(zip(letters, map(int, values))), int(answer)


def verbal(eq):
    def side(expr):
        terms = [term.replace("*", STIMULI["times"]) for term in expr.split("+")]
        return STIMULI["plus"].join(terms)
    lhs, rhs = eq.split("=")
    return STIMULI["equals"].join((side(lhs), side(rhs)))


def render(family, index, item):
    probability = family == "P"
    title, story, *den, definitions, facts, target = item
    level = index//5+1
    base = f"{family}{index+1:02}"
    seed = SEED + index + 100*probability
    labels = definitions.split(";")
    letters = "abcdef"[:level+1]
    equations = facts.split(";")
    if len(labels) != len(letters) or len(equations) != len(letters):
        raise ValueError(base)
    conditional = CONDITIONAL.get(base)
    solution, answer = solve(letters, equations, target, conditional)
    if probability and not 0 < answer < den[0]:
        raise ValueError(base)
    for variant in VARIANTS:
        rng = random.Random(seed)
        symbols = letters
        names = labels.copy()
        conditions = equations.copy()
        if variant == "renamed":
            symbols = "".join(rng.sample("uvwxyz", len(letters)))
        if variant == "shuffled":
            while conditions == equations:
                rng.shuffle(conditions)
        table = str.maketrans(letters, symbols)
        conditions = [e.translate(table) for e in conditions]
        goal = target.translate(table)
        if variant == "distractors":
            symbols += "r"
            names.append(STIMULI["distractor"])
            conditions.append("r=48")
        variables = "; ".join(f"{s} — {label}" for s,label in zip(symbols,names))
        context = (STIMULI["context"].format(story=story, total=den[0])
                   if probability else story)
        conclusion = f"{goal}=k"
        if conditional:
            group, scale = conditional
            group = group.translate(table)
            kind, params = "conditional", dict(group=group, goal=goal, scale=scale)
            conclusion = f"{scale}*{goal}=k*{group}"
        elif probability:
            kind, params = "probability", dict(goal=goal, total=den[0])
        else:
            kind, params = "count", dict(goal=goal)
        suffix = "_alt" if variant == "paraphrased" else ""
        problem = STIMULI["problem"+suffix].format(
            context=context, variables=variables, question=STIMULI[kind+suffix].format(**params),
            facts="; ".join(map(verbal, conditions)) if suffix else ", ".join(conditions))
        statement = (f"theorem goal : ∃ k : Nat, ∀ {' '.join(symbols)} : Nat, "
                     + " → ".join(conditions+[conclusion]))
        reference = f"by exact ⟨{answer}, by intros; omega⟩"
        yield dict(dataset_version=VERSION, task_id=f"{base}-{variant}", base_task_id=base,
                   family=family, title=title, level=level, variant=variant, seed=seed,
                   split="pilot" if index%5 == level-1 else "holdout",
                   equation_count=len(conditions), core_equations=len(equations),
                   denominator=conditional[1] if conditional else (den[0] if den else None),
                   conditional=bool(conditional), solution=solution, answer=answer,
                   mapping=dict(zip(letters,symbols)), problem=problem, problem_hash=digest(problem),
                   statement=statement, statement_hash=digest(statement), statement_length=len(statement),
                   toolchain=TOOLCHAIN, imports=["Init"], names=[],
                   reference=reference, reference_hash=digest(reference))


def tasks():
    return [row for level in range(5) for family, bank in [("P",PROBABILITY),("D",DISCRETE)]
            for index in range(5*level,5*level+5) for row in render(family,index,bank[index])]


def materialize(create=False):
    rows = tasks()
    return store(DATA, rows, create, {
        DATA/"catalog.md": english_catalog(VERSION, rows),
        DATA/"base.md": english_catalog(VERSION, rows, canonical=True),
        DATA/"index.jsonl": "".join(encode({k:t[k] for k in (
            "task_id","base_task_id","family","title","level","variant","split","problem",
            "statement","problem_hash","statement_hash")})+"\n" for t in rows)})
