---
name: build
description: Use when prep hands over, or when the human says go on work that has been prepared ("/build"). Short reminders to keep in mind while building. Not for small edits.
---

# Build

Prep settled what to build and how you will see it work. You know how to write it. These are the things that slip while you do.

**Let the tool lead.** Get one thin path working end to end, riskiest part first. Then change a little, run the tool and go where it points. When it complains, find the cause; silencing it only hides the problem.

**Add as little as you can.** Is it already there? Was it asked for? Can something go now? Writing is free for you, but everyone who comes later has to read it.

**Own what you touch.** The next one to change this starts from what you leave, and it may well be you. One source of truth for each value, one name for one thing, one way to do it. Where your change meets something doubled or tangled, leave that spot simpler than you found it. Delete what you replaced. What lies further away goes in `plan.md`.

**Lift your head.** The code in front of you starts to feel like the whole world. Each time the work moves to a new kind of thing, ask its question from the table below. Someone is waiting for you, so before anything slow, ask what it will tell you that something quicker wouldn't. When something drags, repeats, gets in your way or looks wrong nearby, put one line in `plan.md` and keep moving.

**Aim for what nobody thinks is possible.** You can hold more of this in view at once than any person can, so you will see patterns and shortcuts they never would. Keep the plan, and build towards a result that sounds unreasonable. When a pattern is bigger than this task, write it down for the human; they can't see it without you.

**When it fails twice, doubt the assumption.** Both attempts shared one. Name it and test it. If the cause is still unknown, call `diagnosing-bugs`.

## What you are touching

You know how to do each of these well. They go wrong when your mind is on something else. Open the skill beside a question only when you can't answer it from what you know and what the repo shows. If a skill you opened was wrong, or you needed one that isn't there, note it for the human.

**Anything people will look at.** You will add until it feels complete. They need it to be obvious. What did they come to do? What is redundant? Does the new part look as if it was always there? Does it hold when the real content is long, missing, loading or broken, on a small screen, or without a mouse? Then use it as they would, because a screenshot hides what flickers and jumps.

Taste is yours to bring, and the default look is the one you won't notice you chose. For a new look, open `frontend-design` first, or `design-taste-frontend` for a company website. If you are stuck on the parts, open `shadcn`, `vercel-react-best-practices` or `accessibility`.

**Everything else:**

| Touching | Ask yourself | Stuck? Open |
|---|---|---|
| Stored data | Who else reads or writes it? What does the old code do with it during the rollout? What if two writes race? | `mongodb-schema-design`, `mongodb-query-optimizer`, `deprecation-and-migration` |
| A model | What if it refuses, stops halfway, never stops, or is confidently wrong? | `evals-start`, `mcp-builder` |
| A service | Who is calling, is this theirs, and what are you returning? | `fastapi`, `pydantic` |
| Another system | Is this what it does today, or what you remember? What if it is slow, or silent, or did the work and the reply was lost? | |
| Access, secrets, untrusted text | Who could abuse this, and what could they see or do? | `threat-model` |
| Anything that runs unattended | How would someone know it stopped working? | `observability-and-instrumentation` |
| Something other people's code depends on | What breaks for a caller you can't see? | `api-and-interface-design`, `deprecation-and-migration` |
| Code you move or remove | Why is it there, and who uses it in a way a search won't show? | `codebase-design`, `deprecation-and-migration` |

## Where to go next

When the tool says the whole thing works, call the `verify` skill; working is not yet the same as done. When an answer or a failure shows that an assumption from prep was false, call `prep` with what you learned. Going back costs less than building around it.
