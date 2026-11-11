import re, sys, html
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

PAGE = ROOT / "reservation/rs-05-new-reservation/index.html"
t = PAGE.read_text(encoding="utf-8")
if "rs05-cr" in t:
    print("already patched"); sys.exit(0)

# ---------------------------------------------------------------- accounts from RS-19
r19 = (ROOT / "reservation/rs-19-company-travel-agent-account/index.html").read_text(encoding="utf-8")
ACC = []
for m in re.finditer(r'<div class="variant v-(AC-\d+)">(.*?)(?=<div class="variant v-AC-\d+">|<div class="modal modal--full" id="RS-19-new")', r19, re.S):
    ac, body = m.group(1), m.group(2)
    name = html.unescape(re.search(r'<h2 class="hero2__t">(.*?)</h2>', body).group(1))
    code = re.search(r'Code <b>(\w+)</b>', body).group(1)
    dm = re.search(r"<dt>Room \(when no fixed rate\)</dt><dd>(\d+(?:\.\d+)?) ?%</dd>", body)
    rg = re.search(r'<dt>Rate group</dt><dd>(.*?)</dd>', body).group(1)
    ACC.append((ac, code, name, float(dm.group(1)) if dm else 10.0, rg))
assert len(ACC) == 30
TOP = ACC  # all accounts get a panel

BAR_CP_SGL = {"GDLX": 7999, "PDLX": 8499, "DLXS": 15999, "PRMS": 24000}
MEAL_PP = {"EP": 0, "CP": 799, "MAP": 1899, "AP": 2849}
def rack(ty, plan, occ):
    return BAR_CP_SGL[ty] - 799 + 1500 * (occ - 1) + MEAL_PP[plan] * occ
def r5(x): return int(round(x / 5.0) * 5)

MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
def season_of(label):
    d = int(re.search(r"(\d+)", label).group(1)); m = MON[re.search(r"([A-Z][a-z]{2})$", label.strip()).group(1)]
    md = (m, d)
    if (4, 1) <= md <= (6, 30): return "Summer", 0.90
    if (7, 1) <= md <= (9, 30): return "Monsoon", 0.80
    if (12, 21) <= md or md <= (1, 10): return "High peak", 1.35
    return "Winter", 1.00

def money(s):
    return float(s.replace("₹", "").replace(",", "")) if s and s not in ("–", "-") else 0.0

# ---------------------------------------------------------------- pieces
def company_block(fid, season_name, mult, suffix):
    opts = '<option value="" selected>None – direct booking (no contract rates)</option>' + "".join(
        f'<option value="{c}">{c} · {esc(n)}</option>' for _ac, c, n, _d, _r in TOP)
    panels = ""
    for ac, code, name, disc, rg in TOP:
        f = mult * (1 - disc / 100.0)
        rows = ""
        for ty in ("GDLX", "PDLX", "DLXS", "PRMS"):
            s, d, tp = (r5(rack(ty, "CP", o) * f) for o in (1, 2, 3))
            rows += f'<tr><td class="dt__td nw" data-label="Room type" data-w2 data-t>{ty}</td><td class="dt__td dt__td--right num" data-label="Single" data-w2>{rupees(s)}</td><td class="dt__td dt__td--right num" data-label="Double" data-w2>{rupees(d)}</td><td class="dt__td dt__td--right num" data-label="Triple" data-w2>{rupees(tp)}</td></tr>'
        panels += (f'<div class="rs05-cr__p" data-co="{code}" data-code="RS-05-company-rates">'
                   f'<div class="rs05-cr__h">{ic("check-circle", 16)}<span><b>Contract rates applied</b> · {esc(name)} <span class="code-chip">{code}</span></span></div>'
                   f'<p class="field__hint">{rg} · {season_name} season for these dates · CP · before GST · each night takes the rate of its own date (see Rooms &amp; rates)</p>'
                   f'<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Account rates for {esc(name)}</caption><thead><tr><th scope="col">Room type</th><th scope="col" class="dt__th--right">Single</th><th scope="col" class="dt__th--right">Double</th><th scope="col" class="dt__th--right">Triple</th></tr></thead><tbody>{rows}</tbody></table></div>'
                   f'<div class="rs05-cr__d"><div class="field" data-fw="s"><label class="field__label" for="cd{suffix}{code}">Extra discount for this booking</label>'
                   f'<div class="field__wrap"><input class="field__input num" id="cd{suffix}{code}" type="number" min="0" max="100" value="0"><span class="field__suffix">%</span></div>'
                   f'<span class="field__hint">Up to 5 % you can give yourself; above that goes to the Sales Manager (RS-20)</span></div>'
                   f'<div class="field"><label class="field__label" for="cr{suffix}{code}">Reason</label><input class="field__input" id="cr{suffix}{code}" type="text" placeholder="Why the extra discount?"></div></div>'
                   f'<a class="fd-link" href="/reservation/rs-19-company-travel-agent-account/#{ac}" data-leads-to="RS-19">Open the rate grid of {code} →</a></div>')
    return (f'<div class="rs05-wide rs05-co"><div class="field"><label class="field__label" for="{fid}">Company / travel agent</label>'
            f'<div class="field__wrap"><select class="field__input field__input--select" id="{fid}" name="company">{opts}</select>'
            f'<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>'
            f'<span class="field__hint">Pick the account (code and name) – its contracted rates, credit and billing are used for this booking</span></div>'
            f'<div class="rs05-cr">{panels}</div></div>')

