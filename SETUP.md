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
- Links go to `~/.claude/skills` and `~/.agents/skills`. Most harnesses read one of these:
  Claude Code (`~/.claude/skills`); Codex, Cursor, OpenCode, Gemini CLI (`~/.agents/skills`).
- If your harness reads another folder (Copilot `~/.copilot/skills`, Antigravity
  `~/.gemini/config/skills`, OpenCode `~/.config/opencode/skills`), run
  `ASSFLOW_TARGETS="<that folder>" <repo>/scripts/sync` too.
- **Exit 3 = collision**: a real folder with the same name already exists. sync never deletes it.
  Show the human the list and ask before you move anything.

## 2b. Moving from copied skills

If the harness already has real folders with our names (an older install copied them), sync exits 3
and lists them. With the human's OK, for each one:
1. Check nothing is using it right now (another thread running `send-it` reads these files).
2. Move it aside, never delete: `mv ~/.claude/skills/<name> ~/.claude/skills-backup-<date>/`.
3. Old names that assflow replaced: `assflow` → `cultivate`. Move the old folder aside the same way.
4. Re-run sync until it exits 0.

## 3. Context budget (Claude Code)

Every installed skill puts its description into every session. Vendor skills that only our steps
call should be listed by name only. For each `vendor.lock` row with `visibility` = `name-only`, add
it to `skillOverrides` in `~/.claude/settings.json`:

```json
{ "skillOverrides": { "tdd": "name-only", "babysit-pr": "name-only" } }
```

Merge with what is there; never remove other keys. Show the diff before you write.

## 4. Harness tools

Our skills name harness tools only in `skills/*/references/harness-*.md`. Read the file for your
harness. If none exists, tell the human which tools you use to wait on a PR and to ask a blocking question.

If your harness has no Skill tool: "Use the `X` skill" means read `<your skills folder>/X/SKILL.md`
and follow it. (Do not use `../X` from inside a linked folder: links resolve to the vendor repo.)

## 4b. Model tiers

`skills/send-it/references/tiers.yaml` names the preferred model and effort for each tier (deep,
frontier, everyday, flash). Skills name only the tier. List the models your harness offers. If one
in the file is missing, ask the human which model they prefer for that tier, and write their answer
into the file (a PR, like any other change). Do not pick for them during setup.

## 5. Output style

`output-styles/ashwath.md` is how the human wants every reply written. It is not a skill: it must be
always on. Link it where your harness reads always-on instructions:

- **Claude Code:** `ln -s <repo>/output-styles/ashwath.md ~/.claude/output-styles/ashwath.md`, and
  `"outputStyle": "ashwath"` in `~/.claude/settings.json`.
- **Codex:** link it as `~/.codex/AGENTS.md`. If that file already exists, ask the human first.
- **T3 Code:** nothing to do. It runs Claude Code or Codex, so it uses their setup.
- **A harness that takes only pasted text** (Cursor user rules, ChatGPT custom instructions): give the
  human the file body without the frontmatter to paste.

If a real file is already at the target, move it aside (`<name>.bak-<date>`), never delete it.

## 6. Report

Run `<repo>/scripts/sync --status` and show the human a table: skill · where linked · ok/collision.
Add one row for the output style: where it is linked, or "pasted".

## Update · uninstall

- Update: `git -C <repo> pull --ff-only && <repo>/scripts/sync`.
- Bump a vendor: change its `sha` in `vendor.lock` (one commit, with why), then sync.
- Uninstall: remove the links that `scripts/sync --status` shows as `ok` and the output style link;
  nothing else was written, except the `skillOverrides` keys and the `outputStyle` setting you added.
