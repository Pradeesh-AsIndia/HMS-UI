#!/usr/bin/env python3
"""RS-17 Room Calendar: book from a free slot, 'all floors together', room-category filter, vertical view. One-shot."""
import re, sys, datetime
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")
P = ROOT / "reservation/rs-17-room-calendar-tape-chart/index.html"
t = P.read_text(encoding="utf-8")
if "rs17-new" in t:
    print("already patched"); sys.exit()

D0 = datetime.date(2026, 10, 22)
NCOL = 14
def dlab(i):
    d = D0 + datetime.timedelta(days=i)
    return d, d.strftime("%a"), d.day, d.strftime("%b")

PLUS = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#plus"/></svg>'

def book_href(room, typ, i):
    d = D0 + datetime.timedelta(days=i)
    return f"/reservation/rs-05-new-reservation/?room={room}&amp;type={typ}&amp;arrival={d.isoformat()}#from-calendar"

# ---------------------------------------------------------------- rows: add type class, free cells, OOO bar; collect data for vertical view
floors = {}   # floor digit -> list of dict(room,type,cells)
tok = re.compile(r'<div\b|</div>')

def end_of(s, start):
    d = 0
    for m in tok.finditer(s, start):
        if m.group(0) == '</div>':
            d -= 1
            if d == 0:
                return m.end()
        else:
            d += 1
    raise ValueError("unbalanced")

out = []
pos = 0
n_rows = 0
for m in re.finditer(r'<div class="rb-row" id="r-(\d+)" role="row">', t):
    room = m.group(1)
    start = m.start()
    end = end_of(t, start)
    row = t[start:end]
    typ = re.search(r'<span class="rb-meta">\s*<b>(\w+)</b>', row).group(1)
    ooo = "rb-hkchip--ooo" in row
    covered = {}
    for bm in re.finditer(r'<a class="rs17-bar rs17-bar--(\w+)" href="(#bk-[^"]+)"[^>]*?style="grid-column:(\d+) / span (\d+)"[^>]*>.*?<b>([^<]*)</b>\s*<small>([^<]*)</small>', row, re.S):
        kind, href, s_, n_, nm, sm = bm.group(1), bm.group(2), int(bm.group(3)), int(bm.group(4)), bm.group(5), bm.group(6)
        for c in range(s_, s_ + n_):
            covered[c] = (kind, href, nm, sm)
    if ooo:
        for c in range(1, 6):
            covered.setdefault(c, ("ooo", None, "OOO", "until 26 Oct"))
    free_html = ""
    for c in range(1, NCOL + 1):
        if c not in covered:
            d, dow, dom, mon = dlab(c - 1)
            free_html += (f'<a class="rs17-new" style="grid-column:{c}" href="{book_href(room, typ, c-1)}" data-leads-to="RS-05" '
                          f'aria-label="Book room {room} ({typ}) from {dow} {dom} {mon}" title="Book room {room} from {dow} {dom} {mon}">{PLUS}</a>')
    ooo_html = ""
    if ooo:
        ooo_html = '<span class="rs17-bar rs17-bar--ooo rs17-ooo" style="grid-column:1 / span 5"><span class="rs17-nm"><b>Out of order</b><small>until 26 Oct</small></span></span>'
    ti = row.index('<div class="rs17-track">')
    te = end_of(row, ti)
    close = te - len("</div>")
    new_row = row[:close] + ooo_html + free_html + row[close:]
    new_row = new_row.replace('<div class="rb-row" id="r-%s" role="row">' % room, '<div class="rb-row rt-%s" id="r-%s" role="row">' % (typ, room), 1)
    floors.setdefault(room[0], []).append(dict(room=room, typ=typ, cells=covered))
    out.append(t[pos:start]); out.append(new_row)
    pos = end
    n_rows += 1
out.append(t[pos:])
assert n_rows == 92, n_rows
t = "".join(out)

