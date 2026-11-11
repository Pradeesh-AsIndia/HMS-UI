"""RS-05: rate-plan master complete, plan and room-type rules shown, selling rules for the stay, promo / package / day use, full lists."""
from kit import *
import datetime as dt

F = "reservation/rs-05-new-reservation/index.html"
C = "reservation/rs-05-new-reservation/rs-05-new-reservation.css"
s = rd(F)
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)

# ---- 1 rate plan dropdowns: the three plans RSS-07 has and RS-05 lacked
s, n1 = re.subn(
    r'(<option value="ADV15"(?: selected)?>ADV15 · advance</option>)(?!\s*<option value="GROUP")',
    r'\1<option value="GROUP">GROUP · group rate</option><option value="PKG-AYUR">PKG-AYUR · Ayurveda retreat</option><option value="COMP">COMP · complimentary</option>',
    s,
)


def inr(n):
    x = str(int(n))
    if len(x) > 3:
        h, t = x[:-3], x[-3:]
        h = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", h)
        x = h + "," + t
    return "₹" + x


NEWR = ""
for t, f in TYPES.items():
    for p, v in (("GROUP", f["rate"] * 0.8), ("PKG-AYUR", f["rate"] + 3800), ("COMP", 0)):
        NEWR += f'<span class="rb__r" data-k="{t}-{p}" data-flow="rb-new"><strong class="num">{inr(round(v))}</strong>&nbsp;<span class="rb__u">before GST</span></span>'


# ---- 2 panel with the facts of the chosen room type and rate plan, inside each .rb block
def panel():
    h = '<div class="rbi" data-flow="rs05-rbi">'
    for t, f in TYPES.items():
        h += (
            f'<dl class="rbi__g rbi__t rbi__t--{t}"><div><dt>Room type</dt><dd>{f["name"]} · {f["area"]} m²</dd></div>'
            f'<div><dt>Capacity</dt><dd>Base {f["base"]} · max {f["maxo"]} guests · max {f["ad"]} adults · max {f["ch"]} children · minimum guests 1</dd></div>'
            f'<div><dt>Bed and view</dt><dd>{f["bed"]} · {f["view"]}</dd></div>'
            f'<div><dt>In the room</dt><dd>{f["feat"]}</dd></div>'
            '<div><dt>Extra bed</dt><dd>Allowed · max 1 extra bed per room · ₹1,500 / night</dd></div>'
            '<div><dt>Connecting / accessible</dt><dd>Connecting rooms possible · accessible room on request (Room Assignment)</dd></div></dl>'
        )
    for p, f in PLANS.items():
        book = f'Book at least {f["ahead"]} days ahead · ' if f["ahead"] else ""
        h += (
            f'<dl class="rbi__g rbi__p rbi__p--{p}"><div><dt>Rate plan</dt><dd>{p} · {f["name"]} · {f["type"]}</dd></div>'
            f'<div><dt>Inclusions</dt><dd>{f["inc"]}</dd></div><div><dt>Visible to</dt><dd>{f["vis"]} · {f["rule"]}</dd></div>'
            f'<div><dt>Sale window</dt><dd>{book}up to 365 days ahead · minimum stay {f["minst"]} night{"s" if f["minst"] > 1 else ""}</dd></div>'
            f'<div><dt>Cancellation policy</dt><dd>{f["cancel"]}</dd></div><div><dt>Advance policy</dt><dd>{f["adv"]}</dd></div>'
            '<div><dt>Extra guests</dt><dd>Extra adult ₹1,800 / night · extra child above 11 no charge · children 11 and under free with existing beds (max 2)</dd></div></dl>'
        )
    return h + "</div>"


PANEL = panel()
out = []
pos = 0
cnt = 0
for m in re.finditer(r'<div class="rb">', s):
    if m.start() < pos:
        continue
    end = close_of(s, m.start())
    blk = s[m.start():end]
    if 'data-flow="rs05-rbi"' not in blk:
        # new rate rows sit after the last PRMS row
        k = blk.rfind('data-k="PRMS-ADV15"')
        if k > 0 and 'data-flow="rb-new"' not in blk:
            e = blk.find("</span></span>", k)
            if e > 0:
                e += len("</span></span>")
                blk = blk[:e] + NEWR + blk[e:]
        blk = blk[: blk.rfind("</div>")] + PANEL + "</div>"
        cnt += 1
    out.append(s[pos:m.start()] + blk)
    pos = end
