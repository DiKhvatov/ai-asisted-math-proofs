# Verification boundary and data policy

- Trust the installed operating system, pinned Lean toolchain, imported libraries
  and reviewed orchestration. Treat model output as untrusted text. Generation
  receives public task fields only. The remote provider's retention policy,
  model revisions and determinism cannot be controlled by this repository.
- On the supported Mac, `sandbox.py` starts separate Seatbelt processes with
  deny-by-default profiles, minimal environment, temporary working directory,
  limited runtime reads and no network or persistent writes. The Mathlib
  profile additionally reads build products. CPU, wall time, output size and
  sampled RSS have limits. This is not a VM; the kernel is shared and transient
  memory peaks may be missed. Do not bypass the sandbox on unsupported hosts.
- `dev1` accepts a restricted language of local applications and fixed tactics.
  `finite1` reconstructs a witness proof. Both use Lean 4.19.0 `Init`, 200,000
  heartbeats, 5 CPU seconds, 10 wall seconds and a 512 MiB RSS budget.
  The checker audits the resulting theorem's axioms. Mock `by assumption` and
  baseline `by solve_by_elim` are development controls, not LLM observations.
- For Mathlib subjects, a syntax filter precedes the Lean driver. The verifier
  supplies the declaration; proof strings are elaborated against the original
  environment, not preceding candidates. The axiom allowlist is `propext`,
  `Classical.choice`, `Quot.sound`. Each proof gets 400,000 heartbeats.
  Batches of up to 24 share outer limits (30 CPU seconds, 120 wall seconds,
  4,400 MiB sampled RSS). Failed infrastructure batches are bisected locally
  without requesting another generation. A failed singleton is technical.
- Raw transcripts, provider diagnostics, SSH logs, databases, credentials,
  private references and original workbooks stay local. Never attach them
  to a pull request or paste them into a notebook. An ignored path is not
  encryption. Review the actual Git diff before sharing. Do not commit a
  previously tracked secret just because a new ignore rule matches it.
- Stable IDs and seed 1729 support paired comparisons. Preserve model-facing
  bytes and raw outcomes. English reading aids are derived from the same
  declarations. A change to a task, model, checker or allowed syntax requires
  a separately identified experiment or sensitivity analysis.
