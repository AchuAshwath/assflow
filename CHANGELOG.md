# Changelog

Each entry: what changed, why (the evidence), and the number we expect to move.

## Unreleased

- `pr` starts a self review after it opens the pull request (`staged-review/scripts/self-review`) and acts on the verdict: fix or decline each open finding, push, run it again; stop on `passed` or `needs-human` (`pr/references/self-review.md`).
  Why: GitHub refuses a review request that names the author, and T3 Code's watcher does not wake on a review from your own account, so the thread that opens the pull request has to start the review and wait for it.
  Expect: a staged review on above 80% of the pull requests `pr` opens; 0 runs started after a `needs-human` verdict.
- New skill `staged-review`, with `engwire/` setup notes and `engwire-review` (Engwire) in `vendor.lock`. Stage 1 is the normal review; stage 2 (security and merge risk, `differential-review` on a fresh Fable agent) starts only when stage 1 has no open `high` finding. The state lives in a marker in the review body. A run that does not lower the open count hands over to a person.
  Why: Engwire ran `engwire-review` only (15 runs, 13–30 Nov), with one paragraph on security, and nothing reviewed our own pull requests: GitHub refuses a review request that names the author.
  Expect: every pull request we open gets a staged review; no review thread goes past the run where the open count stops falling.
- Trimmed to skills only: removed `scripts/check`, `evals/`, `debate/`, `DESIGN.md`, `profile/`, `notes/`. Kept `scripts/sync` (download and link vendor skills). Why: the repo should be skills and markdown; the tooling was more than it needs.

## v0.1.0 — 2026-11-30

First version, from the design debate in `debate/` (Claude ⇄ Fable, 3 rounds).

- Repo layout: `skills/` (ours), `vendor.lock` + `scripts/sync` (vendor skills linked at pinned commits, never copied), `scripts/check`, `evals/`.
- `assflow` (build skill) renamed **`cultivate`**; the stack and repo are named assflow.
- Every step is its own named skill call and leaves an artifact; inline summaries of child skills removed from `prep` and `cultivate`.
  Why: 40 prep sessions called till 0×, soil-test 0×, plot 0×; 20 build sessions called tdd 0×, simplify 0×, verification-before-completion 0×.
  Expect: prep → till/soil-test above 80%; cultivate → tdd/verify/simplify above 80%.
- Receipts block in plan.md; the gate in send-it reads it.
- `babysit-pr` and `leaving-pr-comments` (tstack) linked and called by name instead of read by absolute path.
  Why: the watch tool ran in 34/39 send-it sessions, but babysit-pr's rules (verify bot findings, keep the PR small) were read in only 7/40 (Fable r1). Expect: babysit-pr called in above 80%.
- Review fixes from Fable r4: stale-receipt rule allows fixes to a review's own findings; a watch-step fix re-runs only slice, prove and code-review; one seed rule; receipts parsed by step name; sync treats a foreign symlink as a collision, prunes links it no longer owns, keeps vendor licences; check enforces one SHA per repo, no empty lock fields, and resolves Read-form paths.
- Briefs to child threads carry facts only (`cultivate/references/brief.md`).
  Why: delegated runs reached the build step 3/25 vs typed 9/13 (Fable r1).
- `full-send` = read send-it + merge overrides; the gate is written once, in send-it.
- New vendor skills linked through plot and the skill map: threat-model, vuln-scan (Anthropic), api-and-interface-design, deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation (Addy Osmani), better-ui, interface-review (Jakub Krehel), review-animations (Emil Kowalski), evals-start (Hamel Husain & Shreya Shankar), mcp-builder (Anthropic), shadcn.
