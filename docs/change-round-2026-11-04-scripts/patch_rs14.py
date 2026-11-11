import re, sys, html
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

PAGE = ROOT / "reservation/rs-14-group-reservation/index.html"
t = PAGE.read_text(encoding="utf-8")
if "RS-14-rates" in t:
    print("already patched"); sys.exit(0)

BAR_CP_SGL = {"GDLX": 7999, "PDLX": 8499, "DLXS": 15999, "PRMS": 24000}
MEAL_PP = {"EP": 0, "CP": 799, "MAP": 1899, "AP": 2849}
TYPES = [("GDLX", "Garden Deluxe Room"), ("PDLX", "Pool Deluxe Room"), ("DLXS", "Deluxe Suite"), ("PRMS", "Premium Suite")]
def rack(ty, plan, occ):
    return BAR_CP_SGL[ty] - 799 + 1500 * (occ - 1) + MEAL_PP[plan] * occ
def r5(x): return int(round(x / 5.0) * 5)
def inp(v, label):
    return f'<input class="field__input num rg-in" type="text" inputmode="numeric" value="{rupees(v)[1:]}" aria-label="{esc(label)}">'
def sel(opts, label, cur=0):
    o = "".join(f"<option{' selected' if i == cur else ''}>{x}</option>" for i, x in enumerate(opts))
    return f'<div class="field__wrap"><select class="field__input field__input--select" aria-label="{esc(label)}">{o}</select></div>'

FACTORS = {"GRP-0001": 0.88, "GRP-0002": 0.85, "GRP-0003": 0.82}
DAYPLANS = {"GRP-0001": ["CP", "MAP", "CP"], "GRP-0002": ["CP", "AP", "MAP"], "GRP-0003": ["EP", "CP", "CP"]}
INCL = {"EP": "", "CP": "Breakfast", "MAP": "Breakfast · Dinner", "AP": "Breakfast · Lunch · Dinner"}

