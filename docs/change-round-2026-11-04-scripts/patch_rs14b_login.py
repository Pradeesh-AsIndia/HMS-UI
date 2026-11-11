"""RS-14: "Group confirmation" opens a pop-up with the rate of each day's meal plan.
Login: every role lands on the CM-06 welcome page (RSS-02 start-page option, default Welcome)."""
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
PAGE = ROOT / "reservation/rs-14-group-reservation/index.html"


def rupees(v):
    v = Decimal(v).quantize(Decimal("0.01"), ROUND_HALF_UP)
    whole, frac = f"{v:.2f}".split(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts) + "," + tail
    return f"₹{whole}.{frac}"


def modal(grp, name, days):
    rows, rate_sum, gst_sum = [], Decimal(0), Decimal(0)
    for night, meal, inc, rate in days:
        pct = Decimal(5) if rate <= 7500 else Decimal(18)
        gst = (rate * pct / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)
        rate_sum += rate
        gst_sum += gst
        rows.append(f'<tr><td class="dt__td nw" data-label="Night" data-t><b>{night}</b></td>'
                    f'<td class="dt__td" data-label="Meal plan"><b>{meal}</b> · {inc}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Rate">{rupees(rate)}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="GST">{rupees(gst)} ({pct:.0f}%)</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Night total">{rupees(rate + gst)}</td></tr>')
    rows.append(f'<tr class="rs14-ctot"><td class="dt__td" colspan="2" data-label="Total" data-t><strong>Total room rate · {len(days)} night(s)</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Rate"><strong>{rupees(rate_sum)}</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="GST"><strong>{rupees(gst_sum)}</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Night total"><strong>{rupees(rate_sum + gst_sum)}</strong></td></tr>')
    mid = f"RS-14-conf-{grp}"
    return (f'<div class="modal modal--lg" id="{mid}" data-code="RS-14c" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
            f'<a class="modal__backdrop" href="#{grp}" aria-label="Close" tabindex="-1"></a><div class="modal__box">'
            f'<div class="modal__head"><div><h2 class="modal__title" id="{mid}-t">Group confirmation</h2><p class="modal__desc">{grp} · {name}</p></div>'
            f'<a class="modal__close" href="#{grp}" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div>'
            '<div class="modal__body"><h3 class="s-card-title">Rate for each day · Pool Deluxe, double</h3>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort><caption class="sr-only">Rate for each day of the stay</caption>'
            '<thead><tr><th scope="col">Night</th><th scope="col">Meal plan</th><th scope="col" class="dt__th--right">Rate</th><th scope="col" class="dt__th--right">GST</th><th scope="col" class="dt__th--right">Night total</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
            '<p class="field__hint rs14-cnote">The document lists every room category in the same way, at the rate set for its occupancy and each day\'s meal plan. These are the rates billed to the guest folios.</p></div>'
            f'<div class="modal__foot"><a class="btn" href="#{grp}">Close</a><a class="btn btn--primary" href="#{grp}">Send to the organiser</a></div>'
            '</div></div>')


def main():
    src = open(PAGE, encoding="utf-8", newline="").read()
    if 'data-code="RS-14c"' in src:
        raise SystemExit("already patched")
    parts = re.split(r'(?=<div class="variant v-GRP-)', src)
    done = 0
    for i, p in enumerate(parts):
        m = re.match(r'<div class="variant v-(GRP-\d+)"', p)
        if not m:
            continue
        grp = m.group(1)
        name = re.search(r"Group rates · ([^<]+)<", p).group(1)
        table = re.search(r'data-code="RS-14-7-days".*?</table>', p, re.S).group(0)
        days = []
        for tr in re.findall(r"<tr>(.*?)</tr>", table, re.S):
            tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
            if len(tds) == 5 and "select" in tds[1]:
                meal = re.search(r"<option selected>(\w+)", tds[1]).group(1)
                rate = Decimal(re.sub(r"[^\d]", "", re.sub("<[^>]+>", "", tds[4])))
                days.append((re.sub("<[^>]+>", "", tds[0]), meal, re.sub("<[^>]+>", "", tds[2]), rate))
        old = '<a class="btn" href="/reservation/rs-11-confirmation-and-voucher/" data-leads-to="RS-11">Group confirmation</a>'
        if old not in p or not days:
            raise SystemExit(f"{grp}: nothing to patch")
        p = p.replace(old, f'<a class="btn" href="#RS-14-conf-{grp}" data-opens="RS-14c">Group confirmation</a>')
        anchor = f'<div class="modal" id="RS-14a-{grp}"'
        if anchor not in p:
            raise SystemExit(f"{grp}: no pop-up anchor")
        p = p.replace(anchor, modal(grp, name, days) + "\n              " + anchor)
        p = p.replace("Group confirmations are sent from the Confirmation screen.", "Group confirmations are sent from the Group confirmation button at the top of this booking.")
        parts[i] = p
        done += 1
    PAGE.write_text("".join(parts), encoding="utf-8", newline="")
    with open(ROOT / "reservation/rs-14-group-reservation/rs-14-group-reservation.css", "a", encoding="utf-8", newline="") as f:
        f.write(".rs14-ctot > td { background: var(--surface-2); }\n.rs14-cnote { margin: 10px 0 0; }\n")
    print("groups", done)

    for rel, old, new in [
        ("common/cm-01-login/cm-01-login.js",
         'const home = (roleId) => next ?? (roleId === "role-admin" ? screenUrl("RSS-01") : screenUrl("RS-01"));',
         'const home = (_roleId) => next ?? screenUrl("CM-06");'),
        ("js/core/shell.js",
         'export const homeFor = (roleId) => (roleId === "role-admin" ? screenUrl("RSS-01") : screenUrl("RS-01"));',
         'export const homeFor = (_roleId) => screenUrl("CM-06");'),
        ("js/pages/index.js",
         'location.replace(s ? (s.roleId === "role-admin" ? screenUrl("RSS-01") : screenUrl("RS-01")) : "/common/cm-01-login/");',
         'location.replace(s ? screenUrl("CM-06") : "/common/cm-01-login/");'),
    ]:
        f = ROOT / rel
        t = open(f, encoding="utf-8", newline="").read()
        if old not in t:
            raise SystemExit("not found: " + rel)
        f.write_text(t.replace(old, new), encoding="utf-8", newline="")
    print("login updated")


main()
