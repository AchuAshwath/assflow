# Fable r1

Evidence base: my own scan of 290 main-session transcripts from the last 9 days, of which 40 are send-it runs (15 typed `/send-it`, 25 model-invoked in delegated T3 threads). Caveat: the delegated runs are mostly docs tasks from one day (26 Nov).

## 1. Top 5 disagreements

**1. "A step that is its own named Skill call is never skipped."**
- Counter: false at n=40. A named call is not enough; what predicts compliance is a tool with an effect or an artifact the next step consumes.
- Evidence: `assflow` is a named call in send-it:23, yet it ran in 12/40. Inside the 16 assflow sessions: `/code-review` 13, `pr` 11, `spec-review` 2 (2/7 at bed size, so seed-skip does not explain it), `tdd`, `simplify` and `verification-before-completion` 0. Against that: `watch_pull_request` (a tool) 35/40, `plan-file.md` read 28/31 prep sessions (its format is needed), `router.md` 4/31, `facts.tsv` 1/31.
- Proposal: receipts, not calls. Each step appends one line to a `## Receipts` block in plan.md (step, skill, command, head SHA). `pr` and the gate read that block, and a missing receipt means not ready.

**2. Keep till / soil-test / plot as three child skills and "make the model call them".**
- Counter: they are not skipped as calls, they are skipped as work. In 31 prep sessions: 0 Skill calls, 0 reads of their SKILL.md, 0 user invocations, and the soil-test ledger was written once.
- Cause: prep:46-48 summarises each child in one line, so the model has "enough". assflow:49 does the same to `tdd`: a full inline recipe, then "(skill: `tdd`)".
- Proposal: delete every inline summary of a child; a step line is the name plus the artifact it must leave (`till-report.md`, `facts.tsv`), and plot refuses to start without them. A/B it (section 4). If calls stay under 80%, fold the three into `prep/references/` as phases (pstack poteto-mode:108 playbook pattern) and free three listing slots.

**3. Principle 5 (thin brief) fixes delegation.**
- Counter: right direction, insufficient. Typed runs reached assflow 9/13; delegated runs 3/25. The delegated prompt says "Your full brief is in this file… follow it exactly", and the brief wins over the chain.
- Also: docs tasks do not fit red-to-green slices, so skipping was rational.
- Proposal: a brief carries goal, facts and constraints, never procedure (lint the template). A parent that already prepped starts the child at `cultivate` with the plan path. `cultivate` gets a proof-type row per work kind (code, docs, data, UI).

**4. Borrow by `Read <vendor path> §Section`.**
- Counter: path reads are the weakest link. babysit-pr (send-it:27, an absolute `~/.claude/skill-library/...` path) was read in 7/40 runs. Absolute paths break every other harness; section anchors break on upstream edits.
- Proposal: link every vendor skill flat as a sibling and call it by name. One fallback line, written once in SETUP.md: "No Skill tool? Read `../<name>/SKILL.md`" (tstack full-stop:11 does exactly this). `scripts/check` bans absolute paths and verifies each cited heading exists at the pinned SHA.

**5. Vendor set v1 (about 20 "New" skills) linked globally.**
- Counter: no usage evidence for any of them, and the already-installed vendor workflow skills have 0 calls in 9 days. The listing budget is 1% of context and drops descriptions of the least-invoked skills first (code.claude.com/docs/en/skills, "Skill listing budget"), which are exactly the vendor ones. Today: 39 skills, 12.7k description chars.
- Proposal: an admission rule. A vendor skill is linked only if a glue step names it or the router picks it. The rest stays unlinked in IMPORTED.md.

## 2. Open questions

1. **Vendor mechanism:** no submodules and no copies. `vendor.lock` (repo, SHA, sub-path, installed name, license); SETUP.md tells the agent to sparse-clone at the SHA into `~/.agents/vendor/` and symlink. Handles monorepos; redistributes nobody's text.
2. **Invocation**, in order: receipts plus gate; remove summaries; copy the steps into the todo tool at entry (pstack does; todo use here is 0/47). Optional Claude-only layer: a `hooks:` block in send-it's frontmatter (PreToolUse on PR creation, checks receipts). Reject the SessionStart bootstrap (taxes every session, fights the "use only when the user says" descriptions) and the transcript-reading Stop hook (an engine).
3. **Gate:** in send-it, once. full-send says "send-it's gate, plus no human change requests, then merge" (tstack full-stop:31 pattern). Today it is duplicated (send-it:28-32, full-send:28-35).
4. **Evals:** weekly funnel per entry type (typed vs delegated), conditioned on plan Size and work kind. Count receipts, plus outcomes: CI red after push, review findings after "Ready", human corrections. A change ships with before/after at n≥10 and a CHANGELOG line.
5. **Context:** `skillOverrides: "name-only"` for vendor skills only glue calls (no vendor edit, docs "Override skill visibility"). Full descriptions only for entry skills.
6. **Cross-harness:** keep "Use the `X` skill" verbatim; Codex reads `~/.agents/skills` (mattpocock link-skills.sh:10-11). Harness tools (`watch_pull_request`, `AskUserQuestion`, Monitor) move to `references/harness-<name>.md` (superpowers using-superpowers:59-65).

## 3. Missing for public quality

- LICENSE, and a license column per vendor.
- A name collision policy (users already have `pr`, `tdd`), plus uninstall and update steps.
- Scrub personal content: pr cites "Ashwath's own PRs"; T3-only tools sit in the core path.
- SCOPE.md and CONTRIBUTING; one worked example thread.
- The repo name `assflow` will limit adoption.
- Footer: keep only `Next:`. It is what fixes "Prepped is not the end" (send-it:26); Called-by and Uses duplicate the README map and will drift.

## 4. Cheap experiments first

1. prep A/B on a fixture repo, 10 headless runs each: current vs no-summaries plus required artifacts. Measure till/soil-test/plot calls and `facts.tsv`.
2. Does a skill-frontmatter hook fire in T3 Code? Unverified; no hook events appear in any T3 transcript today.
3. Renamed symlink: does `spec-review → mattpocock/code-review` list under the folder name or the frontmatter name?
4. Does "Use the `tdd` skill" still trigger a call when tdd is name-only?
5. Codex on the same fixture: does the phrase load `~/.agents/skills/till`?
6. Delegated brief: procedure-free vs current, 5 runs each, count `cultivate` calls.
