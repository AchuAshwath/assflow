# Example: a body that follows this skill

Repo template: *What changes / Type / Checked*. The skill's sections sit inside it.

```markdown
## What changes

Each page now paints once, in its final state: the sidebar stays still, the title no longer fades in, and saved
progress is there on the first frame. Closes #43.

| What the reader sees | Before | After |
|---|---|---|
| First sidebar link, y-position | 109px → 201px (92px jump at ~780ms) | 201px from the first frame |
| Page title | fades up from opacity 0, ~30 frames | opacity 1 on every frame |
| Done ✓ / partial ● marks, Next label | appear after paint | right on the first painted frame |
| Layout shifts per page switch (prod, throttled) | 4, incl. the sidebar (CLS 0.0095) | 0 |

Measured in Chrome 157 (normal launch), production build, click Next on Overview 01 → 02, light and dark,
new and returning reader, Fast-4G-like network with 4x CPU slowdown.

- Sidebar card: rendered by the new `site/src/components/Sidebar.astro`, not injected by `progress.ts`.
- Saved progress: a head script sets each element as the parser inserts it, before paint.

**Door:** two-way - CSS, markup and a client script; a revert restores the old behaviour, no stored data changes.
**Blast radius:** layout of every docs page (sidebar, title, footer); readers' saved progress is read, never rewritten.

Not in this PR: Mermaid rendering (#44), Scenario pages (#46).

## Type

- [x] Website (`site/`)

## Checked

- `npm run lint` ✅ · `check_modules.py` ✅ 0 problems · `npx astro check` ✅ 0 errors · `npm run build` ✅ (after rebase)
- Clicked through: tick a box → ● in sidebar; Next → ✓ and 1/10; badge undo → back to "✓ Complete and continue"

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

## Why each part is there

| Part | Why |
|---|---|
| First sentence states the reader's result, not the code | The reviewer learns the "what" before reading the diff |
| Before/after table with real numbers | Evidence, not a claim; the reviewer can compare without running it |
| One "Measured in…" line | Lets anyone repeat the measurement; states the setup that the numbers depend on |
| Two bullets with real paths | Names only the files that carry the change |
| Door + blast radius | Tells the reviewer how slowly to read, and what to look at |
| "Not in this PR" with issue numbers | Stops "why didn't you also fix X?" and links the parallel work |
| Checked with commands and results | A reviewer sees exactly what ran, and what was clicked |

## Side-by-side ASCII, when the change is a structure (from PR #42)

```text
Sidebar before                      Sidebar after
Get started                         Get started
Overview                            Overview
Deep dive 01–11                     Deep dive 🔒 01–13   (labs moved in as 12, 13)
Optional labs                       Scenario             (4 deep-dive pages locked)
Reference
Scenario
```
