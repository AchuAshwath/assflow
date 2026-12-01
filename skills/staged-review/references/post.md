# Posting a staged review

`engwire-review`'s `post-review.md` applies: the re-check, the payload, the anchor check, one post. This file replaces its body shape and adds one condition to its approval.

## Body

```markdown
**Staged review of `9f8e7d6`.** Stage 1 passed. Stage 2: 1 open (2 before).

| ID | Finding | Status |
|---|---|---|
| S2-1 | `GET /contracts/{id}` returns a contract of another tenant | fixed |
| S2-2 | The migration drops `legacy_amount`; the description calls it a two-way door | open |

<two to four lines: what you read, what you did not, anything with no line to attach to>

Reviewed by: stage 1 `claude-fable-5-2`, stage 2 `claude-fable-5-2`.

<!-- staged-review {"v":1,"sha":"<the 40-hex sha>","stage1":{"read":true,"open":[]},"stage2":{"read":true,"open":["S2-2"]},"verdict":"open"} -->
```

**First line**, by verdict:

| Verdict | First line says |
|---|---|
| `passed` | "Stage 1 passed. Stage 2 passed. Nothing open." |
| `open`, stage 2 not started | "Stage 1: 2 open. Stage 2 starts when stage 1 has nothing open." |
| `open`, later run | the count now and the count before, per stage |
| `needs-human` | "Stopped: this run did not reduce the open findings (2 before, 2 now). A person takes it from here." Or the stage that did not complete, and why. |

**Table.** Only findings with an ID. Statuses: `new`, `open`, `fixed`, `declined`, and `late` beside `new` for the exception in `state.md`. Leave the table out when no finding ever had an ID.

**Model line.** Copy your exact model ID from your own system prompt. Take stage 2's from what its agent returned. Never guess; write `not stated` if a model is not stated. When stage 2 did not run, name stage 1 only.

**Marker.** The last line, on one line, valid JSON, with the full sha. `open` lists the IDs that are open after this run. `read` is `true` only when the stage finished a read of the whole diff, in this run or an earlier one. A stage that started and did not complete is `false`, so the next run reads all of it.

## Inline comments

- Only findings first reported in this run get an inline comment. A `high` one begins with its ID in bold: `**S1-2** …`.
- A finding that stays open from an earlier run gets no second comment. Its table row is enough.
- Medium and low findings from a stage's first read are posted inline as `engwire-review` describes, without an ID.

## Event

`APPROVE` only when the verdict is `passed` **and** every approval condition in `engwire-review`'s `post-review.md` holds. Otherwise `COMMENT`. On your own pull request it is always `COMMENT`: GitHub rejects an approval from the author.

## Report

End your output with this line, exactly, as the last line:

```
staged-review: <passed|open|needs-human> | stage 1: <n> open | stage 2: <n> open|not started | <review URL>
```

When nothing was posted (the pull request closed, the account changed, a bad invocation), the last line is `staged-review: not-posted | <reason>`.
