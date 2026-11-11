"""One season set (RSS-09) and one rate base (RSS-08) on every rate grid.
Season: Regular 100 %, Peak 135 %, Shoulder 95 %, Monsoon 85 %.
Rack: double and single from RSS-08 (weekday), triple = double + extra adult 1,800,
meal plans differ from CP by the meal values of RSS-05 per guest: EP −799, MAP +1,399, AP +1,199 +1,399."""
from kit import *

D2 = dict(GDLX=7999, PDLX=8499, DLXS=14500, PRMS=24000)
D1 = dict(GDLX=7399, PDLX=7799, DLXS=13299, PRMS=22099)
MEAL = dict(EP=-799, CP=0, MAP=1399, AP=2598)
OLD_BAR = dict(GDLX=7999, PDLX=8499, DLXS=15999, PRMS=24000)
OLD_MEAL = dict(EP=0, CP=799, MAP=1899, AP=2849)
NAMES = (("Summer", "Shoulder"), ("High peak", "Peak"), ("Winter", "Regular"))
OLD_S = dict(Summer=0.9, Monsoon=0.8, Winter=1.0, Peak=1.35)
OLD_S["High peak"] = 1.35
NEW_S = dict(Summer=0.95, Monsoon=0.85, Winter=1.0)
NEW_S["High peak"] = 1.35
OCC = dict(single=1, double=2, triple=3)


def num(v):
    return int(v.replace(",", ""))


def fmt(n):
    return f"{n:,}"


def fmt_in(n):
    x = str(int(n))
    if len(x) > 3:
        h, t = x[:-3], x[-3:]
        h = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", h)
        x = h + "," + t
    return x


def rack(t, plan, occ):
    b = {1: D1[t], 2: D2[t], 3: D2[t] + 1800}[occ]
    return b + MEAL[plan] * occ


def old_rack(t, plan, occ):
    return OLD_BAR[t] - 799 + 1500 * (occ - 1) + OLD_MEAL[plan] * occ


def conv(val, t, plan, occ, season):
    """keep the account's discount, move to the new rack and season"""
    ratio = num(val) / (old_rack(t, plan, occ) * OLD_S[season])
    ratio = round(ratio, 2)
    return fmt_in(round(rack(t, plan, occ) * NEW_S[season] * ratio / 5) * 5)


log = {}
# ---- RS-19 grids: one panel per season, in the order Summer, Monsoon, Winter, High peak
F = "reservation/rs-19-company-travel-agent-account/index.html"
s = rd(F)
if "Season factor (% of Regular)" not in s:
    ORDER = {"1": "Summer", "2": "Monsoon", "3": "Winter", "4": "High peak"}
    DATES = {"1": ["2027-04-01", "2027-05-31"], "2": ["2027-06-01", "2027-09-30"], "3": ["2026-10-01", "2026-12-19", "2027-01-06", "2027-03-31"], "4": ["2026-12-20", "2027-01-05"]}
    FACT = {"1": "95", "2": "85", "3": "100", "4": "135"}
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<section class="stabs__panel" data-code="RS-19-3-season-(\d)"', s):
        k = m.group(1)
        end = close_of(s, m.start(), "section")
        b = s[m.start():end]
        season = ORDER[k]

        b = re.sub(r'(value=")([\d,]+)(?=" aria-label="(GDLX|PDLX|DLXS|PRMS) (EP|CP|MAP|AP) (single|double|triple)")', lambda mm: mm.group(1) + conv(mm.group(2), mm.group(3), mm.group(4), OCC[mm.group(5)], season), b)
        n += 1

        def rk(mm):
            return f'{mm.group(1)}₹{fmt_in(round(rack(mm.group(2), mm.group(3), 2) * NEW_S[season]))}'

        b = re.sub(r'(<span class="code-chip">(GDLX|PDLX|DLXS|PRMS)</span>[^<]*</td>\s*<td[^>]*data-label="Meal plan"[^>]*>(EP|CP|MAP|AP)</td>\s*<td[^>]*data-label="Rack · double"[^>]*>)₹[\d,]+', rk, b)
        di = iter(DATES[k])
        b = re.sub(r'(type="date" value=")[^"]*"', lambda mm: mm.group(1) + next(di, "2027-03-31") + '"', b)
        b = re.sub(r'(Season factor \(% of )Winter(\)</label>\s*<div class="field__wrap">\s*<input[^>]*value=")\d+', lambda mm: mm.group(1) + "Regular" + mm.group(2) + FACT[k], b)
        out.append(s[pos:m.start()] + b)
        pos = end
    s = "".join(out) + s[pos:]
    log["rs19 panels"] = n
    wr(F, s)

