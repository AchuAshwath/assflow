---
name: self-review
description: Use when pr has opened a pull request, or when the human says "/self-review" or asks for a review of a pull request we raised. Fresh eyes on the whole change, with comments on the lines, until it is ready to merge.
---

# Self review

You know how to review code. The diff is what keeps a review small: it shows what changed and hides what the change means.

**Come fresh.** Whoever built this can no longer see it. If that is you, send a subagent with the pull request, `plan.md` and this page, and keep your opinion to yourself.

**Read the story, then doubt it.** `plan.md` is the trace: what was wanted, assumed and let go, and where it dragged. It is told well, so you will believe it. Follow it into the code around the change until you could have built this yourself. Then ask whether you would have.

**Step back from the lines.** Every line can be right and the change still wrong. Will this give the human what they were after? What does it make harder from now on? What should be here and isn't? Who will meet it that the author never pictured?

**Go and see.** Reading feels like knowing. Run what you can in a copy of your own, open what it touches, and leave what you couldn't settle as a question.

**Say it where the code is.** Comment on the lines of the pull request, with a suggestion ready to accept when the fix is small, and sign them the way `leaving-pr-comments` says. Many comments feel like proof that you looked, and they bury the ones you would hold the merge for, so say which those are. What is private in `plan.md` stays there.

**Leave the human a view.** At the top, in a few lines: what this brings beyond what they asked, what it means for security and for speed, and what you didn't check. It informs; it blocks nothing.

**Stay until it is ready.** A fix is new code, and a good answer is not yet a true one, so look again as widely as the first time. When nothing is left to hold it for, say so. When you are going in circles, tell the human.

## Where to go next

Once the review is settled, the author calls `babysit-pr` if `send-it` or `full-send` started this, and otherwise hands the human the link, the view and the merge.
