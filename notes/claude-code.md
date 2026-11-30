# Claude Code (macOS) — setup notes

Set up 2026-11-30 by Claude Code in T3 Code.

- Linked into `~/.claude/skills` and `~/.agents/skills` with `scripts/sync`: 8 of ours + 40 vendor skills, 96 links, 0 broken.
- Vendor checkouts: `~/.agents/vendor/` (19 repos, about 31 MB).
- Old copied folders moved aside (not deleted): 29 to `~/.claude/skills-backup-20261130/` (incl. the old `assflow`), 3 to `~/.agents/skills-backup-20261130/`.
- `skillOverrides` in `~/.claude/settings.json`: 19 vendor skills set to `name-only` (backup: `settings.json.bak-20261130`).
- Local edits lost by going as-is (upstream text now wins):
  - `tdd` said "see the `spec-review` skill"; upstream says `code-review` (Matt Pocock's, which we link as `spec-review`).
  - `systematic-debugging` pointed at `tdd` / `verification-before-completion`; upstream says `superpowers:test-driven-development` (not installed) and `superpowers:verification-before-completion`.
  - `web-design-guidelines` was an older 1.0.0 copy; now upstream 1.1.0.
- Not managed by assflow (left as real folders): aws-*, gsap-*, engwire-review, fastapi, synced, and the T3/Claude built-ins.
- Check after any change: `scripts/check` and `scripts/sync --status`.
