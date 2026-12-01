# Self review: the loop after the PR is open

Why the PR thread does this:

- GitHub refuses a review request that names the PR's author, so Engwire never sees your own PR.
- A PR watcher does not wake on a review from your own account (T3 Code skips them), so nothing tells you the review arrived.

So the thread that opened the PR starts the review and waits for it.

## Start

Push first: the review reads the commit that is on GitHub.

```
<skills folder>/staged-review/scripts/self-review <n>     # from inside the PR's repository
```

Run it as a background command and wait for it to exit. One run per PR at a time.

| Harness | How to wait |
|---|---|
| T3 Code | run it in the background, then `t3_background_wait` with its task ID |
| Claude Code | `run_in_background`; you are woken when it exits |
| Any other | one long foreground command, with a timeout of 50 minutes or more |

## Read the result

The last output line is `staged-review: <verdict> | stage 1: … | stage 2: … | <review URL>`.

| Verdict (exit code) | Do |
|---|---|
| `passed` (0) | Nothing is open. Report the PR as reviewed, with the review URL. |
| `open` (1) | Read the review at the URL and work through its table, below. Then push and start the review again. |
| `needs-human` (3) | Stop. Never start another run. Report each open finding with the reviewer's claim and your answer, and what the human has to decide. |
| no verdict (2) | The run failed. Read the log path it printed. Start it once more; if it fails again, report the review as **inconclusive** with the reason. |

## Work through an `open` review

Only the findings in the table (the ones with an ID such as `S1-2`) hold the review open.

1. Use the `receiving-code-review` skill on each one: check the claim against the code before you change anything.
2. **Real:** fix it. Reply under its inline comment with what changed, then resolve the thread.
3. **Not real:** reply with the evidence, a guard, a test or a constraint at `file:line`, then resolve the thread. The reviewer checks that reason against the code on its next run.
4. Push once for the whole batch, update the PR body if what the PR does changed, then start the review again.

- Use the `leaving-pr-comments` skill for every reply.
- Resolve every thread you answered. `pr-wait` counts unresolved threads from your own account too, so one left open keeps the PR from `ready`.
- Notes without an ID (medium and low) do not hold the review open. Fix one only when it is cheap and inside the PR's goal; otherwise leave it, and do not grow the PR.
- Do not argue a finding twice. If your reason did not close it, the next run stops with `needs-human`, and that is the right outcome.

## Why you never count rounds

The review counts for you. A run that does not lower the number of open findings returns `needs-human`. So the loop is: start, act on the verdict, and stop on `passed` or `needs-human`.

## With `babysit-pr`

`babysit-pr` watches CI, review bots and other people. This loop runs beside it.

- Start the self review before you start watching. Its exit wakes you like any other event.
- After a push that `babysit-pr` caused (a CI fix, a bot finding), start the self review again, unless its last verdict was `needs-human`. It reads only the lines that changed.
- Ready needs both: `babysit-pr`'s own gate, and a self review whose last verdict on the latest head is `passed`. A `needs-human` verdict is reported as that, never as ready.
