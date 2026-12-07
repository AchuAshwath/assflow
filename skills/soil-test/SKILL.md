---
name: soil-test
description: Checks that facts are real before they are used in a plan, and attacks a plan before anyone sees it - lists each claim, opens its original source, runs or reads it, and gives a verdict of confirmed, wrong or unverifiable on a certainty ladder, with fresh sub-agents that do not see our conclusions. Use only when the user says "soil-test" ("soil-test this", "/soil-test") or when prep or plot calls it. Not for proving a finished change works (use verification-before-completion).
---

# soil-test

Test the soil before planting. A claim is a lead until it is checked. "Finding facts is your job, never the user's." (Matt Pocock)

## Targets

- **Claims:** a list from `till`, a draft message, an answer, a memory note, a number.
- **A plan:** the plan file from `plot` (see "Attack a plan").

## 1. The ledger

One row per claim. Write it to `facts.tsv` next to the plan when there is one.

| Claim | Kind | Plan depends on it? | Source | Re-check command | Rung | Verdict | Evidence |
|---|---|---|---|---|---|---|---|
| discount is stored as a percent (7) | code | yes | `orders/models.py:41` | `pytest -k discount_storage` | 4 | confirmed | row id 1832: `discount: 7` |
| 12 orders have the bug | data | yes | my count | `python scripts/count_bad_discounts.py` | 4 | **wrong** | script says 14 |
| the API rounds to 2 places | doc | no | wiki page | `grep -n round api/orders.py` | 2 | unverifiable | no rounding in the code; wiki may be stale |

Kinds: code · data · doc · memory · external.

## 2. The ladder (pstack `blast-radius`)

1. Someone said so (memory, summary, a message). Worthless on its own.
2. You pointed at the exact line, record or quote.
3. You showed the bad case cannot happen (all callers, all values).
4. You ran it: a test, a script, a query, a request.
5. You reproduced it in the running app with real data.

- Code and data claims the plan depends on: rung 4 or more.
- Document claims the plan depends on: rung 2, with the quote and its place (page, message link).
- Other claims: rung 2 or more.

## 3. Rules

- Open the original (the code, the record, the PDF, the thread), not a summary of it.
- Numbers are recounted by a script, never by eye. Show the command.
- "X does not exist" needs the search you ran, shown.
- Memory notes and earlier conclusions start at rung 1 until matched to the code today.
- A root cause must first rule out stale local data, a stale branch and a stale build.
- "Inconclusive is not a pass." (pstack) Unverifiable is a verdict, not a pass.
- Each unverifiable claim becomes an assumption or a question, and goes in the **Not verified** list.

## 4. Fresh verifiers

Use a fresh sub-agent (it gets the claims and the repo, not our reasoning) when a claim is one a bed or field plan depends on, or when there are more than 5 claims. Seed size and plain answers: check inline. "A fresh-context verifier replaces self-graded verification: the author confirming its own claims is anchored." (Every) Brief: `references/verifier-brief.md`.

- **Tier:** everyday (`../send-it/references/tiers.yaml`). Move down to flash when every claim is checked by one command. Move up to deep when the plan's Risk is auth, money, migration or delete.
- **More than 6 claims:** split them across 2–3 verifiers, started in one message so they run at the same time. Merge their rows into one `facts.tsv`.

## 5. Attack a plan

Target = the plan file. Before the human sees it:
- **Seed size:** skip.
- **Bed size:** one fresh sub-agent, frontier tier, gets the plan file and the repo, not the conversation. "Break this plan. Keep only findings you proved by a run or a `file:line`." (pstack `interrogate`: "Leave out anything you did not run.")
- **Field size or risky work** (money, auth, deletes, data migrations): three attackers with different angles, started in one message (tstack `council` is the three-model version): **correctness** on the deep tier; **blast radius** and **simpler alternative** on the frontier tier at `high` effort.
  Why the split: replaying 3 past deep correctness attacks on frontier/high recalled 8 of 14 findings, missing every scenario the deep attacker proved by running it, while frontier re-running its own attack recalled 6 of 7. The cheaper angles were not replayed; move them back to deep if their receipts stop finding proven problems.
- Never move an attacker below frontier: an everyday-tier replay recalled 3 of 7 and contradicted a run-proven finding.
- Each proven finding changes the plan or becomes a named risk. Record in the plan: `Attack: who, proven findings, what changed`.

## Output

```
Confirmed:     <n>     Wrong: <n> (list, with the right value)     Unverifiable: <n>
Not verified:  <list>  (each → assumption or question)
Ledger:        <path to facts.tsv, or the table inline>
```

## In assflow

Called by: prep, plot, human · Uses: none · Next: return the ledger (claims) or the attack result (plan) to the caller.
