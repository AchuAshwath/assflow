---
name: plot
description: Lays out a build plan from verified facts and has it attacked - approach with the option not taken, places touched, blast radius, slices, a test list in cultivate's format, assumptions and open decisions - written to the plan file that cultivate builds from. Use only when the user says "plot" a plan ("plot this", "/plot") or when prep calls it. Not for charts or graphs (use dataviz).
---

# plot

Mark out the beds before planting: where each change goes and why. plot writes a plan, not code. Needs: `till-report.md` and `facts.tsv` (bed and field size) — without them, go back to prep. Build only on confirmed facts; the rest are assumptions or questions.

## Steps

**Seed size:** write only the six lines (`../prep/references/plan-file.md`); skip steps 1, 4, 5, 7, 8 and 10.

1. **Approach.** At most 2 options side by side, with the real effect of each. Pick one, say why, and say why not the other. Draw it (flow or before/after) when that is clearer. A design, never a sprint or timeline table.
2. **Cut.** The smallest plan that meets "done when". Anything else goes to Out of scope or a follow-up.
3. **Places touched.** Every `file:line`, including callers, background jobs, scripts and the UI that reads the output.
4. **Blast radius.** What else could break outside the diff (data already stored, other consumers, the wire format). Name the one fact the change is safe because of, and how it will be proven by running code. Set `Risk: auth | money | migration | delete | none` in the plan; cultivate's extra review keys off it. (pstack `blast-radius`)
5. **Slices.** Vertical: each slice is one behaviour, end to end, testable alone. Mark each "needs input: yes / no", its **area** (the repo, or the package in a monorepo, whose files it changes) and **depends on** (the slices it needs first, or `-`). Slices in different areas with no dependency can be built at the same time. When two areas meet (an API both sides use, a field name, a generated file), write that **contract** in the plan (shape, names, one real example) so each side builds against it.
6. **Test list.** One row per behaviour: `behaviour · input · expected (literal) · source of the expected value · wrong version it catches`. Name the public interface each row is tested through (`Test at`); the human approves it with the plan, so `tdd` does not ask again. Format: `../cultivate/references/test-list.md`.
   - **Edge rows are required, not advice.** For every input, write endpoint and parser the change adds or touches, add a row for each case that applies: missing or `None`, blank, padding and letter case, too long or out of range for where it is stored, another spelling of the same value (leading zeros, `OL123W` vs `123`, a path vs a key), non-ASCII, and the wrong type (a list where a dict is expected).
   - **Reader rows.** One row for each other reader or writer of what changes: other endpoints, background jobs, merges and redirects, deletes and account clean-up.
   - An edge you decide not to handle is a Decision with its reason, not a silent gap.
7. **Skills for the build.** 1-3 stack skills from `../cultivate/references/skill-map.md`, each with why. API change: use the `api-and-interface-design` skill now. Removing or migrating something: use the `deprecation-and-migration` skill. Auth, money or user data: use the `threat-model` skill.
8. **Decisions.** Settled ones (base branch, reviewer, names) from the sources. Open ones, each with a recommendation. yolo mode: answer them yourself as assumptions (`question · answer · source · what changes if wrong`).
9. **Fill** plan.md (`../prep/references/plan-file.md`). Keep its `## Receipts` block; append, never overwrite.
10. **Attack.** Use the `soil-test` skill with the plan as target (bed: one fresh sub-agent; a self-attack does not count) (skip for seed size). Apply proven findings: each fix becomes a test-list row, with its own edge rows. Record `Attack: …`, bump the version.

## Rules

- No product code and no test code in the plan. Names, places and behaviours only.
- Real values in the test list and the example.
- Every fact in the plan traces to a row in `facts.tsv`.
- Field size: split into PR families first; one plan each; say the order and what depends on what.

## In assflow

Called by: prep, human · Uses: soil-test, api-and-interface-design, deprecation-and-migration, threat-model · Next: return the absolute plan path to prep.
