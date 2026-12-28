"""Build the five subject formulations, submitting only the four new ones."""
import argparse
import fcntl
import random
from concurrent.futures import ThreadPoolExecutor
import topology_run as run
from topology_run import subjects, study, jobs as original_jobs

OUT = run.OUT.parent / "topology02"
ALT = {
    3: "Suppose F and G are closed supersets of A and B, respectively. Show that F ∪ G contains the closure of the union of A and B.",
    5: "Given a continuous map f : X → Y, an open subset U of X and a closed subset F of Y, show that removing the preimage of F from U leaves an open set.",
    6: "Suppose f : X → Y and g : Y → Z are continuous. For F closed in Z and U open in X, show that the points outside U mapped into F by g ∘ f form a closed subset of X.",
    8: "Start with any subset A of X. Show that applying the operation ‘take the closure of the interior’ twice gives the same set as applying it once.",
    10: "Show that every boundary point of the union of two subsets A and B of X lies on the boundary of A or on the boundary of B.",
    14: "Suppose B contains the interior of A and is itself contained in A. Show that B and A have the same interior.",
    15: "An open set U is contained in a closed set F. Show that every boundary point of U belongs to F but not to U.",
    18: "Show that the closure and the interior of a subset A coincide whenever A has no boundary points.",
    21: "The closure of A contains a subset D that is dense in X. Show that A itself is dense in X.",
    22: "Suppose D is dense in X and the open sets U and V meet. Show that U and V have a common point belonging to D.",
    37: "Assume Y is Hausdorff and f, g : X → Y are continuous. For any open U in X, show that the points of U at which f and g differ form an open subset of X.",
    38: "Assume Y is Hausdorff. Show that two continuous maps f, g : X → Y must be equal if their restrictions to a dense subset D of X coincide.",
    43: "Given a homeomorphism e : X → Y and a nonempty connected subset B of Y, show that the preimage under e of the closure of B is connected and nonempty.",
    47: "Suppose f is a continuous map from X × Y to Z. Show that the image under f of the product of compact subsets K of X and L of Y is compact.",
    48: "For nonempty connected subsets A of X and B of Y, show that the product of their closures is connected and nonempty.",
}

TITLES = {
    3: "Closure of a union inside closed supersets",
    5: "Removing a closed preimage from an open set",
    6: "Closed difference for a composite preimage",
    8: "Idempotence of closure after interior",
    10: "Boundary of a union",
    14: "Interior of an intermediate set",
    15: "Boundary of an open subset of a closed set",
    18: "Empty boundary and equality of closure and interior",
    21: "Density from containment in a closure",
    22: "A dense set meets intersecting open sets",
    37: "Open disagreement set for continuous maps",
    38: "Agreement on a dense set",
    43: "Connected preimage under a homeomorphism",
    47: "Continuous image of a compact product",
    48: "Product of closures of connected sets",
}


def rows():
    original = original_jobs()
    for t in run.rows():
        if t["variant"] != "lean":
            continue
        key = t["base_task_id"]
        num = int(key[1:])
        group = list(subjects.variants(key, TITLES[num], "Topology", None, t["problem"], t["statement"]))
        for item in group:
            item["split"] = None  # No pilot/holdout partition in this study.
        group[1]["problem"] = t["problem"].split(". ", 1)[0]+". "+ALT[num]
        group[1]["problem_hash"] = subjects.digest(group[1]["problem"])
        if subjects.messages(group[0]) != original[t["task_id"]]:
            raise ValueError("Canonical mismatch")
        yield from group


def jobs():
    tasks = [t for t in rows() if t["variant"] != "canonical"]
    random.Random(study.SEED).shuffle(tasks)
    return {t["task_id"]: subjects.messages(t) for t in tasks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cloud", action="store_true")
    parser.add_argument("--recover-cloud", action="store_true")
    parser.add_argument("--gpu", nargs=3)
    parser.add_argument("--small-device", type=int)
    args = parser.parse_args()
    tasks = list(rows())
    if len({subjects.encode(subjects.messages(t)) for t in tasks}) != 75 or len(jobs()) != 60:
        raise ValueError("Unexpected prompt count")
    subjects.preflight(tasks)
    folder = subjects.ROOT/"data/topology1"
    folder.mkdir(exist_ok=True)
    (folder/"index.jsonl").write_text("".join(subjects.encode(t)+"\n" for t in tasks))
    catalog = ["# Topology · five formulations per problem", ""]
    base = ["# Topology · 15 problems", ""]
    for t in tasks:
        prompt = subjects.messages(t)[1]["content"]
        code = run.HEADER+t["statement"]+" :="
        rendered = prompt.replace(code, "```lean\n"+code+"\n```")
        catalog.extend([f"## {t['task_id']} · {t['title']}", "", rendered, ""])
        if t["variant"] == "canonical":
            base.extend([f"## {t['base_task_id']} · {t['title']}", "", rendered, ""])
    (folder/"catalog.md").write_text("\n".join(catalog))
    (folder/"base.md").write_text("\n".join(base))
    if not (args.cloud or args.gpu or args.recover_cloud):
        raise SystemExit(0)
    OUT.mkdir(exist_ok=True)
    run.OUT = study.OUT = OUT
    run.jobs = study.jobs = jobs
    with (OUT/"run.lock").open("w") as lock, ThreadPoolExecutor(5) as pool:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.recover_cloud:
            if args.cloud or args.gpu:
                parser.error("Run recovery separately")
            for model in run.CLOUD:
                run.recover_cloud(model)
        cloud = [pool.submit(study.cloud, model) for model in run.CLOUD] if args.cloud else []
        if args.gpu:
            if args.small_device is not None:
                run.select_device(args.small_device, small_only=True)
            small, medium, large = args.gpu
            first = [pool.submit(study.gpu, small, 1.7), pool.submit(study.gpu, medium, 8)]
            for future in first:
                future.result()
            study.gpu(large, 14)
        for future in cloud:
            future.result()
