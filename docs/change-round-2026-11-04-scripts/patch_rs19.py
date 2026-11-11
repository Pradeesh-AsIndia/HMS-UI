import re, sys, html
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

PAGE = ROOT / "reservation/rs-19-company-travel-agent-account/index.html"
t = PAGE.read_text(encoding="utf-8")
if "RS-19-3-grid" in t:
    print("already patched"); sys.exit(0)

STOP = {"pvt", "ltd", "limited", "llp", "private", "the", "of", "and", "co", "company", "inc", "corp", "a", "an", "p"}
def code_from(name, used):
    words = [w for w in re.split(r"[^A-Za-z0-9]+", name) if w and w.lower() not in STOP]
    if not words:
        words = re.split(r"[^A-Za-z0-9]+", name)
    c = "".join(w[0].upper() for w in words)[:6]
    if len(c) < 3:
        c = (c + words[0][1:4].upper())[:4]
    base, n = c, 1
    while c in used:
        n += 1
        c = f"{base}{n}"
    used.add(c)
    return c

# ---- list: account id -> name, type
rows_list = re.findall(r'<tr class="ty-[a-z-]+"[^>]*>\s*<td class="dt__td"[^>]*><a href="#(AC-\d+)"><strong>(.*?)</strong></a></td>\s*<td class="dt__td nw" data-label="Type" data-w2>(.*?)</td>', t, re.S)
used = set()
CODE = {}
for m in re.finditer(r'<div class="variant v-(AC-\d+)">.*?<h2 class="hero2__t">(.*?)</h2>', t, re.S):
    CODE[m.group(1)] = code_from(html.unescape(m.group(2)), used)
assert len(CODE) == 30, len(CODE)
print(sorted(CODE.items())[:6])

TYPE_INFO = {  # business source, segment, rate group
    "Company": ("Corporate", "Corporate", "Corporate rate – Kochi"),
    "Company / corporate": ("Corporate", "Corporate", "Corporate rate – Kochi"),
    "Travel agent": ("Travel agent", "Leisure (FIT)", "Travel agent – contracted"),
    "Government agency": ("Government", "Government", "Government rate"),
    "Airline (crew)": ("Airline crew", "Crew", "Airline crew rate"),
}

# ---- rate model
BAR_CP_SGL = {"GDLX": 7999, "PDLX": 8499, "DLXS": 15999, "PRMS": 24000}
TYPES = [("GDLX", "Garden Deluxe Room"), ("PDLX", "Pool Deluxe Room"), ("DLXS", "Deluxe Suite"), ("PRMS", "Premium Suite")]
MEAL_PP = {"EP": 0, "CP": 799, "MAP": 1899, "AP": 2849}
SEASONS = [
    ("Summer", [("2026-04-01", "2026-06-30")], 0.90, "1 Apr – 30 Jun"),
    ("Monsoon", [("2026-07-01", "2026-09-30")], 0.80, "1 Jul – 30 Sep"),
    ("Winter", [("2026-10-01", "2026-12-20"), ("2027-01-11", "2027-03-31")], 1.00, "1 Oct – 20 Dec · 11 Jan – 31 Mar"),
    ("High peak", [("2026-12-21", "2027-01-10")], 1.35, "21 Dec – 10 Jan"),
]
def rack(ty, plan, occ):
    ep = BAR_CP_SGL[ty] - 799
    return ep + 1500 * (occ - 1) + MEAL_PP[plan] * occ
def r5(x):
    return int(round(x / 5.0) * 5)
def money(n):
    return rupees(n)[1:]
def inp(val, label):
    return f'<input class="field__input num rg-in" type="text" inputmode="numeric" value="{money(val)}" aria-label="{esc(label)}">'

