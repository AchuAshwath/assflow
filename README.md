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

## The idea: the engineer is the gardener

Writing code is cheap now. A model writes in seconds what took an engineer fifteen minutes, and it
can read a whole codebase. What is still scarce is judgement: which questions to ask before saying
"done", and what the agent keeps in its context when it decides.

So the engineer is the gardener. The gardener picks the plants (the stack), arranges them (which
file goes where, which pattern a feature follows) and sets the pattern. Agents keep the garden and
grow it along that pattern. When something new needs a new pattern, the gardener designs it and
writes it into the repo's `AGENTS.md`, and the agents follow it from then on.

Skills are the gardener's experience, written once:

1. **Say less.** The human should not repeat good practice every time. The agent looks it up.
2. **Nudge, don't order.** A skill is a conscience, not a manual: short, always present, and it
   asks the question the agent would not ask on its own (regression, edge cases, who else reads
   this, performance, security, latency).
3. **Spend well.** Context, tokens and time are the budget. A strong model looks first and judges
   last; cheaper models build in between, in parallel; programs check what a program can check.

Prep means preparing, not planning: understand the scope, then decide which tools it needs and make
them ready. A long plan document is not the goal.

The skills below are being rewritten around this idea. Notes for the rewrite, one idea per row:
`rethink/ideas.csv` (columns: id, theme, idea, why_or_example, source, status).

## Install

Point your agent (Claude Code, Codex, Cursor, OpenCode, T3 Code…) at this repo and say:

> Set up github.com/AchuAshwath/assflow for yourself. Follow SETUP.md.

It clones the repo, fetches the vendor skills at pinned commits, and **links** them into your
harness's skills folder. Update = `git pull && scripts/sync`.

## How it is built

Three kinds of skill:

| Kind | What it is | Examples |
|---|---|---|
| **vendor** | A great author already wrote the method. Used as-is, under its original name, pinned in `vendor.lock`. Never copied. An **add-on** in `vendor-extend/<name>/` is appended at sync, under `## In assflow`; delete the folder to drop it. | `tdd` (Matt Pocock), `babysit-pr` (Theo), `verification-before-completion` (superpowers) |
| **glue** | Our order of steps. One named skill per step, no method inside. | `send-it`, `full-send`, `prep`, `cultivate` |
| **ours** | Nothing out there does it, so we wrote it, borrowing with credit. | `till`, `soil-test`, `plot`, `pr` |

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
| pr | cultivate, human | leaving-pr-comments |

Which vendor skill serves which step, and the stack shelf `plot` picks from:
`skills/cultivate/references/skill-map.md`. Where each comes from: `vendor.lock`.

## Repo

```
skills/        our skills
output-styles/ how replies are written (always on, not a skill; SETUP.md §5 links it)
vendor.lock    every vendor skill: repo, commit, path, licence, linked?, why
scripts/sync   download vendor skills at those commits and link everything
vendor-extend/ add-ons appended to a vendor skill at sync (babysit-pr: self review)
skills/send-it/references/tiers.yaml  the one file that names models: preferred model + effort per tier
```

## Improving it

One change per skill per PR, backed by evidence from real threads: which step got skipped, and why.
Add a CHANGELOG line with what you expect to change. See `CONTRIBUTING.md`.

## Credits

Theo Browne (tstack: full-send, full-stop, babysit-pr, leaving-pr-comments) · Lauren Tan (pstack:
blast-radius, interrogate, correct, how, why) · Matt Pocock (tdd, grilling, codebase-design,
diagnosing-bugs, code-review) · Jesse Vincent (superpowers) · Trail of Bits · Every (compound
engineering: fresh verifier) · Addy Osmani · Anthropic · Jakub Krehel · Emil Kowalski · Vercel ·
Hamel Husain & Shreya Shankar. Each vendor skill keeps its own licence (see `vendor.lock`).
