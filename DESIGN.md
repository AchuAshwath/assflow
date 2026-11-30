# assflow — design (draft r0, for debate)

Owner: Ashwath. Goal: one public-ready GitHub repo of agent skills that (1) carries his dev workflow
(prep → build → PR → watch → gate), (2) vendors the best skills from top authors under their
original names, (3) installs into any harness by pointing an agent at SETUP.md, (4) gets better
every week from evidence in real T3 Code / Claude Code threads.

## Evidence we start from
- Audit of 5 send-it/prep/assflow threads (since 24 Nov): spec-review, /simplify, independent
  verifier skipped 4/4; watch_pull_request / babysit-pr skipped 3/3; pr skipped 1/5.
  Steps that were their own named Skill call were never skipped (/code-review ran 4/4).
- Transcript scan, last 8 days, 289 Claude sessions (Skill tool calls):
  pr 45 · code-review 40 · prep 31 · send-it 25 · assflow 16 · spec-review 3 · till 0 ·
  soil-test 0 · plot 0 · tdd 0 · simplify 0 · verification-before-completion 0 · babysit-pr 0.
  => prep's children are followed inline (or skipped), never invoked as skills.

## Principles
1. Three kinds of skill:
   - vendor: a great author already wrote the method → use as-is, original name, never copy its rules.
   - glue (ours): our order only; one named skill per step ("Use the `X` skill"). No method inside.
   - ours (content): nothing out there does it → we write it; borrow a part by
     `Read <vendor path> §Section`, never paste.
2. Small skills, one job, 40–120 lines. Variant = base + overrides (tstack full-stop pattern).
3. Every one of our skills ends with a footer: `## In assflow` · Called by · Uses · Next.
4. README holds the who-calls-whom map.
5. Briefs to child threads: "send it: <task>. Plan: <path>" only, never a paraphrased step list.

## Layout
```
assflow/
  README.md         humans: what it is, the map, credits
  SETUP.md          agents: how to link this repo into your harness (symlinks, never copies)
  IMPORTED.md       vendor skill → upstream path, why we use it, which step uses it
  skills/           ours: send-it full-send prep till soil-test plot cultivate pr
  vendor/           git submodules, one per upstream repo, pinned
  evals/            how we measure: transcript scan + thread audit, results log
  scripts/check     lint: frontmatter, size, footer, every named skill resolves
  CHANGELOG.md
```

## The stack (names)
```
send-it   = prep (yolo | discuss) → cultivate → stop at gate (never merge)
full-send = Read ../send-it/SKILL.md and follow it + merge at gate if merging is yours
prep      → till → soil-test → plot     (+ grilling in discuss)
cultivate → tdd (per slice) → verification-before-completion → code-review → spec-review
            → simplify → pr → babysit-pr → [gate]
babysit-pr, pr → leaving-pr-comments ; review comments → receiving-code-review
correction from the human → correct (pstack)
```
Gate (written once, in babysit-pr? or in send-it?): proof covers the diff, checks green, bots done,
findings fixed or answered, up to date, mergeable.

## Vendor set v1 (install = link)
Workflow: tdd, grilling, codebase-design, diagnosing-bugs (mattpocock) · verification-before-completion,
systematic-debugging, receiving-code-review, using-git-worktrees (superpowers) · babysit-pr,
leaving-pr-comments (tstack) · differential-review, property-based-testing (trailofbits) ·
spec-review = mattpocock code-review (only rename, clashes with built-in /code-review) ·
pstack how/why/interrogate/blast-radius/correct (read, disable-model-invocation).
New: vuln-scan, threat-model (anthropic defending-code) · api-and-interface-design,
deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation (addyosmani) ·
interface-review, better-ui family (jakubkrehel) · review-animations (emilkowalski) ·
agent-browser + dogfood (vercel-labs) · evals skills (ai-evals-course) · mcp-builder (anthropics) ·
postgres-database-migration (timescale).
Parked: test-audit, modernize, refactor-safely, review-loop, impeccable, react-doctor.

## Open questions for the debate
1. Vendor mechanism: submodules vs copied folders + lock (commit SHA) vs `npx skills` lock file.
   Huge monorepos (cursor/plugins, shadcn-ui/ui, humanlayer) can't be submodules cheaply.
2. Invocation reliability: how do we make the model actually call till/soil-test/plot/tdd/simplify?
   Options: explicit "Use the X skill" lines; checklists with a box per Skill call; descriptions that
   say "called by prep"; a SessionStart bootstrap (superpowers); disable-model-invocation on entry
   skills; a Stop hook that checks the transcript for required Skill calls.
3. Where the gate lives (once): babysit-pr is vendor (can't edit) → gate in send-it?
4. Evals: transcript scan script (Skill calls per session vs expected sequence) + T3 thread audit.
   What metrics, what cadence, how results turn into changes (CHANGELOG entry per change + evidence).
5. Context budget: each installed skill's description loads every session. Which vendor skills
   should be linked globally vs only read on demand from vendor/?
6. Cross-harness: Codex has no Skill tool by that name; how should "Use the X skill" read there?
