---
name: send-it
description: 'Use when the user says "send it" ("send it: <task>", "/send-it"). Not for anything else, even if the user wants work done.'
---

# send-it

The human is not watching. You own the work from the description to a PR that is ready for review. You never merge. Based on Theo's tstack `full-send` / `full-stop`.

A brief from a parent gives facts and constraints. It never replaces a step below.

## 0. Fresh start (before anything else)

Run in a fresh session. If this conversation holds anything before the message that started you (other work, earlier discussion, a long thread), start a new session and stop here. Skip this when that message is the first in the session, or when it says `Fresh start: yes`.

The new session sees nothing of this one, so the brief must stand alone:
- the trigger and the task in the user's words: `send it: <task>`, or `/full-send <task>` under full-send;
- the absolute repo path, the base branch, and the worktree and branch if one exists;
- every link, file, PR or plan path the user gave, and each decision the user already made here, one line each;
- `Fresh start: yes`.

Start it with the harness's way to open a session with a clean context:
- T3 Code: `t3_thread_launch`, a top-level thread in the repo.
- Claude Code: `claude --bg "<brief>"`, run from the repo.
- Codex: `codex exec "<brief>"`, run from the repo.
- Antigravity: `invoke_subagent` with the brief, in its own worktree.
- None of these: show the human the brief and ask them to run `/clear` (or open a new session) and paste it.

Reply with the new session's link or id and the brief, then stop.

**First:** copy steps 1–4 into your todo tool. Each step appends its receipt to plan.md `## Receipts` (format: `references/receipts.md`).

**Every step runs, in order.** `prep` and `cultivate` are always Skill tool calls, however small the change looks. Size is prep's call, made inside prep: it changes how much each step does (seed: till and soil-test inline, no attack), never whether prep or cultivate runs. Doing a step's work yourself instead of calling its skill (`prep: done inline`, `review: self-review`) is a missing receipt.

**Gates.** A gate reads plan.md `## Receipts` with the command it gives. A receipt that is missing, or `inline` where the size does not allow it, sends you back: call that skill again and name the missing step. Go on only when the gate passes. Never write a receipt for a step that did not run.

**Excuses that mean you are skipping a step** (each one is wrong):

| Thought | Reality |
|---|---|
| "It is a small change" | Size is prep's call, made inside prep. Call prep. |
| "I can plan it inline" / "I can review it myself" | Inline work is a missing receipt. Call the skill. |
| "I know this tool" (ruff, uv, pytest) | Memory is a guess. Read its `--help` and the repo's settings. |
| "There is no remote, so the workflow does not fit" | Only `pr` and watch skip, with reason `offline`. |
| "The skill would say what I already know" | Knowing the topic is not calling the skill. Call it. |

**Offline.** No git remote, PR or CI (a sandbox, a local clone): the steps that need them (cultivate's `pr`, watch, the gate's checks and bots) write a skip receipt with the reason `offline`, and the work is committed on a branch. Every other step still runs; a missing remote is never a reason to skip prep or cultivate.

1. **Plan.** Call the Skill tool with `prep`, mode yolo, `Run: send-it`, and the task in the user's words. Skip it if you were given an approved plan path.
   Leaves: plan.md with status `auto` or approved.
   **Gate 1** (before step 2): `grep -E '^- (till|soil-test|plot|attack) · ' <plan>` shows `till` and `soil-test`, and above seed `plot` and `attack`, each naming the skill it called.
2. **Build.** Call the Skill tool with `cultivate`, unattended. Needs: plan.md.
   Leaves: an open PR and receipts for every build step.
   **Gate 2** (before step 3): `grep -E '^- (entry|stack|slice [0-9]+|wrong versions|prove|code-review|scope|pr) · ' <plan>` shows each of them (`pr` may be a skip with reason `offline`).
3. **Watch.** Call the Skill tool with `babysit-pr`. Each CI failure or real finding: reproduce it, then re-run cultivate steps 1 (a new slice), 3 (prove) and 4.1 (`code-review`) on the new commits only, and push. Receipt `fix <n>`. Harness tools: `references/harness-t3.md` or `references/harness-claude-code.md`.
   - The same check or finding fails after 2 fix rounds: stop fixing that one, finish the others, then end the run **Blocked** with what each round tried.
   - Watch from a small context (see Context below).
   Leaves: receipt `watch`.
4. **Gate.** Ready only when all are true on the latest head:
   - gates 1 and 2 pass again on the latest head, and no prove or review receipt is stale;
   - required checks are green (or cannot run: say **inconclusive** and why);
   - review bots are done; each finding is fixed or answered with a written reason;
   - the branch is up to date with its base and mergeable.
   Leaves: receipt `gate`, then the report.

A child that returns ("Prepped", "Ready", the PR link) is not your stop. Go to the next step.

**Start points:** a plan path → step 2. A plan path and a PR URL → step 3.

## Context

plan.md and its receipts hold everything a later step needs; earlier conversation does not.

- After step 2, when this thread is long (well past 100k tokens) and the harness can start a fresh thread, start one in the same worktree with `send it: watch <PR URL>. Plan: <plan path>` (with `Run: full-send`: `/full-send watch <PR URL>. Plan: <plan path>`, so the new thread can merge), write a `handoff` receipt (the new thread and the brief), and stop here. The new thread is top-level, not a delegated child: it owns the PR, watches it and gates. T3 Code: `references/harness-t3.md`.

## Permission

"send it" permits, for this task only: a branch, commits, pushing that branch, rebasing it and `--force-with-lease` on it, opening the PR, and the test methods proof needs (running the app, a browser, screenshots) even if a project file says to ask first.

It does not permit: merging, auto-merge, a merge queue, pushing to the base branch, bypassing branch protection, production, deleting data, or anything outside the repo.

## Asking

A question in a normal message goes unseen. Use the harness's blocking question tool (`AskUserQuestion` in Claude Code), with the PR link, what blocks you and the options, your pick first. Ask only when: prep found a decision no source settles · you cannot prove the change · the next step is outside the permission · the goal is ambiguous in a way that changes the result. No tool or no answer: take the safe path, leave the work on its branch, and start the final message with the question.

## Report

| State | Report |
|---|---|
| **Ready for review** | PR link, head SHA, the receipts, review outcome, assumptions, risks. "Open and unmerged." |
| **Waiting** | the question with your pick, and where the work is |
| **Blocked** | what blocks it, what you tried, what would unblock it |

## In assflow

Called by: human, full-send · Uses: prep, cultivate, babysit-pr · Next: report the state above; the PR stays open and unmerged.
