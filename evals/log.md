# Eval log

| Week | Sessions | send-it → cultivate | prep → till | prep → soil-test | cultivate → tdd | cultivate → spec-review | cultivate → simplify | cultivate → verify | send-it → babysit-pr | Change made |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 (baseline, 9 days, before this repo) | 172 | 12/39 | 0/40 | 0/40 | 0/20 | 3/20 | 0/20 | 0/20 | 34/39 | — baseline: old skills, summaries inline, no receipts. Watch counts `watch_pull_request` and `pr-wait`. |

## Fixture runs

Fixture: tiny Python repo (`orders/discount.py`), headless `claude -p --model sonnet`, project-only settings, skills linked by `scripts/sync`.

| Date | Run | Skill calls (in order) | Receipts | Cost | Notes |
|---|---|---|---|---|---|
| 2026-11-30 | old skills, prep, seed bug | prep | none | $0.13 | plan only |
| 2026-11-30 | v0.1, prep, seed bug | prep | none | $0.18 | led to: seed still writes receipts; Risk ≠ none is never seed |
| 2026-11-30 | old skills, prep, bed feature | prep | none | $0.18 | plan only, no facts, no attack |
| 2026-11-30 | v0.1, prep, bed feature | prep | 3, all `inline` | $0.23 | artifacts written, but no stage calls, self-attack |
| 2026-11-30 | v0.1 + "inline only at seed", prep, bed | prep → till → soil-test → plot → attack sub-agent | 4, all called | $0.52 | full chain |
| 2026-11-30 | same, cultivate on that plan | cultivate → code-review → spec-review → differential-review | 13 | $0.76 | 5 slices, 16 red/green commits; wrong versions found dead code; stopped at pr (no remote) as told. Not called: tdd, verification-before-completion, simplify (receipts said tdd/verify without a call; simplify `inline`). Led to: the inline rule stated at the top of cultivate. |
| 2026-11-30 | v0.1 + called-not-inline rule at top of cultivate, same plan | cultivate → tdd → verification-before-completion → code-review → spec-review → simplify → differential-review → pr | 13, every build step called | $1.10 | **every step a real Skill call**; stopped Blocked at pr (no remote), PR body drafted |
