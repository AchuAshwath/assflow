# Brief for a child thread

The child sees only this. Give facts and constraints, never the steps: the skill holds the steps,
and a step list in a brief replaces them (audit: delegated runs reached the build step 3/25 times).

```
send it: <task in one line>. Plan: <absolute path>/.prep/<date>-<slug>/plan.md
Repo: <repo> · base <branch> · depends on #<N> (if stacked)
Constraints: <only what the plan does not already say>
```

A parent that already prepped hands the plan path, so the child starts at `cultivate`.
No plan yet → `send it: <task>` alone; the child runs `prep` itself.
