"""Score saved responses offline, with a fresh Lean environment per proof."""
import collections
import fcntl
import json
import re
from catalog import topic
from sandbox import execute, InfrastructureError
from subjects import HEADERS, ROOT, SETS, VARIANTS, digest, encode, load, messages
from study import OUT, write

DRIVER = (ROOT/"src/check_batch.lean").read_text()
BLOCK = re.compile(r'["`#«»\\]|/-|-/|--|\b(sorry\w*|admit|native_decide|unsafe|'
                   r'axiom|macro|elab|syntax|run_\w+|eval\w*|IO|Lean|implemented_by|'
                   r'extern|opaque|partial|command|initialize|set_option|theorem|lemma|'
                   r'example|namespace|end|def|import|attribute|deriving)\b')


def extract(raw):
    if not isinstance(raw,str) or len(raw)>16000:
        return None
    body = raw.strip()
    fence = re.fullmatch(r"```(?:lean4?)?\s*\n(.*?)\n```",body,re.S|re.I)
    if fence:
        body = fence[1].strip()
    if not re.match(r"by\s+\S",body) or BLOCK.search(body) or any(
            ord(c)<32 and c not in "\n\t\r" for c in body):
        return None
    return body


def batch(family, items):
    header = HEADERS[family].splitlines()
    imports = "\n".join(x for x in header if x.startswith("import "))
    opens = "\n".join(x for x in header if x.startswith("open "))
    lines = [imports, DRIVER, "run_cmd do"]
    for i,(statement,body) in enumerate(items):
        # Encode data as string literals; never splice an untrusted command into the driver.
        src = opens+"\n"+statement+" := "+body+"\n"
        lines += [f"  let s{i} ← checkOne {encode(src)} {encode(statement.split()[1])}",
                  f'  IO.println ("CHECK {i} " ++ s{i})']
    code, out = execute("\n".join(lines)+"\n", mathlib=True, wall=120,rss_mb=4400)
    results = re.findall(r"^CHECK (\d+) (\w+)$",out,re.M)
    if code or [int(i) for i,_ in results]!=list(range(len(items))):
        raise InfrastructureError(f"incomplete Lean audit ({code})")
    return [v for _,v in results]


def audit(family,items):
    try:
        answers = batch(family,[(t["statement"],body) for _,t,body,_ in items])
    except InfrastructureError:
        if len(items)==1:
            answers = ["verifier_infra_error"]
        else:
            mid = len(items)//2
            audit(family,items[:mid])
            audit(family,items[mid:])
            return
    for (path,_,_,sha),status in zip(items,answers):
        write(path,dict(status=status,sha=sha))


def score():
    tables = []
    for name in SETS:
        rows = load(name)
        family = rows[0]["family"]
        queue = []
        datasets = {}
        for spec in sorted(OUT.glob("*/spec.json")):
            prompts = json.loads(spec.read_text())["prompts"]
            dest = spec.parent/"checks"
            dest.mkdir(exist_ok=True)
            saved = datasets[spec.parent.name] = []
            for t in rows:
                key = t["task_id"]
                if prompts[key] != messages(t):
                    raise ValueError("prompt changed: "+key)
                raw = spec.parent/(key+".json")
                if not raw.exists() or not raw.stat().st_size:
                    continue
                content = raw.read_text()
                obj = json.loads(content)
                path = dest/raw.name
                sha = digest(content+DRIVER+HEADERS[family])
                saved.append((t,path))
                if path.exists():
                    if json.loads(path.read_text())["sha"] != sha:
                        raise ValueError("audit input changed")
                    continue
                body = extract(obj.get("raw"))
                if body:
                    queue.append((path,t,body,sha))
                else:
                    status = "provider_error" if "error" in obj else "disallowed_proof"
                    write(path,dict(status=status,sha=sha))
        for i in range(0,len(queue),24):
            audit(family,queue[i:i+24])
        tables += [f"## {name} · {len(rows)}", ""]
        for label, group in [("Overall",None),("Variant","variant"),
                             ("Topic","section"),("Level","level")]:
            if group=="level" and family=="t":
                continue
            groups = list(dict.fromkeys(t[group] for t in rows)) if group else [label]
            tables += [f"| Model | {label} | Recorded | Accepted / eligible | Technical |",
                       "|---|---|---:|---:|---:|"]
            for model,saved in datasets.items():
                for g in groups:
                    c = collections.Counter(json.loads(p.read_text())["status"]
                                            for t,p in saved if not group or t[group]==g)
                    n = sum(c.values())
                    err = sum(c[x] for x in ("provider_error","verifier_infra_error","name_collision"))
                    value = next(topic(t) for t in rows if t[group] == g) if group == "section" else g
                    tables.append(f"| {model} | {value} | {n} | {c['accepted']}/{n-err} | {err} |")
            tables.append("")
    report = OUT/"summary.md"
    report.write_text("\n".join(["# subjects01 · snapshot at verification time",
        "", "Single shot. Empty reservations excluded. Format violations count as failures.",
        "", *tables]))
    print(report)


if __name__=="__main__":
    with (OUT/"score.lock").open("w") as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        score()
