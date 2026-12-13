# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# Written for the assflow eval: every role on Opus at high effort, no Fable, no Gemini.
# defaults: 3
# budget: medium (high)
feature, refactoring: opus high
bug-fix: opus high
perf-issue: opus high
hillclimb: opus high
judgment and prose: opus high
arena runners: opus high, opus high
arena cross-judge pool: inherit-parent
swarm workers: opus high
interrogate reviewers: opus high, opus high
