#!/usr/bin/env python3
"""Every report gets a From / To date, a format and a Download button (except night-audit / shift-only reports).
A) pages with a  form.pq-rep  : the Period / Month / Date / Year / Quarter / Months field becomes From + To
B) paper pages without that form: a From / To form is added to the paper bar
C) report libraries (hubs): a period bar is added under the page header
One-shot with guards; re-running skips pages that already carry data-code="*-period".
"""
import re, sys, json, datetime, calendar
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")
AUDIT = json.load(open(r"C:/Users/prade/AppData/Local/Temp/claude/32055b4bb70b3c64/9ade26d5-8c8d-4dce-9438-1e74f2c0dad3/scratchpad/report_audit.json"))

EXEMPT = {
    "front-desk-setup/fds-23-report-distribution/index.html",         # setup of distribution lists
    "front-desk-setup/fds-o05-cashier-shift-report-template/index.html",  # cashier shift report = one shift
    "restaurant-pos/rt-o03-shift-report/index.html",                  # shift report
    "analytics-and-reports-setup/ans-01-report-registry/index.html",  # setup
    "analytics-and-reports-setup/ans-02-report-access/index.html",    # setup
    "analytics-and-reports/an-09-my-scheduled-reports/index.html",    # schedules, not a report
}
PERIOD = {"period", "month", "date", "year", "quarter", "months", "as at", "as on", "financial year", "fy", "return period", "period (month)"}
TODAY = datetime.date(2026, 10, 22)
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MABBR = {m.lower(): i for i, m in enumerate(calendar.month_abbr) if m}

CHEV = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
DL = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#download"/></svg>'
PLAY = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#play"/></svg>'


def parse_range(text):
    """Return (from, to) dates for a Period / Month / Date text, or None."""
    s = (text or "").strip()
    low = s.lower()
    if not s:
        return None
    m = re.search(r"\b(\d{4})-(\d{2})-(\d{2})\b", s)
    if m:
        d = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        return d, d
    m = re.search(r"\b(\d{1,2})[ -](jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*[ -](\d{4})\b", low)
    if m:
        d = datetime.date(int(m.group(3)), MABBR[m.group(2)], int(m.group(1)))
        return d, d
    m = re.search(r"\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{4})", low)
    if m:
        y, mo = int(m.group(2)), MONTHS[m.group(1)]
        a = datetime.date(y, mo, 1)
        b = datetime.date(y, mo, calendar.monthrange(y, mo)[1])
        if "to date" in low or (b > TODAY >= a):
            b = min(b, TODAY)
        return a, b
    if "year to date" in low or "financial year" in low or low.startswith("fy") or low in ("year", "this year"):
        return datetime.date(2026, 4, 1), TODAY
    m = re.search(r"(\d+)\s*month", low)
    if m:
        n = int(m.group(1))
        y, mo = TODAY.year, TODAY.month - n + 1
        while mo < 1:
            mo += 12; y -= 1
        return datetime.date(y, mo, 1), TODAY
    if "quarter" in low or re.search(r"\bq[1-4]\b", low):
        return datetime.date(2026, 7, 1), datetime.date(2026, 9, 30)
    if "today" in low:
        return TODAY, TODAY
    return None


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def date_field(idn, name, label, value):
    return (f'<div class="field" data-fw="s"><label class="field__label" for="{idn}">{label}</label>'
            f'<input class="field__input" id="{idn}" name="{name}" type="date" value="{value}"></div>')


def fmt_field(idn):
    return (f'<div class="field" data-fw="x"><label class="field__label" for="{idn}">Download as</label><div class="field__wrap">'
            f'<select class="field__input field__input--select" id="{idn}" name="format"><option value="pdf" selected>PDF</option><option value="xlsx">Excel</option><option value="csv">CSV</option></select>{CHEV}</div></div>')


def end_of(s, start):
    d = 0
    for m in re.finditer(r"<div\b|</div>", s[start:]):
        if m.group(0) == "</div>":
            d -= 1
            if d == 0:
                return start + m.end()
        else:
            d += 1
    raise ValueError("unbalanced")


def split_fields(inner):
    """top-level <div class="field ...">...</div> blocks of a form body"""
    out = []
    pos = 0
    for m in re.finditer(r'<div class="field\b', inner):
        if m.start() < pos:
            continue
        e = end_of(inner, m.start())
        out.append((m.start(), e))
        pos = e
    return out


def field_label(block):
    m = re.search(r'field__label[^>]*>([^<]*)<', block)
    return (m.group(1).strip() if m else "")


def field_value(block):
    m = re.search(r'<option[^>]*selected[^>]*>([^<]*)</option>', block)
    if m:
        return m.group(1)
    m = re.search(r'value="([^"]*)"', block)
    if m:
        return m.group(1)
    m = re.search(r'<option[^>]*>([^<]*)</option>', block)
    return m.group(1) if m else ""


def ensure_dates(rng):
    return rng if rng else (datetime.date(2026, 10, 1), TODAY)


