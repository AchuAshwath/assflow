# Fable r4: review of the build (5035189)

**Verdict: ship after fixes 1–3.** Each is a few lines; nothing is architectural. 4–6 should follow in the same week; the rest are polish.

Ran: `python3 scripts/check` → 0 errors, 1 warning (pr is 145 lines). `bash -n scripts/sync` → clean. I read sync but did not execute it.

## Fix before shipping

**1. The gate cannot be passed as written.**
- `skills/send-it/references/receipts.md:22`: a review receipt is stale when product code changed after its SHA.
- `skills/cultivate/SKILL.md:29`: fix the findings (which changes product code), then re-run step 3 only.
- `skills/send-it/SKILL.md:18,21`: every CI fix is a new slice, and the gate needs fresh receipts.
- So a review whose findings were fixed is stale at once, and each bot fix reopens all three reviews. A model will fudge the receipt.
- Fix: "stale when product code changed after its SHA, except commits that fix that review's own findings. After a watch-step fix: redo `prove` and `code-review` on the new commits only." Say in send-it:18 which cultivate steps a fix re-runs (1, 3, 4.1), not the whole skill.

**2. `evals/receipts.py:22-23` matches by substring, so it reports receipts that are not there.**
- `pr` matches "prove" and ".prep/"; `till` matches "still true" (your own example line); `review` matches "spec-review".
- Fix: take the first field of each line (`l[2:].split(" · ")[0]`) and compare it with a fixed list of step names. Put that list in receipts.md.
- Also `receipts.md:7`: the `entry` example has four fields, the format says five.

**3. Seed size has three different rules.**
- `prep/SKILL.md:46-50` says every stage is its own skill call with a file; `plot/SKILL.md:8` refuses without `till-report.md` and `facts.tsv`.
- `plan-file.md:66` and `router.md:19,22` say inline is fine for seed.
- `cultivate/SKILL.md:18,31` has no seed rule for wrong versions or scope, but `receipts.py:10` does not require them for seed.
- Fix: one seed line in prep ("seed: till and soil-test inline, receipts still written; plot accepts that") and one in cultivate ("seed: 1–2 wrong versions; scope still runs").

## Fix this week

**4. sync and existing installs.**
- `scripts/sync:59-60`: `ln -sfn` repoints any existing symlink, including one a user made to another repo. Fix: a symlink whose target is outside `$ROOT` and `$VENDOR` is a collision too.
- No pruning: a skill flipped to `linked = no` stays linked and `--status` shows it `ok`. Fix: remove links that point into `$ROOT` or `$VENDOR` and are not in the current set.
- The owner's machine: every one of our 8 skills and about 25 vendor copies are real folders today, so the first sync exits 3 with about 35 collisions, and the old `assflow` folder stays live. SETUP.md needs a "moving from copies" section.

**5. The baseline for the watch step is wrong.**
- `CHANGELOG.md:16` and `evals/log.md:5` say watch was reached 8/42. That counts `babysit-pr` only; `watch_pull_request` was called in 35 of 40 send-it sessions in my scan.
- `evals/funnel.py:58,61`: a Read of `prep/SKILL.md` counts as "entered prep", so sessions that edit the skills inflate the totals (38 vs my 31).
- Fix: enter on typed or call only; count `watch_pull_request` or `pr-wait` as the watch step.

**6. sync bugs that are latent today.**
- `sync:29,33`: one folder per repo but a SHA per row. Two SHAs for one repo silently overwrite each other. Fix: check enforces one SHA per repo.
- `sync:73`: tab is whitespace to `read`, so an empty field shifts the columns. Fix: check rejects empty fields.
- `sync:35,41`: a repo with subpath `.` plus other subpaths gets a sparse checkout without the root skill's folders.
- `sync:43`: `/*.md` leaves the vendor LICENSE file out. Add `/LICEN*`.
- `sync:18,56`: a skills path with a space breaks.

## Polish

7. **Stale names.** `cultivate/references/test-list.md:23,37` still say "assflow" and point at a step 4 that no longer puts the tables in a PR comment. `prep/references/router.md:12` says `research` is in vendor.lock; it has no row. check reads only SKILL.md, so it sees neither.
8. **check gaps.**
   - A Read-form path with a typo passes.
   - The skill-map "Call" column is not compared with the lock.
   - Footers leave out read-only skills (`cultivate:49` lacks interface-review and correct; `prep:86` lacks how and why), so the README map is incomplete.
9. **Copied vendor method.** `send-it/references/harness-*.md` restate babysit-pr (its lines 13-14 and 57 already pick `watch_pull_request` or `pr-wait`). Keep only what it lacks: unwatch before a final stop, and a child never watches.
10. **`plot/SKILL.md:22` "Write the plan file"** can overwrite the receipts till and soil-test appended. Say "fill plan.md; keep `## Receipts`".
11. **`README.md:20`** still has `<owner>`.
