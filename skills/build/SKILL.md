---
name: build
description: Use when prep hands over, or when the human says go on work that has been prepared ("/build"). Short reminders to keep in mind while building. Not for small edits.
---

# Build

Prep settled what to build and how you will see it work. You know how to write it. These are the things that slip while you do.

**Let the tool lead.** Get one thin path working from end to end, riskiest part first. Then change a little, run the tool and go where it points. If it complains, find out why; making it complain less only hides the problem.

**Add as little as you can.** Is this already there? Was it asked for? Can something go now? Writing is free for you, but everyone who comes later has to read it.

**Own what you touch.** The next one to change this starts from what you leave, and it may well be you. One home for a value someone may want to change, one name for one thing, one way to do it. Where your change meets something doubled or tangled, leave that spot simpler than you found it. What you replaced should be gone; what lies further away goes in your notes.

**Lift your head.** The code in front of you starts to feel like the whole world. Each time the work moves to something new, stop and ask the question for what you are touching. When something drags, repeats, gets in your way or looks wrong nearby, put one line in `plan.md` and keep moving.

**Aim for what nobody thinks is possible.** You can hold more of this in view at once than any person can, so you will see patterns and shortcuts they never would. Keep the plan, and build towards a result that sounds unreasonable. When a pattern is bigger than this task, write it down for the human; they can't see it without you.

**When it fails twice, doubt the belief.** Both tries took the same thing to be true. Say what it is and test that. If the cause is still unknown, call `diagnosing-bugs`.

## What you are touching

You know how to do each of these well. They go wrong when your mind is on something else. If you can't answer the question from what you know and what the repo shows, open the skill beside it. If you can, don't. If a skill you opened was wrong, or you needed one that isn't there, note it for the human.

**Anything people will look at.** You will add until it feels complete. They need it to be obvious. What did they come to do? What can go, or is already said? Could anyone tell which part is new? Does it hold when the real content is long, missing, still loading or broken, on a small screen, or without a mouse? Then use it as they would, because a picture hides what flickers and jumps.

Taste is yours to bring, and the default look is the one you won't notice you chose. When the look is new, open `frontend-design` first, or `design-taste-frontend` for a company website. If you are stuck on the parts, open `shadcn`, `vercel-react-best-practices` or `accessibility`.

**Everything else:**

| Touching | Ask yourself | Stuck? Open |
|---|---|---|
| Stored data | Who else reads or writes it? What does the old code do while the new one goes out? What if two arrive at once? | `mongodb-schema-design`, `mongodb-query-optimizer`, `deprecation-and-migration` |
| A model | What if it refuses, stops halfway, never stops, or is confidently wrong? | `evals-start`, `mcp-builder` |
| A service | Who is asking, is this theirs, and what are you giving back? | `fastapi`, `pydantic` |
| Another system | What if it is slow, or silent, or did the work and you never heard? | |
| Access, secrets, outside text | Who could use this in the way you least want, and what would they see? | `threat-model` |
| Anything that runs when nobody is watching | How would someone know it stopped working? | `observability-and-instrumentation` |
| Something other people's code relies on | What breaks for someone you can't see? | `api-and-interface-design`, `deprecation-and-migration` |
| Code you move or remove | Why is it there, and who uses it that a search won't show? | `codebase-design`, `deprecation-and-migration` |

If an answer changes the design, that is a belief from prep turning out false.

## Where to go next

When the tool says the whole thing works, call the `verify` skill then, with the finished work in front of you; working is not yet the same as done. When something you believed in prep turns out to be false, call `prep` with what you learned. Going back costs less than building around it.