# ---------------------------------------------------------------- vertical views (one per floor)
def vert_html(fl):
    rooms = floors[fl]
    head = '<tr><th scope="col" class="rv-corner">Date</th>' + "".join(
        f'<th scope="col" class="rt-{r["typ"]}"><b>{r["room"]}</b><small>{r["typ"]}</small></th>' for r in rooms) + "</tr>"
    body = ""
    for i in range(NCOL):
        d, dow, dom, mon = dlab(i)
        cls = ' class="is-today"' if i == 0 else (' class="is-weekend"' if d.weekday() in (4, 5) else "")
        tr = f'<tr{cls}><th scope="row"><b>{"Today" if i == 0 else dow}</b><small>{dom} {mon}</small></th>'
        for r in rooms:
            c = r["cells"].get(i + 1)
            if c is None:
                tr += (f'<td class="rt-{r["typ"]}"><a class="rv-c rv-c--free" href="{book_href(r["room"], r["typ"], i)}" data-leads-to="RS-05" '
                       f'aria-label="Book room {r["room"]} ({r["typ"]}) from {dow} {dom} {mon}" title="Book room {r["room"]} from {dow} {dom} {mon}">{PLUS}</a></td>')
            elif c[1] is None:
                tr += f'<td class="rt-{r["typ"]}"><span class="rv-c rv-c--ooo" title="Out of order {c[3]}">OOO</span></td>'
            else:
                tr += f'<td class="rt-{r["typ"]}"><a class="rv-c rv-c--{c[0]}" href="{c[1]}" data-opens="RS-17b" title="{c[2]} · {c[3]}">{c[2]}</a></td>'
        body += tr + "</tr>"
    return (f'<div class="rb-vert" data-code="RS-17-vertical"><div class="rb-vert__s" role="region" aria-label="Room calendar, dates down, floor {fl}" tabindex="0">'
            f'<table class="rv-t" data-nosort><caption class="sr-only">Room calendar, dates down, floor {fl}</caption><thead>{head}</thead><tbody>{body}</tbody></table></div></div>')

for fl in sorted(floors):
    a = t.index('id="floor-%s"' % fl)
    ca = t.index('<div class="rb-cal"', a)
    ce = end_of(t, ca)
    t = t[:ce] + vert_html(fl) + t[ce:]

# ---------------------------------------------------------------- tabs, options, markers
tab_all = '<a class="rb-tab" href="#floor-all">All floors<span class="stabs__n">92</span></a>\n'
anchor = '<nav class="rb-tabs" aria-label="Floors">'
assert anchor in t
t = t.replace(anchor, anchor + tab_all, 1)
opts = '''<div class="rb-opts" data-code="RS-17-options">
<input class="rb-r" type="radio" name="rbv" id="vw-h" checked aria-label="Dates across (horizontal)"><input class="rb-r" type="radio" name="rbv" id="vw-v" aria-label="Dates down (vertical)">
<div class="rb-seg" role="group" aria-label="View"><span class="rb-seg__k">View</span><label for="vw-h">''' + '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#columns"/></svg>' + '''Dates across</label><label for="vw-v"><svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#rows"/></svg>Dates down</label></div>
<input class="rb-r" type="radio" name="rbc" id="rc-all" checked aria-label="All room categories"><input class="rb-r" type="radio" name="rbc" id="rc-GDLX" aria-label="Garden Deluxe"><input class="rb-r" type="radio" name="rbc" id="rc-PDLX" aria-label="Pool Deluxe"><input class="rb-r" type="radio" name="rbc" id="rc-DLXS" aria-label="Deluxe Suite"><input class="rb-r" type="radio" name="rbc" id="rc-PRMS" aria-label="Premium Suite">
<div class="rb-seg" role="group" aria-label="Room category"><span class="rb-seg__k">Room category</span><label for="rc-all">All</label><label for="rc-GDLX">GDLX <small>48</small></label><label for="rc-PDLX">PDLX <small>40</small></label><label for="rc-DLXS">DLXS <small>3</small></label><label for="rc-PRMS">PRMS <small>1</small></label></div>
<span class="rb-hint">Click a free slot (+) to book that room from that date.</span>
</div>
<span class="rb-mark" id="floor-all" aria-hidden="true"></span>
'''
anchor = '<div class="rb-floors">'
assert anchor in t
t = t.replace(anchor, opts + anchor + '<div class="rb-all-head" data-code="RS-17-all"><h2 class="s-card-title">All floors</h2><span class="field__hint">92 rooms on five floors in one list · 70 occupied tonight</span></div>', 1)

