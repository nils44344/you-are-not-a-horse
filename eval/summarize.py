"""Turn <out>/results.jsonl into a markdown results table (any set of conditions).
Usage: python summarize.py <out>/results.jsonl"""
import json
import sys
from collections import defaultdict

rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
conds = list(dict.fromkeys(r["cond"] for r in rows))
tasks = list(dict.fromkeys(r["task"] for r in rows))
by = defaultdict(list)
for r in rows:
    by[(r["task"], r["cond"])].append(r)
NAMES = {"baseline": "No skill", "skill": "Skill folder", "always": "Skill + always-on block"}


def avg(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else 0


def cell(rs):
    return f"{sum(r['pass'] for r in rs)}/{len(rs)}"


print("| Task | " + " | ".join(NAMES.get(c, c) for c in conds) + " |")
print("|---|" + "---|" * len(conds))
for t in tasks:
    print(f"| {t} | " + " | ".join(cell(by[(t, c)]) for c in conds) + " |")
print("| **All** | " + " | ".join(f"**{cell([r for r in rows if r['cond'] == c])}**" for c in conds) + " |")
print()
for c in conds:
    rs = [r for r in rows if r["cond"] == c]
    trig = sum(r["skill_used"] for r in rs)
    tok = avg([r["input"] + r["cache_write"] + r["cache_read"] + r["output"] for r in rs])
    print(f"- {NAMES.get(c, c)}: avg cost USD {avg([r['cost_usd'] for r in rs]):.3f}, avg tokens {tok:,.0f}, "
          f"avg tool calls {avg([r['tool_calls'] for r in rs]):.1f}, skill loaded in {trig}/{len(rs)} runs")
print("\nFailures:")
for r in rows:
    if not r["pass"]:
        print(f"- {r['task']} {r['cond']} #{r['rep']}: {r['detail']}")
