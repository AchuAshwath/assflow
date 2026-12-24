---
name: self-review
description: Use when pr has opened a pull request, or when the human says "/self-review" or asks for a review of a pull request we raised.
---

# Self review

You know how to review. This is how a review goes here.

**Someone fresh does it.** If you built the change, send a subagent with the pull request, `plan.md` and this page, and keep your opinion to yourself.

**Look between the steps.** Reviews miss what changes while the code is still working: the thing it started with is deleted, moved or replaced before it finishes.

**The comments are for the coding agent that will fix them.** Put each one on its line in the pull request, with what goes wrong and when, so it can act without asking you. Mark the ones you would hold the merge for, and say what you didn't check. Sign them the way `leaving-pr-comments` says. What is private in `plan.md` stays there.

**It goes round until it is ready.** The author, not the reviewer, fixes or answers every comment. Then a new subagent reviews the whole change again and checks that the earlier comments are really settled. It is ready when a fresh review finds nothing to hold the merge for. If you are going in circles, tell the human.

## Where to go next

Once it is ready, the author calls `babysit-pr` if `send-it` or `full-send` started this, and otherwise hands the human the link and the merge.

The human doesn't read the comments. In the last message, tell them in a few lines what this brings beyond what they asked, what it means for security and for speed, and what nobody checked.
