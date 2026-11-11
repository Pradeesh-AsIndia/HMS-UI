"""RS-16: the waitlist is optional (RSS-11); show the approval route and an Approval column."""
import re
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
PAGE = ROOT / "reservation/rs-16-waitlist/index.html"
CSS = ROOT / "reservation/rs-16-waitlist/rs-16-waitlist.css"
RSS11 = "/setup/rss-11-inventory-and-overbooking/"


def ic(name, s=14):
    return (f'<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{name}"/></svg>')


APPROVAL = {
    "Rekha Pillai": ("tentative", "clock", "Awaiting approval", "With Sales Manager"),
    "Daniel Hughes": ("tentative", "clock", "Awaiting approval", "Overdue, moved to Front Office Manager"),
    "Arvind Shetty": ("ready", "check", "Approved", "Sales Manager, 21 Oct"),
    "Meenakshi Iyer": ("tentative", "clock", "Awaiting approval", "With General Manager, more than 2 rooms on a night"),
    "Thomas Abraham": ("ready", "check", "Approved", "Front Office Manager, 19 Oct"),
    "Sandra Mueller": ("cancelled", "x", "Declined", "General Manager, 24 Oct: stays on the waitlist, no over-booking"),
}

BANNER = f"""<div class="s-note wl-opt" data-code="RS-16-option">{ic("info", 18)}<span><b>Over-booking and waitlist are on for this hotel.</b> They are optional: when switched off in <a href="{RSS11}" data-leads-to="RSS-11">hotel setup</a>, this screen leaves the menu and a booking with no free room only offers other dates or room types.</span></div>
          <section class="card wl-route" data-code="RS-16-route">
            <div class="wl-route__h"><h2 class="s-card-title">When no room is free</h2><a class="btn btn--xs" href="/reservation/rs-05-new-reservation/#RS-05-nort" data-leads-to="RS-05">See the booking step</a></div>
            <ol class="wl-route__s">
              <li><b>Reservation person</b><span>Confirms the over-booking on the booking screen</span></li>
              <li><b>Sales Manager</b><span>First approver</span></li>
              <li><b>Front Office Manager</b><span>If the Sales Manager is away or the limit is above that level</span></li>
              <li><b>General Manager</b><span>Above that limit, or more than 2 rooms over-booked on a night</span></li>
            </ol>
            <p class="field__hint">Requests wait in <a href="/reservation/rs-20-approvals/" data-leads-to="RS-20">Approvals</a>. An overdue request moves up to the next approver. A waitlist entry is kept for the hours set in hotel setup, then cancelled and the guest is told.</p>
          </section>
          """

CSS_ADD = """
/* Optional waitlist: banner and approval route */
.wl-opt { margin-bottom: 12px; }
.wl-route { margin-bottom: 14px; }
.wl-route__h { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; }
.wl-route__s { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin: 0 0 10px; padding: 0; list-style: none; counter-reset: wl; }
.wl-route__s li { position: relative; display: grid; align-content: start; gap: 2px; padding: 10px 12px 10px 44px; border-radius: var(--r-md); box-shadow: inset 0 0 0 1px var(--line); counter-increment: wl; font-size: 13px; }
.wl-route__s li::before { content: counter(wl); position: absolute; left: 12px; top: 10px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--br-600); color: #fff; font-size: 12px; font-weight: 700; }
.wl-route__s span { color: var(--ink-3); font-size: 12.5px; line-height: 1.4; }
@media (max-width: 1024px) { .wl-route__s { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 760px) { .wl-route__s { grid-template-columns: 1fr; } }
"""


def main():
    src = open(PAGE, encoding="utf-8", newline="").read()
    if 'data-code="RS-16-route"' in src:
        raise SystemExit("already patched")
    head, sep, rest = src.partition('<div class="pgw">')
    if not sep:
        raise SystemExit("no list found")
    src = head + BANNER + sep + rest

    start = src.index('data-code="RS-16-list"')
    end = src.index("</table>", start)
    tbl = src[start:end]
    tbl = tbl.replace("--srt-cols:auto auto auto auto auto max-content", "--srt-cols:auto auto auto auto auto auto max-content", 1)
    tbl, n = re.subn(r'(<th scope="col">Status</th>)(\s*)', r'\1\2<th scope="col">Approval</th>\2', tbl, count=1)
    if n != 1:
        raise SystemExit("no Status header")

    done = 0

    def row(m):
        nonlocal done
        tr = m.group(0)
        for name, (kind, icon, label, who) in APPROVAL.items():
            if name in tr:
                cell = (f'<td class="dt__td" data-label="Approval" data-w><span class="pill pill--{kind}">{ic(icon)}{label}</span>'
                        f'<br><span class="field__hint">{who}</span></td>')
                out, k = re.subn(r'(\s*)(<td class="dt__td nw" data-a>)', lambda x: x.group(1) + cell + x.group(1) + x.group(2), tr, count=1)
                if k != 1:
                    raise SystemExit("no action cell: " + name)
                done += 1
                return out
        raise SystemExit("row without approval data")

    tbl = re.sub(r'<tr style=.*?</tr>', row, tbl, flags=re.S)
    src = src[:start] + tbl + src[end:]
    PAGE.write_text(src, encoding="utf-8", newline="")
    with open(CSS, "a", encoding="utf-8", newline="") as f:
        f.write(CSS_ADD)
    print("rows", done)


main()
