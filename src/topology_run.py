"""Single-shot topology study. Run from the repository root."""
import argparse
import fcntl
import hashlib
import inspect
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import study
import subjects
from cluster_smoke import remote

HERE = subjects.ROOT/"reports/topology"
OUT = subjects.ROOT / "results/topology01"
SHA = "429a488384bd223eba515d12ab6cc68565a069d2890ce73ebf60a8747ec10863"
CLOUD = ("ollama-cloud/gemma4:31b", "ollama-cloud/gpt-oss:120b", "ollama-cloud/ergo")
HEADER = """import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
"""
subjects.HEADERS["T"] = HEADER
PROBLEMS = {
    3: (1, "If A ⊆ F and B ⊆ G, where F and G are closed, prove that the closure of A ∪ B is contained in F ∪ G.",
        "(A B F G : Set X) (ha : A ⊆ F) (hb : B ⊆ G) (hf : IsClosed F) (hg : IsClosed G) : closure (A ∪ B) ⊆ F ∪ G"),
    5: (2, "Let f : X → Y be continuous, U open in X and F closed in Y. Prove that U ∖ f⁻¹(F) is open.",
        "(f : X → Y) (U : Set X) (F : Set Y) (hf : Continuous f) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \\ f ⁻¹' F)"),
    6: (3, "Let f : X → Y and g : Y → Z be continuous, F closed in Z and U open in X. Prove that (g ∘ f)⁻¹(F) ∖ U is closed.",
        "(f : X → Y) (g : Y → Z) (F : Set Z) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f) ⁻¹' F \\ U)"),
    8: (1, "For every A ⊆ X, prove that cl(int(cl(int(A)))) = cl(int(A)), where int and cl denote interior and closure.",
        "(A : Set X) : closure (interior (closure (interior A))) = closure (interior A)"),
    10: (1, "For any A, B ⊆ X, prove that ∂(A ∪ B) ⊆ ∂A ∪ ∂B, where ∂ denotes the topological boundary.",
         "(A B : Set X) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B"),
    14: (1, "If int A ⊆ B ⊆ A, prove that int B = int A.",
         "(A B : Set X) (h : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A"),
    15: (1, "If U is open and F is closed and contains U, prove that ∂U ⊆ F ∖ U.",
         "(U F : Set X) (hu : IsOpen U) (hf : IsClosed F) (h : U ⊆ F) : frontier U ⊆ F \\ U"),
    18: (1, "If ∂A is empty, prove that cl A = int A.",
         "(A : Set X) (h : frontier A = ∅) : closure A = interior A"),
    21: (1, "Let D be dense in X and D ⊆ cl A. Prove that A is dense in X.",
         "(D A : Set X) (hd : Dense D) (h : D ⊆ closure A) : Dense A"),
    22: (1, "Let D be dense in X, and let U and V be open with nonempty intersection. Prove that some point of D belongs to both U and V.",
         "(D U V : Set X) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h : (U ∩ V).Nonempty) : ∃ x ∈ D, x ∈ U ∧ x ∈ V"),
    37: (2, "Let Y be Hausdorff, f and g continuous maps from X to Y, and U open in X. Prove that the set of all x ∈ U such that f(x) ≠ g(x) is open.",
         "[T2Space Y] (f g : X → Y) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x ∈ U | f x ≠ g x}"),
    38: (2, "Let Y be Hausdorff. Continuous maps f and g from X to Y agree on a dense set D. Prove that f = g.",
         "[T2Space Y] (f g : X → Y) (D : Set X) (hf : Continuous f) (hg : Continuous g) (hd : Dense D) (h : EqOn f g D) : f = g"),
    43: (2, "Let e be a homeomorphism from X onto Y and B ⊆ Y nonempty and connected. Prove that e⁻¹(cl B) is nonempty and connected.",
         "(e : X ≃ₜ Y) (B : Set Y) (h : IsConnected B) : IsConnected (e ⁻¹' closure B)"),
    47: (3, "Let K ⊆ X and L ⊆ Y be compact and f : X × Y → Z continuous. Prove that f(K × L) is compact.",
         "(K : Set X) (L : Set Y) (f : X × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f) : IsCompact (f '' (K ×ˢ L))"),
    48: (2, "Let A ⊆ X and B ⊆ Y be nonempty and connected. Prove that cl A × cl B is nonempty and connected.",
         "(A : Set X) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B)"),
}


