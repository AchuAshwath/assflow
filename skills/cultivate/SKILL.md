---
name: cultivate
description: Builds an approved prep plan and opens the pull request - checks the plan still holds, builds in red-to-green slices (a test commit, then a fix commit), proves it with evidence run in this session, reviews the diff, checks scope, shows the before/after, and opens the PR with the pr skill without merging. Use only when the user says "cultivate" ("cultivate it", "/cultivate"), says go to build a prep plan that is approved, or when send-it calls it. Not for small edits made during a normal conversation.
---

# cultivate

Grow what prep laid out, and prove it grew. cultivate builds from plan.md; it does not decide what to build. Never merge.

**First:** copy steps 0–6 into your todo tool. After each step, append its receipt to plan.md `## Receipts` (`../send-it/references/receipts.md`). No receipt = not done. A skip is a receipt with a reason this skill allows. At bed and field size, "use the `X` skill" means a Skill tool call, and the receipt's skill field is `X`; an `inline` receipt does not count.

**Modes:** attended (default, the human is here: one stop at step 5) · unattended (send-it called you: no stop, the before/after goes in the PR body).

0. **Entry.** plan.md status is approved or `auto`, and `Needed` is empty — else use the `prep` skill and stop. Fresh branch from the plan's base. Other work in flight: use the `using-git-worktrees` skill. Code moved since the plan's Synced SHA in its places → re-run the plan's re-check commands; a fact now wrong → back to prep with the evidence.
   Leaves: receipt `entry`.
1. **Slices.** For each test-list row, use the `tdd` skill at the plan's `Test at` seam. Input range rows (parsers, money, converters): use the `property-based-testing` skill. Commit rules: `references/slices.md`.
   - Slices in different areas with `depends on: -`: build each area in its own frontier-tier sub-agent, all started in one message (`references/slices.md` §Parallel areas). Slices in one area stay in order.
   Leaves: one receipt per row with its red SHA and green SHA.
2. **Wrong versions.** With the real code in place, try 2–5 plausible mistakes; each must turn a test red (`references/test-list.md` §Wrong versions). A survivor = one more slice.
   Leaves: receipt `wrong versions · <n> tried, <n> red` and the table.
3. **Prove.** Use the `verification-before-completion` skill with the proof for the plan's Kind (`references/proof-kinds.md`). Paste real output. "Inconclusive is not a pass."
   - A browser click-through that follows written steps and reports what each page shows: a flash-tier sub-agent does the clicking; you judge the result against the plan.
   Leaves: receipt `prove`.
4. **Review.** Start these sub-agents in one message, so they run at the same time on the same diff. Tiers: `../send-it/references/tiers.yaml` (pass `model` and `effort` to each). Give each the diff as `<base SHA>..<head SHA>` and the plan path, not pasted diff text. Each one uses its skill, reports findings, and **edits nothing**:
   - `code-review` skill with its level named in the call (`medium`; `high` when plan.md `Risk:` is not `none`), so it does not reuse a level typed earlier: frontier tier. Deep tier when plan.md `Risk:` is not `none`.
   - `spec-review` skill against `origin/<base>` with plan.md as the spec: everyday tier.
   - `simplify` skill, report only: everyday tier.
   - plan.md `Risk:` is not `none`: also the `differential-review` skill and a fresh verifier briefed from `../soil-test/references/verifier-brief.md`, both deep tier.
   - Seed size: `code-review` only; `spec-review` and `simplify` get a skip receipt. Wrong versions: 1–2. Scope still runs.
   - UI diff: after they return, read `<skills folder>/interface-review/SKILL.md` and follow it (model cannot call it).
   When all have returned: fix the real findings in one pass (two findings on the same line: take the one that keeps the plan's behaviour), say why you skip the rest, then re-run step 3.
   Leaves: one receipt per review, each naming its tier and model.
5. **Scope + show.** Read the whole diff against "Places touched"; unplanned hunks move to a follow-up. Then the before/after with real values. Attended: stop for OK.
   Leaves: receipt `scope`.
6. **Ship.** Use the `pr` skill. Needs: fresh receipts 0–5 (a prove or review receipt is stale if product code changed after its SHA — redo it).
   Leaves: receipt `pr` with the PR URL.

Review comments later: use the `receiving-code-review` skill. A human correction: read `<skills folder>/correct/SKILL.md` (pstack) and turn it into the cheapest check that fails on it.

## Stop states

| State | Report |
|---|---|
| **Ready** | PR URL, head SHA, the receipts |
| **Waiting** | the step-5 stop, or a decision only the human can make, with your pick |
| **Blocked** | the blocker, what you tried |
| **Back to prep** | the plan fact that broke, with the evidence |

## In assflow

Called by: send-it, human · Uses: prep, using-git-worktrees, tdd, property-based-testing, verification-before-completion, code-review, spec-review, simplify, differential-review, interface-review, pr, receiving-code-review, correct · Next: return the PR URL to the caller (send-it goes on to watch it); attended, tell the human the PR is open.
