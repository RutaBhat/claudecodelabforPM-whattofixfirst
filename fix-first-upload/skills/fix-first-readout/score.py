#!/usr/bin/env python3
"""Re-score issues with the CLAUDE.md rubric and write reports/fix-first.md."""
import csv, re, sys
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[3]
U, B = "data/usage_by_issue.csv", "data/backlog.csv"

def rows(p):
    with open(root / p, newline="") as f:
        return list(csv.DictReader(f))

agg = defaultdict(lambda: {"hit": 0, "stop_pre": 0, "stop_post": 0, "delay": 0.0})
for r in rows(U):
    a = agg[r["issue"]]
    if r["window"] == "post":
        a["hit"] += int(r["filers_hit"]); a["stop_post"] += int(r["filers_stopped"])
        a["delay"] = max(a["delay"], float(r["median_delay_hours"]))
    else:
        a["stop_pre"] += int(r["filers_stopped"])

out = []
for b in rows(B):
    a = agg[b["issue"]]
    rise = a["stop_post"] - a["stop_pre"]
    if rise > 1000:
        sev, affected, why = 3, rise, f"filers_stopped rose by {rise:,} ({a['stop_pre']:,} to {a['stop_post']:,}) > 1,000"
    elif a["delay"] >= 24:
        sev, affected, why = 2, a["hit"], f"median_delay_hours {a['delay']:g} >= 24"
    else:
        sev, affected, why = 1, a["hit"], f"median_delay_hours {a['delay']:g} < 24; stopped rise {rise:,} <= 1,000"
    w = float(b["eng_weeks"])
    out.append(dict(b, sev=sev, affected=affected, why=why, w=w, score=affected * sev / w))
out.sort(key=lambda x: (-x["score"], x["w"]))

L = ["# Fix-first readout", "",
     "Scored with the CLAUDE.md rubric: priority = affected filers x severity / eng-weeks. "
     "Post window Tue Mar 3 - Mon Mar 9, 2026; pre window Tue Feb 24 - Mon Mar 2, 2026.", "",
     "## Ranking", "",
     f"| Rank | Issue | Team | Severity | Affected filers | Eng-weeks | Priority |", "|---|---|---|---|---|---|---|"]
for i, x in enumerate(out, 1):
    L.append(f"| {i} | {x['issue']} | {x['team']} | {x['sev']} | {x['affected']:,} | {x['w']:g} | {x['score']:,.0f} |")
L += ["", f"Sources: affected filers and severity from `{U}`; eng-weeks, team and fix from `{B}`.", "",
      "## How each issue scored", ""]
for i, x in enumerate(out, 1):
    L += [f"{i}. **{x['issue']}** — severity {x['sev']} ({x['why']}; `{U}`). "
          f"Affected {x['affected']:,} (`{U}`) x {x['sev']} / {x['w']:g} eng-weeks (`{B}`) = {x['score']:,.0f}. "
          f"Fix: {x['fix']} (`{B}`)."]
cap = 3.0; used = 0; fit = []
for x in out:
    if used + x["w"] <= cap: used += x["w"]; fit.append(x["issue"])
L += ["", "## Capacity", "",
      f"One sprint = 3 eng-weeks (CLAUDE.md). Taking issues in rank order while they fit: {', '.join(fit)} = {used:g} eng-weeks.", ""]
order = ",".join(x["issue"] for x in out)
L.append(f"<!-- ranking: {order} -->")
text = "\n".join(L)
assert not re.search(r"[\w.]+@[\w.]+|\d{3}[-.\s]\d{3}[-.\s]\d{4}", text), "contact detail in report"
(root / "reports").mkdir(exist_ok=True)
rp = root / "reports/fix-first.md"
if rp.exists() and f"<!-- ranking: {order} -->" in rp.read_text():
    print(f"Ranking unchanged ({order}); reports/fix-first.md not rewritten.")
    sys.exit(0)
rp.write_text(text)
print(text)
