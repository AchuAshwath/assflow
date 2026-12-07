# Changelog

Each entry: what changed, why (the evidence), and the number we expect to move.

## Unreleased

- `cultivate`: reviewers get `<base>..<head>` SHAs and the plan path instead of re-gathering the diff; `code-review` is called with its level named (`medium`, `high` when `Risk:` is not `none`). Why: Dec 2026 audit — the diff was gathered about 5 times per run, a review asked for medium ran at a high level reused from an earlier call. Expect: fewer tokens per reviewer and no code-review above the level asked for, with the same findings.

- `plot`: edge rows are required in the test list (missing or `None`, blank, padding and case, too long or out of range, other spellings of the same value, non-ASCII, wrong type) for every input, write endpoint and parser; one reader row for each other reader or writer of what changes; each attack fix becomes a test row. Why: an x-ray of 70 late review findings (26 from two benchmark runs, 44 from Engwire on real PRs) found 62 (89%) had no test-list row: 26 were edge cases the plan named only as advice, 19 were readers and invariants no step looked at, and 15 came in after the attack (its own fixes among them; storing `work_id` as text let `OL0123W` bypass one award per work). The merge candidate's blind-judge defects were the same kind: `edition_key=OL99999999999M` returns a 500, `{"viaf": None}` is stored as `"None"`. Expect: fewer late findings of the edge and reader kind per run.

- `soil-test`: no Fable. On field-size or risky plans all three attackers (correctness, blast radius, simpler alternative) run on Opus at `high` effort; the correctness attacker proves each finding by running code, and every attacker treats the plan's Decisions as settled. Claims are checked inline with one command each; a sub-agent verifier runs only for a claim no single command settles, and never moves up a tier. Why: Fable counts about 4x Opus against the weekly limit, and on the Best Book benchmark task (SWE-bench Pro, `Risk: auth`) it ran almost every step ($14.41 of $20.76). Replays: Opus/high recalled 8 of 14 Fable attack findings, and all 6 misses were bugs Fable proved by running code, hence the run-code rule. The claim verifiers confirmed 20 of 20 claims across two benchmark runs. 7 of 70 late review findings re-raised a decision the plan had already made. Expect: no Fable in any run, and attack findings still proven by a run or a `file:line`.

- `prep`: when a plan is approved, prep tells the human the build can start fresh (`/clear` or a new thread, then `cultivate <plan path>`). Why: Nov 28–Dec 7, main threads above 150k tokens made 68% of cache-read cost on this seat; the plan file already carries everything cultivate reads. Expect: attended builds start under 50k tokens of context.

- `till`: fan-out sub-agents name a tier — everyday for an end-to-end sub-area, flash for a pattern sweep — and pass `model` even to Explore. Why: Explore and unnamed sub-agents ran on Opus (15 of 19 Explore runs Nov 30–Dec 7); a replay of a past Opus sweep on Haiku found 2/2 of its hits at about 1/6 the cost, while the same Haiku skipped a downstream trace, so end-to-end reading stays on everyday. Expect: no till sub-agent on the orchestrator's model.

- `output-styles/ashwath.md`: a visual must be rendered by the app, not drawn with characters; code blocks are for code, commands and output only. Why: the style asked for "a flow as a diagram" but never said the diagram must render, so agents drew boxes and arrows inside code blocks, which are hard to read. Expect: flows and systems arrive as Mermaid, tables or rendered HTML, not code-block drawings.

- `cultivate`: code-review, spec-review and simplify run at the same time as report-only sub-agents on their tiers (code-review frontier, deep for risky diffs; spec-review and simplify everyday), then one fix pass; independent areas build in parallel sub-agents with contract questions routed through the parent; browser click-throughs go to a flash sub-agent. Why: in 18 v0.1.0 runs the three reviews ran one after another for 16.5 min per run, and tdd built every area in series for 10.8 min. Expect: the review step under 9 min, and a bed-size run under 45 min of active work.

- `plot`: each slice names its area (repo or package) and what it depends on; where two areas meet, the plan writes the contract (shape, names, one example). Why: most v0.1.0 runs changed worker, be and fe, and tdd built every slice one after another (10.8 min per run); cultivate needs these fields to build independent areas at the same time. Expect: every bed and field plan has area and depends-on on each slice.

- `soil-test`: verifiers run on the everyday tier (flash when each claim is one command, deep for risky plans), split across 2–3 parallel verifiers above 6 claims; the bed attacker is frontier, field or risky attackers are deep. Why: in 18 v0.1.0 runs, verifiers found wrong facts in 10 of 25 plans and every attack (18 of 18) found 3–10 proven problems, so attack keeps the strongest model; soil-test took 5.5 min per run with one verifier. Expect: soil-test under 3.5 min per run, wrong facts still caught.

- Added `skills/send-it/references/tiers.yaml`: four tiers (deep, frontier, everyday, flash), each with a preferred model and effort; skills name only a tier. Receipts name the tier and model each sub-agent ran on; SETUP §4b asks the human for their models on a new harness. Why: audit of 18 v0.1.0 runs (30 Nov–3 Dec): 302 of 374 sub-agents ran on Opus, including mechanical work (simplify angles, browser checks); a run averaged 54 min of active work and $15 API-equivalent. Expect: under half of sub-agents on Opus, with the tier visible in every receipt.

- Added `output-styles/ashwath.md`, rewritten from the old `~/.claude/output-styles/ashwath.md`, and SETUP.md §5 to link it per harness. Why: about 30 replies in 40 days lost the human ("I don't understand anything", "which PR?"). The old rules "no recaps", "use real names" and "explain a term the first time" made replies lean on IDs and shorthand, and its Files rule banned T3 Code's own file-link format. The new style gives reasons and limits for each wish instead of blunt rules. Expect: fewer "I don't get it" replies in a month of threads.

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
