# finite1: finite probability and discrete counting

[Base problems](../data/finite1/base.md) · [Variants](../data/finite1/catalog.md)
· [Original index](../data/finite1/index.jsonl)

P and D each have 25 base tasks, five at each level. Each level in each family
has one pilot and four holdout bases. Level 1–5 corresponds to 2–6 natural-number
counters and equations in the core system. The equations are supplied, so this
measures solving a given model, not deriving it from an informal story.

The target is a single natural witness valid for every assignment satisfying
the premises. In ordinary probability this is the numerator for a fixed
denominator; in conditional tasks the scale times the favorable count equals
the numerator times the conditioning population. In D it is a count.

`src/finite.py` solves with exact rational elimination, checks full rank,
natural solutions, valid conditioning and integral answers. It checks whether
each right-hand side affects the goal over the rationals. This is not a bound
on proof length. All 250 private reference proofs passed Lean; the original
manifest digest (`digest(encode(tasks()))`) is
`ec2821046ec85163dbf171702284fc92d56fa14c354daac37929a58e9042fccc`.

| Formulation | Change relative to canonical |
|---|---|
| canonical | Original text and equations |
| paraphrased | Question first, equations verbalized, same Lean statement |
| shuffled | Equation order permuted in both text and Lean |
| renamed | Consistent counter renaming in both text and Lean |
| distractors | Independent notebook-page count and `r=48` added to both |

The model sees the natural-language problem and Lean declaration. The accepted
format is `by exact ⟨N, by intros; omega⟩`. The verifier reconstructs the fixed
template from the digits and checks it with Lean `Init`. A right number in an
unsupported proof can fail the protocol. A wrong witness can pass the format
check but fail Lean. Do not recode either based on a guess about intent.

Use the separate subject CSVs. The historical stacked SVG divides accepted counts
by all 250 scheduled formulations; each color contributes to the whole. The log
plot uses eligible responses. Ergo has one technical failure (`P09-distractors`).
Use the CSVs for new charts and state which denominator was used.
