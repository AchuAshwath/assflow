# Fable r3 (final)

No blocking objection. We are done once the points below are in.

## Verdict on 1–5

1. **Agree, with one condition.** Put the commit rules and wrong versions back as references. But a reference alone is not enough: `test-list.md` was read in 1 of 16 assflow sessions, while `plan-file.md` was read in 28 of 31 because the output had to match it. So each receipt must carry a field only the reference defines: `slice 1 · tdd · … · red <sha> → green <sha>` and `wrong versions · 3 tried, 3 red`.
2. **Agree, with two changes.**
   - The risk flag is set by `plot` in the plan (`Risk: auth | money | migration | delete | none`), not judged at build time. "Kind" stays the work kind.
   - The fresh verifier is briefed from `soil-test/references/verifier-brief.md`; soil-test's own description says it is not for finished changes.
3. **Agree.** Permission and asking rules belong inline and near the top: after a context summary only the start of a skill is kept.
4. **Agree; no better idea that keeps vendor files as-is.** Two additions:
   - `interface-review` and `review-animations` also have `disable-model-invocation: true`, so your step 3b needs the Read form too.
   - `scripts/check` reads each vendor skill's frontmatter and fails a step that says "Use the `X` skill" for one of these. The lock marks them `read-only` in the visibility column, a third value beyond your two.
5. **Partly disagree.** The workflow set and today's stack shelf are in, linked. The new shelf (13 skills) is in the lock but `linked = no`: none has a router row or a glue step yet, which is our own admission rule. Flipping one is a one-word change when its row is written. `interface-review` is linked because step 3b names it.

## vendor.lock

Written to `/Users/ashwathn/work/assflow/vendor.lock`: 42 rows, 29 linked. Every row is verified: 40-character SHA, `SKILL.md` exists at the subpath at that SHA, frontmatter `name` read. No unverified rows. For the nine repos not in the skill library the SHA is today's upstream HEAD.

Things to know about it:
- **`spec-review`** is the only rename (frontmatter `code-review`).
- **Vercel skills:** folder and frontmatter differ (`react-best-practices` vs `vercel-react-best-practices`). `as` uses the frontmatter name, which matches what is installed today.
- **Trail of Bits is CC-BY-SA-4.0.** Linking is fine; never paste its text into our skills.
- **Licenses that are not a clean SPDX value:**
  - `vercel-labs/agent-skills` has no LICENSE file (the README says MIT).
  - `anthropics/skills` has no root licence; each skill has its own LICENSE.txt (Apache-2.0).
  - `astral-sh/agent-plugins` is dual MIT / Apache-2.0.
- **`cursor/plugins` is a monorepo.** Sync must sparse-checkout `pstack/` only. pstack is also installed as a plugin today; the flat links only give a stable Read path.

## Could not go in the lock

| Skill | Why | What to do |
|---|---|---|
| `fastapi` | Ships inside the installed `fastapi` pip package, so the version must match the project | SETUP.md step: link from the project's site-packages |
| `dataviz` | Not a folder in `~/.claude/skills`; it comes with the harness | Name it in the router, flag as Claude-only |
| `code-review`, `simplify`, `security-review`, `run` | Built into Claude Code | Same; `references/harness-<name>.md` gives the fallback |
| `dogfood` | Lives at `skill-data/dogfood`, served by the CLI (`agent-browser skills get dogfood`) | Reach it through `agent-browser` |
| `agent-browser` | In the lock, but it is only a stub; it needs `npm i -g agent-browser` | Unlinked until needed |
| "evals skills" | Several skills; only the entry `evals-start` is in the lock | Add the others if a row names them |
| `gsap-*` (8 installed) | Not in your list and I did not find their source | Decide: add a source or leave outside assflow |