# ---- RS-05 contract rates
F = "reservation/rs-05-new-reservation/index.html"
s = rd(F)
if 'data-flow="rs05-rates"' not in s:
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<div class="rs05-cr__p"', s):
        i = s.find("<table", m.start())
        e = s.find("</table>", i) + 8
        out.append(s[pos:i] + re.sub(r"<tr\b.*?</tr>", lambda rm: (lambda row, t: row if not t else re.sub(r'(data-label="(Single|Double|Triple)"[^>]*>)₹([\d,]+)', lambda x: f"{x.group(1)}₹{conv(x.group(3), t.group(1), 'CP', OCC[x.group(2).lower()], 'Winter')}", row))(rm.group(0), re.search(r">(GDLX|PDLX|DLXS|PRMS)</td>", rm.group(0))), s[i:e], flags=re.S))
        pos = e
        n += 1
    s = "".join(out) + s[pos:]
    s = s.replace('class="rs05-cr__h"', 'class="rs05-cr__h" data-flow="rs05-rates"', 1)
    # meal plans differ by the meal values
    for t, base in (("GDLX", 8799), ("PDLX", 9299), ("DLXS", 15999), ("PRMS", 26399)):
        for p, adj in (("EP", -1598), ("MAP", 2798), ("AP", 5196)):
            s = re.sub(rf'(data-k="{t}-BAR-{p}"[^>]*><strong class="num">)₹[\d,]+', rf"\g<1>₹{fmt_in(base + adj)}", s)
    log["rs05 contract tables"] = n
    wr(F, s)

# ---- RSS-02 grid and season table
F = "setup/rss-02-hotel-details/index.html"
s = rd(F)
if "Regular (base season)" not in s:
    occ2 = dict(Single=1, Double=2, Triple=3)
    s, n = re.subn(r'value="[\d,]+"( aria-label="(GDLX|PDLX|DLXS|PRMS) (EP|CP|MAP|AP) (Single|Double|Triple) \((?:SGL|DBL|TPL)\)")', lambda m: f'value="{fmt_in(rack(m.group(2), m.group(3), occ2[m.group(4)]))}"{m.group(1)}', s)
    log["rss02 inputs"] = n
    i = s.find("Seasons of the hotel")
    a = s.find("<tbody>", i)
    b = s.find("</tbody>", a)
    rows = ""
    for nm, d, f in (("Regular", "1 Oct – 19 Dec · 6 Jan – 31 Mar", "100 % (base)"), ("Peak", "20 Dec – 5 Jan", "135 %"), ("Shoulder", "1 Apr – 31 May", "95 %"), ("Monsoon", "1 Jun – 30 Sep", "85 %")):
        rows += f'<tr><td class="dt__td" data-label="Season" data-w2 data-t><b>{nm}</b></td><td class="dt__td" data-label="Dates" data-w2>{d}</td><td class="dt__td dt__td--right num" data-label="Factor on the rack rate" data-w2>{f}</td></tr>'
    s = s[: a + 7] + rows + s[b:]
    s = s.replace("Rack rate grid · Winter (base season)", "Rack rate grid · Regular (base season), weekday")
    s = re.sub(r'(data-label="Extra adult \(bed \+ meals\)"[^>]*>)₹1,500', r"\1₹1,800", s)
    s = s.replace("Season dates are kept in", "Prices come from the Rate Calendar (RSS-08) for 1 and 2 adults; meal plans differ by the meal values of RSS-05. Season dates are kept in")
    wr(F, s)

