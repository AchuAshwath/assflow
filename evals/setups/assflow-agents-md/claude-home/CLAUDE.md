# assflow

When a skill's step says "call the Skill tool with X", make that call. Never do a step's work inline.

Order under send-it: prep (till → soil-test → plot) → cultivate (stack → tests → code → wrong
versions → prove → code-review → pr) → watch.

Before writing code, call the Skill tool for each stack skill whose signal the repo shows:
- `[tool.ruff]` in pyproject.toml, ruff.toml, or ruff in pre-commit → `ruff`
- `uv.lock`, or `[tool.uv]` → `uv`
- `fastapi` imported → `fastapi`
- `pydantic` imported in a file you change → `pydantic`
- `.tsx`/`.jsx` files and `react` in package.json → `vercel-react-best-practices`
- `components.json` → `shadcn`

Before the first use of a command-line tool, read its `--help` and the repo's settings for it.
