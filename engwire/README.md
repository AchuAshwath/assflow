# Engwire: for the agent doing the install

[Engwire](https://github.com/engwire/engwire) runs a review on this machine when someone asks the
human for a review on GitHub. This folder sets it up to run the `staged-review` skill.

```
A teammate asks for your review ──► Engwire ──────────────┐
                                                          ├─► /staged-review owner/repo#42 at <sha>
You open your own pull request ──► scripts/self-review ───┘        one review, posted as you
```

GitHub refuses a review request that names the author, so Engwire never sees your own pull requests.
For those, `skills/staged-review/scripts/self-review` starts the same skill.

Do `SETUP.md` steps 1 and 2 first. Engwire needs the skills they link.

## 1. Check the skills

```
ls ~/.claude/skills/staged-review/SKILL.md ~/.claude/skills/engwire-review/SKILL.md ~/.claude/skills/differential-review/SKILL.md
```

All three must exist. Engwire loads user skills only, from `~/.claude/skills`.

## 2. Install Engwire

```
curl -fsSL https://engwire.com/install.sh | sh
engwire --version
```

It also needs `gh` 2.31 or newer, logged in, and Claude Code.

macOS: if the binary is killed at once (exit 137), the release build failed the signature check.
Build it from source instead: clone `github.com/engwire/engwire`, run `bun install` and
`bun run build`, and copy `dist/engwire-darwin-arm64` to `~/.local/bin/engwire`.

## 3. Write the config

Ask the human which repositories Engwire may review. Never guess: a rule lets an agent run on a
contributor's code.

**No config yet:**

```
engwire setup --repo 'acme/api' --repo 'acme/web'
```

This writes `~/.config/engwire/config.toml` with `skill = "engwire-review"` and the full paths to
`gh` and `claude`. Then change two values:

| Setting | From | To | Why |
|---|---|---|---|
| `skill` in `[[review]]` | `"engwire-review"` | `"staged-review"` | run both stages |
| `run_timeout` in `[advanced]` | `"20m"` (commented out) | `"40m"` | one run can do two stages |

**A config exists:** copy it to `config.toml.bak-<date>`, then change the same two values.

Show the human the diff before you write. `config.example.toml` here shows the result.

## 4. Check and start

```
engwire doctor            # every line must pass; it names a skill that cannot run
engwire service install   # macOS. Run it again after every config edit: there is no reload
engwire status
```

Linux: run `engwire run` under your own supervisor (see Engwire's `docs/linux.md`).

## 5. Try it

- A teammate's pull request: ask them to request the human's review. Engwire starts within a minute.
- The human's own pull request: `~/.claude/skills/staged-review/scripts/self-review <number>` from
  inside that repository.

## Which model reviews

Engwire starts Claude Code with the human's own settings, so the model is `model` in
`~/.claude/settings.json`. Stage 2 asks for `fable` by name. Every review ends with the models that
read it.

## Update

`git pull` and `scripts/sync` update the skills. Engwire reads the skill again on every run, so the
service needs no restart for a skill change.
