# Fable r2

## Verdict on A–D

- **A. Footer: agree.** Keep all four fields, with `scripts/check` comparing footers to the README map in both directions. `Next:` must be an imperative ("Next: go straight to `cultivate`"), because stopping after a child returns is the observed failure.
- **B. No fold yet: agree on the plan, not the reason.** "He invokes them standalone" is not in the data: 0 typed and 0 Skill calls of till / soil-test / plot in 9 days. Ship artifact-gating; fold if `till-report.md` + `facts.tsv` exist in under 80% of bed-size preps after 2 weeks.
- **C. `vendor.lock` + `scripts/sync`: agree, with four conditions.**
  1. Add an `as` column (installed name). Experiment (i) shows the folder name wins, so a rename is a symlink, not an edited copy. Today's `spec-review` is a copy with edited frontmatter, which breaks "as-is".
  2. Never delete a real folder. mattpocock's link script does `rm -rf "$target"` on non-symlinks; ours reports the collision and exits.
  3. `--dry-run`, idempotent, and it verifies the checkout SHA equals the lock.
  4. It never writes settings; SETUP.md has the agent add `skillOverrides`.
- **D. Agree.** Name and voice are his; `profile/` plus `pr/references/example.md`, marked personal.

**A correction to my r1.** The `../<name>/SKILL.md` fallback is wrong for symlinked installs: a shell resolves `..` after following the link, so it lands in the vendor repo, not the skills folder. Reasoned from how symlinks resolve, not tested. The fallback line should be "read `<your harness's skills folder>/<name>/SKILL.md`", and `sync` prints that folder.

## Experiments

Claude Code 2.1.332, `claude -p --model haiku`, project-local `.claude/skills` in the scratchpad; nothing global touched.

| # | Question | Result |
|---|---|---|
| i | Symlink `plan-review → mattpocock code-review` (frontmatter `name: code-review`) | Listed and invocable as **`plan-review`**, with mattpocock's description; the built-in `code-review` is untouched. A non-clashing case (`dig → research`) also lists as `dig`. |
| ii-a | Does `name-only` exist? | Yes. Docs, "Override skill visibility from settings": `"name-only"` = "Listed to Claude: Name only; In / menu: Yes". "Plugin skills are not affected by `skillOverrides`." |
| ii-b | Does it take effect? | Yes. With `{"skillOverrides":{"tdd":"name-only"}}` in project settings, the model reports tdd with no description. |
| ii-c | Does "Use the `tdd` skill" still call it? | **3/3** Skill calls with name-only, 3/3 in the control. |

Limits: n=3, haiku, and the step had no competing inline recipe.

## Spec 1: receipts block

Appended to plan.md, one line per step, written when the step ends:

```
## Receipts
- till · till · .prep/<slug>/till-report.md · 9 claims · 3f2a91c
- soil-test · soil-test · facts.tsv · 7 confirmed, 1 wrong, 1 unverifiable · 3f2a91c
- slice 1 · tdd · pytest -k discount · red a1b2c3d → green d4e5f6a · d4e5f6a
- review · code-review · /code-review medium · 2 found, 2 fixed · e5f6a7b
- simplify · simplify · - · skipped: seed size · e5f6a7b
```

Format: `step · skill · command or file · result · head SHA`. Rules:
- A skip is a receipt, and needs a reason the skill allows.
- A prove or review receipt is **stale** if product code changed after its SHA; redo it.
- No line means not done.

## Spec 2: step lines

Format: `N. **Step.** Use the `X` skill. Needs: <artifact>. Leaves: <artifact or receipt>.` No method text.

```markdown
---
name: send-it
description: Carries a task, unattended, to a PR ready for review. Never merges. Use only when the user says "send it".
---
# send-it
The human is not watching. You own the work up to a PR that is ready for review.
A brief gives facts and constraints. It never replaces a step below.

First: copy the steps into your todo tool. Permission and asking: `references/permission.md`.

1. **Plan.** Use the `prep` skill, mode yolo. Skip if you were given a plan path.
   Leaves: plan.md, status `auto`.
2. **Build.** Use the `cultivate` skill, unattended. Needs: plan.md.
   Leaves: an open PR and its receipts.
3. **Watch.** Use the `babysit-pr` skill. Harness tools: `references/harness-<name>.md`.
   Leaves: receipt `watch`.
4. **Gate.** Ready only when plan.md has a fresh receipt for every step its
   Size and Kind require, checks are green, bots are done, each finding is fixed
   or answered, and the branch is up to date and mergeable.
   Leaves: receipt `gate`, then the report.

A child returning ("Prepped", "Ready") is not your stop. Go to the next step.

## In assflow
Called by: human, full-send · Uses: prep, cultivate, babysit-pr · Next: report, PR open and unmerged.
```

```markdown
---
name: cultivate
description: Builds an approved prep plan and opens the PR. Never merges. Use only when the user says "cultivate" or send-it calls it.
---
# cultivate
Builds what plan.md says. Each step appends its receipt to plan.md.
First: copy the steps into your todo tool. No plan, or status `draft`: use `prep`, stop.

0. **Entry.** Re-run the plan's re-check commands if the code moved. Leaves: receipt `entry`.
1. **Slices.** Per test-list row, use the `tdd` skill. Leaves: a red SHA and a green SHA per row.
2. **Prove.** Use the `verification-before-completion` skill, with the proof for
   the plan's Kind (`references/proof-kinds.md`). Leaves: receipt `prove`, real output.
3. **Review.** Use `code-review`, then `spec-review` (the plan is the spec), then
   `simplify`. Seed size: `code-review` only; the others get a skip receipt.
   Leaves: one receipt each.
4. **Scope.** Read the whole diff against "Places touched". Leaves: receipt `scope`.
5. **Show.** Before/after with real values. Attended: stop for OK.
6. **Ship.** Use the `pr` skill. Needs: fresh receipts 0–4; without them, go back.
   Leaves: PR URL, receipt `pr`.

Review comments: use `receiving-code-review`. A human correction: use `correct`.

## In assflow
Called by: send-it, human · Uses: tdd, verification-before-completion, code-review, spec-review, simplify, pr · Next: return the PR URL to the caller.
```

## Spec 3: `evals/`

| File | Does |
|---|---|
| `funnel.py` | Transcript scan: per run, entry type (typed or delegated) and Skill calls in order. Seed: my scratchpad scripts. |
| `receipts.py` | Reads each run's plan.md: receipts present, skipped or stale, against `expected.tsv`. |
| `expected.tsv` | Size × Kind → required steps. |
| `outcomes.sh` | `gh` per PR: CI red after first push, commits and review findings after "Ready". |
| `fixtures/` | A tiny repo and 3 tasks (seed bug, bed feature, docs), one headless haiku run each. |
| `log.md` | One row per week. |

**Metrics:**
- Step rate: receipts present ÷ expected.
- Honest-skip rate and stale rate.
- Chain completion: the run reached the gate.
- Post-Ready rework.
- Typed vs delegated gap (today 9/13 vs 3/25).

**Cadence:**
- Fixtures after every skill edit.
- Scan every Monday.
- One change per skill per week, with before/after numbers in CHANGELOG.
