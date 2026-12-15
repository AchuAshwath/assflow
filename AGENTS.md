# AGENTS.md — assflow

This repo is installed: `~/.claude/skills/<name>` and `~/.agents/skills/<name>` are links into its
main checkout (find it with `readlink ~/.claude/skills/prep`). What is on that checkout's `main` is
what every agent on this machine runs.

## Rules

1. Every change is a pull request. Never push to `main` (a ruleset blocks it anyway).
2. Edit skills here, never in `~/.claude/skills` — those are links.
   Work on a branch in a **git worktree**, not by switching branches in the main checkout: the links
   follow whatever the main checkout has, so a branch there changes every agent's skills at once.
3. **After a PR merges, update the installed copy at once**, in the main checkout:
   ```
   git -C <main checkout> switch main
   git -C <main checkout> pull --ff-only
   <main checkout>/scripts/sync
   ```
   Then tell the human the new `main` SHA. If the checkout has uncommitted changes, stop and ask.
4. A PR that changes `vendor.lock` needs the `scripts/sync` step above, or the old vendor version stays linked.
5. One skill per PR. Keep its "Where to go next" and the README in step, and run `scripts/flow check`.
6. This repo is public. No client names, client code or private repo details in any file or commit.
