"""English reading aids. Model-facing text belongs to the immutable indexes."""
TOPICS = ("Foundations", "Equations", "Commutators", "Subgroups", "Homomorphisms")
TITLES = {
    "P": ("Complement", "Two colors", "Threshold", "Two ways to win", "Admission",
          "Two languages", "Three sectors", "False alarm", "Two machines", "Three zones",
          "Symmetric difference", "Mixed batches", "Two stages", "Exactly one success",
          "Residue classes", "Diagnostics", "Two routes", "Two subscriptions",
          "Three prize tiers", "Two filters", "Three suppliers", "Two selection channels",
          "Three events", "Classification errors", "Outcome tree"),
    "D": ("Handshakes", "Matching", "Codes", "Tree", "Slots", "Bipartite graph",
          "Connected components", "Ternary strings", "Seating", "Tournament",
          "Plane graph", "Two vertex types", "Paths in a DAG", "Check-symbol code",
          "Triples and pairs", "Two face types", "Rooted tree", "Tiling", "Incidences",
          "Two deletion rounds", "Lossy network", "Forest components", "Automaton",
          "Planar network", "Block system"),
    "G": (
        "Uniqueness of the identity", "Uniqueness of the inverse", "Inverse of the inverse",
        "Inverse of a product", "Groups of exponent at most two are abelian",
        "Left cancellation", "Unique solutions to left and right multiplication equations",
        "Order of an inverse", "Order of a product under cyclic permutation",
        "Product of commuting elements of coprime orders",
        "Commutativity and squares of products", "Commutativity and three consecutive powers",
        "Powers of a conjugate", "A conjugation relation forcing the 48th power to be trivial",
        "Two involutive generators whose product has cube one", "Powers and group cardinality",
        "An involution in a group of even order", "Product of all elements with a unique involution",
        "Trivial commutator and commutativity", "Inverse of a commutator",
        "Conjugation is an automorphism", "Order of a conjugate", "Normality of the derived subgroup",
        "The quotient by the derived subgroup is abelian", "Minimality of the derived subgroup",
        "Commutator with a product on the right", "Commutator with a product on the left",
        "Commutator of integer powers", "Derived subgroup of S₃", "Derived subgroup of a dihedral group",
        "Normality of the center", "A cyclic central quotient implies commutativity",
        "Nontrivial center of a finite p-group", "Normal subgroups meeting the center in a p-group",
        "Normality of subgroups of index two", "Conjugation of a normal subgroup",
        "Intersection of normal subgroups", "Normal subgroups with trivial intersection commute",
        "Groups of order p² are abelian", "Classification of groups of order twice an odd prime",
        "Normality of the kernel", "Image of a homomorphism", "First isomorphism theorem",
        "Homomorphisms preserve integer powers", "Injectivity implies trivial kernel",
        "Image of a subgroup", "Preimage of a subgroup", "Normal images under surjections",
        "Normal preimages", "Surjection from S₄ to S₃ with Klein four kernel"),
}


def topic(t):
    family = t["family"]
    if family == "G":
        return TOPICS[int(t["base_task_id"][1])-1]
    if family in ("t", "T"):
        return t["section"]
    return "Probability" if family == "P" else "Discrete mathematics"


def english_catalog(name, rows, *, canonical=False):
    lines = [f"# {name} · {'Base problems' if canonical else 'All formulations'}",
             "English summaries with the exact Lean goals. For the original prompts, "
             "including wording and block order, see [index.jsonl](index.jsonl) and the generator."]
    for t in rows:
        if canonical and t["variant"] != "canonical":
            continue
        base = t["base_task_id"]
        number = int(base[-2:])-1
        if base.startswith("G"):
            number += 10*(int(base[1])-1)
        title = TITLES[base[0]][number]
        key = base if canonical else t["task_id"]
        lines.append(f"## {key}. {title} · {topic(t)} · level {t['level']} · {t['split']}")
        if base.startswith("G"):
            lines.append("Prove the following group-theoretic statement.")
        elif base.startswith("P"):
            kind = "conditional probability" if t["conditional"] else "probability"
            lines.append(f"Find the numerator `k` of the {kind} with fixed denominator "
                         f"`{t['denominator']}`. Use the counts and constraints below.")
        else:
            lines.append("Find the natural number `k` determined by the counting constraints below.")
        lines.append("```lean\n"+t["statement"]+"\n```")
    return "\n\n".join(lines)+"\n"
