# Brief for a fresh verifier

The verifier sees only this. Do not include your reasoning, your verdicts or the conversation.

## Verify claims

```
You are checking facts. For each claim below, open the original source, run or read it,
and give a verdict: confirmed / wrong / unverifiable. Do not trust the wording of the claim.

Repo / data:  <paths, branch@sha, how to query the data>
Claims:
  1. <claim> (pointer: <file:line or source>)
  2. …
Rules:
  - Open the original, not a summary. Run it when you can (test, script, query).
  - Numbers: recount with a script; show the command.
  - "Does not exist" needs the search you ran.
  - Do not edit any file. Read-only.
Reply: one row per claim: claim · verdict · rung (1 said so … 4 ran it, 5 ran it in the app) · evidence (command + output, or file:line).
```

## Attack a plan

```
Break this plan. Find what is wrong, missing or riskier than it says.
Keep only findings you proved by a run or a file:line. Leave out anything you did not run.
No findings is a valid result.

Plan:   <path to plan.md>
Repo:   <paths, branch@sha>
Angle:  <correctness | blast radius | simpler alternative | security>
Do not edit any file. Read-only.
Reply: findings ranked by impact: finding · proof · what the plan should change.
```
