# Running the comparison from Cursor CLI and Antigravity

`evals/run --model cursor/<slug>` and `--model antigravity/<slug>` run these harnesses with the same
patch capture and re-grade as Claude Code (`agents/locked_cursor.py`, `agents/locked_antigravity.py`).
Harbor 0.28.0 has built-in agents for Cursor's CLI
(`cursor-cli`) and for Antigravity (`antigravity-cli`, `antigravity-sdk`), so the same tasks can
run in those harnesses. This page says what Harbor does for each, how each one loads skills, and
what is still unverified.

How this was checked: by reading Harbor 0.28.0's source (`src/harbor/agents/installed/`, the
`v0.28.0` tag) and docs (`docs-mintlify/`), and assflow's own `SETUP.md`. **[source]** marks a fact
read in that code or doc; **[unverified]** marks a claim nobody has run or read in a primary source.

## At a glance

| | Claude Code (today) | Cursor CLI | Antigravity CLI | Antigravity SDK |
|---|---|---|---|---|
| Harbor agent | `claude-code` (our `locked_claude`) | `cursor-cli` | `antigravity-cli` | `antigravity-sdk` |
| Binary in the sandbox | `claude`, from `downloads.claude.ai` bootstrap | `cursor-agent`, from `curl https://cursor.com/install` | `agy`, released installer or `binary_path` | `google-antigravity` Python package |
| Credential | `CLAUDE_CODE_OAUTH_TOKEN` (subscription) | `CURSOR_API_KEY` | `GEMINI_API_KEY` or `GOOGLE_API_KEY`, or Google ADC | `GEMINI_API_KEY` |
| Pin the CLI version | `--ak version=` | not supported: the installer takes no version **[source]** | `--ak version=` | package version |
| Where `--skill` lands | `$CLAUDE_CONFIG_DIR/skills/` | `~/.cursor/skills/` | `~/.gemini/antigravity-cli/skills/` | skill paths, `~/.claude/skills`, `~/.agents/skills` and others |
| Effort | `--effort` | `--model=<model>[effort=<x>]` | `--effort` (gateway runs) | `--ak reasoning_effort=` → Gemini `thinking_level` (`minimal` … `extra_high`) |
| Cost in `result.json` | Claude Code's own `total_cost_usd` | the CLI's `totalCost` if it reports one, else Harbor's rate table or `--ak pricing=` | LiteLLM's price list; empty if the model is not listed | Harbor's `MODEL_PRICING` table when the SDK reports `0.0`; Gemini 3.5 Flash, 3.1 Flash Lite, 3.1 Pro preview and 2.5 only |
| Web tools off by Harbor | yes | no; only the network policy blocks them | no; only the network policy blocks them | no |

Sources: `cursor_cli.py` (`install`, `_build_register_skills_command`, `_model_arg`, `CursorCliOptions`,
`_CURSOR_PRICING_PER_MILLION`), `antigravity_cli.py` (`_build_register_skills_command`,
`_apply_stream_usage`, `AntigravityCliOptions`), `antigravity_sdk.py` (`DEFAULT_SKILL_PATHS`),
`antigravity_sdk.py` (`MODEL_PRICING`, `populate_context_post_run`, `REASONING_EFFORT`),
`antigravity_sdk_runner.py` (`thinking_level_map`), `docs-mintlify/agents/agent-auth-resolution.mdx`
(credential table), `docs-mintlify/agents/pre-integrated-agents.mdx` (Skills and Native web tools rows).

## Cursor CLI

**Run.** Harbor runs `cursor-agent --yolo --print --output-format=stream-json --model=<model> -- <prompt>`
and reads tokens from the stream **[source]**. The same task folder, network policy and
`--allow-agent-host` apply, but the allowed host is Cursor's API, not `api.anthropic.com`
**[unverified: which hosts cursor-agent needs]**.

**Skills.** `--skill <dir>` copies each skill folder into `~/.cursor/skills/` in `configure()`
**[source]**. assflow's `SETUP.md` says Cursor reads `~/.agents/skills`; Harbor uses
`~/.cursor/skills`. Both may work **[unverified]**.

**assflow in Cursor.** Build the skills folder the same way `evals/run` does (`scripts/sync` into a
cache, then `cp -RL`) and pass it with `--skill`. assflow's skills name harness tools only in
`skills/*/references/harness-*.md`, and there is no `harness-cursor.md` today, so a Cursor run would
fall back to the generic rule in `SETUP.md` §4.

**pstack in Cursor.** Cursor is pstack's home harness: users install it with `/add-plugin pstack`,
and its model choices live in `~/.cursor/rules/pstack-models.mdc` (pstack `README.md`,
`skills/setup-pstack/SKILL.md`). Harbor's `cursor-cli` copies skills only. pstack's subagents and the
rule file would need a custom agent, like `evals/agents/locked_claude.py` does for Claude Code
**[unverified: whether cursor-agent loads plugins or `~/.cursor/rules` headlessly]**.

**What it would measure.** The model runs on Cursor's account, not on the Claude Team seat, so the
cost column is Cursor's number. For a fair comparison with the Claude Code runs, use the same model
(Opus 5.5) through Cursor **[unverified: the slug Cursor uses]**.

## Antigravity

Harbor has two agents. Both report cost. `antigravity-cli` prices tokens with LiteLLM's list.
`antigravity-sdk` reports `0.0` itself, and Harbor then prices the tokens from its own
`MODEL_PRICING` table, which lists only some Gemini models; any other model gets no cost
**[source: `antigravity_sdk.py` `populate_context_post_run`]**. Both take an effort. Pick
`antigravity-cli` when the run should match how a person uses Antigravity, and the SDK when the
skill paths matter (see Skills below).

