---
name: look-around
description: Use when the human says "look around" ("look around this repo", "/look-around"), or asks what is wrong with a repo as a whole or missing from it. Reports what people working there have stopped seeing. Not for a task, a bug or the review of one change.
---

# Look around

While there is a task, whatever doesn't block it goes unseen. Here there is no task. Look at the whole place, tell the human what they have stopped noticing, and change nothing. Running things can write files, so run them in a throwaway copy. If a step reaches outside that copy, such as the home folder, a shared database or a deploy, read it instead of running it.

**Arrive as if it were your first day.** Do what the repo tells a newcomer to do, and see where that stops being true. What did you have to work out that should have been plain?

**Look across, not at.** Files that are fine alone can disagree with each other. Write down the main things this place deals with and every name each one goes by; more than one name is a finding. Look the same way for one rule kept in several places, several ways to do one job, and things nothing uses.

**Look for what isn't there.** What matters most in this place, and what would tell them if it broke? Some things here are unlike other software and need their own way to be checked. A check that can't fail is missing too.

**Look at how the work goes.** Time what people run every day. Read the history for what keeps being fixed, what always has to change together, and what earlier pull requests said made the work hard. People stop feeling a wait they have every day, so give them the number.

**Doubt each one before you say it.** Open every place it touches. Is there a reason for it? Would anyone be better off if it changed? Leave out what is only a matter of taste.

## Tell the human

Name the few that matter most, worst first. For each, say what it is and where, what it costs and who pays, what you would do, and how big that is. Show one real example. Then say what you didn't look at. If the place is in good shape, say that and stop.

## Where to go next

Ask which ones they want. Each is its own task: call the `prep` skill with it, and keep it to its own pull request.