# ---- RS-14 group grids
F = "reservation/rs-14-group-reservation/index.html"
s = rd(F)
if 'data-flow="rs14-rates"' not in s:
    occ2 = dict(Single=1, Double=2, Triple=3)
    s, n = re.subn(r'value="([\d,]+)"( aria-label="(GDLX|PDLX|DLXS|PRMS) (Single|Double|Triple) \((EP|CP|MAP|AP)\)")', lambda m: f'value="{conv(m.group(1), m.group(3), m.group(5), occ2[m.group(4)], "Winter")}"{m.group(2)}', s)
    s = s.replace("<main ", '<main data-flow="rs14-rates" ', 1)
    log["rs14 inputs"] = n
    wr(F, s)

# ---- names and dates everywhere the old set shows
for F in ("reservation/rs-19-company-travel-agent-account/index.html", "reservation/rs-05-new-reservation/index.html", "reservation/rs-08-modify-reservation/index.html", "reservation/rs-11-confirmation-and-voucher/index.html", "reservation/rs-14-group-reservation/index.html", "setup/rss-02-hotel-details/index.html"):
    s = rd(F)
    o = s
    i = s.find("<main")
    h, b = s[:i], s[i:]
    b = b.replace("1 Apr – 30 Jun", "1 Apr – 31 May").replace("1 Jul – 30 Sep", "1 Jun – 30 Sep").replace("1 Oct – 20 Dec · 11 Jan – 31 Mar", "1 Oct – 19 Dec · 6 Jan – 31 Mar").replace("21 Dec – 10 Jan", "20 Dec – 5 Jan").replace("21 Dec – 10 Jan · Onam week", "20 Dec – 5 Jan")
    for a, c in NAMES:
        b = re.sub(rf"\b{a}\b", c, b)
    b = re.sub(r"\bwinter\b", "regular", b)
    s = h + b
    if s != o:
        wr(F, s)

# ---- RSS-09 is the master; RSS-07 says how the meal plans are priced
F = "setup/rss-09-seasons-and-special-dates/index.html"
s = rd(F)
s = re.sub(r'<p class="s-note" data-flow="rss09-map">.*?</p>', '<p class="s-note" data-flow="rss09-map">These seasons are the only ones in the system. The rate grid (RSS-02), company rates (RS-19), group rates (RS-14) and bookings (RS-05, RS-08, RS-11) all use them.</p>', s, flags=re.S)
wr(F, s)
F = "setup/rss-07-rate-plans/index.html"
s = rd(F)
if "BAR-CP − breakfast" not in s:
    for code, txt in (("BAR-EP", "BAR-CP − breakfast ₹799 per guest"), ("BAR-MAP", "BAR-CP + dinner ₹1,399 per guest"), ("BAR-AP", "BAR-CP + lunch and dinner ₹2,598 per guest")):
        i = s.find(f">{code}<")
        j = s.find("Same as BAR-CP", i)
        if 0 < j < i + 2500:
            s = s[:j] + txt + s[j + len("Same as BAR-CP"):]
    wr(F, s)

# ---- airport transfer: FDS-26 sedan price agrees with RSS-17 and FDS-08
F = "front-desk-setup/fds-26-concierge-transport-setup/index.html"
s = rd(F)
if "₹1,940" not in s:
    s = s.replace("₹1,800", "₹1,940")
    s, n = re.subn(r'(aria-label="Guest price Airport (?:pickup|drop)"[^>]*value=")1800|(value=")1800("[^>]*aria-label="Guest price Airport)', lambda m: (m.group(1) or m.group(2)) + "1940" + (m.group(3) or ""), s)
    s = re.sub(r'(Guest price Airport (?:pickup|drop)[^<]*</label>\s*(?:<div[^>]*>\s*)?(?:<span[^>]*>[^<]*</span>\s*)?<input[^>]*value=")1800', r"\g<1>1940", s)
    wr(F, s)
print(log)
