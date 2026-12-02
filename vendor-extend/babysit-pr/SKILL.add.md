## In assflow: self review

This part is added by assflow (`vendor-extend/babysit-pr/`), not by the skill's author. It applies only when the PR has the label `self-review`. With that label, a reviewer that runs as the user (Engwire) reviews the PR and posts the review **from the user's own account**.

### Waiting for it

The waits above do not report it. T3 Code's watcher skips the user's own reviews, and a review with no line comments leaves no thread for `pr-wait`. So, next to the normal wait, run `self-review-wait` from this skill's directory (use its absolute path) as one background command:

```bash
self-review-wait <pr> [--repo owner/name] [--timeout 30m]
```

It exits 0 with the review URL when the user's next review arrives, 1 on timeout or when the PR closes, and 2 on bad input. It reads GitHub once a minute and always ends. It is the one waiting script besides `pr-wait` that this skill allows, because no watcher reports the user's own review.

Run it the way your harness waits on a background command. In Claude Code use a background command or Monitor. Elsewhere run it as one long command.

### Acting on it

Treat it like any other reviewer: verify each finding against the code, fix the real ones, and reply with a reason to the rest.

After you push the fixes and update the PR description, ask for the next self review. Remove the label and add it again; adding it while it is already there does nothing:

```bash
gh pr edit <pr> --remove-label self-review && gh pr edit <pr> --add-label self-review
```

Then run `self-review-wait` again.

### When to stop

Ask again only when both are true:

1. The last self review had at least one `high` finding (one that withholds approval).
2. This push fixes at least one of those findings.

Otherwise:

- **No `high` findings** in the last self review: the self review is done. Carry on with the normal babysitting.
- **The new self review has as many `high` findings as the one before, or more:** stop asking. Tell the user which findings keep coming back. One more round will not settle them.
