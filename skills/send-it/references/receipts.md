# Receipts

The proof that a step ran. Each step appends one line to plan.md under `## Receipts` when it ends. The gate and the `pr` skill read this block; a missing line means the step did not happen.

```
## Receipts
- entry · cultivate · plan.md v3 · re-check 4/4 confirmed · 3f2a91c
- till · till · .prep/<slug>/till-report.md · 9 claims · 3f2a91c
- soil-test · soil-test · facts.tsv · 7 confirmed, 1 wrong, 1 unverifiable · 3f2a91c
- stack · ruff, fastapi · ruff: format only touched lines (ruff format --diff); fastapi: Annotated deps; uv run --help read · 3f2a91c
- slice 1 · tdd · pytest -k discount · red a1b2c3d → green d4e5f6a · d4e5f6a
- code-review · code-review · /code-review medium · 2 found, 2 fixed · e5f6a7b
- prove · verification-before-completion · pytest -q · 214 passed · e5f6a7b
- watch · babysit-pr · PR #412 · CI green, 3 bot findings answered · 9c8d7e6
- gate · send-it · all true · 9c8d7e6
```

Format: `step · skill · command or file · result · head SHA` — five fields, ` · ` between them.

Step names (the first field), fixed: `till` `soil-test` `plot` `attack` `entry` `stack` `slice <n>` `wrong versions` `prove` `code-review` `interface-review` `scope` `pr` `handoff` `watch` `fix <n>` `gate` `merge`.

Rules:
1. Write it when the step ends, never in advance.
2. The skill field names the skill you **called**. `inline` is allowed only at seed size; at bed or field size an `inline` receipt is a missing receipt.
3. A skip is a receipt with a reason the calling skill allows (for example "seed size").
4. A prove or review receipt is **stale** when product code changed after its SHA — except commits that fix that same review's findings. After a later fix (a CI failure, a bot finding): redo `slice`, `prove` and `code-review` on the new commits only.
5. A receipt cites something checkable: a command, a file, a SHA, a PR link.
6. Gates read this block with `grep -E '^- <step> · '`, so each receipt is one line that starts with `- <step> · `. A step with no receipt is run again, never written in afterwards.
7. A step that started sub-agents names each one's tier and the model it ran on in the command field, e.g. `verifier: everyday → sonnet/medium`. A model not from `tiers.yaml` says why (the harness did not offer it). A sub-agent that ran on the orchestrator's model because no `model` was passed is a missing receipt.