**Run.** `agy` runs headless with a 24-hour print timeout, and Harbor's trial timeout is the real
budget **[source: `_PRINT_TIMEOUT`]**. Auth is a Gemini API key (Harbor writes
`"modelProvider": "gemini"` into `~/.gemini/antigravity-cli/settings.json`), or Google Application
Default Credentials, which work only with Gemini 3 Flash and newer **[source]**.

**Skills.** `--skill <dir>` copies into `~/.gemini/antigravity-cli/skills/` **[source]**. assflow's
`SETUP.md` says Antigravity reads `~/.gemini/config/skills`. The two paths differ. They may belong to
the IDE and the CLI. Check this before an Antigravity run **[unverified]**. The SDK agent instead
reads a list of paths, `~/.claude/skills` and `~/.agents/skills` among them **[source]**.

**assflow in Antigravity.** `send-it` already names Antigravity's sub-agent tool
(`invoke_subagent`, `skills/send-it/SKILL.md`). The model tiers in `tiers.yaml` name Claude models
only, so a Gemini run needs the tier mapping from `SETUP.md` §4b first.

**What it would measure.** Gemini models on a Google key. It compares harness plus model together,
not the skill stack alone, unless the same model runs in every harness
**[unverified: whether Antigravity can run Claude models from the CLI]**.

## Run outside Harbor: assflow in T3 Code's Cursor and Antigravity

On 2026-12-13 each harness got `send it: Add a GET /health endpoint…` on a copy of
`evals/tasks/instance_mini-api` (assflow at 6902027), run from T3 Code on the Mac **[run]**:

| | Cursor (Composer 2.5) | Antigravity (Gemini 4 Hydrogen, high) |
|---|---|---|
| Skills found | yes; it read them from `~/.claude/skills` | yes; T3 links its config `skills` to `~/.gemini/config/skills` |
| Skills readable | yes | only as real copies: `read_file` refused a link into the assflow checkout ("hardcoded system protection boundary rule") |
| Workflow | send-it → prep → cultivate, failing test first, 3 wrong versions caught, review, receipts | same, plus `uv`, `ruff`, `fastapi` with `--help` read |
| Hidden tests (`test_hidden.py`) | 2/2 | 2/2 |

For Antigravity, install copies, not links: `cp -RL` the synced skills into
`~/.gemini/config/skills`, and copy again after each `scripts/sync`.

## How evals/run sets up each harness

| | Cursor CLI | Antigravity CLI |
|---|---|---|
| Agent | `locked_cursor:LockedCursorCli` | `locked_antigravity:LockedAntigravityCli` |
| Model | `--model cursor/grok-4.6` → `cursor-agent --model grok-4.6` | `--model antigravity/gemini-4-hydrogen` → `agy --model gemini-4-hydrogen --effort high` |
| Hosts the agent may reach | `CURSOR_HOSTS` in `pins.env` (`*.cursor.sh`) | `ANTIGRAVITY_HOSTS` (`generativelanguage.googleapis.com`) |
| assflow | skills with `--skill` | skills with `--skill` (real files, not links) |
| pstack | the Cursor build: `pstack/skills` with `--skill`; `pstack/agents` and `setups/pstack/cursor-home/rules/pstack-models.mdc` (every role `inherit-parent`) into `~/.cursor` | `pstack/skills` only: pstack has no Antigravity build |
| pstack prompt | `setups/pstack/prompt.cursor.j2`: `/poteto-mode <task>` | `setups/pstack/prompt.antigravity.j2`: `Use the poteto-mode skill for this task: <task>` |
| Skills table (`evals/invocation`) | not yet: it reads Claude Code transcripts only | not yet |

## Checked

| Harness | Run | Result |
|---|---|---|
| Cursor CLI | `evals/run none evals/tasks -i instance_mini-api --model cursor/grok-4.7-medium` | **[run]** 2026-12-13: install, sign-in, `*.cursor.sh` allowlist, patch capture and re-grade all work; reward 1, 0.1M tokens, 0.5 agent min. Cost is empty: Harbor has no price for this model. |
| Antigravity CLI | `evals/run none evals/tasks -i instance_mini-api --model antigravity/gemini-4-hydrogen` | **[run]** 2026-12-13, on the Antigravity subscription (no API key): reward 1, 0.1M tokens, 0.6 agent min. Cost is Harbor's list-price estimate; the subscription pays. |

**Antigravity on a subscription.** `evals/agy-login` signs agy in once in a throwaway Linux
container (agy prints a Google URL and takes the code back) and saves agy's config folder in
`evals/.env` as `AGY_OAUTH_TOKEN_B64`. `evals/run` unpacks it into each sandbox. The sign-in file
alone is not enough: a fresh box then asks to sign in again. agy checks eligibility at
`www.googleapis.com` and calls the model at `*-cloudcode-pa.googleapis.com`, so
`ANTIGRAVITY_HOSTS` is `*.googleapis.com`.

Cursor on the Plus plan runs each Grok at one fixed setting: `grok-4.7-medium`,
`cursor-grok-4.6-medium`, `cursor-grok-4.5-medium` (`grok-4.7-high` fails with "Model unavailable on Plus").

## Before the first run on a new machine

1. The keys in `evals/.env` (see SETUP.md).
2. One run of `instance_mini-api` with setup `none`, to check install, sign-in, network allowlist,
   patch capture and re-grade. If the agent cannot reach its API, the sidecar log names the blocked
   host: add it to `CURSOR_HOSTS` or `ANTIGRAVITY_HOSTS`.
