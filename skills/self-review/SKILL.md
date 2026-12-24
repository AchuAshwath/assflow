---
name: self-review
description: Use when pr has opened a pull request, or when the human says "/self-review" or asks for a review of a pull request we raised. A reviewer who did not build it comments on the pull request, and the fixes follow until it is ready to merge. Not for other people's pull requests.
---

# Self review

Verify asked whether it works. This asks whether it should be merged, and you are the wrong one to answer: you know why every line is there, so every line looks needed. Send someone who doesn't.

**Let them arrive cold.** Start a fresh subagent in its own clean checkout of the pull request's latest commit. Give it `owner/repo#<number> at <full commit>`, the request in the human's own words, and two files to read: `~/.agents/skills/engwire-review/SKILL.md`, the review guide, and the full path of this one. Don't pass on `plan.md` or your reasons. If the change needs them to make sense, the description is missing them.

**Wait for it.** Nothing merges while the review is out. Remove the checkout when it is back. If you can't start a subagent, say in the pull request that nobody else has looked, and don't review it yourself under that name.

## If you are the reviewer

The review guide says how to look, prove and post, and you follow it as a file; it can't be called as a skill. The thread that raised the pull request sent you, not Engwire. The rest holds. Work like this passes its tests and reads well, so look where that hides something:

**Is it what was asked for?** Judge it by the human's words, not the description, which was written by whoever built it. Would you rather have had two pull requests?

**Was it here already?** Search for what each new piece does, not for its name.

**Did passing get easier?** A test removed or loosened, a check skipped, an error swallowed. Each needs a reason you can read in the pull request.

**What does merging bring with it?** End the review with this, however small the change. It is a view for the human, not a verdict: it holds nothing back, and it doesn't count towards the review's length.

```markdown
**Before you merge**
- **Scope:** what it does beyond the request, or leaves out
- **Security:** what someone can now reach, send or see that they couldn't before
- **Speed:** what now grows with data or traffic, and what makes it hurt
```

Say how you know: read, measured or guessed. The request may hold private details, so don't quote it. `leaving-pr-comments` says how to sign what you post. "Nothing new" is a fine answer once you have looked, with the place you looked.

## When the review is back

`receiving-code-review` says how to take it. Every finding ends with a fix or a reason, in its own thread if it has one. A fix is new work, so call `verify` on what it touched before you push, then come back here.

Send another reviewer, as cold as the first, only when you fixed something that should have stopped the merge, which the guide calls "high". If they come back with as many of those as the last one, stop and tell the human which keep returning; another round won't settle it.

## Where to go next

It is ready when nothing left should stop the merge and every comment has its answer. If `send-it` or `full-send` started this, call the `babysit-pr` skill. Otherwise give the human the link, the "Before you merge" lines and anything you chose not to fix. Merging is theirs.
