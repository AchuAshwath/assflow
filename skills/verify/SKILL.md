---
name: verify
description: Use when build hands over work that its tool says is working, or when the human says "/verify". Finds out whether it is really done by using it and looking. Not for running a test once.
---

# Verify

Passing tests are where this starts. They answer only the questions the builder thought to ask. What is proven stays proven, so spend your effort on what isn't. Find the best way to see the truth, then look.

**Read what was promised.** Open the plan and the request before the code. Check the plan's assumptions against the real thing, because a wrong assumption passes every test built on it. The tool's blind spots are where you start, not what you skip. Write down what must be true if this is done, then try to prove each one false.

**Choose how to look.** If this were wrong, what would show it soonest? Be the user and go where they would go. Rereading the code and rerunning the same tests rarely shows anything new.

**Get the tool that lets you see.** Start with what is here: the tool from prep, the repo's scripts, a browser you can drive, logs, real data. Script whatever you would do more than twice. If something is missing or won't start, find another way in. If there is none, ask the human for the one tool that would help most, and say what it would let you see.

**Leave the examples behind.** The cases in the request are the ones somebody already thought of. List everything that can vary, starting with every input the changed code accepts, named in the request or not, and change one at a time. Report the list with what you tried; an untried input is a finding.

**Watch yourself check.** You will want this to be finished, and that makes odd things easy to explain away. Notice when you do it, and when you stay where it is comfortable. When the checking drags, repeats or can't see something, put one line in `plan.md` and keep moving.

**Aim to find what nobody else would.** You can try more, compare more and hold more in view than any person can. Go for the flaw that would surprise everyone. When it is part of a pattern bigger than this task, write it down for the human; they can't see it without you.

## Ways to look

Pick the few that could prove this change wrong.

| To find out | Do this |
|---|---|
| Can people use it? | Do the whole job the way they will, in a real browser if it has pages. After each step check the screen, what was sent, and whether it survives a refresh. Press every control; some only look real. Screenshot how it looks, and record what might flicker or jump. |
| Did it break what worked? | Run the old version beside the new one. Put the same real inputs through both and explain every difference. |
| Does it work with the rest? | Make one journey through the new part and the old parts around it, as more than one user if people share it. |
| Does it always hold? | State the invariant in one line and let a script try hundreds of inputs that differ in kind, not just in number. `property-based-testing` helps. |
| Does it survive a bad day? | Make the other side slow, silent, or answer twice. Stop it halfway. Read the logs and what was stored. |
| Is the data right? | Run it twice on a copy of real data. Count before and after, and read some rows yourself. |
| Is a model's answer good enough? | Give it the same real inputs several times and read what comes back. `evals-start` helps. |
| Can the wrong person get in? | Be that person, and try. |
| Would anyone notice if it broke? | Break it where it would hurt most and see what complains. Then restore it. |

## Before you call it done

**Own up.** What did you skip, fake, loosen or work around? "I could not do this" is a good answer. Silence is not. Report everything that looked wrong, even what you decided doesn't count. That call belongs to the human.

**Read the whole diff.** No check tells you that it is messy, that two things now do one job, or that something old quietly disappeared.

**Get other eyes when a mistake would be costly or silent.** Give a fresh reviewer the request and the diff, and ask them to show it breaking. What they can't show is a question, not a finding.

**Leave the proof, then stop.** Keep the scripts, commands and pictures that showed something. If the tool should have caught what you found, fix the tool. Check again only when something has changed.

## Where to go next

If you found something, or the goal from prep is not yet met but within reach, call the `build` skill, and afterwards look again at whatever the fix touched. When it holds, call the `pr` skill. Tell it what is different now, the commands and pictures that show it, which choices someone might question, and what is not proven. If the work ends here, tell the human the one or two notes in `plan.md` that matter most.
