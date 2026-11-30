# Router: request type → stages → skills → deliverable

Pick the row that matches the ask. If two match, take the one whose deliverable the human asked for. Skills in the "helpers" column are optional: load the ones that fit (at most 3).

| Request | Signals | Stages | Helpers | Deliverable |
|---|---|---|---|---|
| **UI bug** | screenshot, "looks wrong", "on the page" | till (open the page with `run`, read the component + its data) → soil-test (is the data wrong or the view?) → plot if a fix is asked | `run`, `diagnosing-bugs`, `vercel-react-best-practices`, `web-design-guidelines` | verdict first: bug or not, how bad, where. Then plan |
| **Backend / data bug** | wrong value, error, "why is X" | till → soil-test (rule out stale local data first) → plot if asked | `diagnosing-bugs`, `systematic-debugging`, pstack `why` | cause first (`file:line` + one red command). Then plan |
| **Feature / next step** | "add", "build", "step N", "support X" | till → soil-test → plot | `grilling` (discuss), `codebase-design`, `frontend-design` (mock), pstack `how` | plan |
| **Refactor / migration** | "move", "rename", "split", "upgrade" | till → soil-test → plot (field size likely) | `codebase-design`, pstack `blast-radius`, `property-based-testing` | plan, one per PR family |
| **Audit / review** | "audit", "review", "did we address", "is it ready" | till (one sub-agent per area) → soil-test each finding (proven by a run or `file:line`) → plot if asked | `/code-review`, `spec-review`, `differential-review`, `/security-review`, `accessibility` | verdict vs the goal, findings ranked; then a plan per fix family |
| **Research / compare** | "compare", "look at docs", "what are the options" | till (sources, docs, web) → soil-test key claims | web search, official docs | answer: options side by side + one recommendation + sources |
| **Explain / why / how** | "what is", "why", "how does", "walk me through" | till → soil-test the key claims | pstack `how` / `why` | answer: worked example with real values |
| **Data / numbers** | "how many", "which deals", "count" | till → soil-test (recount by a script) | `dataviz` | answer: table + the command that made it |
| **Thread to digest** | a Slack/issue/PR link + "tell me what…" | till (read it all) → soil-test the claims that matter | - | answer: what it says, what it asks of us, what it changes |
| **Message / spec draft** | "draft", "write a message", "reply to" | till → soil-test every fact in the draft | output style, `artifact-design` if others will read it | draft, shown rendered; never sent without "send" |

Notes:
- Answer, verdict, draft: sync only what the answer reads; soil-test inline, with a sub-agent only for a claim a decision depends on. No `.prep/` folder.
- When a verdict turns into a plan, write the anchor to the plan file then.
- "Fix it" in the ask → after the verdict/cause, continue to plot. Otherwise stop at the verdict/cause and offer the plan.
- Seed size (one place, no decision, Risk none): till → soil-test the one fact the plan depends on, inline → six-line plan + receipts, presented in one turn. Any Risk other than none → bed size.
- Field size: split into PR families first; one plan each; mark which need human input.
