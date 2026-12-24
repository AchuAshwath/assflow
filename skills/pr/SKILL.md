---
name: pr
description: Use when you open a pull request, write or rewrite its title or description, or push a branch for review ("raise a PR", "make this reviewable"), and when verify hands over finished work.
---

# PR

The reviewer has the change open and one minute for it. Help them decide.

**Send only what belongs.** Start from the latest base branch. Stop anything still writing files, then read exactly what you are about to commit. If it can't be explained in a minute, split it.

**Let them see it.** Someone should understand the change from the pictures alone, before reading a word. A table lists facts; it does not show how something looks or fits together.

**Be straight about the risk.** The reviewer trusts what you admit more than what you claim.

**Give back what you learned.** Look back over the whole run, with your notes in `plan.md`. What slowed you down, and what would you do differently? What looked wrong nearby, or is part of something bigger than this task? Which skill was wrong or missing? Only you saw it, and it can make every task after this one better. It goes under "Along the way", written for anyone who can read this repo. Security holes and private details stay out; tell the human about those directly.

## The description

If the repo sets its own headings, in a template or its `AGENTS.md`, keep them and put these parts where they fit. Otherwise use this, and drop a section only when it has nothing true to say.

```markdown
## What changes
What was wrong, and what is true now, for someone who was not there. Link the issue.

## Before and after
The pictures, then the command or steps that reproduce it.

## Merge danger
**Door:** two-way (a revert undoes it) or one-way, and why
**Blast radius:** what breaks, and for whom, if this is wrong
**Safe because:** the one fact, and how it was proved

## Not proven
What you could not check, what you left out, and the choice to think hardest about.

## Checked
Each command you ran, and its real result.

## Along the way
What this work taught you about working here: what made it harder than it should be, and what would make the next task better.
```

## Before and after

Every PR shows both sides, in the form that fits what changed:

| What changed | Show, before and after |
|---|---|
| Anything people look at | Screenshots of every screen and state it touched, in each theme and at each size it supports. The same page, size and data on both sides, cropped to what changed. A recording when it moves. |
| How the code or system fits together | Two Mermaid diagrams, one of how it was and one of how it is, with the changed part marked |
| What happens, and in what order | Two Mermaid flows, or the old and new steps side by side |
| How it behaves over time | Two timelines. Say so on the picture if it is simulated. |
| What comes out | The same real input through both, with the two results |
| Speed or cost | The two numbers, how you measured them, and how much they vary |

Take "before" from the base branch. Look at every picture yourself; if you can't see the difference, neither can they. Keep the few that carry the change in view, and fold the rest away.

## Putting images in

Save them outside the repo, use their full local paths in the description, and let the GitHub command line upload them:

```bash
gh pr create --base <branch> --title "..." --body-file body.md --attach /full/path/before.png --attach /full/path/after.png
```

It swaps each path for a GitHub link. For a PR that is already open, `gh pr edit <number>` takes the same files. Read the description back and check that no local path is left. Images never go into git, in this branch or any other. If you can't take or upload one, say so in the PR and tell the human.

## Open it

Open it ready for review, not as a draft. Then, if the repo has a "self-review" label, put it on: it asks the human's own reviewer for a review.

```bash
gh label list --limit 200 --json name --jq '.[].name' | grep -x self-review
gh pr edit <number> --add-label self-review
gh pr view <number> --json labels
```

The last line must show the label. If the first prints nothing, skip the rest and tell the human that the repo has no such label.

When a later push changes what the PR does, update the description and the pictures to match, and use `leaving-pr-comments` to say what moved.

## Where to go next

If writing the description shows you a problem in the change, fix it and call `verify` again; don't list it as known.

Give the human the link, what changed and what needs their decision. From what you learned, tell them the one or two that matter most, what each costs and the fix you suggest, and offer to do each one separately. If there is nothing, say nothing. Merging is theirs, unless `full-send` started this.

If `send-it` or `full-send` started this, don't stop there: call the `babysit-pr` skill, and save what you learned for your last message.
