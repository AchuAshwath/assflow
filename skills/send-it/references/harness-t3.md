# T3 Code — what babysit-pr does not already say

- Before any final stop (Ready, Waiting, Blocked, a question): `unwatch_pull_request`.
- A delegated child never watches a PR; the parent that owns it does.
- Ask a blocking question with `AskUserQuestion`.
- A brief to a child thread: `send it: <task>. Plan: <absolute plan path>` — facts and constraints, never a step list.
