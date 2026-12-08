---
name: till
description: Gets up to speed on the ground before a build is planned - syncs, reads every cited source and the code path, and returns what was synced, read and not read, a short map, one real example and a list of claims to verify. Use only when the user says "till" ("till this", "/till") or when prep calls it. It does not verify; soil-test does.
---

# till

Loosen the soil and find the rocks before anything is planted. till reads and reports. It does not plan, fix or judge.

## 0. Sync

1. For each repo the task touches: `git fetch`, note the branch and HEAD, fast-forward only if the working tree is clean. Never stash, reset or switch branches someone else is using; report instead.
2. Refresh local data with the project's own command when the task depends on data (see the repo's AGENTS.md / CLAUDE.md / memory).
3. Re-read the memory notes for this area.
4. Output a **Synced** list. If something could not be synced, say "not synced" and why. Never hide it.

```
Synced:  api   main@3f2a91c   fetched 2026-11-24 10:12   (clean, fast-forwarded 4 commits)
         web   test@8c01d2e   fetched 2026-11-24 10:12   (dirty: 2 files, not pulled)
         data  local copy of orders DB, refreshed 2026-11-24 09:40
```

## 1. Read the sources first

1. Read every source the ask cites or links: thread, issue, PR (with comments), spec page, document, screenshot, memory note. Open the original, not a summary.
2. Before proposing anything new, search for what already exists (a page, a helper, a script, an open PR).
3. Output a **Read** list and a **Not read** list (with the reason: no access, too large, not found).

## 2. Read the code

1. Follow the path end to end: entry point → logic → storage → where the output is read (API, UI, job, report).
2. For "why": `git log -L` / blame on the lines that matter, the PR that added them.
3. For a bug: build one command that shows it (a test, a script, a request) and run it.
4. For a UI question: open the page in a browser (`agent-browser`, or the `run` skill) and look.

## 3. Report

Write it to `till-report.md` next to the plan (inline in your answer when there is no `.prep/` folder).

```
Synced:     …
Read:       …            Not read: …
Map:        <A → B → C, with file:line at each step>
Real example: <one record: what it shows today, what it should show (if known)>
Claims:     1. <claim> — <file:line or source>
            2. …
Open:       <what till could not find out>
```

- The claims list is the input to `soil-test`. Every statement that a plan or an answer will depend on goes in it, including ones from memory.
- Keep the map short. One line per step.
- Exit when you can explain how it works today and what the change would touch. No questions to the human before this point, unless access is missing.

## Fan out (big areas)

For an audit or a large area, give each sub-area to a fresh sub-agent with the same report format. Merge the reports; keep each claim's source.

- Tier (`../send-it/references/tiers.yaml`, pass `model` and `effort`, including to the built-in Explore agent): everyday for a sub-area that follows a path end to end; flash for a pattern sweep (find every place a literal, name or call appears); everyday for anything else, so no sub-agent starts without a `model`.

## In assflow

Called by: prep, human · Uses: none · Next: return the report to prep; `soil-test` checks the claims list.
