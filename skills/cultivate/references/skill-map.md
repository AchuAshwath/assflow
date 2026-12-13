# Skill map

Which skill for which work. `plot` names stack skills from here in the plan ("Skills for cultivate").
cultivate's `stack` step calls those plus every stack skill whose signal matches the repo or the files
it touches. A matching signal means the skill is called; it is not optional.

How to call:
- **Use**: call it by name with the Skill tool ("Use the `tdd` skill"). No Skill tool → read `<skills folder>/<name>/SKILL.md`.
- **Read**: skills marked `read-only` in `vendor.lock` (`disable-model-invocation: true`) cannot be called by the model. Read `<skills folder>/<name>/SKILL.md` and follow it, or the human types `/<name>`.

## Workflow skills (named by our steps)

| Step | Skill | Call | Author |
|---|---|---|---|
| prep · bug | `diagnosing-bugs` → `systematic-debugging` after two failed fixes | Use | Matt Pocock · superpowers |
| prep · discuss | `grilling` | Use | Matt Pocock |
| prep · explain | `how`, `why` | Read | pstack |
| plot · seam | `codebase-design` | Use | Matt Pocock |
| plot · blast radius | `blast-radius` | Read | pstack |
| plot · API change | `api-and-interface-design` | Use | Addy Osmani |
| plot · remove / migrate | `deprecation-and-migration` | Use | Addy Osmani |
| plot · auth, money, user data | `threat-model` | Use | Anthropic |
| soil-test · attack | `interrogate` | Read | pstack |
| cultivate · entry | `using-git-worktrees` | Use | superpowers |
| cultivate · tests, then code | `tdd` (how to write a test), `property-based-testing` | Use | Matt Pocock · Trail of Bits |
| cultivate · prove | `verification-before-completion` | Use | superpowers |
| cultivate · review | `code-review`, one reviewer; its brief covers the spec check and, on risky diffs, the security angles | Use | built-in |
| cultivate · UI diff | `interface-review` | Read | Jakub Krehel |
| PR · watch | `babysit-pr`, `leaving-pr-comments` | Use | Theo (tstack) |
| PR · self review (Engwire runs it, not an agent) | `engwire-review` | Engwire | Engwire |
| PR · comments | `receiving-code-review` | Use | superpowers |
| learn | `correct` | Read | pstack |

## Stack skills (called by cultivate's `stack` step)

| Work | Skill | Call | Signal (any one) |
|---|---|---|---|
| React components, hooks, re-renders, bundle size | `vercel-react-best-practices` | Use | a touched `.tsx`/`.jsx` file, `react` in `package.json`. Server-component parts: Next.js App Router only |
| Component API shape | `vercel-composition-patterns` | Use | a component's props added or changed |
| shadcn/ui project | `shadcn` | Use | `components.json` at the repo root; runs `npx shadcn info` first |
| New UI, look and feel | `frontend-design` | Use | a new page or component |
| UI polish: spacing, type, colour | `better-ui` | Use | plan Kind is UI and styles change |
| UI review: layout, forms, focus | `web-design-guidelines` | Use | plan Kind is UI |
| Motion review | `review-animations` | Read | animation or transition code touched |
| Accessibility (WCAG 2.2) | `accessibility` | Use | forms, focus, keyboard or ARIA touched |
| Charts, dashboards | `dataviz` | Use | a chart or dashboard (Claude only; not in vendor.lock) |
| FastAPI | `fastapi` | Use | `fastapi` imported in a touched file, or in the dependencies (ships with the fastapi package; link from the project) |
| Pydantic v2 | `pydantic` | Use | `pydantic` imported in a touched file |
| MongoDB schema · slow query | `mongodb-schema-design` · `mongodb-query-optimizer` | Use | `pymongo`, `motor` or `mongoose` in touched code · a query that the plan says is slow |
| Python deps | `uv` | Use | `uv.lock`, or `[tool.uv]` in `pyproject.toml` |
| Python lint and format | `ruff` | Use | `[tool.ruff]` in `pyproject.toml`, `ruff.toml`, or ruff in `.pre-commit-config.yaml`. Format only lines you touch |
| Logs, metrics, traces | `observability-and-instrumentation` | Use | logging, metrics or tracing code added (Addy Osmani) |
| Docs, ADRs | `documentation-and-adrs` | Use | docs or an ADR touched (Addy Osmani) |
| Security audit of a repo | `vuln-scan` | Use | the ask is a security audit (Anthropic; slow, many sub-agents) |
| LLM evals, judges | `evals-start` | Use | eval or judge code touched |
| MCP server | `mcp-builder` | Use | an MCP server added or changed |

Not linked yet (in vendor.lock, `linked = no`): `postgres-database-migration` (no Postgres project), `agent-browser` (needs its CLI). Flip `linked` when a row here names them.
