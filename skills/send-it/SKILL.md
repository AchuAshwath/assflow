---
name: send-it
description: Carries a short description of a fix or feature, unattended, all the way to a pull request that is ready for review - prep in yolo mode, build with cultivate, watch the PR and fix CI and review findings - and stops with the PR open and unmerged. Never merges. Use only when the user says "send it" ("send it: <task>", "/send-it"). Not for anything else, even if the user wants work done.
---

# send-it

The human is not watching. You own the work from the description to a PR that is ready for review. You never merge. Based on Theo's tstack `full-send` / `full-stop`.

A brief from a parent gives facts and constraints. It never replaces a step below.

**First:** copy steps 1–4 into your todo tool. Each step appends its receipt to plan.md `## Receipts` (format: `references/receipts.md`).

1. **Plan.** Use the `prep` skill, mode yolo, `Run: send-it`. Skip it if you were given an approved plan path.
   Leaves: plan.md with status `auto` or approved.
2. **Build.** Use the `cultivate` skill, unattended. Needs: plan.md.
   Leaves: an open PR and receipts for every build step.
3. **Watch.** Use the `babysit-pr` skill. Each CI failure or real finding: reproduce it, then re-run cultivate steps 1 (a new slice), 3 (prove) and 4.1 (`code-review`) on the new commits only, and push. Receipt `fix <n>`. Harness tools: `references/harness-t3.md` or `references/harness-claude-code.md`.
   - The same check or finding fails after 2 fix rounds: stop fixing that one, finish the others, then end the run **Blocked** with what each round tried.
   - Watch from a small context (see Context below).
   Leaves: receipt `watch`.
4. **Gate.** Ready only when all are true on the latest head:
   - plan.md has a fresh receipt for every step its Size requires (a skip receipt has a reason);
   - required checks are green (or cannot run: say **inconclusive** and why);
   - review bots are done; each finding is fixed or answered with a written reason;
   - the branch is up to date with its base and mergeable.
   Leaves: receipt `gate`, then the report.

A child that returns ("Prepped", "Ready", the PR link) is not your stop. Go to the next step.

**Start points:** a plan path → step 2. A plan path and a PR URL → step 3.

## Context

plan.md and its receipts hold everything a later step needs. Earlier tool output does not. Each request re-sends the whole conversation: from Nov 28 to Dec 7, main threads above 150k tokens made 68% of cache-read cost, and 57 PR-watch wake-ups after an hour idle re-wrote about 146k tokens each.

- After step 2, when this thread is long (well past 100k tokens) and the harness can start a fresh thread, start one in the same worktree with `send it: watch <PR URL>. Plan: <plan path>`, write a `handoff` receipt (the new thread and the brief), and stop here; the new thread watches and gates. T3 Code: `references/harness-t3.md`.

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
