"""Change round 2026-11-04: RS-19 "Visible on" row, screen registry, build log, tracker, hand-off lines."""
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")


def rd(rel):
    return open(ROOT / rel, encoding="utf-8", newline="").read()


def wr(rel, text):
    with open(ROOT / rel, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# RS-19
page = "reservation/rs-19-company-travel-agent-account/index.html"
s = rd(page)
old = "<dt>Online</dt><dd>Corporate booking page and channel manager (when ticked in Integrations)</dd>"
new = ('<dt>Visible on</dt><dd class="rs19-vis">'
       '<label><input type="checkbox" checked> Reservation desk</label>'
       '<label><input type="checkbox" checked> Corporate booking page</label>'
       '<label><input type="checkbox"> Channel manager (only the channels ticked here receive these rates)</label></dd>')
print("RS-19 rows", s.count(old))
if old in s:
    wr(page, s.replace(old, new))
    css = "reservation/rs-19-company-travel-agent-account/rs-19-company-travel-agent-account.css"
    wr(css, rd(css) + "\n.rs19-vis { display: grid; gap: 4px; }\n.rs19-vis label { display: flex; align-items: flex-start; gap: 8px; }\n.rs19-vis input { margin-top: 3px; flex: none; }\n")

# Registry
reg = "js/core/screens.js"
s = rd(reg)
if '"code": "RS-25"' not in s:
    i = s.index('"code": "RS-24"')
    end = s.index("\n", i)
    entries = "".join(
        f'\n {{ "code": "{c}", "title": "{t}", "file": "/reservation/{f}/", "module": "reservation", "group": "Reservations", '
        f'"icon": "{ic}", "nav": true, "permission": "{c}.view", "purpose": "{p}", "openedFrom": "{o}", "leadsTo": "{l}" }}'
        + ("," if c != "RS-27" else "")
        for c, t, f, ic, p, o, l in [
            ("RS-25", "Room Allocation", "rs-25-room-allocation", "door-open",
             "Allocate, swap and un-allocate rooms for coming arrivals before they check in",
             "menu, RS-01", "RS-07, RS-09, RS-10, RS-18, FD-03"),
            ("RS-26", "Expected Arrivals", "rs-26-expected-arrivals", "log-in",
             "Bookings arriving in any date range, with filters, print and export",
             "menu, RS-01, RS-21", "RS-07, RS-25"),
            ("RS-27", "Pick-up Performance", "rs-27-pick-up-performance", "trending-up",
             "Room nights picked up by stay date, room type, source and account, against last year, budget and forecast",
             "menu, RS-21", "RS-21, RS-07"),
        ])
    line = s[i - 3:end]
    s = s[:end] + ("," if not line.rstrip().endswith(",") else "") + entries + s[end:]
    a = '"RS-23": "Channel Queue", "RS-24": "Service View",'
    if a not in s:
        raise SystemExit("nav label line not found")
    s = s.replace(a, a + ' "RS-25": "Room Allocation", "RS-26": "Expected Arrivals", "RS-27": "Pick-up Performance",')
    head = "const STATIC = ["
    s = s.replace(head, head + '"RS-25", "RS-26", "RS-27", ', 1)
    wr(reg, s)

# Build log
log = "docs/BUILD_LOG.md"
s = rd(log)
if "## 2026-11-04 – Change round" not in s:
    s = s.rstrip() + """

## 2026-11-04 – Change round (reservation, hotel setup)

Full list, rules and gotchas: `docs/CHANGE_ROUND_2026-11-04.md`. Patch scripts: `docs/change-round-2026-11-04-scripts/`.

| Change | Where |
|---|---|
| "Open · Counter" removed from the top bar; "+ New" removed on Reservation Setup | every page; `setup/` |
| Welcome page without figures; start-page option; sign-in lands on the welcome page | CM-06, RSS-02, CM-01 |
| Rate grid and Channel manager in hotel setup | RSS-02 tab "Rates & distribution" |
| New screens Room Allocation, Expected Arrivals, Pick-up Performance | RS-25, RS-26, RS-27 |
| New reports: availability chart, agent detail, out of order, out of service, occupancy; cancellation and no-show rebuilt | RS-21 (RS-R23 … R27, R10, R11) |
| Company code from the name, seasonal rate grid, upload, extra discount, "Visible on" | RS-19 |
| Contract rates at booking, rate for each night, 5-room limit and convert to group, no-room over-booking flow | RS-05 |
| Export pop-up with filters | RS-06, RS-25/26/27, RSS-04, RSS-08, FD-16, FD-37, 11 FDS pages |
| Optional over-booking and waitlist, approval route, group and extension rules | RSS-11, RSS-14, RS-16 |
| Group rates by category, occupancy and meal plan; meal plan per day; price per room; group confirmation with day-wise rates | RS-14 |
| In-house bookings can be extended or changed; each extra night takes the rate loaded for that date, with discount or own price | RS-08 (50 bookings), button on RS-07 |
| Confirmation documents list each night and the total room rate | RS-11 (121 documents on 114 bookings) |
"""
    wr(log, s + "\n" if not s.endswith("\n") else s)

# Tracker
tr = "docs/BUILD_TRACKER.md"
s = rd(tr)
if "| RS-25 |" not in s:
    lines = s.split("\n")
    k = next(i for i, l in enumerate(lines) if "| RS-R22 |" in l)
    eol = "\r" if lines[k].endswith("\r") else ""
    add = [
        f"| – | Round 2026-11-04 | RS-R{n} | {t} | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R{n}) |{eol}"
        for n, t in [(23, "Availability chart"), (24, "Agent / company detail"), (25, "Out of order rooms"), (26, "Out of service rooms"), (27, "Occupancy status")]
    ] + [
        f"| – | Round 2026-11-04 | {c} | {t} | Main screen | Done (static) | static, reservation/{f}/ |{eol}"
        for c, t, f in [("RS-25", "Room Allocation", "rs-25-room-allocation"), ("RS-26", "Expected Arrivals", "rs-26-expected-arrivals"), ("RS-27", "Pick-up Performance", "rs-27-pick-up-performance")]
    ]
    lines[k + 1:k + 1] = add
    wr(tr, "\n".join(lines))

# Hand-off and project rules
ho = "docs/HANDOFF.md"
s = rd(ho)
if "CHANGE_ROUND_2026-11-04" not in s:
    mark = "> **2026-10-28 – project restructured"
    wr(ho, s.replace(mark, "> **2026-11-04 – change round finished (read `CHANGE_ROUND_2026-11-04.md`):** new RS-25, RS-26, RS-27, in-house extension on RS-08, day-wise rates on RS-11.\n\n" + mark, 1))
cl = "CLAUDE.md"
s = rd(cl)
if "CHANGE_ROUND_2026-11-04" not in s:
    wr(cl, s.rstrip() + "\n\n- **Change round 2026-11-04 (user)** – see `docs/CHANGE_ROUND_2026-11-04.md`: room allocation, expected arrivals, pick-up (RS-25 / 26 / 27), reports, rate grids, in-house extension (RS-08), group rates (RS-14), optional waitlist (RSS-11, RS-16), welcome page after sign-in (CM-06).\n")
print("done")