def patch(rel):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    bk = Path(r"C:/Users/prade/AppData/Local/Temp/claude/32055b4bb70b3c64/9ade26d5-8c8d-4dce-9438-1e74f2c0dad3/scratchpad/backup") / rel
    if not bk.exists():
        bk.parent.mkdir(parents=True, exist_ok=True)
        bk.write_text(t, encoding="utf-8", newline="")
    mi = t.index("<main")
    head, main = t[:mi], t[mi:]
    if '-period"' in main:
        return "skip(already)"
    url = "/" + rel.rsplit("/", 1)[0] + "/"
    result = None

    # ------------------------------------------------ A) existing pq-rep form
    fm = re.search(r'(<form class="pq-rep"[^>]*>)(.*?)(</form>)', main, re.S)
    if fm:
        inner = fm.group(2)
        blocks = split_fields(inner)
        keep = []
        first_pos = None
        rng = None
        pieces = []
        last = 0
        for a, b in blocks:
            blk = inner[a:b]
            lab = field_label(blk)
            if lab.lower() in PERIOD:
                if first_pos is None:
                    first_pos = len(pieces)
                    pieces.append(inner[last:a])
                    pieces.append("@@RANGE@@")
                else:
                    pieces.append(inner[last:a])
                if rng is None:
                    rng = parse_range(field_value(blk))
                last = b
            # fields that are not period fields are kept as they are
        pieces.append(inner[last:])
        newinner = "".join(pieces)
        rng = ensure_dates(rng)
        if first_pos is None:
            newinner = "@@RANGE@@" + newinner
        code = re.search(r'data-code="([A-Z0-9-]+)"', main[main.index('class="paper"'):]) if 'class="paper"' in main else None
        pre = (code.group(1) if code else "rp").lower()
        rep = (date_field(f"{pre}-from", "from", "From", rng[0].isoformat()) + date_field(f"{pre}-to", "to", "To", rng[1].isoformat()))
        newinner = newinner.replace("@@RANGE@@", rep, 1)
        # format field before the Run button
        run = re.search(r'<a class="btn" href="#flow-filter">', newinner)
        fmt = fmt_field(f"{pre}-fmt")
        if run:
            newinner = newinner[:run.start()] + fmt + newinner[run.start():]
        else:
            newinner += fmt
        newform = fm.group(1).replace('<form class="pq-rep"', f'<form data-code="{pre.upper()}-period" class="pq-rep"') + newinner + fm.group(3)
        main = main[:fm.start()] + newform + main[fm.end():]
        # Export -> Download
        main = re.sub(r'(<a class="btn" href="#exported">(?:<svg.*?</svg>)?)Export(</a>)', r"\1Download\2", main, count=1, flags=re.S)
        if 'href="#exported"' not in main:
            main = main.replace('</form><a', '</form><a class="btn" href="#flow-done">' + DL + 'Download</a><a', 1) if False else main
        result = "A"
    else:
        # ------------------------------------------------ B) paper bar without the form
        pb = re.search(r'<div class="paper-bar no-print">(.*?)</div>', main, re.S)
        meta = re.search(r'paper__meta">(.*?)</div>', main, re.S)
        rng = parse_range(re.sub(r"<[^>]+>", " ", meta.group(1)) if meta else "") or None
        rng = ensure_dates(rng)
        if rng[0] == rng[1]:
            rng = (rng[0], rng[1])
        pre = "rp"
        form = (f'<form data-code="{pre.upper()}-period" class="pq-rep" action="{url}" method="get">'
                + date_field(f"{pre}-from", "from", "From", rng[0].isoformat()) + date_field(f"{pre}-to", "to", "To", rng[1].isoformat())
                + fmt_field(f"{pre}-fmt")
                + f'<button class="btn" type="submit">{PLAY}Run</button>'
                + f'<button class="btn" type="submit" name="download" value="1">{DL}Download</button></form>')
        if pb:
            inner = pb.group(1)
            inner2 = re.sub(r'<a class="btn" href="#exported">(?:<svg.*?</svg>)?Export</a>', "", inner, flags=re.S)
            inner2 = re.sub(r'<span class="fd-muted">Print with Ctrl\+P[^<]*</span>', "", inner2)
            back = re.search(r'<a class="btn pb-back".*?</a>', inner2, re.S)
            if back:
                inner2 = inner2[:back.end()] + form + inner2[back.end():]
            else:
                inner2 = form + inner2
            main = main[:pb.start()] + '<div class="paper-bar no-print">' + inner2 + "</div>" + main[pb.end():]
            result = "B"
        else:
            # ------------------------------------------------ C) hub / library: a period bar under the page header
            hd = main.index("</header>") + len("</header>")
            code = re.search(r'<span class="code-chip"[^>]*>([^<]+)</span>', main)
            pre = (code.group(1) if code else "rp").lower().replace(" ", "")
            bar = (f'\n          <form data-code="{pre.upper()}-period" class="rpb no-print" action="{url}" method="get" aria-label="Report period">'
                   f'<span class="rpb__t">{DL.replace("download", "calendar-range")}Report period</span>'
                   + date_field(f"{pre}-from", "from", "From", rng[0].isoformat()) + date_field(f"{pre}-to", "to", "To", rng[1].isoformat())
                   + fmt_field(f"{pre}-fmt")
                   + f'<button class="btn" type="submit">{PLAY}Show</button>'
                   + f'<button class="btn" type="submit" name="download" value="1">{DL}Download</button>'
                   + '<span class="rpb__h">The period applies to every report you open from this page.</span></form>\n')
            main = main[:hd] + bar + main[hd:]
            result = "C"
    p.write_text(head + main, encoding="utf-8", newline="")
    return result


def main():
    cands = [r["page"] for r in AUDIT if not r["dates"] and r["page"] not in EXEMPT]
    cands += ["banquets-and-events/bq-09-banquet-reports/index.html"]
    stats = {}
    for rel in cands:
        try:
            r = patch(rel)
        except Exception as e:  # noqa
            r = "ERROR " + repr(e)
            print(rel, r)
        stats[r] = stats.get(r, 0) + 1
    print(stats)


if __name__ == "__main__":
    main()