def rows():
    for number, (n, text, goal) in PROBLEMS.items():
        prefix = ["", "Let X be a topological space.", "Let X and Y be topological spaces.",
                  "Let X, Y and Z be topological spaces."][n]
        binders = " ".join(f"{{{x} : Type*}} [TopologicalSpace {x}]" for x in "XYZ"[:n])
        key = f"T{number:02}"
        for variant in ("lean", "english"):
            yield dict(task_id=key+"-"+variant, base_task_id=key, family="T",
                       variant=variant, problem=prefix+" "+text,
                       statement=f"theorem goal {binders} {goal}")


def jobs():
    tasks = list(rows())
    random.Random(study.SEED).shuffle(tasks)
    prompts = {}
    for t in tasks:
        if t["variant"] == "lean":
            prompt = subjects.messages(t)
        else:
            prompt = [dict(role="system", content="Lean 4.19.0 with Mathlib. Formalize and prove the entire problem. "
                           "Output only one theorem named goal starting with 'theorem goal', with explicit declarations "
                           "of all variables (autoImplicit false), arbitrary universes (Type*) and a proof starting with := by. "
                           "No Markdown, comments, imports, other declarations, sorry, admit, native_decide or metaprogramming. No explanation."),
                      dict(role="user", content=t["problem"]+"\n\nAvailable environment:\n"+HEADER)]
        prompts[t["task_id"]] = prompt
    return prompts


def recover_cloud(model):
    """Preserve the initial bridge 404 and send only previously unrouted prompts."""
    folder = OUT/model.split("/")[-1].replace(":", "-")
    spec = json.loads((folder/"spec.json").read_text())
    if spec["model"] != model or spec["prompts"] != jobs():
        raise ValueError("Unexpected original schedule")
    selected = {}
    for key, prompt in jobs().items():
        raw = folder/(key+".json")
        if not raw.stat().st_size:
            raise ValueError("Original request still pending")
        data = json.loads(raw.read_text())
        if data.get("error") == "exit=1 http=404 tag=ModelNotFoundError upstream_codes=[]":
            selected[key] = prompt
    if selected:
        study.OUT = OUT/"routing-recovery"
        study.jobs = lambda: selected
        study.cloud(model)


def select_device(index, *, small_only=False):
    """Pin the candidate GPU before the runner's two availability checks."""
    source = inspect.getsource(remote)
    old = 'return g[5] == "0"'
    assert source.count(old) == 1
    condition = f'g[0] == "{index}"'
    if small_only:
        condition = f"(size != 1.7 or {condition})"
    pinned = source.replace(old, f'return {condition} and g[5] == "0"')
    # study.gpu uses inspect.getsource to ship the trusted runner over SSH.
    import importlib.util
    path = OUT/f"device_{index}.py"
    path.write_text(pinned)
    spec = importlib.util.spec_from_file_location("pinned_runner", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    study.remote = module.remote


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("book", type=Path)
    p.add_argument("--gpu", nargs=3, metavar=("SMALL", "MEDIUM", "LARGE"))
    p.add_argument("--cloud", action="store_true")
    p.add_argument("--recover-cloud", action="store_true")
    p.add_argument("--small-device", type=int)
    args = p.parse_args()
    if hashlib.sha256(args.book.read_bytes()).hexdigest() != SHA:
        p.error("Translations are pinned to the original Topology15 workbook")
    subjects.preflight([dict(t, variant="canonical") for t in rows() if t["variant"] == "lean"])
    print("Checked 15 declarations;", len(jobs()), "prompts per model", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    study.OUT, study.jobs = OUT, jobs
    if args.recover_cloud:
        if args.gpu or args.cloud:
            p.error("Run routing recovery separately")
        with (OUT/"recovery.lock").open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            for model in CLOUD:
                recover_cloud(model)
        sys.exit()
    with (OUT/"run.lock").open("w") as lock, ThreadPoolExecutor(5) as pool:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        cloud = [pool.submit(study.cloud, m) for m in CLOUD] if args.cloud else []
        if args.gpu:
            small, medium, large = args.gpu
            if args.small_device is not None:
                select_device(args.small_device)
                study.gpu(small, 1.7)
                study.remote = remote
                study.gpu(medium, 8)
                study.gpu(large, 14)
                sys.exit()
            first = [pool.submit(study.gpu, small, 1.7), pool.submit(study.gpu, medium, 8)]
            for job in first:
                job.result()
            study.gpu(large, 14)
        for job in cloud:
            job.result()
