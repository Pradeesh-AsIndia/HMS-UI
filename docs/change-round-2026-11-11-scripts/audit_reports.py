#!/usr/bin/env python3
"""Audit: which report pages have From / To dates and an Export / Download control."""
import re, sys, json
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")
SKIP_DIRS = {"docs", "node_modules", ".git", "css", "js", "assets", "tools", "dev-tools", "setup"}
res = []
for d in sorted(ROOT.iterdir()):
    if not d.is_dir() or d.name in SKIP_DIRS or d.name.startswith("."):
        continue
    for sub in sorted(d.iterdir()):
        if not sub.is_dir():
            continue
        name = sub.name
        is_rep = re.match(r"^[a-z]+-r\d+", name) or name.endswith(("-reports", "-report")) or "reports" in name or "-report-" in name
        if not is_rep:
            continue
        pages = sorted(sub.glob("*.html"))
        for pg in pages:
            t = pg.read_text(encoding="utf-8", errors="replace")
            if "<main" not in t:
                continue
            m = t[t.index("<main"):]
            has_from = bool(re.search(r'>\s*From\s*<|name="(from|date_from|dateFrom|df|rf|fromDate|[a-z]*-?from)"|Period from|>From date|From date', m))
            has_to = bool(re.search(r'>\s*To\s*<|name="(to|date_to|dateTo|dt|rt|toDate|[a-z]*-?to)"|Period to|>To date|To date|until', m))
            has_dates = has_from and has_to
            has_exp = bool(re.search(r'Export|Download|PDF|Excel', m))
            night = bool(re.search(r'night-audit|night audit|Night Audit', name + " " + m[:3000]))
            res.append(dict(page=str(pg.relative_to(ROOT)).replace("\\", "/"), dates=has_dates, f=has_from, t=has_to, exp=has_exp, size=len(m), night=night))
json.dump(res, open(r"C:/Users/prade/AppData/Local/Temp/claude/32055b4bb70b3c64/9ade26d5-8c8d-4dce-9438-1e74f2c0dad3/scratchpad/report_audit.json", "w"), indent=0)
tot = len(res)
nd = [r for r in res if not r["dates"]]
ne = [r for r in res if not r["exp"]]
print("report pages:", tot, "| without From/To:", len(nd), "| without export:", len(ne))
from collections import Counter
print(Counter(r["page"].split("/")[0] for r in nd))
for r in nd[:150]:
    print(" noDates", r["page"], r["f"], r["t"], r["exp"])