def nights_table(rows, plan, suffix):
    meal = plan.split("-")[-1] if "-" in plan else plan
    body = ""
    tr = tg = tt = 0.0
    for (n, rate, disc, slab, gst, tot) in rows:
        s, _m = season_of(n)
        body += (f'<tr><td class="dt__td" data-label="Night" data-w2 data-t>{n}</td><td class="dt__td nw" data-label="Season" data-w2>{s}</td><td class="dt__td nw" data-label="Meal plan" data-w2>{meal}</td>'
                 f'<td class="dt__td dt__td--right num" data-label="Room rate" data-w2>{rate}</td><td class="dt__td dt__td--right num" data-label="GST" data-w2>{gst}</td><td class="dt__td dt__td--right num" data-label="Night total" data-w2>{tot}</td></tr>')
        tr += money(rate); tg += money(gst); tt += money(tot)
    body += (f'<tr class="rs05-tot"><td class="dt__td" data-label="Night" data-t><b>{len(rows)} night{"s" if len(rows) != 1 else ""}</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
             f'<td class="dt__td dt__td--right num" data-label="Room rate"><b>{rupees(tr)}</b></td><td class="dt__td dt__td--right num" data-label="GST"><b>{rupees(tg)}</b></td><td class="dt__td dt__td--right num" data-label="Night total"><b>{rupees(tt)}</b></td></tr>')
    return (f'<section class="rs05-nights" data-code="RS-05-C-nights"><div class="rs05-nights__h"><h3 class="rs05-sec__t">Rate for each night</h3>'
            f'<a class="btn btn--xs" href="#RS-05c-{suffix}" data-opens="RS-05c">Edit nights</a></div>'
            f'<p class="field__hint">Every night takes the rate loaded for its own date – season, rate plan and meal plan. A stay across two seasons shows two rates. The confirmation (RS-11) lists these rows with the total.</p>'
            f'<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rate for each night</caption><thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col">Meal plan</th><th scope="col" class="dt__th--right">Room rate</th><th scope="col" class="dt__th--right">GST</th><th scope="col" class="dt__th--right">Night total</th></tr></thead><tbody>{body}</tbody></table></div></section>')

