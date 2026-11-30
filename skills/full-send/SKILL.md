---
name: full-send
description: Typed by the user only. Does everything send-it does, then merges the PR once the gate passes - but only in a repo where merging is the user's to do.
disable-model-invocation: true
---

# full-send

The human typed `/full-send`. Based on Theo's tstack `full-send`.

Read `../send-it/SKILL.md` and follow all of it — steps, receipts, permission, asking — with `Run: full-send`. The overrides below win.

## 1. Is merging yours? (before any work)

Check, and treat an error (403 / 404) as "unknown", not "allowed":
- the repo's AGENTS.md / CLAUDE.md, CONTRIBUTING, memory notes;
- `gh api repos/<owner>/<repo>/rules/branches/<base>` and `.../branches/<base>/protection`;
- `gh repo view --json viewerPermission`.

Any source says someone else merges, a human review you cannot give is required, or "we never merge" → run send-it exactly as written and say in the report why you did not merge.

## 2. Gate, plus one

send-it's gate, plus: no human review requests changes. Keep the PR watched until it merges.

## 3. Merge

- Use the merge method the repo uses (allowed methods, recent merged PRs). With a merge queue or auto-merge, stay until GitHub reports merged.
- Right before merging: `git fetch` and check again. Never merge when BEHIND or DIRTY.
- Never `--admin`, never bypass branch protection, never push to the base branch.
- After: stop watching, add receipt `merge`, report the PR link, merge commit, receipts and every assumption.

Cannot pass the gate and cannot fix it → ask (send-it "Asking") and leave the PR open.

## In assflow

Called by: human · Uses: send-it · Next: report merged (or why not); nothing after.