s = "".join(out) + s[pos:]


# ---- 3 selling rules for the dates of each booking, after "Rate for each night"
def rules_section(dates):
    rows = []
    for d in dates:
        mn, cta, ctd, stop = restrict(d)
        sp = special(d)[0]
        rows.append(f'<tr><td class="dt__td" data-label="Night" data-w2 data-t>{d.strftime("%a")} {d.day} {d.strftime("%b")}</td><td class="dt__td" data-label="Season" data-w2>{season(d)}</td><td class="dt__td" data-label="Special date" data-w2>{sp or "–"}</td><td class="dt__td" data-label="Min stay" data-w2>{mn or "–"}</td><td class="dt__td" data-label="Closed to arrival" data-w2>{cta or "–"}</td><td class="dt__td" data-label="Closed to departure" data-w2>{ctd or "–"}</td><td class="dt__td" data-label="Stop-sell" data-w2>{stop or "–"}</td></tr>')
    wk = any(d.weekday() in (4, 5) for d in dates)
    return (
        '<section class="rs05-nights" data-code="RS-05-C-rules" data-flow="rs05-rules"><div class="rs05-nights__h"><h3 class="rs05-sec__t">Selling rules for these dates</h3>'
        '<a class="btn btn--xs" href="/setup/rss-10-restrictions/" data-leads-to="RSS-10">Restrictions</a></div>'
        '<p class="field__hint">Read from Seasons &amp; Special Dates (RSS-09), Restrictions (RSS-10) and Reservation Parameters (RSS-14). A rule that stops the sale shows here before the booking can be saved.</p>'
        '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Selling rules for these dates</caption><thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col">Special date</th><th scope="col">Min stay</th><th scope="col">Closed to arrival</th><th scope="col">Closed to departure</th><th scope="col">Stop-sell</th></tr></thead><tbody>'
        + "".join(rows)
        + '</tbody></table></div><p class="field__hint">Booking horizon 365 days · longest stay 30 nights · up to 5 rooms per booking · '
        + ("weekend uplift 10% on Fri and Sat nights is in the rates above" if wk else "weekend uplift 10% on Fri and Sat nights (none in this stay)")
        + "</p></section>"
    )


def dates_in(section):
    out = []
    for w, d, mo in re.findall(r'data-label="Night"[^>]*>(\w{3}) (\d{1,2}) (\w{3})<', section):
        y = 2026 if MON[mo] >= 6 else 2027
        out.append(dt.date(y, MON[mo], int(d)))
    return out


out, pos, c2 = [], 0, 0
for m in re.finditer(r'<section class="rs05-nights" data-code="RS-05-C-nights">', s):
    end = close_of(s, m.start(), "section")
    sec = s[m.start():end]
    if s[end:end + 120].find('data-flow="rs05-rules"') >= 0:
        continue
    ds = dates_in(sec)
    if ds:
        out.append(s[pos:end] + rules_section(ds))
        pos = end
        c2 += 1
s = "".join(out) + s[pos:]

# ---- 4 promo code, package, kind of stay (once per variant, beside External reservation ID)
EXTRA = (
    '<div class="field" data-flow="rs05-extra"><label class="field__label">Promo code</label><input class="field__input" name="promoCode" placeholder="If the rate plan has one"><span class="field__hint">Set on the rate plan (RSS-07)</span></div>'
    '<div class="field" data-flow="rs05-extra"><label class="field__label">Package</label><div class="field__wrap"><select class="field__input field__input--select" name="package">'
    "<option selected>No package</option><option>AYUR · Ayurveda retreat (min 3 nights)</option><option>ROMANCE · Romantic escape (DLXS, PRMS, min 2 nights)</option><option>GALA · New Year's gala stay (30–31 Dec, min 2 nights)</option>"
    '</select></div><span class="field__hint">Packages come from Add-ons &amp; Packages (RSS-17)</span></div>'
    '<div class="field" data-flow="rs05-extra"><label class="field__label">Kind of stay</label><div class="field__wrap"><select class="field__input field__input--select" name="stayKind">'
    "<option selected>Overnight</option><option>Day use (same day, 09:00–18:00)</option></select></div><span class=\"field__hint\">Day use is allowed by RSS-14; the times come from FDS-04</span></div>"
)
s, n4 = re.subn(r'(<div class="field">\s*<label class="field__label" for="[^"]*">External reservation ID</label>)', lambda m: (EXTRA + m.group(1)), s) if 'data-flow="rs05-extra"' not in s else (s, 0)

