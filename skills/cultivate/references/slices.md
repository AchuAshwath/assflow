# Tests, then code: commit rules

The test list was designed and attacked with the plan, so every row is known before the build. Write them all first, then the code. This replaces the `tdd` skill's one-test-at-a-time loop; use `tdd` for how to write each test, not for the order.

1. Write a test for every row. Run them in one shell call and commit in the same call: `<new tests> ; git add <test files> && git commit -m "test(scope): <behaviours>"`. The output must show each fails for the right reason (missing behaviour, not a typo or an import error); if one does not, fix it and amend.
2. Write the code. Run the related tests and commit in one shell call: `<related tests> && git add <files> && git commit -m "feat(scope): …"` (or `fix`). A test still red: fix the code, not the test, and run again.

Keep runs few and quiet: one call for red and one for green, related test files only, `-q` with failures only. The full suite runs once, at prove (step 3).

Rules:
- Push only after a green commit, so CI never sees a red head. Never `--no-verify`.
- A commit hook runs the tests? Mark the new test as an expected failure in the test commit (pytest `xfail(strict=True)`, vitest `test.fails`) and remove the mark in the fix commit.
- Never edit a test to make it pass. If a test was wrong, say which and why, then change it.
- A behaviour found mid-way: add a row to the test list and the plan's change log. It changes scope → stop (attended) or ask (unattended).
- Follow the stack skills and tool help from the `stack` step while you write the tests and the code, not after.

Receipt per area: `slice <n> · tdd · <test command> · red <sha> → green <sha> · <sha>`

## Parallel areas

When plan.md gives slices in two or more areas (repos, or packages in a monorepo) with `depends on: -` between them:

1. One sub-agent per area, frontier tier (`../../send-it/references/tiers.yaml`), all started in one message. Each gets: the absolute plan path, its area's slice numbers, its worktree and branch, and the plan's `Contracts` line. Facts, never a step list (`brief.md`).
2. Worktrees: a different repo already has its own. Two packages in one repo: each sub-agent works in its own worktree on a branch off the feature branch; merge them back into the feature branch when both are green. Touching a file outside its area is a stop, not a fix.
3. Each sub-agent follows the order and commit rules above for its rows, and returns: test command, red SHA, green SHA. You write the receipts; sub-agents do not edit plan.md.
4. A sub-agent that needs something from another area (a field name, a response shape) does not guess. It stops and returns the question. You decide, update the plan's `Contracts` line, and continue every affected sub-agent with the answer (the harness's tool for messaging a running sub-agent: see `../../send-it/references/harness-*.md`).
5. An area that depends on another area waits for it; start it when that area is green.
6. Wrong versions (step 2) and prove (step 3) run once, after every area is green, on the merged result.
