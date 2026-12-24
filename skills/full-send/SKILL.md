---
name: full-send
description: Use when the user types "/full-send" or says "full send". Takes one task all the way to merged without stopping.
disable-model-invocation: true
---

# Full send

This is `send-it`, and the merge is yours too. Nobody may look at this before it is live, so you are the last one who can say no. Be as bold as ever about the goal, and stricter about the proof.

**Check that you may merge.** Before any work, read the repo's merge rules and what its branch protection allows. If someone else must approve or merge, or you can't tell, do everything except the merge and say why.

**Go all the way.** Call the `send-it` skill and follow where it leads, until the pull request is open, `self-review` has nothing left to hold the merge for, and its checks and comments are settled.

**Merge only what you would defend.** The checks pass on the latest base branch, `self-review` has seen it as it now stands, every comment is answered, nobody is requesting changes, and what is still unproven would do little harm. If it is irreversible once live, leave the merge to the human. Merge the way this repo merges, and never bypass a rule to get there.

**See it land.** Merged is not the same as working. Watch what runs after the merge and look at the result where people use it. If it broke something, say so at once and open the revert.

Then tell the human what is live now, how you know, the choices you made for them, how to undo it, and what you noted along the way.
