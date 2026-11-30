# assflow

A small set of agent skills that takes a task from "here is the problem" to a pull request that is
proven, reviewed and watched until it is ready — built mostly from the best skills other people wrote.

```
send it: fix the discount rounding on /orders
   │
   ├─ prep ──── till → soil-test → plot          plan.md (facts checked, plan attacked)
   ├─ cultivate ─ tdd per slice → wrong versions → verification-before-completion
   │              → code-review → spec-review → simplify → pr
   ├─ babysit-pr  CI, review bots, comments
   └─ gate        receipts fresh · checks green · findings answered · mergeable → report
```

## Install

Point your agent (Claude Code, Codex, Cursor, OpenCode, T3 Code…) at this repo and say:

> Set up github.com/AchuAshwath/assflow for yourself. Follow SETUP.md.

It clones the repo, fetches the vendor skills at pinned commits, and **links** them into your
harness's skills folder. Update = `git pull && scripts/sync`.

## How it is built

Three kinds of skill:

| Kind | What it is | Examples |
|---|---|---|
| **vendor** | A great author already wrote the method. Used as-is, under its original name, pinned in `vendor.lock`. Never copied. | `tdd` (Matt Pocock), `babysit-pr` (Theo), `verification-before-completion` (superpowers) |
| **glue** | Our order of steps. One named skill per step, no method inside. | `send-it`, `full-send`, `prep`, `cultivate` |
| **ours** | Nothing out there does it, so we wrote it, borrowing with credit. | `till`, `soil-test`, `plot`, `pr` |

Rules that came from evidence (see `evals/` and `CHANGELOG.md`):
1. **A step is its own skill call, and leaves an artifact the next step needs.** An inline summary of a child skill gets followed instead of the skill.
2. **Every step writes a receipt** to plan.md (`step · skill · command · result · SHA`). The gate reads receipts. No receipt, not done.
3. **A brief to a child thread carries facts, never steps.** A step list in a brief replaces the skill.
4. **A variant is the base plus overrides.** `full-send` = "read send-it and follow it" + the merge.
5. **Small skills** (aim ≤ 120 lines), detail in `references/`, and every skill ends with an
   `## In assflow` footer that `scripts/check` matches against the map below.

## Map

| Skill | Called by | Uses |
|---|---|---|
| send-it | human, full-send | prep, cultivate, babysit-pr |
| full-send | human | send-it |
| prep | human, send-it | till, soil-test, plot, diagnosing-bugs, systematic-debugging, grilling, how, why |
| till | prep, human | none |
| soil-test | prep, plot, human | none |
| plot | prep, human | soil-test, api-and-interface-design, deprecation-and-migration, threat-model |
| cultivate | send-it, human | prep, using-git-worktrees, tdd, property-based-testing, verification-before-completion, code-review, spec-review, simplify, differential-review, interface-review, pr, receiving-code-review, correct |
| pr | cultivate, human | leaving-pr-comments |

Which vendor skill serves which step, and the stack shelf `plot` picks from:
`skills/cultivate/references/skill-map.md`. Where each comes from: `vendor.lock`.

## Repo

```
skills/        ours + glue (8 skills)
vendor.lock    every vendor skill: repo, commit, path, licence, linked?, visibility, why
scripts/sync   fetch vendor at the locked commits, link everything (never deletes a real folder)
scripts/check  lint: names, sizes, footers vs this map, no absolute paths, lock format
evals/         how we measure whether the skills are followed, and the weekly log
profile/       personal: the owner's output style (not part of the skills)
debate/        the design debate that produced this layout
```

## Improving it

One change per skill per week, each backed by evidence:
1. Run `evals/funnel.py` (which skills real sessions called, in order) and read receipts in recent plan.md files.
2. Find the step that is skipped or wrong most often. Change only that.
3. `scripts/check`, then a fixture run (`evals/README.md`).
4. Add a CHANGELOG line with the before/after numbers.

## Credits

Theo Browne (tstack: full-send, full-stop, babysit-pr, leaving-pr-comments) · Lauren Tan (pstack:
blast-radius, interrogate, correct, how, why) · Matt Pocock (tdd, grilling, codebase-design,
diagnosing-bugs, code-review) · Jesse Vincent (superpowers) · Trail of Bits · Every (compound
engineering: fresh verifier) · Addy Osmani · Anthropic · Jakub Krehel · Emil Kowalski · Vercel ·
Hamel Husain & Shreya Shankar. Each vendor skill keeps its own licence (see `vendor.lock`).