def grid_table(disc, mult, ac):
    rows = ""
    for ty, nm in TYPES:
        for plan in ("EP", "CP", "MAP", "AP"):
            f = mult * (1 - disc / 100.0)
            s, d, tp = (r5(rack(ty, plan, o) * f) for o in (1, 2, 3))
            extra = r5((1500 + MEAL_PP[plan]) * f)
            child = "Free" if plan == "EP" else money(r5(MEAL_PP[plan] / 2.0))
            rows += (f'<tr><td class="dt__td nw" data-label="Room type" data-w2 data-t><span class="code-chip">{ty}</span> {nm}</td>'
                     f'<td class="dt__td nw" data-label="Meal plan" data-w2>{plan}</td>'
                     f'<td class="dt__td dt__td--right num nw" data-label="Rack · double" data-w2 data-m>{rupees(r5(rack(ty, plan, 2) * mult))}</td>'
                     f'<td class="dt__td" data-label="Single (SGL)" data-w2>{inp(s, f"{ty} {plan} single")}</td>'
                     f'<td class="dt__td" data-label="Double (DBL)" data-w2>{inp(d, f"{ty} {plan} double")}</td>'
                     f'<td class="dt__td" data-label="Triple (TPL)" data-w2>{inp(tp, f"{ty} {plan} triple")}</td>'
                     f'<td class="dt__td dt__td--right num nw" data-label="Extra adult (bed + meals)" data-w2 data-m>{rupees(extra)}</td>'
                     f'<td class="dt__td dt__td--right num nw" data-label="Child 6–11 (meals only)" data-w2 data-m>{child if child == "Free" else "₹" + child}</td>'
                     f'<td class="dt__td nw" data-label="Basis" data-w2 data-m>BAR − {disc:g} %</td></tr>')
    return ('<div class="s-scroll rs19-gridscroll"><table class="dt__table dt--hug rs19-gt" data-nosort data-mc>'
            '<caption class="sr-only">Rates per room type, meal plan and occupancy</caption><thead><tr>'
            '<th scope="col">Room type</th><th scope="col">Meal plan</th><th scope="col" class="dt__th--right">Rack · double</th>'
            '<th scope="col">Single (SGL)</th><th scope="col">Double (DBL)</th><th scope="col">Triple (TPL)</th>'
            '<th scope="col" class="dt__th--right">Extra adult (bed + meals)</th><th scope="col" class="dt__th--right">Child 6–11 (meals only)</th><th scope="col">Basis</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def season_panel(ac, i, name, ranges, mult, label, disc):
    rr = "".join(f'<div class="rs19-range"><div class="field" data-fw="s"><label class="field__label" for="rg{ac}{i}f{j}">From</label><input class="field__input num" id="rg{ac}{i}f{j}" type="date" value="{a}"></div>'
                 f'<div class="field" data-fw="s"><label class="field__label" for="rg{ac}{i}t{j}">To</label><input class="field__input num" id="rg{ac}{i}t{j}" type="date" value="{b}"></div></div>'
                 for j, (a, b) in enumerate(ranges))
    return (f'<section class="stabs__panel" data-code="RS-19-3-season-{i + 1}" aria-label="{name}">'
            f'<div class="rs19-sbar"><div class="field"><label class="field__label" for="rg{ac}{i}n">Season name</label><input class="field__input" id="rg{ac}{i}n" type="text" value="{name}"></div>'
            f'{rr}<a class="btn btn--xs" href="#RS-19a-{ac}">{ic("plus", 14)}Add date range</a>'
            f'<div class="field" data-fw="s"><label class="field__label" for="rg{ac}{i}m">Season factor</label><div class="field__wrap"><input class="field__input num" id="rg{ac}{i}m" type="number" value="{round(mult * 100)}"><span class="field__suffix">% of Winter</span></div></div>'
            f'<div class="rs19-sbar__acts"><a class="btn btn--xs" href="#">Apply factor</a><a class="btn btn--xs" href="#">Copy from another season</a><a class="btn btn--xs" href="#">Reset to BAR − {disc:g} %</a></div></div>'
            + grid_table(disc, mult, ac) + '</section>')

def rates_panel(ac, name, code, typ, disc, disc_card):
    radios = "".join(f'<input type="radio" name="rg{ac}" id="rg{ac}-{i + 1}"{" checked" if n == "Winter" else ""} aria-label="{n}">' for i, (n, *_r) in enumerate(SEASONS))
    labels = "".join(f'<label for="rg{ac}-{i + 1}">{n}<span class="stabs__n">{lab.split(" · ")[0]}…</span></label>' if False else f'<label for="rg{ac}-{i + 1}">{n}</label>' for i, (n, _r, _m, lab) in enumerate(SEASONS))
    panels = "".join(season_panel(ac, i, n, r, m, lab, disc) for i, (n, r, m, lab) in enumerate(SEASONS))
    season_list = "".join(f'<li><b>{n}</b> {lab}</li>' for n, _r, _m, lab in SEASONS)
    return (
        f'<section class="stabs__panel" data-code="RS-19-3" aria-label="Rates &amp; discounts">'
        f'<section class="card rs19-gridcard" data-code="RS-19-3-grid">'
        f'<header class="rs19-h"><div><h3 class="s-card-title">Rate grid · {esc(name)} <span class="code-chip">{code}</span></h3>'
        f'<p class="field__hint">Per room per night before GST · every room type, meal plan and occupancy · picked automatically when a booking is made in this account\'s name (RS-05) and sent to the channel manager when the account is online.</p></div>'
        f'<div class="rs19-acts"><a class="btn" href="#RS-19-upload">{ic("upload", 15)}Upload rates</a>'
        f'<a class="btn" href="#RS-19a-{ac}">{ic("plus", 15)}Add season</a>'
        f'<a class="btn" href="#">{ic("download", 15)}Download grid</a></div></header>'
        f'<ul class="rs19-seasons-sum" aria-label="Seasons of this contract">{season_list}</ul>'
        f'<div class="stabs rs19-seasons">{radios}<div class="stabs__list" role="tablist">{labels}</div><div class="stabs__panels">{panels}</div></div>'
        f'<p class="field__hint">Rates are before GST (5 % up to ₹7,500 a night, 18 % above). A date that falls in two seasons uses the later season; a date in no season uses BAR. Changes are saved with <b>Save rates</b> and logged in History.</p>'
        f'<div class="rs19-savebar"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">Save rates</a></div></section>'
        f'<div class="rs19-rd">{disc_card}'
        f'<section class="card rs19-more" data-code="RS-19-3-extra"><h3 class="s-card-title">Rate rules for this account</h3>'
        f'<dl class="s-kv rs19-kv"><dt>Rate group</dt><dd>{TYPE_INFO[typ][2]}</dd>'
        f'<dt>Rates picked for</dt><dd>Every booking made in the name of this account · stays by arrival date, each night by its own season</dd>'
        f'<dt>Extra discount at booking</dt><dd>Allowed up to <b>5 %</b> by a Reservation Agent · above that goes to Approvals (RS-20)</dd>'
        f'<dt>Online</dt><dd>Corporate booking page and channel manager (when ticked in Integrations)</dd>'
        f'<dt>Min stay / stop-sell</dt><dd>No minimum · stop-sell follows the hotel</dd></dl></section></div>'
        f'</section>')

DISC_RE = re.compile(r'<section class="card rs19-disc">.*?</section>', re.S)
VARIANT_RE = re.compile(r'(<div class="variant v-(AC-\d+)">)(.*?)(?=<div class="variant v-AC-\d+">|<div class="modal rs19-new"|<div class="modal[^"]*" id="RS-19-new")', re.S)

def patch_variant(m):
    head, ac, body = m.group(1), m.group(2), m.group(3)
    code = CODE[ac]
    name = html.unescape(re.search(r'<h2 class="hero2__t">(.*?)</h2>', body).group(1))
    hero = re.search(r'<p class="hero2__s">(.*?) · (AC\d+) · (GST [^<]*)</p>', body)
    typ = hero.group(1)
    info = TYPE_INFO.get(typ, TYPE_INFO["Company / corporate"])
    body = body.replace(hero.group(0), f'<p class="hero2__s">{hero.group(1)} · Code <b>{code}</b> · {hero.group(2)} · {hero.group(3)}</p>', 1)
    # details
    km = re.search(r'<dt>Key account manager</dt>\s*<dd>(.*?)</dd>', body, re.S)
    sales = km.group(1) if km else "Farah Khan"
    first_kv = body.index('<dl class="s-kv">')
    close = body.index("</dl>", first_kv)
    add1 = (f'<dt>Company code</dt><dd><b class="rs19-code">{code}</b> <small>made from the name</small></dd>'
            f'<dt>Business source</dt><dd>{info[0]}</dd><dt>Market segment</dt><dd>{info[1]}</dd><dt>Rate group</dt><dd>{info[2]}</dd><dt>Sales person</dt><dd>{sales}</dd>')
    body = body[:close] + add1 + body[close:]
    # discount percent
    dm = re.search(r"<dt>Room \(when no fixed rate\)</dt><dd>(\d+(?:\.\d+)?) ?%</dd>", body)
    disc = float(dm.group(1)) if dm else 10.0
    disc_card = DISC_RE.search(body)
    disc_html = disc_card.group(0) if disc_card else ""
    # rates panel
    s = body.index('<section class="stabs__panel" data-code="RS-19-3"')
    e = body.index('<section class="stabs__panel" data-code="RS-19-4"')
    # the closing tag of the rates panel sits just before panel 4
    body = body[:s] + rates_panel(ac, name, code, typ, disc, disc_html) + "\n" + body[e:]
    return head + body

t2, n = VARIANT_RE.subn(patch_variant, t)
print("variants patched:", n)
assert n == 30
t = t2

# ---- list: add Code, Rate group, Sales person
def add_cols(match):
    row = match.group(0)
    ac = re.search(r'href="#(AC-\d+)"', row).group(1)
    typ = re.search(r'data-label="Type" data-w2>(.*?)</td>', row).group(1)
    info = TYPE_INFO.get(typ, TYPE_INFO["Company / corporate"])
    sales = {"Company / corporate": "Farah Khan", "Travel agent": "Farah Khan"}.get(typ, "Meera Pillai")
    # after first td (Account)
    first_end = row.index("</td>") + 5
    ins = f'\n<td class="dt__td nw" data-label="Code" data-w2><b>{CODE[ac]}</b></td>'
    row = row[:first_end] + ins + row[first_end:]
    # before the status cell add rate group and sales person
    st = row.index('<td class="dt__td" data-label="Status"')
    ins2 = f'<td class="dt__td nw" data-label="Rate group" data-w2>{info[2]}</td>\n<td class="dt__td nw" data-label="Sales person" data-w2>{sales}</td>\n'
    return row[:st] + ins2 + row[st:]
ls = t.index('<table class="srt dt__table dt--hug" data-code="RS-19-L-list"')
le = t.index("</table>", ls)
seg = t[ls:le]
seg = re.sub(r'<tr class="ty-[a-z-]+"[^>]*>.*?</tr>', add_cols, seg, flags=re.S)
# header: after the first th add Code, before the Status th add two
first_th_end = seg.index("</th>") + 5
seg = seg[:first_th_end] + '<th scope="col">Code</th>' + seg[first_th_end:]
sp = seg.index('<th scope="col"><input class="srt-i srt-a6"')
seg = seg[:sp] + '<th scope="col">Rate group</th><th scope="col">Sales person</th>' + seg[sp:]
t = t[:ls] + seg + t[le:]

# ---- New account modal: company code + seasons + upload + further discount
t = t.replace(
    '<label class="field__label">Account code</label><input class="field__input" type="text" value="AC031" placeholder=""><span class="field__hint">Next free code – you may change it</span></div>',
    '<label class="field__label">Account no.</label><input class="field__input" type="text" value="AC031" placeholder=""><span class="field__hint">Next free number – you may change it</span></div>'
    '\n                  <div class="field"><label class="field__label">Company code <span class="field__req">*</span></label><input class="field__input rs19-code-in" type="text" value="" placeholder="Made from the name, e.g. MSEP" maxlength="6" pattern="[A-Z0-9]{3,6}"><span class="field__hint">Filled in from the account name when you save: first letters of the words, “Pvt”, “Ltd”, “LLP” left out (Malabar Spice Exports Pvt Ltd → MSE). Unique; you can change it until the first booking. Used on bookings, invoices and channel rate files.</span></div>', 1)
assert "Company code <span" in t
extra_fields = ('<div class="field"><label class="field__label">Business source</label><div class="field__wrap"><select class="field__input field__input--select"><option>Corporate</option><option>Travel agent</option><option>OTA</option><option>Government</option><option>Airline crew</option></select></div></div>'
                '<div class="field"><label class="field__label">Market segment</label><div class="field__wrap"><select class="field__input field__input--select"><option>Corporate</option><option>Leisure (FIT)</option><option>Group / conference</option><option>Government</option><option>Crew</option></select></div></div>'
                '<div class="field"><label class="field__label">Rate group</label><div class="field__wrap"><select class="field__input field__input--select"><option>Corporate rate – Kochi</option><option>Travel agent – contracted</option><option>Government rate</option><option>Airline crew rate</option><option>ONLINE PORTALS – OTA</option></select></div></div>')
t = t.replace('<section class="rs19-sec"><h3 class="rs19-sec__t">Tax and address</h3><div class="s-grid2">',
              '<section class="rs19-sec"><h3 class="rs19-sec__t">Classification</h3><div class="s-grid2">' + extra_fields + '</div></section>\n                <section class="rs19-sec"><h3 class="rs19-sec__t">Tax and address</h3><div class="s-grid2">', 1)
t = t.replace('<label class="field__label">Booking contact</label><input class="field__input" type="text" value="" placeholder="Name and designation"></div>',
              '<label class="field__label">Booking contact</label><input class="field__input" type="text" value="" placeholder="Name and designation"></div>'
              '\n                  <div class="field"><label class="field__label">Designation</label><input class="field__input" type="text" value="" placeholder="e.g. Travel desk manager"></div>', 1)

# replace the small BAR table of the modal by the seasonal block
rs = t.index('<div class="s-scroll rs19-rgrid">')
re_ = t.index("</div>", t.index("</table>", rs)) + len("</div>")
season_rows = "".join(f'<tr><td class="dt__td" data-label="Use" data-sel><input type="checkbox" checked aria-label="Use {n}"></td><td class="dt__td nw" data-label="Season" data-w2 data-t><b>{n}</b></td>'
                      f'<td class="dt__td" data-label="From" data-w2><input class="field__input num" type="date" value="{r[0][0]}" aria-label="{n} from"></td>'
                      f'<td class="dt__td" data-label="To" data-w2><input class="field__input num" type="date" value="{r[0][1]}" aria-label="{n} to"></td>'
                      f'<td class="dt__td" data-label="Factor" data-w2><div class="field__wrap"><input class="field__input num" type="number" value="{round(m * 100)}" aria-label="{n} factor"><span class="field__suffix">%</span></div></td></tr>'
                      for n, r, m, _l in SEASONS)
seasonal = (
    '<div class="rs19-newgrid"><h4 class="rs19-sub">Seasons and date ranges</h4>'
    '<p class="field__hint">Make a rate grid for each season. Winter has two date ranges; you can add more ranges for festivals or events after saving.</p>'
    '<div class="s-scroll rs19-rgrid"><table class="dt__table dt--hug" data-nosort data-mc><thead><tr><th scope="col"></th><th scope="col">Season</th><th scope="col">From</th><th scope="col">To</th><th scope="col">Factor</th></tr></thead>'
    f'<tbody>{season_rows}</tbody></table></div>'
    '<h4 class="rs19-sub">Rates for every room, meal plan and occupancy</h4>'
    '<div class="rs19-chips"><label class="arl-col"><input type="checkbox" checked>All room types (GDLX, PDLX, DLXS, PRMS)</label>'
    '<label class="arl-col"><input type="checkbox" checked>EP</label><label class="arl-col"><input type="checkbox" checked>CP</label><label class="arl-col"><input type="checkbox" checked>MAP</label><label class="arl-col"><input type="checkbox" checked>AP</label>'
    '<label class="arl-col"><input type="checkbox" checked>Single</label><label class="arl-col"><input type="checkbox" checked>Double</label><label class="arl-col"><input type="checkbox" checked>Triple</label></div>'
    '<div class="rs19-upl"><a class="btn" href="#RS-19-upload">' + ic("upload", 15) + 'Upload the rate sheet</a><a class="btn" href="#">' + ic("download", 15) + 'Download the template</a>'
    '<span class="field__hint">The template has one sheet per season: room type × meal plan × single / double / triple. Or leave the grid on “BAR minus the discount” and edit single rates after saving.</span></div></div>')
t = t[:rs] + seasonal + t[re_:]
t = t.replace('<p class="field__hint">A discount above the desk limit goes to Approvals (RS-20). Rates and discounts can be set separately for every account.</p>',
              '<div class="s-grid2"><div class="field" data-fw="s"><label class="field__label">Extra discount allowed at booking</label><div class="field__wrap"><input class="field__input num" type="number" value="5"><span class="field__suffix">%</span></div><span class="field__hint">The reservation agent may take this much off the account rate for a special case</span></div>'
              '<div class="field" data-fw="s"><label class="field__label">Above that goes to</label><div class="field__wrap"><select class="field__input field__input--select"><option>Sales Manager</option><option>Front Office Manager</option><option>General Manager</option></select></div></div>'
              '<div class="field"><label class="field__label">Show these rates on</label><div class="field__wrap"><select class="field__input field__input--select"><option>Reservations only</option><option>Reservations and corporate booking page</option><option>Reservations, booking page and channel manager</option></select></div></div></div>'
              '<p class="field__hint">A discount above the desk limit goes to Approvals (RS-20). Rates and discounts can be set separately for every account.</p>', 1)

# ---- upload modal (shared)
upload = modal("RS-19-upload", "Upload account rates", "One Excel or CSV file for every room type, meal plan, occupancy and season.",
    '<div class="s-grid2"><label class="field"><span class="field__label">Account</span><select class="field__input field__input--select"><option>This account</option>'
    + "".join(f"<option>{CODE[a]} · {esc(html.unescape(n))}</option>" for a, n, _t in rows_list[:10]) + '</select></label>'
    '<label class="field"><span class="field__label">File</span><input class="field__input" type="file" accept=".xlsx,.csv"></label>'
    '<label class="field"><span class="field__label">Seasons in the file</span><select class="field__input field__input--select"><option>All seasons in the file</option><option>Winter only</option><option>Summer only</option><option>Monsoon only</option><option>High peak only</option></select></label>'
    '<label class="field"><span class="field__label">When a rate already exists</span><select class="field__input field__input--select"><option>Replace it</option><option>Keep the existing rate</option><option>Ask me for each season</option></select></label></div>'
    '<p class="ra-rule">' + ic("info", 14) + 'Columns: Season · From · To · Room type · Meal plan (EP, CP, MAP, AP) · Single · Double · Triple · Extra adult · Child. Rates are before GST. The file is checked before anything is saved: missing occupancies, overlapping dates and a rate below ₹1,500 are listed for you to fix.</p>'
    '<div class="rs19-check"><b>Check before saving</b><ul><li>Room types and meal plans must exist in Setup (RSS-03, RSS-05)</li><li>No two seasons of the same account may overlap</li><li>Double must not be below single, triple not below double</li></ul></div>',
    '<a class="btn" href="#">Cancel</a><a class="btn" href="#">' + ic("download", 15) + 'Download the template</a><a class="btn btn--primary" href="#">' + ic("upload", 15) + 'Check and upload</a>', "md")
hb = t.index("<!-- Help box")
t = t[:hb] + upload + "\n          " + t[hb:]

PAGE.write_text(t, encoding="utf-8", newline="")
print("RS-19 patched")

css = ROOT / "reservation/rs-19-company-travel-agent-account/rs-19-company-travel-agent-account.css"
c = css.read_text(encoding="utf-8")
c += """

/* ── 2026-11-04: company code, seasonal rate grid, upload ── */
.rs19-code { font-family: var(--font-display); font-size: 15px; letter-spacing: 0.06em; color: var(--br-600); }
.rs19-code-in { text-transform: uppercase; letter-spacing: 0.06em; }
.rs19-gridcard { margin-bottom: 14px; }
.rs19-acts { display: flex; flex-wrap: wrap; gap: 8px; }
.rs19-seasons-sum {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 4px 0 12px;
  padding: 0;
  list-style: none;
}
.rs19-seasons-sum li {
  padding: 4px 12px;
  border-radius: 999px;
  background: var(--surface-2);
  box-shadow: inset 0 0 0 1px var(--line);
  color: var(--ink-2);
  font-size: 12px;
}
.rs19-seasons-sum b { margin-right: 6px; color: var(--ink); }
.rs19-sbar {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  gap: 10px 14px;
  margin-bottom: 12px;
  padding: 12px 14px;
  border-radius: var(--r-lg);
  background: var(--surface-2);
  box-shadow: inset 0 0 0 1px var(--line);
}
.rs19-range { display: flex; gap: 10px; }
.rs19-sbar__acts { display: flex; flex-wrap: wrap; gap: 6px; margin-left: auto; }
.rs19-gridscroll { max-height: 520px; }
.rs19-gt .rg-in { width: 104px; text-align: right; }
.rs19-gt td, .rs19-gt th { white-space: nowrap; }
.rs19-savebar { display: flex; justify-content: flex-end; gap: 8px; margin-top: 12px; }
.rs19-more { align-self: start; }
.rs19-sub { margin: 14px 0 6px; font-family: var(--font-display); font-size: 15px; font-weight: 500; }
.rs19-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 6px 0 10px; }
.rs19-upl { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 8px; }
.rs19-upl .field__hint { flex: 1 1 260px; }
.rs19-check { margin-top: 12px; padding: 10px 14px; border-radius: var(--r-lg); background: var(--surface-2); box-shadow: inset 0 0 0 1px var(--line); font-size: 12.5px; }
.rs19-check ul { margin: 6px 0 0; padding-left: 18px; color: var(--ink-3); }
.ra-rule { position: relative; margin-top: 10px; padding-left: 22px; color: var(--ink-3); font-size: 12.5px; line-height: 1.5; }
.ra-rule .icon { position: absolute; left: 0; top: 2px; color: var(--br-600); }
@media (max-width: 760px) {
  .rs19-sbar__acts { margin-left: 0; }
  .rs19-gt .rg-in { width: 100%; }
}
"""
css.write_text(c, encoding="utf-8", newline="")
