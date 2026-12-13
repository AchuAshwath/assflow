---
name: cultivate
description: Use when the user says "cultivate" ("cultivate it", "/cultivate", "cultivate <plan path>"), says go to build an approved prep plan, or when send-it calls it. Not for small edits made during a normal conversation.
---

# cultivate

Grow what prep laid out, and prove it grew. cultivate builds from plan.md; it does not decide what to build. Never merge.

**First:** copy steps 0–6 into your todo tool. After each step, append its receipt to plan.md `## Receipts` (`../send-it/references/receipts.md`) in the same shell call as the step's last command, not in a call of its own. No receipt = not done. A skip is a receipt with a reason this skill allows. At bed and field size, "call the Skill tool with `X`" means exactly that, and the receipt's skill field is `X`; an `inline` receipt does not count.

**Gates.** Before each step, check that every earlier step has its receipt: `grep -E '^- (entry|stack|slice [0-9]+|wrong versions|prove|code-review|scope) · ' <plan>` lists them. One missing → go back and run it, then continue. Never write a receipt for a step that did not run.

**Context:** every tool call re-reads the whole conversation, so make fewer, fuller calls. Batch reads into one command, keep test output to failures (`-q`), and never run a command again just to see its output.

**Modes:** attended (default, the human is here: one stop at step 5) · unattended (send-it called you: no stop, the before/after goes in the PR body).

0. **Entry.** plan.md status is approved or `auto`, `Needed` is empty, and prep's receipts are there (`till`, `soil-test`, and above seed `plot` and `attack`) — else call the Skill tool with `prep`, name what is missing, and stop. Fresh branch from the plan's base. Other work in flight: call the Skill tool with `using-git-worktrees`. Code moved since the plan's Synced SHA in its places → re-run the plan's re-check commands; a fact now wrong → back to prep with the evidence.
   Leaves: receipt `entry`.
1. **Stack, then tests, then code.**
   - **Stack first.** Take the skills in plan.md `Skills for cultivate`, add every skill whose signal matches in `references/skill-map.md` §Stack skills (the repo's config, or the files in Places touched), and call the Skill tool once per skill (a `read-only` one: read its SKILL.md). A matching signal is not optional.
   - **CLI help before use.** For each command-line tool the build will run (`uv`, `ruff`, `pytest`, `npm` scripts, `alembic`, `gh`, …), read `<tool> --help` and the subcommand's `--help`, and the repo's settings for it (`pyproject.toml`, `package.json` scripts, pre-commit), before its first use. What you remember about a tool is a guess; its help text and the repo's settings are the source.
   - Receipt: `stack · <skills> · <one rule you take from each skill; the flag or setting you took from each tool's help> · <sha>`. No signal matches → `stack · none · <why>`.

   Then write every test-list row as a test at the plan's `Test at` seam; call the Skill tool with `tdd` for how to write a good test. Input range rows (parsers, money, converters): call the Skill tool with `property-based-testing`. Run them all once: each fails for the right reason. Commit. Then write the code and run the related tests once to green. Commit. Order and commit rules: `references/slices.md`.
   - Areas with `depends on: -` between them: build each area in its own frontier-tier sub-agent, all started in one message (`references/slices.md` §Parallel areas).
   Leaves: receipt `stack`, then receipt `slice <n>` per area with its red SHA and green SHA.
2. **Wrong versions.** With the real code in place, one script deletes each added guard line in turn and adds 1–3 plausible mistakes the test list does not name; each must turn a test red (`references/test-list.md` §Wrong versions). A survivor = a new row, its test and its fix.
   Leaves: receipt `wrong versions · <n> tried, <n> red` and the table.
3. **Prove.** Call the Skill tool with `verification-before-completion` with the proof for the plan's Kind (`references/proof-kinds.md`). Run the full test suite here, once. Paste real output. "Inconclusive is not a pass."
   - A browser click-through that follows written steps and reports what each page shows: a flash-tier sub-agent does the clicking; you judge the result against the plan.
   Leaves: receipt `prove`.
4. **Review.** One reviewer sub-agent on the frontier tier (`../send-it/references/tiers.yaml`; pass `model` and `effort`, `high` when plan.md `Risk:` is not `none`). It calls the Skill tool with `code-review` with its level named in the call (`medium`; `high` when `Risk:` is not `none`), gets the diff as `<base SHA>..<head SHA>` and the plan path, not pasted diff text, starts no sub-agents of its own, and **edits nothing**. Its brief asks for:
   - the diff against plan.md as the spec: every "done when" and test row met; any behaviour outside "Places touched";
   - correctness and the edge rows the plan may still miss;
   - `Risk:` is not `none`: security too: input length caps, NUL bytes, CSRF, Unicode in ids, auth checked before input is read;
   - the PR body draft and changed comments, read as claims;
   - plan.md Decisions as settled: raise one only with a fact the plan did not have.

   UI diff: after it returns, read `<skills folder>/interface-review/SKILL.md` and follow it (model cannot call it). Seed size: the reviewer at `medium`, and 1–2 wrong versions.
   Fix the real findings in one pass, say why you skip the rest, then re-run step 3.
   Leaves: receipt `code-review` naming its tier and model.
5. **Show.** The before/after with real values. Attended: stop for OK.
   Leaves: receipt `scope` with the reviewer's answer on behaviour outside "Places touched".
6. **Ship.** Call the Skill tool with `pr`. Needs: fresh receipts 0–5, `stack` included (a prove or review receipt is stale if product code changed after its SHA — redo it).
   Leaves: receipt `pr` with the PR URL.

Review comments later: call the Skill tool with `receiving-code-review`. A human correction: read `<skills folder>/correct/SKILL.md` (pstack) and turn it into the cheapest check that fails on it.

## Stop states

| State | Report |
|---|---|
| **Ready** | PR URL, head SHA, the receipts |
| **Waiting** | the step-5 stop, or a decision only the human can make, with your pick |
| **Blocked** | the blocker, what you tried |
| **Back to prep** | the plan fact that broke, with the evidence |

## In assflow

Called by: send-it, human · Uses: prep, using-git-worktrees, stack skills (skill map), tdd, property-based-testing, verification-before-completion, code-review, interface-review, pr, receiving-code-review, correct · Next: return the PR URL to the caller (send-it goes on to watch it); attended, tell the human the PR is open.
