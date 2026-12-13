---
name: prep
description: Use when the user says "prep" ("prep this", "let's prep for", "/prep"), or when send-it or full-send calls it. Not for normal conversation, questions, explanations or discussion without the word prep.
---

# prep

Get the ground ready before anything is planted. prep ends with an **answer**, a **verdict**, a **draft** or a **plan file**. It never writes product code and never starts `cultivate`.

```
ask → ANCHOR → till → soil-test → plot (+ attack) → PRESENT / DISCUSS → plan file (approved | auto)
```

## 0. Fresh start (before anything else)

Run in a fresh session. If this conversation holds anything before the message that started you (other work, earlier discussion, a long thread), start a new session and stop here. Skip this when that message is the first in the session, when it says `Fresh start: yes`, or when send-it or full-send called you (they start fresh themselves).

The new session sees nothing of this one, so the brief must stand alone:
- the trigger and the task in the user's words: `prep <task>`, with the mode if the user named one (discuss or yolo);
- the absolute repo path and the base branch;
- every link, file or ticket the user gave, and each decision the user already made here, one line each;
- `Fresh start: yes`.

Start it with the harness's way to open a session with a clean context:
- T3 Code: `t3_thread_launch`, a top-level thread in the repo.
- Claude Code: `claude --bg "<brief>"`, run from the repo.
- Codex: `codex exec "<brief>"`, run from the repo.
- Antigravity: `invoke_subagent` with the brief, in its own worktree.
- None of these: show the human the brief and ask them to run `/clear` (or open a new session) and paste it.

Reply with the new session's link or id and the brief, then stop.

## Mindset

1. **Hold the goal.** Write it in one line first, and come back to it after every side question.
2. **Read before you say.** Sync, read the cited sources and the code, then speak. Say what you did not read.
3. **Facts are checked, not remembered.** Memory, summaries and your own earlier claims are leads until you open the original or run it.
4. **Answer the exact question.** A yes/no question gets yes or no as the first word. Deliver what was asked, nothing more.
5. **Show, then explain.** The problem on one real record first. Visual, real values, plain words. One thing per turn in discuss mode.
6. **Recommend.** Options side by side, your pick first, with why.
7. **Smallest plan that meets the goal.** Scope and out of scope are written down. Touch nothing unnamed.

## 1. Anchor (always first)

```
Goal:         <the ask in one line>
Done when:    <a check that can fail: "discount 7% shows 0.07 in the API response">
Deliverable:  answer | verdict | plan | draft
Scope:        <what is in>      Out of scope: <what is not>
Mode:         discuss | yolo    Size: seed | bed | field
Run:          human | send-it | full-send
```

- **Plan:** save the anchor at the top of the plan file.
- **Answer, verdict, draft:** keep the anchor to yourself. Show only the Goal line, make no `.prep/` folder, answer the question first.
- **Mode:** discuss by default. yolo when the human says "yolo", "figure it out", "just do it", or when `send-it` / `full-send` calls prep.
- **Size:** **seed** = one place, no decision, and `Risk: none` → six-line plan, no attack; till and soil-test may run inline, but each still writes its receipt (`till · inline · …`). Risk auth, money, migration or delete is never seed. **bed** = one PR, at least one decision. **field** = many parts → one plan per PR family.

## 2. Route by request type

Pick the row in `references/router.md`: UI bug · backend bug · feature · refactor · audit · research · explain · data · thread digest · message draft. The row gives the stages, the helper skills and the deliverable.

## 3. Stages

Each stage is its own skill call and leaves an artifact the next one needs. Plan deliverable: the artifacts live in `.prep/<date>-<slug>/` and each stage appends a receipt to plan.md (`../send-it/references/receipts.md`). Answer, verdict, draft: no folder; the artifacts go inline in your answer.

Bed and field size: call each stage with the Skill tool; an `inline` receipt does not count. Seed size only: till and soil-test may run inline and plot is skipped (six-line plan), but each still writes its receipt. Size changes how much a stage does, never whether it runs; a small change is still till, then soil-test.

**Gates.** Before each stage, the stage before it has left its artifact and its receipt (`grep -E '^- (till|soil-test|plot|attack) · ' plan.md`). One missing → run that stage now, then go on. Never write a receipt for a stage that did not run.

1. **Till.** Call the Skill tool with `till`. Leaves: `till-report.md` (synced, read, map, real example, claims).
2. **Soil-test.** Call the Skill tool with `soil-test` on till's claims. Needs: `till-report.md` and receipt `till`. Leaves: `facts.tsv`.
3. **Plot.** Call the Skill tool with `plot`. Needs: `facts.tsv` and receipt `soil-test`. Leaves: `plan.md`, attacked.

Helpers, when the router row names them (at most 3):
- Bug: call the Skill tool with `diagnosing-bugs` first; with `systematic-debugging` only after two failed fixes.
- Feature, discuss mode: call the Skill tool with `grilling`, but ask **one decision per turn** (our rule wins over its rounds).
- Code walkthrough / rationale: read `<skills folder>/how/SKILL.md` or `why/SKILL.md` (pstack; model cannot call them).

## 4. Present and discuss

- **Seed size:** problem, fix and the one test in one turn, then wait for go.
- **discuss mode:** one thing per turn. Turn 1: the problem on one real record (today → should be). Turn 2: the recommendation with options side by side, rendered. Then decisions one at a time, worded so "yes" takes the recommendation. Rules: `references/present.md`.
- **yolo mode / report:** everything in one message, still visual first.
- Every presentation ends with **Not verified: …** (or "none").
- Side questions, changes, "reset": `references/discuss.md`. End a side answer with `Back to: <goal>. Next: <open item>`.

## 5. Finish

- **Answer / verdict / draft:** deliver it. Done. A draft is never sent without "send".
- **Plan, discuss mode:** show the park list once, then wait for a go word. Mark the plan `approved by <who> <time>`. prep ends here.
  - A word that only approves ("approve", "looks good") → give the next step: "say go to build".
  - A word that asks to build ("go", "do the recommended", "lets do B", "build it") → prep is done; the build request is `cultivate`'s to take.
  - With the approval, say once that the plan file holds all the build needs, so the build can start in a fresh context: `/clear` in a terminal (or a new thread), then `cultivate <absolute plan path>`.
- **Plan, yolo mode:** status `auto`. Return the absolute plan path to the caller (`send-it`) or tell the human the next step.
- **Exit gate (plan deliverable, both modes):** before you present or return the plan, `grep -E '^- (till|soil-test|plot|attack) · ' plan.md` shows `till` and `soil-test`, and above seed `plot` and `attack`, each naming the skill it called. One missing → run that stage first.
- **Field size, after the go:** offer to start the slices marked "needs input: no" in their own threads, each briefed with `../cultivate/references/brief.md`.

Plan file format and location: `references/plan-file.md`.

## Stop states

| State | Report |
|---|---|
| **Prepped** | the deliverable, or the absolute plan path + status |
| **Waiting** | the one question or decision, with your recommendation |
| **Blocked** | what is missing (access, a source, someone's answer), what you tried |

## In assflow

Called by: human, send-it · Uses: till, soil-test, plot, diagnosing-bugs, systematic-debugging, grilling, how, why · Next: plan deliverable → give the caller the absolute plan path (send-it goes straight to `cultivate`); discuss mode → wait for the go word.
