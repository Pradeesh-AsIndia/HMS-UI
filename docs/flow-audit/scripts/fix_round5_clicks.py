"""Click round 2026-11-05, part 5. Idempotent.
RSS-08   Preview changes opens the real preview pop-up (RSS-P08) instead of Done.
STS-05   No level yet opens the list of the 29 active items, worked out from STS-01 against the level table.
RS-05    the 7 ids repeated in each of the 17 booking copies get a number, each with its own label.
RS-18    Request deletion or anonymising asks for the details.
site map pop-up codes with no single target open the screen's first copy of the pop-up, or the screen.
New pop-ups of parts 1 and 2 are rebuilt with options from the setup lists (RSS-19, RSS-23, RSS-24)."""
import collections
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import fix_add_forms as P1  # noqa: E402
import fix_add_forms2 as P2  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ROOT = P1.ROOT
TAG = re.compile(r"<svg.*?</svg>|<[^>]+>|\s+", re.S)
clean = lambda x: TAG.sub(" ", x).strip()
CLOSE = P1.CLOSE


def edit(path, fn):
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    n = fn(t)
    if n != t:
        p.write_text(n, encoding="utf-8", newline="")
        print("changed", path)


def remove_modal(t, mid):
    s = f'<div class="modal" id="{mid}"'
    i = t.find(s)
    if i < 0:
        return t
    depth = 0
    for m in re.finditer(r"<div\b|</div>", t[i:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return t[:i] + t[i + m.end() :]
    raise ValueError(mid)


# 1 RSS-08
def rss08(t):
    for parent in ("RSS-P06", "RSS-P07"):
        i = t.index(f'id="{parent}"')
        j = t.index('href="#flow-done"', i)
        if ">Preview changes" in re.sub(r"<svg.*?</svg>|\s+", "", t[j : j + 400], flags=re.S).replace("Previewchanges", ">Preview changes"):
            t = t[:j] + 'href="#RSS-P08"' + t[j + len('href="#flow-done"') :]
    return t


edit("setup/rss-08-rate-calendar/index.html", rss08)


# 2 STS-05
def nolevel():
    a = (ROOT / "stores-setup/sts-01-item-master/index.html").read_text(encoding="utf-8")
    b = (ROOT / "stores-setup/sts-05-reorder-and-par-levels/index.html").read_text(encoding="utf-8")
    items = {}
    for tb in re.findall(r"<table\b.*?</table>", a, re.S):
        if "Preferred vendor" not in tb:
            continue
        for r in tb.split("<tbody>")[1].split("</tr>"):
            c = [clean(x) for x in re.findall(r"<td\b[^>]*>(.*?)</td>", r, re.S)]
            if not c or "Added just" in c[0] or "Imported" in c[0]:
                continue
            k = re.search(r"ST-[A-Z]+-\d+", c[0])
            if k and c[6].startswith("Active"):
                group = c[0].split(" · ", 1)[1] if " · " in c[0] else ""
                items[k.group(0)] = (c[0].split(" ST-")[0].strip(), c[1].split("  ")[0].strip(), group.strip())
        break
    have = set()
    for tb in re.findall(r"<table\b.*?</table>", b, re.S):
        if "Reorder level" in tb:
            for r in tb.split("<tbody>")[1].split("</tr>"):
                have |= set(re.findall(r"ST-[A-Z]+-\d+", clean(r)))
    rows = [(k, *v) for k, v in items.items() if k not in have]
    assert len(rows) == 29, len(rows)
    return rows


def sts05(t):
    if 'id="nolevel" data-flow="nolevel"' in t:
        return t
    rows = nolevel()
    trs = "".join(f'<tr><td class="dt__td" data-label="Item" data-t><b>{n}</b><br><small>{k}</small></td><td class="dt__td" data-label="Group">{g}</td><td class="dt__td nw" data-label="Unit">{u}</td></tr>' for k, n, u, g in rows)
    html = (
        '<div class="modal modal--lg" id="nolevel" data-flow="nolevel" role="dialog" aria-modal="true" aria-labelledby="nolevel-t"><a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a>'
        f'<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="nolevel-t">No level yet</h2><p class="modal__desc">{len(rows)} active items with no reorder level in any store. Use Add level at the top of this screen to set one.</p></div><a class="modal__close" href="#" aria-label="Close">{CLOSE}</a></div>'
        '<div class="modal__body"><div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Active items with no reorder level</caption>'
        f'<thead><tr><th scope="col">Item</th><th scope="col">Group</th><th scope="col">Unit</th></tr></thead><tbody>{trs}</tbody></table></div></div></div>'
        '<div class="modal__foot"><a class="btn" href="/stores-setup/sts-01-item-master/">Item Master</a><a class="btn btn--primary" href="#">Close</a></div></div></div>'
    )
    t = t.replace('<span id="nolevel"></span>', "")
    t = t.replace('class="st-tile st-tile--warn" href="/stores-setup/sts-01-item-master/"', 'class="st-tile st-tile--warn" href="#nolevel"')
    k = t.rfind("</main>")
    return t[:k] + html + t[k:]


edit("stores-setup/sts-05-reorder-and-par-levels/index.html", sts05)


# 3 RS-05 ids
def rs05(t):
    for x in ("ar-adv", "ar-late", "ext-id", "disc", "room1_disc", "req-due", "consent-by"):
        for attr in ("id", "for"):
            n = [0]

            def sub(m):
                n[0] += 1
                return m.group(0) if n[0] == 1 else f'{attr}="{x}-{n[0]}"'

            t = re.sub(rf'\b{attr}="{x}"', sub, t)
    return t


edit("reservation/rs-05-new-reservation/index.html", rs05)


# 4 RS-18 request
ERASE = [
    dict(label="Request", req=1, type="select", options=["Delete this guest's data", "Anonymise this guest's data"]),
    dict(label="Asked for by", req=1, type="select", options=["The guest", "Someone acting for the guest", "The hotel"]),
    dict(label="Reason", req=1, type="textarea", hint="Goes to the General Manager for approval. Booking and tax records the hotel must keep are not removed."),
]


def rs18(t):
    t, _ = P2.relink(t, "Request deletion or anonymising", "rs18-erase")
    if 'id="rs18-erase"' not in t:
        t = P2.insert(t, P1.modal("rs18-erase", "Request deletion or anonymising", "This guest's personal data.", "Send for approval", ERASE, t))
    return t


edit("reservation/rs-18-guest-profile/index.html", rs18)


# 5 pop-ups rebuilt with options from setup: remove, then parts 1 and 2 add them again
REBUILD = {
    "setup/rss-02-hotel-details/index.html": ["rss02-add-facility", "rss02-add-contact", "rss02-add-registration", "rss02-add-system"],
    "reservation/rs-18-guest-profile/index.html": ["rs18-add-note"],
    "reservation/rs-10-payments-and-deposits/index.html": ["rs10-record"],
    "reservation/rs-25-room-allocation/index.html": ["rs25-swap"],
}
SIGN = {"rs18-add-note": "Show to department", "rs10-record": "Credit / debit card", "rs25-swap": "Guest asked for another room"}
for path, ids in REBUILD.items():
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    n = t
    for mid in ids:
        i = n.find(f'id="{mid}"')
        sign = SIGN.get(mid, "Reservation Agent" if mid != "rss02-add-facility" else "Reservation Agent")
        if i >= 0 and sign not in n[i : i + 15000 if mid != "rss02-add-registration" else i + 20000]:
            n = remove_modal(n, mid)
    if n != t:
        p.write_text(n, encoding="utf-8", newline="")
P1.main()
P2.main()


# 6 site map
def sitemap(t):
    cache = {}

    def sub(m):
        path, fr = m.group(1), m.group(2)
        f = ROOT / path.lstrip("/")
        f = f / "index.html" if f.is_dir() else f
        if not f.exists():
            return m.group(0)
        if f not in cache:
            cache[f] = re.findall(r'\bid="([^"]+)"', f.read_text(encoding="utf-8", errors="replace"))
        ids = cache[f]
        if fr in ids:
            return m.group(0)
        near = next((i for i in ids if i.startswith(fr + "-") and not i.endswith("-t")), None)
        return f'href="{path}#{near}"' if near else f'href="{path}"'

    return re.sub(r'href="(/[^"#]+)#([^"]+)"', sub, t)


edit("dev-tools/site-map/index.html", sitemap)
