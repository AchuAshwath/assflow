---
name: pr
description: Prepare, write and open a pull request visual-first and in plain English - branch from the fresh base branch, rebase, run the checks, Conventional Commits, then a short visual-first PR body (before/after with real numbers, evidence, merge danger, scope) that fills the repo's PR template, opened ready for review with a label and the issue closed. Use this whenever you open a PR, write or rewrite a PR body or title, push a branch "for review", or are told "open a PR", "raise a PR", "ship it", "make this reviewable", "update the PR description" - even if the word "skill" or "PR template" is never said.
---

# PR

A PR is a one-minute briefing for a reviewer who has the diff open. The body shows what changed before it explains it, proves it works with a before and an after, and says how risky it is to merge. Everything else goes in a linked artifact or a comment.

Sources: Matt Pocock's `pr` skill (Summary visual, Evidence, Merge Danger); Cursor's pstack (`poteto-mode/playbooks/opening-a-pr.md`, `blast-radius`, `benchmark-checklist`, docs `06-verify-and-ship.md`: one-minute briefing, Scope, prove the safety fact, vet the number, ready not draft); and Ashwath's own PRs (see `references/example.md`).

## 1. Prepare the branch

1. One branch per PR, from the base branch the plan or the repo's AGENTS.md / CLAUDE.md names (default: the remote default branch): `git fetch origin && git switch -c <type>/<issue>-<slug> origin/<base>`. If cultivate already made the branch, keep it. Never commit on the base branch.
2. Before you open the PR (and again before you ask for review): `git fetch origin && git rebase origin/<base>`, then re-run the build. Stale branches hide conflicts the reviewer then has to find.
3. Read the whole diff yourself (`git diff origin/<base>`). Take out anything unrelated to the issue; parallel work (other issues, other threads) stays in its own PR. If the diff is too big to explain in one minute, propose a split instead of polishing the body.
4. Run the repo's checks and keep the real output: lint, type check, tests, build, and any repo script. A failing check is reported, not hidden. A check that could not run is reported as **inconclusive**, with the reason - never as passed.
5. Before you commit, stop every agent or background job still working in this worktree (verifiers, builds, dev servers that write files), then run `git status` and read exactly what you are about to commit.

### Verify like a reviewer would

Called from `cultivate`: its prove and review receipts in plan.md already did this; reuse that evidence (re-run only receipts that are stale) and skip to section 2.

- State the finish condition first, in checkable words ("the sidebar link has the same y on every frame; 0 layout shifts; light and dark").
- Match the check to the change: a UI change is walked in the running app (production build when load or paint is the point); a CLI change runs the real command; a migration replays a saved input; a perf change compares before and after.
- **Find the one fact the change is safe because of, and prove it by running code** (a script, a test, a probe in the real app) - not by arguing for it. Example: "header and sidebar never animate during the transition" → `document.getAnimations()` lists only `root`.
- **Vet every number before it goes in the PR.** Did both sides run the way production runs (same build, same browser settings, warm or cold cache on both)? Does it repeat over several runs (give the median and range)? Is it on the path a user waits on? Could the tool itself distort it? If you cannot answer, the number is inconclusive. (A Playwright-launched Chrome disables `PaintHolding` and `RenderDocument`; that made a view transition look 300ms slower than it is for real users.)
- For a change you do not fully trust, or a UI/perf change, have an independent verifier (a fresh subagent that gets the goal, the URLs and the method, but not your numbers or conclusions) try to break it. Put its findings, good and bad, in the PR.

## 2. Commit

- Conventional Commits: `type(scope): subject`, imperative, no full stop, names the real thing (`fix(site): stop the page from flickering on every page switch`). Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`.
- Body: short bullets on what and why, not a repeat of the subject. `Closes #N` when it closes an issue.
- End with the attribution trailer the session gives (for example `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`).
- Commit hooks (commitlint, lint-staged) must pass. Do not skip them with `--no-verify`.

## 3. Write the body

**If the repo has a PR template** (`.github/pull_request_template.md` or similar), keep its headings and order, tick its checkboxes honestly, and put the content below inside them. The repo template wins on structure; this skill decides the content. For a template with *What changes / Type / Checked*: the visual, the before/after and the scope go under *What changes*; the merge danger goes at the end of *What changes*; the commands and results go under *Checked*.

**If there is no template**, use this:

```markdown
## What changes

<1–2 sentences: the problem the reader had, and what is true now. Link the issue.>

<the smallest visual that shows the change - see "Pick the visual">

## Evidence

| What the reader sees | Before | After |
|---|---|---|
| <real thing, real place> | <real value> | <real value> |

<one line on how it was measured, so it can be repeated>

## Merge danger

**Door:** two-way | one-way - <why, one line>
**Blast radius:** <what could break if this is wrong, e.g. "sidebar layout on mobile", "consumers of /api/x">
**Safe because:** <the one fact, and the run that proved it - or "unproven">

## Scope

- Not in this PR: <deliberate gaps, follow-ups with their issue numbers>
- Tried and left out: <a rejected option a reviewer would ask about, and the number that decided it>

## Checked

- `<command>` ✅ <result, e.g. "0 errors">
- <manual check: what you opened or clicked, and what you saw>

Closes #N

<footer the session gives, e.g. 🤖 Generated with [Claude Code](https://claude.com/claude-code)>
```

Drop a section that has nothing true to say, except *Merge danger* and *Checked*, which every PR has.

### Pick the visual

Choose the smallest view that makes the point. Usually one, sometimes two, never all.

