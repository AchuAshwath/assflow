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
| **ours** | Nothing out there does it, so we wrote it, borrowing with credit. | `till`, `soil-test`, `plot`, `pr`, `staged-review` |

Rules that came from evidence (see `CHANGELOG.md`):
1. **A step is its own skill call, and leaves an artifact the next step needs.** An inline summary of a child skill gets followed instead of the skill.
2. **Every step writes a receipt** to plan.md (`step · skill · command · result · SHA`). The gate reads receipts. No receipt, not done.
3. **A brief to a child thread carries facts, never steps.** A step list in a brief replaces the skill.
4. **A variant is the base plus overrides.** `full-send` = "read send-it and follow it" + the merge.
5. **Small skills** (aim ≤ 120 lines), detail in `references/`, and every skill ends with an
   `## In assflow` footer that matches the map below.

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
| pr | cultivate, human | leaving-pr-comments, staged-review, receiving-code-review |
| staged-review | Engwire Runner, pr (`scripts/self-review`), human | engwire-review, differential-review |

Which vendor skill serves which step, and the stack shelf `plot` picks from:
`skills/cultivate/references/skill-map.md`. Where each comes from: `vendor.lock`.

## Repo

```
skills/        our skills
vendor.lock    every vendor skill: repo, commit, path, licence, linked?, why
scripts/sync   download vendor skills at those commits and link everything
engwire/       set up Engwire to run staged-review when someone asks for your review
```

## Reviews

`staged-review` reviews a pull request in two stages and posts one review. Stage 1 is the normal
review. Stage 2 (security and merge risk) starts only when stage 1 has nothing open. It stops when a
run does not reduce the open findings, and a person takes over.

| Whose pull request | What starts the review |
|---|---|
| A teammate's, when they ask for your review | Engwire. Setup: `engwire/README.md` |
| Your own | the `pr` skill, right after it opens the pull request (`scripts/self-review`) |

## Improving it

One change per skill per PR, backed by evidence from real threads: which step got skipped, and why.
Add a CHANGELOG line with what you expect to change. See `CONTRIBUTING.md`.

## Credits

Theo Browne (tstack: full-send, full-stop, babysit-pr, leaving-pr-comments) · Lauren Tan (pstack:
blast-radius, interrogate, correct, how, why) · Matt Pocock (tdd, grilling, codebase-design,
diagnosing-bugs, code-review) · Jesse Vincent (superpowers) · Trail of Bits · Every (compound
engineering: fresh verifier) · Addy Osmani · Anthropic · Jakub Krehel · Emil Kowalski · Vercel ·
Hamel Husain & Shreya Shankar · Konstantin Tarkus (Engwire: engwire-review). Each vendor skill keeps its own licence (see `vendor.lock`).
