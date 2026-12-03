# Plan file

The contract between `prep` and `cultivate`. cultivate builds only from a plan file with status approved or `auto`.

## Location

`<main checkout of the repo>/.prep/<YYYY-MM-DD>-<slug>/` with:
- `plan.md`: the plan (below)
- `facts.tsv`: every claim with its verdict and re-check command (from `soil-test`)
- `till-report.md`: the `till` report
- `parked.md`: side questions parked during discussion

Always hand over the **absolute path** of `plan.md`. A new worktree does not contain `.prep/`, so cultivate reads and updates the plan at that path.

Keep `.prep/` out of git: add `.prep/` to the file that `git rev-parse --git-path info/exclude` prints (local only, correct in a worktree too). Do not edit the shared `.gitignore` unless asked. For a change across several repos, put it in the repo with the most changes and name the others in Scope. With no repo, use the session scratchpad and say it will not survive a reboot.

## plan.md

```markdown
# <goal in one line>

Done when:   <check that can fail>
Deliverable: plan        Mode: discuss | yolo      Size: seed | bed | field
Run:         human | send-it | full-send   Ends at: plan | PR ready for review | merged   Build: attended | unattended
Status:      draft | approved by <who> <time> | auto        Version: <n>
Scope:       …           Out of scope: …
Kind:        code | UI | data | docs | config      Risk: auth | money | migration | delete | none

## Ground
Synced:    <repo> <base branch>@<sha> <date> · <data source> <date>   (or "not synced: why")
Read:      <sources, code paths, memory notes>
Not read:  <what and why>
Today → should be: <one real record>

## Facts
Facts the plan depends on (full ledger in facts.tsv):
| Fact | Rung | Re-check command |
Not verified: …

## Approach
<design in a few lines or a diagram; why this and not the other option>
Attack: <who attacked, proven findings, what changed>

## Build
Places touched:  <file:line list>
Blast radius:    <what else could break> · safety fact: <the one fact it is safe because of + how proven>
Slices:          1. <behaviour> (needs input: no · area: be · depends on: -) …
Contracts:       <where two areas meet: shape, names, one real example> (or "none")
Test at:         <the public interface each row is tested through, e.g. "POST /orders", "convert_discount()">
Test list:       | behaviour | input | expected (literal) | source | wrong version caught |
Skills for cultivate: <1-3 stack skills + why>

## Decisions
Settled:     <base branch, reviewer, names, …>
Assumptions (yolo): | question | answer chosen | source | what changes if wrong |
Needed:      <open decisions, each with a recommendation; must be empty before cultivate builds>

## Receipts
- <step> · <skill> · <command or file> · <result> · <head SHA>   (see ../send-it/references/receipts.md)

## Change log
v1 <time> created · v2 <time> <what changed and why>
```

`Run` sets the rest: human → Ends at: plan, Build: attended · send-it → PR ready for review, unattended · full-send → merged, unattended.

**Seed size, six lines + receipts:** Goal · Done when · Status · Synced + base branch · the one fact + the place (`file:line`) · one test row (with Test at), then `## Receipts` with `till` and `soil-test` lines (inline is fine).
