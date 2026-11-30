#!/usr/bin/env python3
"""Check receipts in plan.md files: which required steps have a receipt, which are skipped or missing.

  evals/receipts.py ~/work            scans <root>/**/.prep/*/plan.md
"""
import re, sys
from pathlib import Path

FULL = ["till", "soil-test", "plot", "entry", "slice", "wrong versions", "prove", "code-review", "spec-review", "simplify", "scope", "pr"]
REQUIRED = {  # by Size; a skip receipt with a reason counts as present. Names: skills/send-it/references/receipts.md
    "seed": ["till", "soil-test", "entry", "slice", "wrong versions", "prove", "code-review", "scope", "pr"],
    "bed": FULL,
    "field": FULL,
}
roots = [Path(p).expanduser() for p in sys.argv[1:]] or [Path.home() / "work"]
total = missing_total = 0
for root in roots:
    for plan in sorted(root.glob("**/.prep/*/plan.md")):
        t = plan.read_text(errors="ignore")
        size = (re.search(r"Size:\s*(seed|bed|field)", t) or [None, "bed"])[1]
        m = re.search(r"^## Receipts\s*\n(.*?)(?=^## |\Z)", t, re.S | re.M)
        lines = [l for l in (m.group(1).splitlines() if m else []) if l.startswith("- ")]
        def ok(l):  # at bed/field an `inline` receipt does not count
            f = [x.strip() for x in l[2:].split(" · ")]
            return size == "seed" or len(f) < 2 or f[1] != "inline"
        steps = {re.sub(r" \d+$", "", l[2:].split(" · ")[0].strip()) for l in lines if ok(l)}  # "slice 2" -> "slice"
        missing = [s for s in REQUIRED[size] if s not in steps]
        skipped = [l for l in lines if "skipped" in l]
        total += 1
        missing_total += bool(missing)
        print(f"{plan.parent.name:<45} {size:<6} receipts {len(lines):>2}  skipped {len(skipped)}  missing: {', '.join(missing) or '-'}")
print(f"\n{total} plans, {missing_total} with a missing receipt")