def matrix(f, gid):
    rows = ""
    for ty, nm in TYPES:
        for plan in ("EP", "CP", "MAP", "AP"):
            vals = [r5(rack(ty, plan, o) * f) for o in (1, 2, 3)]
            rows += (f'<tr><td class="dt__td nw" data-label="Room category" data-w2 data-t><span class="code-chip">{ty}</span> {nm}</td><td class="dt__td nw" data-label="Meal plan" data-w2>{plan}</td>'
                     + "".join(f'<td class="dt__td" data-label="{lab}" data-w2>{inp(v, f"{ty} {plan} {lab}")}</td>' for v, lab in zip(vals, ("Single (SGL)", "Double (DBL)", "Triple (TPL)")))
                     + f'<td class="dt__td dt__td--right num nw" data-label="Extra adult" data-w2 data-m>{rupees(r5((1500 + MEAL_PP[plan]) * f))}</td></tr>')
    return ('<div class="s-scroll rs14-gridscroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Group rates by room category, meal plan and occupancy</caption><thead><tr>'
            '<th scope="col">Room category</th><th scope="col">Meal plan</th><th scope="col">Single (SGL)</th><th scope="col">Double (DBL)</th><th scope="col">Triple (TPL)</th><th scope="col" class="dt__th--right">Extra adult</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def day_table(days, f, gid):
    rows = ""
    tot = 0
    for d, plan in zip(days, DAYPLANS[gid]):
        dbl = r5(rack("PDLX", plan, 2) * f)
        tot += dbl
        rows += (f'<tr><td class="dt__td" data-label="Night" data-w2 data-t><b>{d}</b></td><td class="dt__td" data-label="Meal plan that day" data-w2>{sel(["EP", "CP", "MAP", "AP"], "Meal plan on " + d, ["EP", "CP", "MAP", "AP"].index(plan))}</td>'
                 f'<td class="dt__td nw" data-label="Includes" data-w2>{INCL[plan] or "Room only"}</td>'
                 f'<td class="dt__td" data-label="Applies to" data-w2>{sel(["All rooms", "Chosen room categories", "Chosen rooms"], "Applies to on " + d)}</td>'
                 f'<td class="dt__td dt__td--right num nw" data-label="Pool Deluxe · double" data-w2>{rupees(dbl)}</td></tr>')
    rows += (f'<tr class="rs14-tot"><td class="dt__td" data-label="Night" data-t><b>{len(days)} nights</b></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
             f'<td class="dt__td dt__td--right num" data-label="Pool Deluxe · double"><b>{rupees(tot)}</b></td></tr>')
    return ('<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Meal plan for each day of the stay</caption><thead><tr>'
            '<th scope="col">Night</th><th scope="col">Meal plan that day</th><th scope="col">Includes</th><th scope="col">Applies to</th><th scope="col" class="dt__th--right">Pool Deluxe · double</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def per_room(f):
    data = [("Room 1", "PDLX", "DBL", "CP"), ("Room 2", "PDLX", "DBL", "CP"), ("Room 3", "PDLX", "SGL", "CP"), ("Room 4", "GDLX", "DBL", "MAP"), ("Room 5", "GDLX", "TPL", "CP"), ("Room 6", "DLXS", "DBL", "MAP")]
    rows = ""
    for rm, ty, oc, plan in data:
        o = {"SGL": 1, "DBL": 2, "TPL": 3}[oc]
        rate = r5(rack(ty, plan, o) * f)
        rows += (f'<tr><td class="dt__td nw" data-label="Room" data-w2 data-t><b>{rm}</b></td><td class="dt__td nw" data-label="Category" data-w2>{ty}</td><td class="dt__td nw" data-label="Occupancy" data-w2>{oc}</td>'
                 f'<td class="dt__td nw" data-label="Meal plan" data-w2>{plan}</td><td class="dt__td dt__td--right num nw" data-label="Group rate" data-w2>{rupees(rate)}</td>'
                 f'<td class="dt__td" data-label="Own price (₹)" data-w2>{inp(rate, f"{rm} own price")}</td><td class="dt__td" data-label="Reason" data-w2 data-m><input class="field__input" type="text" placeholder="Why a different price?" aria-label="{rm} reason"></td></tr>')
    return ('<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Price for each room</caption><thead><tr>'
            '<th scope="col">Room</th><th scope="col">Category</th><th scope="col">Occupancy</th><th scope="col">Meal plan</th><th scope="col" class="dt__th--right">Group rate</th><th scope="col">Own price (₹)</th><th scope="col">Reason</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def rates_panel(gid, name, days, f):
    return (
        f'<section class="stabs__panel" data-code="RS-14-rates" aria-label="Rates &amp; meals">'
        f'<section class="card" data-code="RS-14-7-matrix"><header class="rs14-h"><div><h3 class="s-card-title">Group rates · {esc(name)}</h3>'
        f'<p class="field__hint">Every room category of the hotel can be in the group. Price each one for single, double and triple occupancy and for every meal plan – by hand, or fill from BAR or the company\'s grid and then adjust. Rates are per room per night before GST.</p></div>'
        f'<div class="rs14-acts"><label class="rs14-src"><span>Fill from</span><select class="field__input field__input--select"><option>Group discount on BAR ({round((1 - f) * 100)} %)</option><option>Company rate grid</option><option>Another group</option><option>Nothing – I type every rate</option></select></label>'
        f'<a class="btn" href="#">{ic("upload", 15)}Upload rates</a></div></header>'
        + matrix(f, gid) + '</section>'
        f'<section class="card" data-code="RS-14-7-days"><h3 class="s-card-title">Meal plan for each day</h3>'
        f'<p class="field__hint">Each night of the stay can have its own meal plan – for example breakfast only on arrival, half board on the conference day. The plan chosen here picks the rate from the grid above for that night.</p>'
        + day_table(days, f, gid) +
        f'<div class="s-note">{ic("info", 18)}<span><b>Billing follows the confirmation.</b> The meal plan and rate of each night, as sent in the group confirmation, are the only ones posted to the guest folios. A change after confirmation needs a new confirmation (RS-11).</span></div></section>'
        f'<section class="card" data-code="RS-14-7-rooms"><h3 class="s-card-title">Price for each room</h3>'
        f'<p class="field__hint">Type an own price for a single room when it differs from the group rate (a VIP, a complimentary room). A different price needs a reason and may go for approval (RS-20).</p>'
        + per_room(f) +
        f'<div class="row"><a class="btn" href="#">Cancel</a><button class="btn btn--primary" type="button">Save rates</button></div></section></section>')

# ---- patch variants
starts = [m.start() for m in re.finditer(r'<div class="variant v-GRP-', t)]
end = t.index('<div class="modal" id="RS-14-new"')
bounds = list(zip(starts, starts[1:] + [end]))
out = [t[:starts[0]]]
for (s, e) in bounds:
    seg = t[s:e]
    gid = re.match(r'<div class="variant v-(GRP-\d+)">', seg).group(1)
    g = gid.replace("-", "")
    name = html.unescape(re.search(r'<h2 class="bk-hero__t">(.*?)</h2>', seg).group(1))
    # dates from the room block grid
    gs = seg.index('data-code="RS-14-2-grid"')
    th = re.findall(r'<th scope="col" class="dt__th--right">([A-Z][a-z]{2} \d+ [A-Z][a-z]{2})</th>', seg[gs:gs + 1500])
    days = th[:]
    assert days, gid
    f = FACTORS[gid]
    # radios, labels, panel (third position)
    seg = seg.replace(f'<input type="radio" name="t{g}" id="t{g}-3" aria-label="Members">', f'<input type="radio" name="t{g}" id="t{g}-r" aria-label="Rates &amp; meals"><input type="radio" name="t{g}" id="t{g}-3" aria-label="Members">', 1)
    seg = seg.replace(f'<label for="t{g}-3">Members</label>', f'<label for="t{g}-r">Rates &amp; meals</label>\n                    <label for="t{g}-3">Members</label>', 1)
    pm = seg.index('<section class="stabs__panel" data-code="RS-14-3"')
    seg = seg[:pm] + rates_panel(gid, name, days, f) + "\n                    " + seg[pm:]
    # add the missing room categories to the block grid
    tb_s = seg.index("<tbody>", gs)
    tb_e = seg.index("</tbody>", tb_s)
    present = set(re.findall(r"<strong>([A-Za-z ]+Room|Deluxe Suite|Premium Suite)</strong>", seg[tb_s:tb_e]))
    add = ""
    for ty, nm in TYPES:
        if nm in present:
            continue
        cells = "".join(f'<td class="dt__td dt__td--right num" data-label="{d}" data-w2><input class="field__input num" style="width:64px" type="number" min="0" value="0" aria-label="{ty} blocked, {d}"> <span class="field__hint">picked 0</span></td>' for d in days)
        add += f'<tr><td class="dt__td" data-label="Room type" data-w2 data-t><strong>{nm}</strong></td>{cells}<td class="dt__td dt__td--right num" data-label="Picked up" data-w2>0 / 0</td></tr>'
    seg = seg[:tb_e] + add + seg[tb_e:]
    out.append(seg)
out.append(t[end:])
t = "".join(out)

# ---- new group sheet
ns = t.index('<div class="modal" id="RS-14-new"')
fs = t.index('<div class="modal__foot">', ns)
newblock = ('<section class="rs14-newrates"><h3 class="s-card-title">Rooms and rates</h3>'
            '<p class="field__hint">Add every room category the group needs and price it for single, double and triple occupancy. Meal plans and the meal plan of each day are set on the group\'s <b>Rates &amp; meals</b> tab after saving.</p>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Room categories and starting rates</caption><thead><tr><th scope="col">Room category</th><th scope="col">Rooms a night</th><th scope="col">Single (CP)</th><th scope="col">Double (CP)</th><th scope="col">Triple (CP)</th></tr></thead><tbody>'
            + "".join(f'<tr><td class="dt__td nw" data-label="Room category" data-w2 data-t><span class="code-chip">{ty}</span> {nm}</td><td class="dt__td" data-label="Rooms a night" data-w2><input class="field__input num rg-in" type="number" min="0" value="0" aria-label="{ty} rooms a night"></td>'
                      + "".join(f'<td class="dt__td" data-label="{lab}" data-w2>{inp(r5(rack(ty, "CP", o) * 0.85), f"{ty} {lab}")}</td>' for o, lab in ((1, "Single (CP)"), (2, "Double (CP)"), (3, "Triple (CP)"))) + '</tr>' for ty, nm in TYPES)
            + '</tbody></table></div><p class="field__hint">Starting rates are BAR less a 15 % group discount; change any of them. All meal plans can be priced on the Rates &amp; meals tab.</p></section>')
t = t[:fs] + newblock + t[fs:]
PAGE.write_text(t, encoding="utf-8", newline="")

css = ROOT / "reservation/rs-14-group-reservation/rs-14-group-reservation.css"
c = css.read_text(encoding="utf-8")
css.write_text(c + """

/* ── 2026-11-04: group rates for every room category, occupancy and meal plan; meal plan per day ── */
.rs14-h { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 10px 16px; margin-bottom: 10px; }
.rs14-acts { display: flex; flex-wrap: wrap; align-items: flex-end; gap: 8px; }
.rs14-src { display: grid; gap: 2px; font-size: 12px; color: var(--ink-3); }
.rs14-gridscroll { max-height: 460px; }
.rg-in { width: 104px; text-align: right; }
.rs14-tot > td { background: var(--surface-2); }
[data-code="RS-14-rates"] .card { margin-bottom: 14px; }
.rs14-newrates { margin-top: 16px; }
@media (max-width: 760px) { .rg-in { width: 100%; } }
""", encoding="utf-8", newline="")
print("RS-14 patched", len(bounds))
