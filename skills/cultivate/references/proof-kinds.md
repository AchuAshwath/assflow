# Proof by kind of work

The plan's Kind picks the proof. `verification-before-completion` owns the rule "run it in this session, paste the output"; this table says *what* to run.

| Kind | Proof that counts | Not a proof |
|---|---|---|
| code (backend, library) | full test suite + the repo's checks (lint, types) + the project's real-data proof if it has one | "tests pass" without output |
| UI | the above + the page in a real browser on the changed flow, before/after screenshots (`agent-browser`, or `run`) | a screenshot of a different page or state |
| data / migration | dry run on a copy, row counts before and after, the re-check query from facts.tsv | the migration "ran without errors" |
| docs | links resolve, examples copied from the doc run as written, rendered preview | spell-check only |
| config / CI | the pipeline run on the branch, the exact job that changed | local run of a different job |

Seed size: the one test row + the repo's checks.
If a proof cannot run here, the receipt says **inconclusive** and why; the gate treats that as not ready unless the human accepts it.
