# evals

How we know whether the skills are followed, and whether a change helped.

| File | What it does |
|---|---|
| `funnel.py` | Reads Claude Code transcripts (`~/.claude/projects/*/*.jsonl`). For each entry skill (send-it, prep, cultivate), how many sessions reached each expected step as a real Skill call. |
| `expected.tsv` | entry · size · step · skill: the calls each entry should lead to. |
| `receipts.py` | Reads `.prep/*/plan.md` under a folder and lists, per plan, which required receipts are present, skipped or missing. |
| `log.md` | One row per week: the numbers, the one change made, why. |

## Cadence

1. **Every Monday:** `evals/funnel.py --days 7` and `evals/receipts.py ~/work`. Add a row to `log.md`.
2. Pick the step with the worst rate. Read 2–3 of those sessions (`funnel.py --show <entry>`, or open the T3 thread) to see *why* it was skipped.
3. Make **one** change to **one** skill. `scripts/check`. Add a CHANGELOG line that names the number you expect to move.
4. Next Monday, compare. Keep or revert.

Thread audits in T3 Code: ask an agent to read the week's send-it threads (`t3_thread_search`, `t3_thread_read`) and fill the same table by hand for steps the transcript cannot show (was the before/after real? did the gate check every condition?).

## Reading the numbers

- A step rate counts **Skill calls**, not good work. A high rate with bad PRs means the skill's content is the problem, not the wiring.
- Sizes are not in transcripts; `receipts.py` has them (plan.md `Size:`), so trust it for size-dependent steps.
- Typed `/send-it` and delegated send-it runs behave differently; split them when the numbers disagree.
