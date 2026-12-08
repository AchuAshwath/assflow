# Test list and wrong versions

## The test list

Agree what to test before you write the tests. One row per behaviour, at an agreed seam.

| # | Behaviour (the test name) | Input | Expected (literal) | Source of the expected value | Wrong version it catches |
|---|---|---|---|---|---|
| 1 | a percent typed on screen is stored as a fraction | `7` (%) | `0.07` | spec: "discount is stored as a fraction" | divides by 10, or stores 7 |
| 2 | every allowed value converts exactly | `0.01 … 100.00` step `0.01` | `value / 100`, exact | spec range + Decimal arithmetic | plain float division (`0.07 / 100` = `0.0007000000000000001`) |
| 3 | a whole number keeps its type | `250000.0` from the DB | `250000` (int) | the default is an int | returns a float, prints "250,000.0" |
| 4 | a value that is not a number is refused | `True`, `"90"`, `NaN` | error | spec: numbers only | accepts bool (Python `True == 1`) |
| 5 | nothing configured = today's behaviour | no settings | today's constant | current code | any default drift |

Rules:
1. **Expected values come from an independent source of truth**: a known-good literal, a worked example, the spec. Never recompute them the way the code does. (Matt Pocock)
2. Test behaviour through the public interface, not private details. "Keep a test that catches the first edit and survives the second." (pstack)
3. Cover edges: min, max, one step, zero, empty, wrong type, missing, unknown key.
4. Prefer a property over the whole input range to a few hand-picked cases when the input is a range (see `property-based-testing`).
5. "Nothing configured" must equal today's behaviour, tested explicitly.
6. Prefer no new test to a bad test.
7. **A literal the spec gives (a message, a key, a status code) is asserted exactly, through the real code path.** Not a substring check, and not through a mock that returns the expected value: `assert resp.status_code == 400 and resp.json()["errors"] == ["Discount must be between 0 and 100"]` with the real validator behind it, so a stray full stop fails.

The test list is approved with the plan (prep). cultivate writes every row first and sees each fail for the right reason; no extra stop here.

## Wrong versions (after green)

With the real code in place, break it on purpose. Each wrong version must turn at least one test red.

1. **Delete each added guard**, one at a time: every new `if` that rejects or branches, every `raise`, every validation call.
2. **1–3 plausible mistakes the test list does not name**, so the check is not graded by the same list that wrote the tests.

| Wrong version | Caught by |
|---|---|
| delete `if not topic.strip(): raise` | row 4 |
| plain float division | row 2 |
| accept bool | none: add a row |

How: one script, run in one shell call, that for each wrong version writes it, runs the related tests, records red or green, and restores; then `git diff` must be clean. A wrong version no test catches = add a row, its test and its fix. A mutation-testing tool (it makes wrong versions automatically), if the project has one, does the same at scale.

Both tables go in the `wrong versions` receipt and in the PR body's evidence (the `pr` skill).
