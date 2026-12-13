# Skill invocation: which assflow fix makes the chain fire (2026-12-13)

**Question.** Under `send it:`, does every skill in the workflow get called, and the stack skills
that fit the repo? Which of the candidate fixes moves that, and what does each cost per run?

**Answer.** The `stack` step in cultivate is the fix that pays: without it ruff, uv and `--help`
fall from 100% to 0% of runs and `tdd` is never called. "Call the Skill tool with X" wording takes
`verification-before-completion` from 1/5 to 5/5. An excuses table in send-it closes the last gap
(`tdd` 5/5) for $0.12 more per run. Gates and trigger-only descriptions show no effect here,
because no run on these tasks skipped prep or cultivate, so there was nothing for them to catch.

## Setup

- **Tasks** (`evals/tasks/`): one FastAPI + Pydantic repo with `uv.lock` and `[tool.ruff]`, so the
  stack signals for `ruff`, `uv` and `fastapi` are all present. The image builds in about 30 s.
  - `instance_mini-api`: "Add a `GET /health` endpoint that returns `{"status": "ok"}`."
  - `instance_mini-api-spec`: the same change, worded as a SWE-bench Pro PR description (the
    shape of the Best Book prompt, the run where prep was skipped).
  - Oracle solution scores 1, `nop` scores 0. Every agent run below scored 1 on the hidden tests.
- **Agent:** Claude Code 2.1.345, Opus 5.5, effort high, headless, offline but for the model API,
  prompt `send it: <task>` (`setups/assflow/prompt.j2`). Harbor 0.28.0 on Docker (Colima).
- **Arms:** each an assflow commit, passed with `--assflow`.

| Arm | assflow | What it is |
|---|---|---|
| main | d7c9124 | today |
| all | 33836cf | every fix on the 8 skill branches |
| no-desc | 0fd6d8e | all, with the 8 old descriptions back |
| no-gates | 0159655 | all, without the gates in send-it, prep and cultivate |
| no-stack | 887fc4c | all, without cultivate's `stack` step and CLI help rule |
| redflags | 18667c9 | all, plus an excuses table in send-it ("it is a small change", "I know this tool", …) |
| agents-md | 33836cf + `setups/assflow-agents-md/claude-home/CLAUDE.md` | all, plus an always-loaded CLAUDE.md with the order and the stack signals |

- **Score:** `evals/invocation` reads every transcript (main session and sub-agents) and the
  plan folder the agent wrapper copies out (`agent/prep/`).
  - chain: share of prep, cultivate, tdd, verification-before-completion, code-review called
    (every run here was seed size, where till and soil-test may run inline and plot is skipped).
  - stack: share of ruff, uv, fastapi used (a Skill call, or reading its SKILL.md: fastapi's skill
    ships inside the fastapi package and is not in vendor.lock).
  - help any / help first: `--help` of uv, ruff, pytest read at all / before the tool's first use.

## Results: `instance_mini-api`, 5 runs per arm

| arm | chain | stack | help any | help first | receipts | cost per run |
|---|---|---|---|---|---|---|
| main | 64% | 0% | 7% | 0% | 100% | $0.75 |
| all | 92% | 100% | 100% | 0% | 100% | $0.88 |
| no-desc | 92% | 100% | 100% | 0% | 100% | $0.92 |
| no-gates | 88% | 100% | 100% | 0% | 100% | $0.82 |
| no-stack | 76% | 0% | 0% | 0% | 100% | $0.70 |
| redflags | **100%** | 100% | 100% | 7% | 100% | $1.00 |
| agents-md | **100%** | 100% | 100% | 7% | 100% | $1.37 |

Runs (of 5) that called each skill:

| skill | main | all | no-desc | no-gates | no-stack | redflags | agents-md |
|---|---|---|---|---|---|---|---|
| prep, cultivate, code-review | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| verification-before-completion | 1 | 5 | 5 | 5 | 4 | 5 | 5 |
| tdd | 0 | 3 | 3 | 2 | 0 | 5 | 5 |
| ruff, uv | 0 | 5 | 5 | 5 | 0 | 5 | 5 |
| till, soil-test as Skill calls (seed allows inline) | 0 | 1 | 0 | 0 | 0 | 1 | 5 |

## Results: `instance_mini-api-spec`, 3 runs per arm

| arm | chain | stack | help any | runs calling tdd | runs calling verification | cost per run |
|---|---|---|---|---|---|---|
| main | 67% | 0% | 0% | 0/3 | 1/3 | $0.84 |
| all | **100%** | 100% | 100% | 3/3 | 3/3 | $0.98 |
| no-desc | 87% | 78% | 100% | 1/3 | 3/3 | $0.95 |
| no-gates | 93% | 100% | 100% | 2/3 | 3/3 | $0.94 |

All 12 called prep and cultivate, so the SWE-bench wording alone does not bring back the Best
Book skip.

Total: 48 agent runs (pilot included), $44.40 at Claude Code's list-price estimate, 2–3.5 min each.

## What it shows

| Fix | Effect (measured) | Cost per run | Verdict |
|---|---|---|---|
| cultivate `stack` step (skill signals, CLI help) | stack 0% → 100%, help 0% → 100%, tdd 0/5 → 3/5 | +$0.13 | keep: the biggest win |
| "Call the Skill tool with X" wording | verification 1/5 → 5/5 (also in no-stack: 4/5) | ~$0 | keep |
| send-it excuses table | tdd 3/5 → 5/5, chain 92% → 100% | +$0.12 | add (now on the send-it branch) |
| always-loaded CLAUDE.md block | same as the excuses table, plus till and soil-test as Skill calls 5/5 | +$0.49 | not worth it at seed size; needs a SETUP step in every harness |
| gates | none here: no run skipped a step for a gate to catch | ~+$0.06 | keep as insurance for the Best Book failure; not proven by this test |
| trigger-only descriptions | spec task: chain 87% → 100%, stack 78% → 100%, tdd 1/3 → 3/3 (3 runs) | ~$0 | keep; weak signal, small sample |

Seen while reading the transcripts:
- Headless Claude Code (`claude -p`, 2.1.345) has no todo tool, only `Task` and `TaskStop`, so
  "copy the steps into your todo tool" does nothing there. The receipts and gates carry the order.
- `--help` is read at cultivate's `stack` step, but prep already ran ruff and pytest while
  checking facts, so "help first" stays near 0%. Moving the rule into till would fix that (not
  measured).
- The agents found fastapi's skill inside the installed package
  (`.venv/.../fastapi/.agents/skills/fastapi/SKILL.md`) and named it in the `stack` receipt.

## Limits

- Every run was seed size, so plot, the attack and gate 1's `plot`/`attack` checks never ran.
- The failure that started this (Best Book, 2026-12-13: `prep: done inline (small change, one module
  family)`) did not happen in any of 48 runs, main included. Gates and descriptions target it; this
  test cannot show whether they stop it. A bed-size task would be the next probe.
- 3–5 runs per arm: a one-run difference is noise.

## Reproduce

```
export SCALE_TOOLING=<scale checkout>/v2/tooling     # patch_replay.py for the re-grade
evals/run assflow evals/tasks -i instance_mini-api --assflow <ref> --job inv-<arm>-r<n>
ASSFLOW_CLAUDE_HOME=evals/setups/assflow-agents-md/claude-home evals/run assflow ... # agents-md arm
evals/invocation --arm-from-name evals/jobs/inv-*-r[0-9]       # CONCURRENCY=3 runs 3 trials at once
```