def breakdown_table(rows, plan):
    meal = plan.split("-")[-1] if "-" in plan else plan
    head = ('<thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col">Meal plan</th><th scope="col">Rate from</th><th scope="col" class="dt__th--right">Room rate</th>'
            '<th scope="col">Override (₹)</th><th scope="col">Discount (%)</th><th scope="col" class="dt__th--right">GST slab</th><th scope="col" class="dt__th--right">GST</th><th scope="col" class="dt__th--right">Night total</th></tr></thead>')
    body = ""
    tr = tg = tt = 0.0
    for i, (n, rate, disc, slab, gst, tot) in enumerate(rows):
        s, _m = season_of(n)
        body += (f'<tr><td class="dt__td" data-label="Night" data-w2 data-t>{n}</td><td class="dt__td nw" data-label="Season" data-w2>{s}</td><td class="dt__td nw" data-label="Meal plan" data-w2>{meal}</td>'
                 f'<td class="dt__td nw" data-label="Rate from" data-w2 data-m>Rate calendar · {plan}</td><td class="dt__td dt__td--right num" data-label="Room rate" data-w2>{rate}</td>'
                 f'<td class="dt__td" data-label="Override (₹)" data-w2 data-m><input class="field__input num rg-in" type="text" inputmode="numeric" placeholder="–" aria-label="Override for {n}"></td>'
                 f'<td class="dt__td" data-label="Discount (%)" data-w2 data-m><input class="field__input num rg-in" type="text" inputmode="numeric" placeholder="0" aria-label="Discount for {n}"></td>'
                 f'<td class="dt__td dt__td--right num" data-label="GST slab" data-w2>{slab}</td><td class="dt__td dt__td--right num" data-label="GST" data-w2>{gst}</td><td class="dt__td dt__td--right num" data-label="Night total" data-w2>{tot}</td></tr>')
        tr += money(rate); tg += money(gst); tt += money(tot)
    body += (f'<tr class="rs05-tot"><td class="dt__td" data-label="Night" data-t><b>Total · {len(rows)} night{"s" if len(rows) != 1 else ""}</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
             f'<td class="dt__td dt__td--right num" data-label="Room rate"><b>{rupees(tr)}</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
             f'<td class="dt__td dt__td--right num" data-label="GST"><b>{rupees(tg)}</b></td><td class="dt__td dt__td--right num" data-label="Night total"><b>{rupees(tt)}</b></td></tr>')
    return f'<table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Daily rate breakdown</caption>{head}<tbody>{body}</tbody></table>'

NORT_NOTE = (f'<div class="s-note rs05-nort-note">{ic("info", 18)}<span>No room of this type free for these dates? <b>Over-booking and the waitlist are optional</b> (Setup → Inventory and Overbooking). '
             f'When they are on, you confirm the over-booking yourself and it then goes for approval. <a href="#RS-05-nort" data-opens="RS-05-nort">Take as over-booking / waitlist</a></span></div>')

