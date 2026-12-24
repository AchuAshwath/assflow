# assflow

A small set of agent skills that takes a task from "here is the problem" to a pull request you can
decide on in a minute, or to merged.

| You say | What happens |
|---|---|
| `prep this` | It gets ready, shows you what it found and recommends, and waits for your go |
| `send it: fix the discount rounding on /orders` | The same without the stop, all the way to an open pull request |
| `/full-send` | `send it`, and it merges too, if the repo allows it and it is safe |
| `look around` | It looks over the whole repo with no task in hand and tells you what you have stopped noticing |

```mermaid
flowchart LR
    P[prep<br/>understand, make a tool<br/>that shows the truth] --> B[build<br/>small steps,<br/>the tool leads] --> V[verify<br/>use it, try to<br/>prove it wrong] --> R[pr<br/>pictures first,<br/>honest about risk] --> S[self-review<br/>fresh eyes on<br/>the whole change] --> W[babysit-pr<br/>checks and<br/>comments] --> M{{merge<br/>yours, or full-send}}
    B -. an assumption was wrong .-> P
    V -. found something .-> B
    S -. saw something .-> B
    R -. what it learned,<br/>for the next task .-> P
```

## The idea: the engineer is the gardener

Writing code is cheap now. What is still scarce is judgement: which questions to ask before saying
"done", and what the agent has in mind when it decides. So the engineer is the gardener, and the
skills are the gardener's experience, written once.

| In the garden | Skill | What it reminds the agent of |
|---|---|---|
| Know the ground and bring the right tools | `prep` | Question the request, follow the effects, have a program that shows where things break |
| Plant a little at a time | `build` | Let that program lead, add as little as you can, ask the right question for what you touch |
| Walk the garden and look | `verify` | Passing tests are where it starts; use the thing and try to prove it wrong |
| Show the gardener | `pr` | A reviewer has one minute; let them see it, and be straight about the risk |
| Ask someone who didn't plant it | `self-review` | The story is told well, so doubt it; step back from the lines, go and see, and say it on the pull request |
| Tend it until it takes | `babysit-pr` | Checks, comments and conflicts, until it is ready |
| Stroll through with nothing to do | `look-around` | What blocks nobody goes unseen: many names for one thing, no way to check what matters |

### How a skill is written

A skill is a friend who reminds you, not a manual that instructs you.

- **Say only what the model can't know or tends to forget.** It knows how to write code. Leave the how to it.
- **Plain words that hold in any repo.** No evidence, history, issue numbers or samples from one repo. Those go in the changelog and the pull request.
- **Open another skill only when stuck.** `build` names the skills on the shelf beside the question they help with.
- **Every skill knows where it sits**, and ends by saying where to go next.

## Install

Point your agent (Claude Code, Codex, Cursor, OpenCode, T3 Code…) at this repo and say:

> Set up github.com/AchuAshwath/assflow for yourself. Follow SETUP.md.

It clones the repo, fetches the vendor skills at pinned commits, and **links** them into your
harness's skills folder. Update = `git pull && scripts/sync`.

### Only what an agent may pick is listed

Every listed skill costs context in every session, in every harness. So each vendor skill has a
`tier` in `vendor.lock`, and sync turns it into plain files that Claude Code, Codex, Antigravity,
Cursor and Grok Build all read the same way:

| Tier | Listed for agents | Who starts it | Example |
|---|---|---|---|
| `auto` | yes | an agent on its own, or you | `prep`, `grilling`, `diagnosing-bugs` |
| `human` | no (hidden by `disable-model-invocation` and `agents/openai.yaml`) | only you: `/name` or `$name` | `council`, `engwire-review`, pstack |
| `shelf` | no; one line in the `more-skills` skill | an agent when a task needs it, or when you name it | `gsap-react`, `shadcn`, `threat-model` |
| `off` | no | nobody | `tstack-full-send` |

To move a skill, change its tier and run `scripts/sync`. It ends with `scripts/flow budget`, which
fails on anything that drifted: a folder sync did not make, a stale catalog, a skill that is not
hidden in every harness, or a Claude-only override.

## How it is built

| Kind | What it is | Examples |
|---|---|---|
| **ours** | Short readings, in `skills/` | `prep`, `build`, `verify`, `pr`, `self-review`, `send-it`, `full-send`, `look-around` |
| **vendor** | A great author already wrote the method. Used as it is, under its own name, pinned in `vendor.lock`, never copied. An add-on in `vendor-extend/<name>/` is appended at sync. | `babysit-pr` (Theo), `diagnosing-bugs` (Matt Pocock), `frontend-design` (Anthropic) |

```
skills/         our skills
output-styles/  how replies are written (always on, not a skill; SETUP.md §4 links it)
vendor.lock     every vendor skill: repo, commit, path, licence, tier, why
vendor-extend/  add-ons appended to a vendor skill at sync (none today)
scripts/sync    fetch vendor skills at those commits and link each by its tier
scripts/flow    check that the skills hold together, trace an agent's path, or measure what each harness lists
```

## Improving it

Use it on real work. When a skill was wrong, or one was missing, the agent tells you at the end.
Change the words, see whether it helps, and add a CHANGELOG line. See `CONTRIBUTING.md`.

## Credits

Theo Browne (tstack: every skill) · Lauren Tan (pstack: every skill) · Matt Pocock (grilling, codebase-design,
diagnosing-bugs, code-review) · Jesse Vincent (superpowers) · Trail of Bits · Every (compound
engineering: fresh verifier) · Addy Osmani · Anthropic · Jakub Krehel · Emil Kowalski · Vercel ·
Hamel Husain & Shreya Shankar. Each vendor skill keeps its own licence (see `vendor.lock`).