| The change is about | Show |
|---|---|
| What a user sees (UI, docs site, output) | before/after table with real values, or side-by-side ASCII (`Sidebar before │ Sidebar after`) |
| Logic or an algorithm | pseudocode, or a `diff` of the pseudocode |
| Runtime flow | call tree (`submitForm → createSession → persistPrompt`) |
| UI structure | component tree with the files that own each part |
| Files moved or split | shallow file tree, or a `diff` of the file tree |
| Several parts talking to each other | a small Mermaid sequence diagram (renders on GitHub) |
| Performance | one number with its unit, `before → after`, and how it was measured |

### Evidence

- A before and an after, not "tests pass". "Tests pass" is a claim; a failing-then-passing test, a measured number or a screenshot is evidence.
- **Any UI change must have before and after screenshots in the PR body.** This is required, not optional: a table of numbers or ASCII art does not replace them. Show both themes when the site has light and dark. Add a recording when the change is motion (a transition, a hover, a scroll). For a non-UI change, give the exact test, command output or measurement.
  - Take "before" from `origin/<base>` and "after" from the branch, at the same viewport, page, scroll position and hover state. Crop to the part that changed; use 2× device scale.
  - Look at each image yourself before you post it. The difference must be visible. Playwright headless hides scroll bars by default (`--hide-scrollbars`); pass `ignoreDefaultArgs: ['--hide-scrollbars']` when scroll bars matter.
  - Attach them with `gh --attach` (gh 2.99 or later; works on `gh pr create`, `gh pr edit` and `gh pr comment`). Save the images outside the repo (the scratchpad), write the body with local paths in a before/after table (`![Before, light](/abs/path/before-light.png)`), and pass each file once: `gh pr edit <n> --body-file body.md --attach /abs/path/before-light.png --attach /abs/path/after-light.png`. `gh` uploads each file to GitHub's own attachment storage (`github.com/user-attachments/...`, the same as a drag-and-drop in the browser) and rewrites the matching path in the body. A file that the body does not reference is appended at the end. Limits: 10 MB per image, 50 files per command, push access needed. Then read the body back (`gh pr view <n> --json body`) and check that every image is a `user-attachments` URL and that no local path is left.
  - Never store screenshots in git: not in the PR's own diff and not in a side branch or ref (the old `pr-assets/<n>` branches made every clone download them). If you cannot take or attach a screenshot, say so in the PR and tell the user; do not open the PR silently without one.
- Say how you measured, in one line, so the reviewer can repeat it. Measure the way a real user meets the change (real browser settings, a production build, both themes, a slow network if load is the point). If a tool distorts the result, say so and show the number without the distortion.

### Merge danger

- **Two-way door**: cheap to reverse; a revert undoes it. **One-way door**: a revert does not undo it (deleted data, a migration that rewrites rows, a message sent, a public API removed, a URL that others now depend on). Be most suspicious of your own "two-way, small" call.
- **Blast radius**: name what could break, concretely - "layout shift on every docs page", "readers' saved progress in localStorage", "mobile menu".
- **Safe because**: the one fact the change is safe because of, and how you proved it (or "unproven"). Add risks you found and the ones you checked and cleared, briefly.

## 4. Write it plainly

- Simplified Technical English: short sentences, everyday words, one name per thing everywhere, active voice. Explain a technical term the first time.
- Real names and real values: file paths, route names, issue numbers, measured numbers. No "improves performance" without the number.
- No preamble ("This PR..."), no SHAs, no rebase history, no file-by-file essay. Mention a rebase only when you resolved a conflict, and say which side you kept.
- Aim for a body a reviewer reads in one minute (about 40 lines). Long measurement logs go in a linked artifact or a comment.
- Prefer a table or a visual to a paragraph. Bullets with "→" for a result.

## 5. Open the PR

1. `git push -u origin <branch>`.
2. `gh pr create --base <base> --title "<the Conventional Commit subject>" --label <bug|enhancement|documentation|...> --body-file -` - open it **ready for review, not as a draft**. Use the label the issue or the brief asks for; check it exists with `gh label list`.
3. In T3 Code, link the PR to the thread (`link_pull_request` with the full URL) right after creating it.
4. **Start the self review.** GitHub does not let you request your own review, so nothing reviews this PR until a teammate looks. Run `<skills folder>/staged-review/scripts/self-review <n>` from inside the repo, as a background command. A fresh session reviews the pushed commit in two stages and posts one review as you; it takes 10 to 40 minutes. What to do with its result: `references/self-review.md`. If the script is not installed, say so in your reply; never skip it silently.
5. Do not merge. Do not start watching CI or other people's reviews unless asked. Post the link, then wait for the self review and act on it. Called from `cultivate` under `send-it`: do not wait here; return the PR URL, and handle the result during the watch step.
6. After a later push that changes what the PR does, rewrite the body (`gh pr edit <n> --body-file -`) so it matches the diff again, and add a short PR comment saying what changed since the last review (use the `leaving-pr-comments` skill for every comment). Then start the self review again, unless its last verdict was `needs-human`.

## 6. Tell the user

Reply in the user's output style: result first, then a short table.

- What changed (one line each).
- Before → after numbers.
- Checks and their results.
- The PR link.
- One next step.

If a Slack hand-off is asked for, draft it in their Slack hand-off format and show it rendered before sending; send only after "send" or "go".

## Example

See `references/example.md` for a filled-in body (PR #48 in NeuralgoLyzr/agent-studio-tour-guide) and the reasons behind each part.

## In assflow

Called by: cultivate, human · Uses: leaving-pr-comments, staged-review (`scripts/self-review`), receiving-code-review · Next: return the PR URL; never stop at the link when send-it called cultivate — it watches next.
