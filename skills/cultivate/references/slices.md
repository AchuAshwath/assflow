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
