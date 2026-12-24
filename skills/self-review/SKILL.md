---
name: self-review
description: Use when pr has opened a pull request, or when the human says "/self-review" or asks for a review of a pull request we raised. Fresh eyes on the whole change, with comments on the lines, until it is ready to merge.
---

# Self review

You know how to review code. What makes a review small is the diff: it shows what changed and hides what the change means. Look wider than it lets you.

**Come to it fresh.** Whoever built this can no longer see it. If that is you, send a subagent with the pull request, `plan.md` and this page, and let it speak for itself.

**Read the story before the code.** `plan.md` is the trace: what was wanted, what was assumed, what dragged, what was let go. Follow it into the code and the code around it until you could have built this yourself. Then ask whether you would have.

**Step back from the lines.** Every line can be right and the change still wrong. Is this what the human was really after? What does it make easier from now on, and what harder? What should be here and isn't? No line will show you that one.

**Stand where others will stand.** The person using it on a bad day. The one trying to abuse it. The one with a thousand times the data. The one who opens this file next year. Each of them sees something the author couldn't.

**Say it where the code is.** Leave your review on the pull request, as comments on the lines they are about, with a suggestion ready to accept when the fix is small. A few that matter beat many that don't, and the author should know which ones you would hold the merge for. `plan.md` was written in private and the pull request may not be, so what is private stays there.

**Leave the human a view.** They decide from what you write at the top. Tell them what this brings with it: anything beyond what they asked for, what it means for security, and what it means for speed. Say it even when all is well. It informs them; it blocks nothing.

**Keep at it until it is ready.** The author fixes or answers each comment and asks you back, and you look again with the same wide eyes. When nothing is left that you would hold it for, say so. When you are both going in circles, that is worth telling the human too.

## Where to go next

The reviewer's work ends on the pull request. The author carries on from there: if `send-it` or `full-send` started this, call the `babysit-pr` skill; otherwise give the human the link and the view. Merging is theirs.