# header buttons + book pop-up
ha = '<a class="btn btn--primary" href="/reservation/rs-05-new-reservation/#new" data-leads-to="RS-05">New reservation</a>'
assert ha in t
t = t.replace(ha, '<a class="btn" href="#rs17-book" data-opens="RS-17-book">Book a room</a> ' + ha, 1)

room_opts = "".join(f'<option value="{r["room"]}">{r["room"]} · {r["typ"]}</option>' for fl in sorted(floors) for r in floors[fl])
sel_chev = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
book = f'''<div class="modal modal--sm" id="rs17-book" data-code="RS-17-book" role="dialog" aria-modal="true" aria-labelledby="rs17-book-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a><form class="modal__box" action="/reservation/rs-05-new-reservation/" method="get"><div class="modal__head"><a class="modal__back" href="#main">← Back</a><div><h2 class="modal__title" id="rs17-book-t">Book a room</h2><p class="modal__desc">Choose the date and the room category, then a specific room if the guest wants one. The reservation opens with the room already assigned.</p></div><a class="modal__close" href="#main" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div><div class="modal__body"><div class="s-grid2">
<div class="field"><label class="field__label" for="bk-arr">Arrival <span class="field__req" title="Required">*</span></label><input class="field__input" id="bk-arr" name="arrival" type="date" value="2026-10-24" min="2026-10-22" required></div>
<div class="field" data-fw="x"><label class="field__label" for="bk-n">Nights <span class="field__req" title="Required">*</span></label><input class="field__input num" id="bk-n" name="nights" type="number" value="2" min="1" max="30" required></div>
<div class="field" data-fw="s"><label class="field__label" for="bk-t">Room category <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="bk-t" name="type" required><option value="GDLX">Garden Deluxe Room (GDLX)</option><option value="PDLX">Pool Deluxe Room (PDLX)</option><option value="DLXS">Deluxe Suite (DLXS)</option><option value="PRMS">Premium Suite (PRMS)</option></select>{sel_chev}</div></div>
<div class="field" data-fw="s"><label class="field__label" for="bk-r">Room</label><div class="field__wrap"><select class="field__input field__input--select" id="bk-r" name="room"><option value="">Any free room of the category</option>{room_opts}</select>{sel_chev}</div><span class="field__hint">A room that is taken for these dates is refused on the next page</span></div>
<div class="field" data-fw="x"><label class="field__label" for="bk-a">Adults</label><input class="field__input num" id="bk-a" name="adults" type="number" value="2" min="1" max="4"></div>
<div class="field" data-fw="x"><label class="field__label" for="bk-c">Children</label><input class="field__input num" id="bk-c" name="children" type="number" value="0" min="0" max="2"></div>
</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit" data-leads-to="RS-05">Continue to the reservation</button></div></form></div>'''
fd = t.index('<div class="modal modal--sm" id="flow-done"')
t = t[:fd] + book + t[fd:]
P.write_text(t, encoding="utf-8", newline="")
print("RS-17 patched:", {k: len(v) for k, v in floors.items()})

