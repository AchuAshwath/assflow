# Slices: commit rules

One test-list row = one slice = two commits. The `tdd` skill owns how to write the test; this file owns the commits.

1. Write the test. Run it. It fails for the right reason (missing behaviour, not a typo or an import error).
2. Commit: `test(scope): <behaviour>`.
3. Write the least code that passes. Run the related tests.
4. Commit: `fix(scope): …` or `feat(scope): …`.

Rules:
- Push only after a green commit, so CI never sees a red head. Never `--no-verify`.
- A commit hook runs the tests? Mark the new test as an expected failure in the test commit (pytest `xfail(strict=True)`, vitest `test.fails`) and remove the mark in the fix commit.
- Never edit a test to make it pass. If a test was wrong, say which and why, then change it.
- A behaviour found mid-way: add a row to the test list and the plan's change log. It changes scope → stop (attended) or ask (unattended).
- Use the stack skills the plan names ("Skills for cultivate") while you write the code, not after.

Receipt per slice: `slice <n> · tdd · <test command> · red <sha> → green <sha> · <sha>`

## Parallel areas

When plan.md gives slices in two or more areas (repos, or packages in a monorepo) with `depends on: -` between them:

1. One sub-agent per area, frontier tier (`../../send-it/references/tiers.yaml`), all started in one message. Each gets: the absolute plan path, its area's slice numbers, its worktree and branch, and the plan's `Contracts` line. Facts, never a step list (`brief.md`).
2. Worktrees: a different repo already has its own. Two packages in one repo: each sub-agent works in its own worktree on a branch off the feature branch; merge them back into the feature branch when both are green. Touching a file outside its area is a stop, not a fix.
3. Each sub-agent uses the `tdd` skill and the commit rules above, and returns per slice: test command, red SHA, green SHA. You write the receipts; sub-agents do not edit plan.md.
4. A sub-agent that needs something from another area (a field name, a response shape) does not guess. It stops and returns the question. You decide, update the plan's `Contracts` line, and continue every affected sub-agent with the answer (the harness's tool for messaging a running sub-agent: see `../../send-it/references/harness-*.md`).
5. A slice that depends on another area's slice waits for it; start it when that slice is green.
6. Wrong versions (step 2) and prove (step 3) run once, after every area is green, on the merged result.
