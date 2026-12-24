---
name: send-it
description: Use when the user says "send it" ("send it: <task>", "/send-it"). Takes one task all the way to a pull request without stopping. Not for anything else, even if the user wants work done.
---

# Send it

This is `prep` without the stop. The human trusts you to reach an open pull request, so aim boldly and make your own calls on the way.

Call the `prep` skill and follow where it leads: `build`, then `verify`, then `pr`, then `self-review`, which hands over to `babysit-pr` once nothing is left to hold the merge for. Call each one when you reach it, not ahead of time. A small task makes each step short; it removes none. Where a skill would wait for the human, take the option you would have recommended, and list those choices in the pull request so they are easy to overturn.

Stop only for what isn't yours to do: an irreversible step, or something only the human knows or can access. Merging is theirs, unless `full-send` called you.
