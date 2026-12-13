# evals

Compare setups of the same coding agent on the same tasks, and measure what each one costs.
Today: Claude Code with no skills (`none`), with assflow (`assflow`), and with pstack
(`pstack`), all on Opus at `high` effort. Each run records the hidden-test reward, tokens,
cost and agent wall time. The harness is [Harbor](https://github.com/harbor-framework/harbor)
0.28.0. New machine: [SETUP.md](SETUP.md).

## How one run works

```mermaid
flowchart LR
  A[evals/run setup tasks] --> B[build setup:<br/>assflow skills or pstack plugin]
  B --> C[agent job<br/>one sandbox per task<br/>network: model API only]
  C --> D[model.patch<br/>diff since the base commit]
  D --> E[re-grade job<br/>fresh sandbox, hidden tests]
  E --> F[evals/table]
```

This follows the locked protocol in SWE-bench Pro V2's `v2/README.md`: the agent phase is
offline except for the model API, the verifier runs in a fresh sandbox on the captured patch,
and each task has a 50-minute budget (`timeout_sec = 3000` in each `task.toml`).

## The three setups

| Setup | Loaded how | Prompt (`setups/<name>/prompt.j2`) |
|---|---|---|
| `none` | nothing; the sandbox has no skills, CLAUDE.md or plugins | the task text |
| `assflow` | assflow's skills plus the vendor skills `vendor.lock` links, built by `scripts/sync` at one assflow commit, passed with Harbor's `--skill` | `send it: <task text>` |
| `pstack` | the Claude Code build of the plugin (`cursor/plugins`, `harness/pstack/claude-code`, commit in `pins.env`) loaded with `--plugin-dir`, plus `setups/pstack/claude-home/rules/pstack-models.md` | `/pstack:poteto-mode <task text>` |

Every prompt ends with the same note: no network but the model API, skip steps that need it,
nobody answers questions.

pstack goes in as a plugin, not with `--skill`, because `--skill` copies skill folders only:
pstack's `poteto-agent` sub-agent and its Claude Code adapter doc (`docs/harness/claude-code.md`)
would be missing, and its skills call each other by the `pstack:` prefix.

**No Fable.** pstack's default review panel names Fable 5.2. Every run sets
`ANTHROPIC_DEFAULT_FABLE_MODEL` to Opus, so a Fable request runs on Opus, and pstack's model
rule puts every role on `opus high`. The `models` column of the table shows every model that
used tokens, so a Fable row would show up there.

## Files

| File | What it does |
|---|---|
| `pyproject.toml`, `uv.lock` | Harbor pinned at 0.28.0 |
| `pins.env` | Claude Code version, model, effort, pstack commit, allowed host |
| `run` | `evals/run <setup> <tasks-dir> [-i task]... [--tasks file] [--model id] [--job name]`: agent job, then re-grade, then table |
| `suite` | `evals/suite <name> [--assflow ref] [--dry]`: every line of `suites/<name>.tsv` under all three setups, then one results file |
| `suites/lite.tsv`, `suites/opus.tsv` | the regular light suite, and one Opus task for before a release |
| `agents/locked_claude.py` | Harbor's `claude-code` agent plus patch capture, `plugin_dirs` and `claude_home` |
| `agents/locked_cursor.py`, `agents/locked_antigravity.py` | Harbor's `cursor-cli` and `antigravity-cli` agents plus the same patch capture (`agents/_locked.py`); see [HARNESSES.md](HARNESSES.md) |
| `table` | `evals/table <job-dir>...`: one row per setup × task, with totals |
| `invocation` | `evals/invocation <job-dir>... [--arm-from-name]`: which skills each run called, in what order, stack skills, `--help` before use, receipts |
| `tasks/instance_mini-api*` | a 30-second FastAPI task for invocation probes (plain and SWE-bench wording) |
| `results/` | write-ups of eval campaigns |
| `setups/` | prompt template and extra files per setup |

Job output goes to `evals/jobs/` and built setups to `evals/.cache/`; git ignores both.

## Suites: the regular, light eval

One command runs a fixed list of tasks under all three setups and writes one results file:

```bash
evals/suite lite --dry     # print the commands, run nothing (free)
evals/suite lite           # Claude lines: about 1 hour, about $10 on the Claude seat
evals/suite opus           # before a release: 1 hard task on Opus, about $10 per setup
```

A suite file has one line per task: `set<TAB>task<TAB>model`. `set` is `hard51` (SWE-bench Pro
HARD-51, from `tasks/fetch`) or `local` (`evals/tasks/`). Each task runs on one model only, so
the suite stays small: the comparison is between setups, not between models.

| Suite | Task | Model | Kind |
|---|---|---|---|
| `lite` | openlibrary 322d7a4 | Sonnet 5.5 | hard |
| `lite` | element-web 772df30 | Haiku 5.5 | hard |
| `lite` | `instance_mini-api`, `instance_mini-api-spec` | Haiku 5.5 | easy |
| `lite` | openlibrary 53d376b | Grok 4.6 (Cursor) | hard |
| `lite` | openlibrary 0dc5b20 | Gemini 4 Hydrogen (Antigravity) | hard |
| `lite` | `instance_mini-api` | Grok 4.7 and Gemini 4 Hydrogen | easy |
| `lite` | `instance_mini-api-spec` | Grok 4.5 and Gemini 4 Hydrogen | easy |
| `opus` | openlibrary 630221a ("Best Book Awards") | Opus 5.5 | hard |

`--model` routes every model alias (opus, sonnet, haiku, fable) and every sub-agent to that one
model, so the `models` column of a Haiku row shows Haiku only. A `cursor/` or `antigravity/` model
runs in that harness ([HARNESSES.md](HARNESSES.md)). Each machine runs the lines it has a key for in
`evals/.env` and skips the rest; `--set` and `--harness` narrow it further. With two machines:

| Machine | Keys in `evals/.env` | Command | Disk |
|---|---|---|---|
| big (HARD-51 images) | all | `evals/suite lite --set hard51` and the Claude local lines | about 20 GB of images |
| small | Cursor, Antigravity | `evals/suite lite --set local --harness cursor,antigravity` | under 1 GB |

Lines that share a set and a model run together, the three setups at once (`CONCURRENCY` = the
number of tasks). Disk: each HARD-51 image is 3–5 GB, so the lite suite needs about 9 GB of
images; the local tasks need under 1 GB. Results go to `evals/results/<UTC start>-<suite>-<assflow commit>.md`.

## The table

```
| setup | task | reward | in-box | tokens | cost | agent min | models | patch | error |
```

- `reward`: from the fresh-sandbox re-grade, the score to report. 1 means every hidden test passes.
- `in-box`: the verifier in the agent's own sandbox, shown for comparison.
- `tokens`: input (cache reads and writes included) plus output, across all models and sub-agents.
- `cost`: Claude Code's own list-price estimate (`total_cost_usd`). On a subscription it is not a bill.
- `agent min`: the agent phase only, without image pull, install or tests.

## Why the custom agent

Scale ships `v2/tooling/locked_claude_code.py`. It is not used here for two reasons. It diffs
against `HEAD`, so work an agent commits is lost (assflow's `send-it` commits on a branch). It
also calls a Harbor 0.22 method that 0.28 removed. `agents/locked_claude.py` records the base
commit before the run and diffs against it. Scale's `patch_replay.py` re-grades the patch
unchanged.