# ---------------------------------------------------------------- variants
starts = [m.start() for m in re.finditer(r'<div class="variant v-', t)]
end = t.index("<!-- Help box")
bounds = list(zip(starts, starts[1:] + [end]))
out = [t[:starts[0]]]
count = 0
for (s, e) in bounds:
    seg = t[s:e]
    suffix = re.match(r'<div class="variant v-([^"]+?)(?: is-default)?">', seg).group(1)
    # nights from the daily breakdown modal
    mm = re.search(r'<div class="modal modal--lg" id="RS-05c-[^"]+".*?</table>', seg, re.S)
    if not mm:
        out.append(seg); continue
    mod = mm.group(0)
    plan = re.search(r'<p class="modal__desc">[^·]*· ([^·]+) ·', mod).group(1).strip()
    rows = []
    for r in re.findall(r'<tr[^>]*>\s*<td class="dt__td" data-label="Night".*?</tr>', mod, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        rows.append((cells[0], cells[1], cells[2], cells[3], cells[4], cells[5]))
    season_name, mult = season_of(rows[0][0])
    # (1) company field
    pat = re.compile(r'<div class="rs05-wide">\s*<div class="field">\s*<label class="field__label" for="(f\d+)">Company / travel agent</label>\s*<input class="field__input" id="\1" type="text" value="">\s*<span class="field__hint">Type to search – gives contracted rate and credit</span>\s*</div>\s*</div>', re.S)
    mfield = pat.search(seg)
    assert mfield, suffix
    seg = seg[:mfield.start()] + company_block(mfield.group(1), season_name, mult, suffix.replace("-", "")) + seg[mfield.end():]
    # (2) nights table before the 5-room note in tab C
    marker = '<div class="s-note s-note--warn rs05-max">'
    assert marker in seg, suffix
    seg = seg.replace(marker, nights_table(rows, plan, suffix) + marker, 1)
    # (3) breakdown table
    ms = seg.index('<div class="modal modal--lg" id="RS-05c-')
    ts = seg.index("<table", ms)
    te = seg.index("</table>", ts) + len("</table>")
    seg = seg[:ts] + breakdown_table(rows, plan) + seg[te:]
    # (4) no-room note after the "Room, meal plan & rate" heading
    h = '<h3 class="rs05-sec__t">Room, meal plan &amp; rate</h3>'
    assert h in seg
    seg = seg.replace(h, h + NORT_NOTE, 1)
    # (5) more-rooms: count and conversion link
    seg = seg.replace('<div class="rs05-more">\n                            <span>\n                            </span>',
                      '<div class="rs05-more">\n                            <span class="rs05-more__n">Rooms in this booking: <b>1</b> of 5 · <a href="#RS-05-togroup" data-opens="RS-05-togroup">need more than 5? convert to a group</a></span>', 1)
    out.append(seg)
    count += 1
out.append(t[end:])
t = "".join(out)
print("variants patched:", count)

# ---------------------------------------------------------------- global modals
togroup = modal("RS-05-togroup", "Make this a group reservation", "A single booking holds up to 5 rooms. For a 6th room the booking becomes a group.",
    '<div class="s-note">' + ic("info", 18) + '<span>The rooms already chosen move into the group as they are. The group gets one booking number, one rooming list, group billing and, if you wish, a room block with a release date.</span></div>'
    '<div class="s-grid2"><label class="field"><span class="field__label">Group name</span><input class="field__input" type="text" placeholder="e.g. Varma–Nair wedding"></label>'
    '<label class="field"><span class="field__label">Rooms in the group</span><input class="field__input num" type="number" min="6" value="6"></label>'
    '<label class="field"><span class="field__label">Group type</span><select class="field__input field__input--select"><option>Wedding / family</option><option>Corporate / conference</option><option>Tour group</option><option>Sports / event team</option></select></label>'
    '<label class="field"><span class="field__label">Rates for the group</span><select class="field__input field__input--select"><option>Enter the rate for each room type (single, double, triple, every meal plan)</option><option>Use the company rate grid</option><option>Use BAR</option></select></label></div>'
    '<div class="s-note">' + ic("clock", 18) + '<span>Next: choose every room category, the rate for each room type and meal plan, and the meal plan for each day of the stay – on the group screen (RS-14).</span></div>',
    '<a class="btn" href="#">Keep 5 rooms</a><a class="btn btn--primary" href="/reservation/rs-14-group-reservation/#RS-14-new" data-leads-to="RS-14">' + ic("users", 15) + 'Convert and open the group</a>', "md")

nort = modal("RS-05-nort", "No room free – take as over-booking?", "Over-booking and the waitlist are optional. This hotel setting is currently ON (Setup → Inventory and Overbooking).",
    '<div class="rs05-nort"><div class="rs05-nort__s"><b>Garden Deluxe Room · Thu 29 Oct – Sat 31 Oct</b><span>0 rooms left · 2 already over-booked of the 3 allowed (3 % of 48)</span></div>'
    '<ol class="rs05-nort__flow"><li><b>You confirm</b><span>You decide the guest should be taken on the waitlist as an over-booking.</span></li>'
    '<li><b>Approval</b><span>Goes to the Sales Manager, then the Front Office Manager, then the General Manager, as set in Approval limits (RSS-25).</span></li>'
    '<li><b>Result</b><span>On approval the booking is saved as a waitlist booking and counts as over-booked on the availability chart. If it is declined the guest is offered another room type or other dates.</span></li></ol></div>'
    '<label class="field"><span class="field__label">Reason for over-booking</span><select class="field__input field__input--select"><option>Likely cancellations / no-shows on these dates</option><option>Repeat or VIP guest</option><option>Corporate or group commitment</option><option>Other</option></select></label>'
    '<label class="sw"><input type="checkbox" role="switch"><span class="sw__track"></span>I confirm that I want to take this booking as an over-booking (waitlist)</label>',
    '<a class="btn" href="#">Choose another room type or date</a><a class="btn btn--primary" href="/reservation/rs-20-approvals/" data-leads-to="RS-20">' + ic("send", 15) + 'Send for approval</a>', "md")
hb = t.index("<!-- Help box")
t = t[:hb] + togroup + "\n          " + nort + "\n          " + t[hb:]
PAGE.write_text(t, encoding="utf-8", newline="")

# ---------------------------------------------------------------- css
css = ROOT / "reservation/rs-05-new-reservation/rs-05-new-reservation.css"
c = css.read_text(encoding="utf-8")
add = ["", "/* ── 2026-11-04: contract rates of the chosen company, nightly rates, group conversion, over-booking ── */",
       ".rs05-cr__p { display: none; margin-top: 10px; padding: 12px 14px; border-radius: var(--r-lg); background: color-mix(in srgb, var(--br-500) 7%, var(--surface)); box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--br-500) 22%, var(--line)); }"]
for ac, code, *_ in TOP:
    add.append(f'.rs05-co:has(option[value="{code}"]:checked) .rs05-cr__p[data-co="{code}"] {{ display: block; }}')
add.append("""
.rs05-cr__h { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; color: var(--st-ready); }
.rs05-cr__h b { color: var(--ink); }
.rs05-cr__d { display: grid; grid-template-columns: minmax(180px, 240px) minmax(0, 1fr); gap: 12px; margin: 10px 0 8px; }
.rs05-cr .s-scroll { margin-top: 6px; }
.rs05-nights { margin-top: 14px; padding: 14px 16px; border-radius: var(--r-lg); background: var(--surface); box-shadow: 0 0 0 1px var(--line), var(--sh-1); }
.rs05-nights__h { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.rs05-tot > td { background: var(--surface-2); }
.rs05-more__n { color: var(--ink-3); font-size: 12.5px; }
.rs05-more__n b { color: var(--ink); }
.rs05-nort-note { margin: 8px 0 12px; }
.rs05-nort__s { display: grid; gap: 2px; margin-bottom: 12px; padding: 10px 14px; border-radius: var(--r-lg); background: var(--surface-2); box-shadow: inset 0 0 0 1px var(--line); font-size: 13px; }
.rs05-nort__s span { color: var(--ink-3); font-size: 12.5px; }
.rs05-nort__flow { display: grid; gap: 8px; margin: 0 0 14px; padding: 0; list-style: none; counter-reset: nf; }
.rs05-nort__flow li { position: relative; display: grid; gap: 2px; padding: 8px 12px 8px 44px; border-radius: 12px; box-shadow: inset 0 0 0 1px var(--line); counter-increment: nf; font-size: 13px; }
.rs05-nort__flow li::before { content: counter(nf); position: absolute; left: 12px; top: 8px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--br-600); color: #fff; font-size: 12px; font-weight: 700; }
.rs05-nort__flow span { color: var(--ink-3); font-size: 12.5px; }
.rg-in { width: 96px; text-align: right; }
@media (max-width: 760px) { .rs05-cr__d { grid-template-columns: 1fr; } .rg-in { width: 100%; } }
""")
css.write_text(c + "\n".join(add) + "\n", encoding="utf-8", newline="")
print("RS-05 patched")
