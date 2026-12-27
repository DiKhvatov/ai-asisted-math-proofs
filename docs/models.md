# Model settings and local reproduction

For offline work, start with [AGENTS.md](../AGENTS.md). All identifiers below
refer to the historical study. Provider aliases do not pin immutable weights.

## Runs included in the public snapshot

| CSV model | finite1 | subjects01 |
|---|---|---|
| `qwen3-1.7b` | Local Ollama 0.40.25, `qwen3:1.7b` | CUDA, Qwen3-1.7B-Q8_0 |
| `qwen3-8b` | CUDA, Qwen3-8B-Q4_K_M | CUDA, same quantization |
| `qwen3-14b` | CUDA, Qwen3-14B-Q4_K_M | CUDA, same quantization |
| `gemma4-31b` | `ollama-cloud/gemma4:31b` | same |
| `gpt-oss-120b` | `ollama-cloud/gpt-oss:120b` | same |
| `mimo-v2.6-flash` | `ollama-cloud/mimo-v2.6-flash` | same alias, then direct `mimo-v2.6-flash:cloud` |
| `ergo` | `ollama-cloud/ergo` (Amazon Ergo) | same |
| `gpt-5.6-luna`, `gpt-6.2-sol` | OpenAI via OpenCode | not scheduled |

CUDA used llama.cpp b13569 with one GPU per server process, temperature zero
and thinking disabled. Context and output limits: 2048/512 for finite1 local
runs, 4096/1024 for subjects01 GPU runs. OpenCode's stateless text endpoint
receives the two messages joined by a blank line. Generation defaults and
usage reporting differ from local inference; the CLI has no enforced output
token cap here. Neither protocol exposes tools or a shared conversation.

The `regime` column records changes within a run. OpenCode initially used a
40 s client timeout. In subjects01, after 260 assignments and 23 timeouts,
the remaining requests received 180 s. After 19 MiMo attempts the budget
increased to 600 s. Three calls ended near 360 s. Starting at attempt 23,
MiMo used the local Ollama bridge to the cloud, one joined prompt, default
generation options and a 600 s timeout. After 26 attempts it switched to
`think=false`, up to four simultaneous requests; after 155 it allowed two
and added rate-limit cooldowns. The user cancelled this run. Concurrency
labels are configured maxima, not measurements of actual overlap.

## Where the maintainer can find evidence

- `results/raw.sqlite`: `batches.config` stores schedules and hashes; join
  `runs.id = attempts.run`. `runs.task` matches `task_id`. Original responses
  are in `attempts.raw`, verdicts in `attempts.verdict`, elapsed seconds in
  `attempts.generation_s`. Open read-only. A task ID alone is not a run key.
- For finite1 use `finite1-all01-qwen3:1.7b`, `finite1-all01-gpt-5.6-luna`
  and `finite1-all01-gpt-6.2-sol`. Each `cloud-finite1-all01-<model>` has
  247 rows plus three controls (P01, D13, P25 canonical) located and checked
  by `compare_cloud.pilot_batches`. Never add all historical smoke runs.
- The two larger finite1 Qwens use `results/*-qwen3-{8,14}b-all01.json`,
  `tasks[].task_id`, `raw`, `generation_s` and `verdict.status`.
- `results/subjects01/<model>/spec.json` stores the prompt schedule.
  `<task_id>.json` holds response or technical status, `checks/<task_id>.json`
  holds the scored verdict. A zero-byte file reserves an interrupted task.
  `continuation.json`, `extended.json`, `direct.json`, `parallel.json` and
  `paced.json` are successive, overlapping schedules. Do not count them as
  observations. A later configuration overrides an earlier one.

`src/export_snapshot.py` is a **maintainer-only** export. It requires the
original database, cluster outputs, local subject schedules and completed
checks. It verifies saved subject prompt and verdict hashes, maps each task
to a subject and writes selected fields only. Before replacing a snapshot,
review exclusions, compare with the original summaries and inspect the diff.
Do not publish `results/`, the source workbook or reference manifests.

```sh
/usr/bin/python3 -B src/score.py
/usr/bin/python3 -B src/export_snapshot.py
python3 -m unittest tests.test_snapshot
```

The first command only scores existing subject responses; the second overwrites
the public snapshot. Neither generates model responses. Scoring requires the
trusted environment below, while reading CSVs does not.

## Rebuilding the verification environment

Supported host: non-root macOS arm64 with Apple Command Line Tools Python,
`sandbox-exec`, `curl`, `unzip` and Make. From the repository root:

```sh
make setup
/usr/bin/python3 -B src/lab.py dataset --dataset finite1
/usr/bin/python3 -B src/lab.py validate --dataset finite1
export PATH="$PWD/.tools/lean-4.19.0-darwin_aarch64/bin:$PATH"
lib="$HOME/.cache/lean-proof-lab/mathlib"
git clone --depth 1 --branch v4.19.0 https://github.com/leanprover-community/mathlib4.git "$lib"
ln -s "$lib" .tools/mathlib
(cd "$lib" && lake env lean --run Cache/Main.lean get)
/usr/bin/python3 -B src/subjects.py
make test
```

Use paths without colons for Lean and Mathlib; if needed place a symlink to
the Lean installation in a colon-free path and use its `bin` on `PATH`.
Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. `subjects.py`
rebuilds from the indexes by default. Importing from scratch takes the original
Markdown and workbook as positional arguments and requires `openpyxl`.
`make dataset`, `make smoke` and `make analyze` concern the development harness,
not the publication snapshot. See `src/lab.py --help` for modes and budgets.

## Live work is a separate experiment

`study.py cloud` can bill the provider and resume unsent assignments, including
cancelled tasks. Do not run it for analysis. New runs need a separate run
directory and budget. `compare_cloud.py` additionally requires matching historical
controls. The development pilot's `OPENAI_API_KEY` belongs in the environment
only. Use authenticated clients and SSH aliases, never credentials in scripts.

The GPU runner expects CUDA, `nvidia-smi`, Python 3 and verified GGUFs under
`~/lean-proof-lab-gpu/`, with llama.cpp and cudart in `b13569/`. Configure
`--small`, `--medium`, `--large` with local aliases. Check current site policy,
other processes and total allocation first. The historical limit was 12 GB
per user across GPUs: 1.7B and 8B ran on different hosts, then 14B alone.
Use `CUDA_VISIBLE_DEVICES`, `OPENBLAS_NUM_THREADS=1`, authenticated loopback
servers and immediate shutdown. Whole-card usage includes other users.
