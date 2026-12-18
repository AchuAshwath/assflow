# Contributing

Every change goes through a pull request. Never push to `main`.

1. Branch from fresh `main`: `git fetch origin && git switch -c <type>/<slug> origin/main`.
2. Change one skill per PR, backed by evidence from a real thread.
3. Keep its "Where to go next" and the README in step, and run `scripts/flow check`.
4. Add a CHANGELOG line: what changed, why, and the number you expect to move.
5. Open the PR with the `pr` skill. Merge when checks pass.

Bumping a vendor skill: change its `sha` in `vendor.lock` in its own PR, with what changed upstream.
Adding one: give it a `tier` (`auto` only if an agent should pick it on its own; most belong on the `shelf`).
