"""Restricted proof language: applications of local hypotheses or fixed tactics."""
import re
import time

from dataset import digest
from sandbox import execute, InfrastructureError, LIMITS

TACTICS = ("by assumption", "by solve_by_elim")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def parse(text, names, finite=False):
    if not isinstance(text, str) or not text or len(text) > 4096:
        raise ValueError("model_output_invalid")
    text = text.strip()
    if finite:
        match = re.fullmatch(r"by\s+exact\s+⟨\s*([0-9]{1,6})\s*,\s*by\s+intros\s*;\s*omega\s*⟩", text)
        if match:
            return f"by exact ⟨{int(match[1])}, by intros; omega⟩"
    if text in TACTICS:
        return text
    if text.startswith("by"):
        match = re.match(r"by\s+exact\s+", text)
        if not match:
            raise ValueError("disallowed_proof")
        text = text[match.end():]
    # Full recursive descent via an explicit stack; emit only trusted names
    # and newly constructed application syntax. Never splice raw model text.
    stack = [[]]
    pos = 0
    for token in re.finditer(r"\s+|[A-Za-z0-9_]+|[()]|.", text):
        pos = token.end()
        word = token.group()
        if word.isspace():
            continue
        if word == "(":
            stack.append([])
        elif word == ")":
            if len(stack) == 1 or not stack[-1]:
                raise ValueError("parse_error")
            term = " ".join(stack.pop())
            stack[-1].append(f"({term})")
        elif word in names and re.fullmatch("[hg][0-9]+", word):
            stack[-1].append(names[names.index(word)])
        else:
            raise ValueError("disallowed_proof")
    if len(stack) != 1 or not stack[0] or pos != len(text):
        raise ValueError("parse_error")
    return "by exact " + " ".join(stack[0])


def audit(output):
    if output.strip() == "'goal' does not depend on any axioms":
        return []
    m = re.fullmatch(r"'goal' depends on axioms: \[([\w.,\s]+)\]", output.strip())
    if not m:
        raise InfrastructureError("missing or ambiguous axiom audit")
    return [x.strip() for x in m[1].split(",")]


def check(task, candidate):
    start = time.monotonic()
    result = dict(integrity=digest(task["statement"]) == task["statement_hash"],
                  axioms=None, diagnostic="", body=None)
    try:
        if not result["integrity"]:
            raise InfrastructureError("statement mismatch")
        body = parse(candidate, task["names"], task["dataset_version"] == "finite1")
        result["body"] = body
        source = (f'import Init\nset_option maxHeartbeats {LIMITS["heartbeats"]}\n'
                  'set_option autoImplicit false\nset_option linter.unusedVariables false\n'
                  f'{task["statement"]} := {body}\n#print axioms goal\n')
        code, out = execute(source)
        if code == 1 and re.search(r":5:\d+: error:", out) and not re.search(r":[1234]:\d+: error:", out):
            result["diagnostic"] = out.split("'goal' depends")[0].strip()[:1024]
            result["status"] = ("resource_timeout" if "heartbeat" in out.lower() else
                                "unsolved_goals" if "unsolved goals" in out else "type_error")
        elif code:
            raise InfrastructureError(f"Lean exit {code}: {out[:300]}")
        else:
            result["axioms"] = audit(out)
            result["status"] = "accepted" if set(result["axioms"]) <= ALLOWED else "disallowed_proof"
    except ValueError as exc:
        result.update(status=str(exc), diagnostic=str(exc))
    except (OSError, InfrastructureError) as exc:
        result.update(status="verifier_infra_error", diagnostic=str(exc)[:512])
    result["verify_s"] = time.monotonic()-start
    return result
