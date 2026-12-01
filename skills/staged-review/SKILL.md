---
name: staged-review
description: Reviews a pull request in two stages and posts one GitHub review - stage 1 is the normal review (the engwire-review skill), and stage 2 (security and merge risk, on a fresh agent) starts only when stage 1 has nothing open. It reads its own earlier reviews on the pull request to know where it is, and hands over to a person when a run does not reduce the open findings. Use only when Engwire Runner or this skill's scripts/self-review invokes it with `owner/repo#123 at <sha>`. Not for a review someone asks for in a conversation.
allowed-tools: Bash, Read, Write, Grep, Glob, Agent, Skill, WebFetch, WebSearch
---

# staged-review

One invocation, one posted review, with a gate in the middle.

- **Stage 1** asks: does this change do what it says, and do it well?
- **Stage 2** asks: is it safe to merge? It starts only when stage 1 has nothing open. A security pass on code that is about to change is wasted.

Act only when invoked with `owner/repo#<number> at <40-hex-sha>`. Anything else stops here with one line and posts nothing.

This skill is `engwire-review` plus overrides. **First, read `<skills folder>/engwire-review/SKILL.md` and its three files.** Its standing rules govern this whole run: both stages, and every agent you start. Then copy steps 1–6 into your todo tool.

## Steps

1. **Orient and gather context.** `engwire-review` steps 1 and 2, unchanged: the checkout, the pinned diff, the description, the comments, the earlier reviews, the linked issue.
   Leaves: the login, `baseRefOid`, the scratch directory, one sentence on what the change is for.
2. **Read the state.** Follow `references/state.md`: find your own last staged review on this pull request and take its marker. No marker: this is the first run.
   Leaves: which stages were read before, the open findings, the last reviewed commit.
3. **Stage 1: the normal review.** `engwire-review` step 3 (its `review.md`: look, record, prove). What this run may read and record: `references/state.md`.
   Leaves: the stage 1 findings, each proved.
4. **Gate.** If stage 2 was never read and stage 1 has an open `high` finding, skip step 5. The body will say that stage 2 has not started.
5. **Stage 2: security and merge risk.** Follow `references/stage-2.md`: one fresh agent, then prove each of its candidates yourself.
   Leaves: the stage 2 findings, each proved, and the model that read them.
6. **Verdict, compose, post, report.** The verdict: `references/state.md`. The body, the event and the last output line: `references/post.md`. Everything else is `engwire-review` steps 4 and 5.

## Rules that keep it short and finite

- **Only `high` findings are counted.** `high` is `engwire-review`'s own level: withhold approval until it is addressed. Medium and low findings are posted once, on a stage's first read, and never again.
- **A stage reads the whole diff once.** After that it checks its open findings and reads only the lines that changed since its last review.
- **A run must make progress.** If a run ends with as many open findings as the run before, or more, the review stops and a person takes over. No round limit is needed: the count can only go down, or the review stops.
- **Style is not a finding.** `engwire-review` already says so. Do not post naming, formatting or "I would do it differently".
- **Never `passed` on a guess.** A stage that did not complete is reported as not complete.

## In assflow

Called by: Engwire Runner, pr (`scripts/self-review`), human · Uses: engwire-review, differential-review · Next: the report line from `references/post.md`; the caller decides what happens next.