# ---------------------------------------------------------------- CSS
C = ROOT / "reservation/rs-17-room-calendar-tape-chart/rs-17-room-calendar-tape-chart.css"
c = C.read_text(encoding="utf-8")
c += '''

/* ═════════ 2026-11-11 · book from a free slot · all floors together · room-category filter · vertical view ═════════ */
.rb > .rb-opts { order: 3; flex: 1 1 100%; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 18px; margin: 0; }
.rb > .rb-floors { order: 4; }
.rb-r { position: absolute; opacity: 0; pointer-events: none; }
.rb-mark { position: absolute; width: 0; height: 0; }

.rb-seg { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 4px; padding: 4px; border-radius: 999px; background: var(--surface); box-shadow: 0 0 0 1px var(--line); }
.rb-seg__k { padding: 0 8px 0 10px; color: var(--ink-3); font-size: 12px; font-weight: 600; }
.rb-seg label { display: inline-flex; align-items: center; gap: 6px; padding: 5px 12px; border-radius: 999px; color: var(--ink-2); font-size: 13px; font-weight: 550; cursor: pointer; }
.rb-seg label small { color: var(--ink-3); font-size: 11px; }
.rb-seg label:hover { background: var(--br-50); }
.rb:has(#vw-h:checked) label[for="vw-h"],
.rb:has(#vw-v:checked) label[for="vw-v"],
.rb:has(#rc-all:checked) label[for="rc-all"],
.rb:has(#rc-GDLX:checked) label[for="rc-GDLX"],
.rb:has(#rc-PDLX:checked) label[for="rc-PDLX"],
.rb:has(#rc-DLXS:checked) label[for="rc-DLXS"],
.rb:has(#rc-PRMS:checked) label[for="rc-PRMS"] { background: var(--em-600); color: #fff; }
.rb:has(#rc-GDLX:checked) label[for="rc-GDLX"] small,
.rb:has(#rc-PDLX:checked) label[for="rc-PDLX"] small,
.rb:has(#rc-DLXS:checked) label[for="rc-DLXS"] small,
.rb:has(#rc-PRMS:checked) label[for="rc-PRMS"] small { color: rgb(255 255 255 / 0.8); }
.rb:has(.rb-r:focus-visible) .rb-seg { outline: 2px solid var(--gold, #c8a96a); outline-offset: 2px; }
.rb-hint { color: var(--ink-3); font-size: 12px; }

/* room category filter (rooms of other categories are hidden, in both views) */
.rb:has(#rc-GDLX:checked) .rb-row:not(.rt-GDLX),
.rb:has(#rc-PDLX:checked) .rb-row:not(.rt-PDLX),
.rb:has(#rc-DLXS:checked) .rb-row:not(.rt-DLXS),
.rb:has(#rc-PRMS:checked) .rb-row:not(.rt-PRMS) { display: none; }
.rb:has(#rc-GDLX:checked) .rv-t :is(th, td):not(.rt-GDLX):not(:first-child),
.rb:has(#rc-PDLX:checked) .rv-t :is(th, td):not(.rt-PDLX):not(:first-child),
.rb:has(#rc-DLXS:checked) .rv-t :is(th, td):not(.rt-DLXS):not(:first-child),
.rb:has(#rc-PRMS:checked) .rv-t :is(th, td):not(.rt-PRMS):not(:first-child) { display: none; }

/* all floors together: every floor under one heading, one date header, one continuous list */
.rb-all-head { display: none; align-items: center; gap: 6px 14px; margin-bottom: 12px; }
.rb-all-head .s-card-title { font-family: var(--font-display); font-size: 22px; font-weight: 500; }
.rb:has(#floor-all:target) .rb-floor { display: block; }
.rb:has(#floor-all:target) .rb-all-head { display: flex; }
.rb:has(#floor-all:target) .rb-floor__head { display: none; }
.rb:has(#floor-all:target) .rb-floor:not(#floor-1) .rb-hdr { display: none; }
.rb:has(#floor-all:target) .rb-floor + .rb-floor { margin-top: 0; }
.rb:has(#floor-all:target) a.rb-tab[href="#floor-all"] { background: var(--em-600); color: #fff; }
.rb:has(#floor-all:target) a.rb-tab:not([href="#floor-all"]) { background: transparent; }

/* free slot: click to book that room from that date */
.rs17-new { position: relative; z-index: 1; grid-row: 1; align-self: stretch; display: grid; place-items: center; margin: 3px 2px; border-radius: 10px; color: transparent; text-decoration: none; transition: background 0.15s, color 0.15s; }
.rs17-new:hover, .rs17-new:focus-visible { background: color-mix(in srgb, var(--em-600) 12%, #fff); box-shadow: inset 0 0 0 1px var(--em-600); color: var(--em-700, var(--em-600)); }
.rs17-ooo { display: flex; align-items: center; padding: 0 12px; cursor: default; }

/* vertical view */
.rb-vert { display: none; }
.rb:has(#vw-v:checked) .rb-vert { display: block; }
.rb:has(#vw-v:checked) .rb-cal { display: none; }
.rb-vert__s { overflow: auto; max-height: min(70vh, 760px); border-radius: 14px; box-shadow: 0 0 0 1px var(--line); background: var(--surface); }
.rv-t { border-collapse: separate; border-spacing: 0; width: max-content; min-width: 100%; font-size: 12px; }
.rv-t th, .rv-t td { padding: 0; border-right: 1px solid var(--line-2); border-bottom: 1px solid var(--line-2); text-align: center; }
.rv-t thead th { position: sticky; top: 0; z-index: 3; min-width: 64px; padding: 8px 4px; background: var(--surface); font-weight: 500; }
.rv-t thead th b { display: block; font-family: var(--font-display); font-size: 15px; font-weight: 550; font-variant-numeric: lining-nums; }
.rv-t thead th small { color: var(--ink-3); font-size: 10.5px; }
.rv-t th.rv-corner, .rv-t tbody th { position: sticky; left: 0; z-index: 4; min-width: 86px; padding: 6px 12px; background: var(--surface); text-align: left; box-shadow: 1px 0 0 var(--line); }
.rv-t th.rv-corner { z-index: 5; }
.rv-t tbody th b { display: block; font-size: 13px; }
.rv-t tbody th small { color: var(--ink-3); font-size: 11px; font-weight: 500; }
.rv-t tr.is-today td { background: color-mix(in srgb, var(--em-600) 7%, transparent); }
.rv-t tr.is-weekend td { background: repeating-linear-gradient(135deg, transparent 0 7px, color-mix(in srgb, var(--br-300) 12%, transparent) 7px 8px); }
.rv-c { display: grid; place-items: center; height: 36px; margin: 2px; padding: 0 6px; border-radius: 8px; overflow: hidden; color: var(--ink); font-weight: 600; white-space: nowrap; text-overflow: ellipsis; text-decoration: none; }
.rv-c--free { color: transparent; }
.rv-c--free:hover, .rv-c--free:focus-visible { background: color-mix(in srgb, var(--em-600) 12%, #fff); box-shadow: inset 0 0 0 1px var(--em-600); color: var(--em-700, var(--em-600)); }
.rv-c--occ { background: linear-gradient(135deg, #2f6fb3, #234f84); color: #fff; }
.rv-c--conf { background: linear-gradient(135deg, #2f9a72, #1f6b4f); color: #fff; }
.rv-c--tent { background: linear-gradient(135deg, #c9962e, #a9781b); color: #fff; }
.rv-c--grp { background: linear-gradient(135deg, #7d62b8, #55398f); color: #fff; }
.rv-c--ooo { background: var(--sunken, #eee); color: #4a5568; font-size: 11px; }

@media (max-width: 760px) {
  .rb-seg { width: 100%; border-radius: 16px; }
  .rb-hint { display: none; }
}
'''
C.write_text(c, encoding="utf-8", newline="")
print("css done")
