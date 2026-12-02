# Skill map

Which skill for which work. `plot` picks 1–3 stack skills from here and writes them in the plan
("Skills for cultivate"); cultivate loads only those. A skill is a reference to consult, not a must.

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
| cultivate · slices | `tdd`, `property-based-testing` | Use | Matt Pocock · Trail of Bits |
| cultivate · prove | `verification-before-completion` | Use | superpowers |
| cultivate · review | `code-review` → `spec-review` → `simplify` | Use | built-in · Matt Pocock · built-in |
| cultivate · risky diff | `differential-review` | Use | Trail of Bits |
| cultivate · UI diff | `interface-review` | Read | Jakub Krehel |
| PR · watch | `babysit-pr`, `leaving-pr-comments` | Use | Theo (tstack) |
| PR · self review (Engwire runs it, not an agent) | `engwire-review` | Engwire | Engwire |
| PR · comments | `receiving-code-review` | Use | superpowers |
| learn | `correct` | Read | pstack |

## Stack skills (picked by plot)

| Work | Skill | Call | Notes |
|---|---|---|---|
| React components, hooks, re-renders, bundle size | `vercel-react-best-practices` | Use | server-component parts: Next.js App Router only |
| Component API shape | `vercel-composition-patterns` | Use | |
| shadcn/ui project | `shadcn` | Use | runs `npx shadcn info` first |
| New UI, look and feel | `frontend-design` | Use | |
| UI polish: spacing, type, colour | `better-ui` | Use | Jakub Krehel |
| UI review: layout, forms, focus | `web-design-guidelines` | Use | |
| Motion review | `review-animations` | Read | Emil Kowalski |
| Accessibility (WCAG 2.2) | `accessibility` | Use | |
| Charts, dashboards | `dataviz` | Use | Claude only; not in vendor.lock |
| FastAPI | `fastapi` | Use | ships with the fastapi package; link from the project |
| Pydantic v2 | `pydantic` | Use | |
| MongoDB schema · slow query | `mongodb-schema-design` · `mongodb-query-optimizer` | Use | |
| Python deps · lint | `uv` · `ruff` | Use | ruff: format only lines you touch |
| Logs, metrics, traces | `observability-and-instrumentation` | Use | Addy Osmani |
| Docs, ADRs | `documentation-and-adrs` | Use | Addy Osmani |
| Security audit of a repo | `vuln-scan` | Use | Anthropic; slow, many sub-agents |
| LLM evals, judges | `evals-start` | Use | Hamel Husain & Shreya Shankar |
| MCP server | `mcp-builder` | Use | Anthropic |

Not linked yet (in vendor.lock, `linked = no`): `postgres-database-migration` (no Postgres project), `agent-browser` (needs its CLI). Flip `linked` when a row here names them.
