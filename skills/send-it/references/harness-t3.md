# T3 Code — what babysit-pr does not already say

- Before any final stop (Ready, Waiting, Blocked, a question): `unwatch_pull_request`.
- A delegated child never watches a PR; the parent that owns it does.
- Ask a blocking question with `AskUserQuestion`.
- A brief to a child thread: `send it: <task>. Plan: <absolute plan path>` — facts and constraints, never a step list.
- Fresh thread for the watch step (send-it Context): `t3_thread_launch` in the same worktree with the brief `send it: watch <PR URL>. Plan: <plan path>`. Call `unwatch_pull_request` here before you stop, so only the new thread watches.
