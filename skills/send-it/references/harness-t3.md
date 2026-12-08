# T3 Code — what babysit-pr does not already say

- Before any final stop (Ready, Waiting, Blocked, a question): `unwatch_pull_request`.
- A delegated child never watches a PR; the thread that owns it does. A fresh top-level thread started for the watch step owns the PR.
- Ask a blocking question with `AskUserQuestion`.
- A brief to a child thread: `send it: <task>. Plan: <absolute plan path>` — facts and constraints, never a step list.
- Fresh thread for the watch step (send-it Context): `t3_thread_launch` (a top-level thread, not `delegate_task`) in the same worktree with the brief from send-it Context. It calls `watch_pull_request` itself. Call `unwatch_pull_request` here before you stop, so only the new thread watches.