# ---- 5 lists that must match their master
STATE_OPTS = "".join(f'<option value="{re.search(r"[(](..)[)]", x).group(1)}"{" selected" if x.startswith("Kerala") else ""}>{x}{" – CGST + SGST" if x.startswith("Kerala") else " – IGST"}</option>' for x in STATES) + '<option value="96">Outside India – export of service</option>'
s, n5 = re.subn(r'(name="placeOfSupply">\s*)<option value="32" selected>Kerala \(32\) – CGST \+ SGST</option>\s*<option value="other">Other state – IGST</option>', lambda m: m.group(1) + STATE_OPTS, s)
s, n6 = re.subn(r"<option>Payment link</option>(\s*)<option>Bank transfer</option>(\s*</select>)", r"<option>Payment link</option>\1<option>Bank transfer</option><option>Cheque</option><option>Company credit (bill to company)</option><option>OTA prepaid / virtual card</option><option>Corporate prepaid</option><option>Gift voucher</option>\2", s)
PREF = "".join(f'<label class="check"><input class="check__input" type="checkbox"><span class="check__box"></span>{x}</label>' for x in ("Jain meals", "Nut allergy", "Early check-in", "Late check-out", "Accessible room"))
s, n7 = re.subn(r'(<span class="check__box"></span>Vegetarian meals</label>)(?!<label class="check"><input class="check__input" type="checkbox"><span class="check__box"></span>Jain)', lambda m: m.group(1) + PREF, s)
s, n8 = s.replace("<option>Likely cancellations / no-shows on these dates</option>", "<option>Re-accommodate guest (WALKGUEST)</option><option>Likely cancellations / no-shows on these dates</option>"), 1

# ---- 6 add-on notes: charged basis, GST, department, booking notice, daily limit (RSS-17)
n9 = 0
for code, a in ADDONS.items():
    note = f'{a["basis"]} · GST {a["gst"]}% · {a["dept"]}' + (f' · {a["outlet"]}' if a["outlet"] != "–" else "") + f' · posts {a["post"].lower()}'
    if a["notice"]:
        note += f' · book {a["notice"]} hours ahead'
    if a["maxd"] != "–":
        note += f' · maximum per day {a["maxd"]}'
    s, n = re.subn(rf'(name="ex_{code}" aria-label="Add [^"]*"></td>\s*<td class="dt__td"[^>]*>[^<]*<br><span class="field__hint">)[^<]*(</span>)', lambda m: m.group(1) + note + m.group(2), s)
    n9 += n
wr(F, s)

css = rd(C)
if ".rbi__g" not in css:
    css += """
/* Facts of the chosen room type and rate plan (RSS-03, RSS-07) */
.rbi { margin-top: 12px; }
.rbi__g { display: none; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 8px 16px; margin: 0 0 8px; padding: 12px; border: 1px solid var(--line, #e7e3da); border-radius: 10px; }
.rbi__g dt { font-size: 12px; color: var(--ink-3); }
.rbi__g dd { margin: 0; font-size: 13px; }
"""
    for t in TYPES:
        css += f'.rb:has(.rb__rt option[value="{t}"]:checked) .rbi__t--{t} {{ display: grid; }}\n'
    for p in PLANS:
        css += f'.rb:has(.rb__rp option[value="{p}"]:checked) .rbi__p--{p} {{ display: grid; }}\n'
    for t in TYPES:
        for p in ("GROUP", "PKG-AYUR", "COMP"):
            css += f'.rb:has(.rb__rt option[value="{t}"]:checked):has(.rb__rp option[value="{p}"]:checked) .rb__r[data-k="{t}-{p}"] {{ display: inline-flex; align-items: baseline; gap: 6px; }}\n'
    wr(C, css)
print("plans", n1, "panels", cnt, "rules", c2, "extra", n4, "gst", n5, "modes", n6, "prefs", n7, "addons", n9)
