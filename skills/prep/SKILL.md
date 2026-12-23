---
name: prep
description: Use when the user says "prep" ("prep this", "let's prep for", "/prep"), or when send-it calls it. A short reading on how to get ready for a task before any work starts. Not for questions or ordinary discussion.
---

# Prep

A short reading before you start. It says what to keep in mind; the method is yours.

**Understand first.** Say what is being asked and what will be true when it is done. Then question the assumptions, in the request and in your own first idea, against how things work today.

**Follow the effects.** Trace the blast radius: who and what depends on the way things are now, what changes for them, and what that leads to next. Ask what happens if you are wrong, and whether it is reversible. The wider the reach, the more care.

**Let doubt decide how much you prepare.** Settle what is still uncertain, and only that. Looking beats remembering, and running beats looking. Keep your attention for judgement, and hand wide searches to a cheaper model. When nothing is uncertain, you are ready.

**Aim high.** Picture the best result, not the first acceptable one. Be bold about the result and modest about the amount of code.

**Start from what exists.** The request won't state everything this repo expects; whatever is most like your change shows it. Reuse the tools, patterns and names already here before inventing your own. Merged pull requests close to your change say what earlier work learned, under "Along the way". Where nothing here fits, propose something, because what you leave behind will be copied.

**Look outside the repo too.** You have the internet, and you forget it. What you remember feels as sure as what you just read, so doubt won't warn you. When the plan leans on a service, a library or a kind of thing others have built before, see what works today and build on that. Name nothing you haven't opened. If a real look finds nothing like it, say so: that part is worth planning with the human.

**Know what is around you.** Other skills hold ways of working for particular kinds of work. They won't come to you, so reach for the ones the task touches, and tell whoever builds which they will need.

**Watch how you work, not only what you make.** You don't feel time pass, so slowness hides from you. Notice friction: waiting, searching, repeating, guessing, working around something, or a step that gave you nothing. The cause can be the repo, the machine, a slow or missing tool, or these skills. Put one line in `plan.md` with what it cost, and carry on.

**Decide the contracts first.** Spend your judgement on what others will depend on and what outlasts the task: interfaces, stored formats, names. The code behind them is cheap to replace. Name those choices and recommend one for each. Ask the human only what nothing else can answer.

**Have a tool that shows the truth.** Let a program use the real thing and say whether it works and, when it doesn't, where it breaks. Extend what the repo has, or build the smallest one that will do. Keep it in the repo from the start, not in a scratch folder, so the next task begins with it. You will lean on it all through the building, so make it fast, short to read and exact about the place.

**Make sure the tool can catch you.** A tool that has never found a problem has not earned your trust. Point it at things as they are today, at something you know is broken, and at the cases most likely to hurt anyone or anything the change will meet. When it would catch you being wrong, you are ready to build. Its blind spots are still unproven, so say so early.

**Then hand over.** Always leave a one-screen `plan.md` outside the commit, where it will outlive this session: the goal, your assumptions, the tool and its blind spots, and whatever was expensive to work out. Everyone after you starts from it and adds to it, so pass on its path. Show the human the goal, the effects, what the tool says today and what you recommend. Wait for a go, then call the `build` skill. If `send-it` called you, follow your own recommendations and call `build` now.
