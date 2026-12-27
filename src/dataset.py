import hashlib
import json
import random
from collections import deque

from sandbox import ROOT

VERSION = "dev1"
SEED = 1729
DATA = ROOT / "data" / VERSION
TOOLCHAIN = (ROOT / "lean-toolchain").read_text().strip()
STIMULI = json.loads((ROOT/"data/fixtures/stimuli.json").read_text(encoding="utf-8"))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def graph(family, depth, rng):
    # Topologically ordered (premises, conclusion) rules, including facts.
    if family == "F3":
        level = list(range(2**depth))
        rules = [([], i) for i in level]
        while len(level) > 1:
            new = []
            for i in range(0, len(level), 2):
                new.append(len(rules))
                rules.append((level[i:i+2], len(rules)))
            level = new
        return rules, level[0]
    rules = [([], 0)]
    level = [0]
    count = 1
    for d in range(1, depth+1):
        width = 1 if family == "F1" or d == depth else rng.randint(2, 3)
        new = list(range(count, count+width))
        count += width
        for v in new:
            for u in level if width == 1 else rng.sample(level, rng.randint(1, len(level))):
                rules.append(([u], v))
        level = new
    return rules, level[0]


def render(family, depth, variant, seed):
    rules, target = graph(family, depth, random.Random(seed))
    n = target + 1
    if variant == "distractors":
        rules += [([], n), ([n], n+1)]
        n += 2
    rng = random.Random(seed + 1)
    atoms = [f"P{i}" for i in range(n)]
    names = [f"h{i}" for i in range(len(rules))]
    if variant == "renamed":
        atoms = [f"X{i}" for i in rng.sample(range(n), n)]
        names = [f"g{i}" for i in rng.sample(range(len(names)), len(names))]
    binders, proof, height, paths, sizes = [], {}, {}, {}, {}
    edges = [[] for _ in atoms]
    for name, (args, v) in zip(names, rules):
        typ = " → ".join(atoms[i] for i in [*args, v])
        binders.append(f"({name} : {typ})")
        if not all(i < v and i in proof for i in args):
            raise ValueError("non-topological or unreachable")
        if len(args) == 1:
            edges[args[0]].append(v)
        paths[v] = paths.get(v, 0) + (paths[args[0]] if len(args) == 1 else 1)
        h = 1 + max((height[i] for i in args), default=-1)
        if v not in height or h < height[v]:
            height[v] = h
            sizes[v] = int(bool(args)) + sum(sizes[i] for i in args)
            proof[v] = name + "".join(f" ({proof[i]})" for i in args)
    if height[target] != depth:
        raise ValueError("depth drift")
    if family != "F3":
        dist = {v: 0 for args, v in rules if not args}
        queue = deque(dist)
        while queue:
            u = queue.popleft()
            for v in edges[u]:
                if v not in dist:
                    dist[v] = dist[u]+1
                    queue.append(v)
        if dist[target] != depth:
            raise ValueError("shortcut")
    relevant = {target}
    for args, v in reversed(rules):
        if v in relevant:
            relevant.update(args)
    if variant == "shuffled":
        original = binders.copy()
        while binders == original:
            rng.shuffle(binders)
    statement = f"theorem goal ({' '.join(atoms)} : Prop) " + " ".join(binders) + f" : {atoms[target]}"
    base = f"{family}-{depth}"
    ref = "by exact " + proof[target]
    return dict(dataset_version=VERSION, split="dev", family=family, seed=seed,
                task_id=f"{base}-{variant}", base_task_id=base, variant=variant,
                depth=depth, vertex_count=n, rule_count=sum(bool(a) for a, _ in rules),
                reference_rule_count=sizes[target], width=max(list(height.values()).count(d)
                    for d in set(height.values())), distractor_count=sum(v not in relevant for _, v in rules),
                path_count=paths[target] if family != "F3" else None,
                statement=statement, statement_hash=digest(statement), statement_length=len(statement),
                imports=["Init"], toolchain=TOOLCHAIN, rules=rules, names=names,
                reference=ref, reference_hash=digest(ref))


def tasks():
    return [render(f, d, v, SEED+i)
            for i, (f, d) in enumerate([("F1", 1), ("F2", 3), ("F3", 2)])
            for v in ("canonical", "shuffled", "renamed", "distractors")]


def public(t):
    return {k: t[k] for k in ("statement", "imports", "toolchain", "problem") if k in t}


def materialize(create=False):
    rows = tasks()
    return store(DATA, rows, create)


def store(directory, rows, create, extra=None):
    files = {directory/"private/manifest.jsonl": "".join(encode(t)+"\n" for t in rows)}
    files.update(extra or {})
    for t in rows:
        files[directory/"public"/(t["task_id"]+".json")] = encode(public(t))+"\n"
    for path, content in files.items():
        if create and not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x") as out:
                out.write(content)
            path.chmod(0o400)
        if path.read_bytes() != content.encode():
            raise ValueError(f"immutable dataset mismatch: {path.name}")
    return rows
