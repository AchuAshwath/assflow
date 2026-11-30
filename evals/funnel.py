#!/usr/bin/env python3
"""Which skills did real sessions call, and how often did each entry reach its expected steps?

  evals/funnel.py                 last 7 days, all Claude Code sessions (~/.claude/projects)
  evals/funnel.py --days 14 --show send-it

A session "entered" a skill if it called it with the Skill tool or the user typed /<name>.
Step rate = sessions that entered <entry> and later called <step skill> / sessions that entered <entry>.
Size is unknown from transcripts, so rows for bed/field are reported as an upper bound.
"""
import argparse, glob, json, os, re, time, collections
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--days", type=int, default=7)
ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
ap.add_argument("--show", help="print the call sequence of sessions that entered this skill")
a = ap.parse_args()

cut = time.time() - a.days * 86400
expected = collections.defaultdict(list)
for line in (Path(__file__).parent / "expected.tsv").read_text().splitlines()[1:]:
    entry, size, step, skill = line.split("\t")
    expected[entry].append((step, skill, size))

ALIASES = {"assflow": "cultivate"}  # old names, so history stays comparable

def events(path):
    out = []
    for line in open(path, errors="ignore"):
        if "Skill" not in line and "command-name" not in line and "SKILL.md" not in line and "watch_pull_request" not in line and "pr-wait" not in line:
            continue
        try:
            o = json.loads(line)
        except ValueError:
            continue
        m = o.get("message") or {}
        c = m.get("content") if isinstance(m, dict) else None
        blocks = [{"type": "text", "text": c}] if isinstance(c, str) else (c or [])
        for b in blocks:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "text":
                out += [("typed", ALIASES.get(x, x)) for x in re.findall(r"<command-name>/?([\w:-]+)</command-name>", b.get("text", ""))]
            elif b.get("type") == "tool_use":
                if b.get("name") == "Skill":
                    s = str(b["input"].get("skill")); out.append(("call", ALIASES.get(s, s)))
                elif b.get("name") in ("Read", "Bash"):
                    s = json.dumps(b["input"])
                    out += [("read", x) for x in re.findall(r"([\w-]{2,})/SKILL\.md", s)]
                    if "pr-wait" in s:
                        out.append(("call", "babysit-pr"))  # babysit-pr's own watcher
                elif "watch_pull_request" in str(b.get("name")) and "unwatch" not in str(b.get("name")):
                    out.append(("call", "babysit-pr"))  # T3 watcher = the watch step
    return out

sessions = [f for f in glob.glob(f"{a.root}/*/*.jsonl") if os.path.getmtime(f) > cut]
calls = collections.Counter()
entered = collections.Counter()
reached = collections.Counter()
for f in sessions:
    ev = events(f)
    names = [n for k, n in ev if k in ("call", "typed")]  # a Read of SKILL.md is not an entry
    calls.update(n for k, n in ev if k == "call")
    for entry, steps in expected.items():
        if entry not in names:
            continue
        entered[entry] += 1
        after = names[names.index(entry) + 1:]
        for step, skill, size in steps:
            if skill in after:
                reached[(entry, step, skill)] += 1
        if a.show == entry:
            print(Path(f).name[:8], " → ".join(f"{k[0]}:{n}" for k, n in ev))

print(f"{len(sessions)} sessions in the last {a.days} days\n")
print("Skill calls:", ", ".join(f"{n} {c}" for n, c in calls.most_common(25)))
print()
for entry, steps in expected.items():
    n = entered[entry]
    print(f"{entry}: entered in {n} sessions")
    for step, skill, size in steps:
        r = reached[(entry, step, skill)]
        pct = f"{100*r//n}%" if n else "-"
        note = "" if size == "any" else f"  (required only at {size}; sizes unknown here)"
        print(f"  {step:<10} {skill:<32} {r:>3}/{n:<3} {pct}{note}")
