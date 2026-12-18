# SETUP — for the agent doing the install

You were asked to set up assflow for the harness you run in. Do it with links, never copies,
so a `git pull` here reaches every harness at once.

## 1. Get the repo

Clone it (or `git pull --ff-only` if it is already here). Remember its absolute path; below it is `<repo>`.

## 2. Fetch vendor skills and link everything

```
<repo>/scripts/sync --dry-run     # read the plan of what it will do
<repo>/scripts/sync               # fetch vendor repos at the locked SHAs, link skills
```

- Vendor repos go to `~/.agents/vendor/` (sparse clones at the SHA in `vendor.lock`).
- Links go to `~/.claude/skills` (Claude Code) and `~/.agents/skills` (Codex, Antigravity, Cursor,
  Grok Build, OpenCode, Gemini CLI). Shelf skills go to `~/.agents/shelf`. Do not link anything into
  other skills folders (`~/.gemini/config/skills`, `~/.codex/skills`, `~/.cursor/skills`): the
  harnesses above already read `~/.agents/skills`, and a second copy goes stale.
- Sync ends with `scripts/flow budget`. Exit 1 = drift; it prints each item and what to do.
  With Codex installed, the item "codex: the always-on instructions do not point at the
  `more-skills` skill" stays until step 4 links `~/.codex/AGENTS.md`; that one is expected here.
- **Exit 3 = collision**: a real folder with the same name already exists. sync never deletes it.
  Show the human the list and ask before you move anything.

## 2b. Moving from copied skills

If the harness already has real folders with our names (an older install copied them), sync exits 3
and lists them. With the human's OK, for each one:
1. Check nothing is using it right now (another thread running `send-it` reads these files).
2. Move it aside, never delete: `mv ~/.claude/skills/<name> ~/.claude/skills-backup-<date>/`.
3. Old names that assflow replaced: `assflow` and `cultivate` → `build`; `till`, `soil-test` and `plot` → `prep`. Move an old folder aside the same way.
4. Re-run sync until it exits 0, or until only the Codex pointer item is left before step 4.

## 3. Context budget

Nothing to set per harness: the `tier` in `vendor.lock` decides what is listed, and sync writes it
as plain files every harness reads. Do not add `skillOverrides` or enable a plugin that carries the
same skills; `scripts/flow budget` fails on both.

If your harness has no Skill tool, "call the `X` skill" means read `<your skills folder>/X/SKILL.md`
and follow it. A skill you do not see is in `more-skills`: read it and follow the path it gives.

## 4. Output style

`output-styles/ashwath.md` is how the human wants every reply written. It is not a skill: it must be
always on. Link it where your harness reads always-on instructions:

- **Claude Code:** `ln -s <repo>/output-styles/ashwath.md ~/.claude/output-styles/ashwath.md`, and
  `"outputStyle": "ashwath"` in `~/.claude/settings.json`.
- **Codex:** link it as `~/.codex/AGENTS.md`. If that file already exists, ask the human first.
  Codex shows skill names without descriptions, so its last section, which points at
  `more-skills`, is how Codex finds shelf skills.
- **T3 Code:** nothing to do. It runs Claude Code or Codex, so it uses their setup.
- **A harness that takes only pasted text** (Cursor user rules, ChatGPT custom instructions): give the
  human the file body without the frontmatter to paste.

If a real file is already at the target, move it aside (`<name>.bak-<date>`), never delete it.

## 5. Report

Run `<repo>/scripts/sync --status` and show the human a table: skill · where linked · ok/collision.
Add one row for the output style: where it is linked, or "pasted".

## Update · uninstall

- Update: `git -C <repo> pull --ff-only && <repo>/scripts/sync`.
- Bump a vendor: change its `sha` in `vendor.lock` (one commit, with why), then sync.
- Uninstall: remove the links that `scripts/sync --status` shows as `ok` and the output style link;
  nothing else was written, except the `outputStyle` setting you added.
