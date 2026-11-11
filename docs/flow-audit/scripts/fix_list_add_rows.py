"""Round of 2026-11-05: master lists in the setup screens that had no way to add an entry get an "Add …" button above the list
and a pop-up form. The form's fields come from the list's own columns: a cell with a dropdown gives the same dropdown, a cell with
an input the same input, a status pill an Active / Inactive choice, anything else a text field with the first row as the example.
Idempotent: a list whose pop-up already exists is skipped. usage: python docs/flow-audit/scripts/fix_list_add_rows.py [--dry]
tools/add-option-scan.mjs lists the candidates; the TARGETS below are the ones that are real master lists (not logs, prints or fixed grids)."""
import glob
import html
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
DRY = "--dry" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[3]
src = (ROOT / "docs/flow-audit/scripts/fix_add_forms.py").read_text(encoding="utf-8")
CHEV = re.search(r"^CHEV = .*$", src, re.M).group(0)
CLOSE = re.search(r"^CLOSE = .*$", src, re.M).group(0)
exec(CHEV + "\n" + CLOSE + "\n" + src[src.index("def dpk_block"):src.index("# the role list")])
PLUS = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#plus"/></svg>'

# (screen folder, regular expression that finds the list's title in the page, button label, every matching list on the page?)
TARGETS = [
    ("setup/rss-23-*", 'HEAD:Code,Currency', "Add currency", 0),
    ("setup/rss-24-*", 'HEAD:Role,What it', "Add role", 0),
    ("setup/rss-10-*", r'>Restrictions<', "Add restriction", 0),
    ("analytics-and-reports-setup/ans-03-*", 'HEAD:Report,Frequency', "Add schedule", 0),
    ("analytics-and-reports-setup/ans-04-*", r'>Layouts<', "Add layout", 0),
    ("banquets-and-events-setup/bqs-02-*", r'A · Sessions', "Add session", 0),
    ("banquets-and-events-setup/bqs-02-*", r'C · Rate versions', "Add rate version", 0),
    ("banquets-and-events-setup/bqs-03-*", r'per plate', "Add course", 1),
    ("banquets-and-events-setup/bqs-05-*", r'A · Payment schedule', "Add instalment", 0),
    ("banquets-and-events-setup/bqs-05-*", r'D · Cancellation slabs', "Add slab", 0),
    ("banquets-and-events-setup/bqs-06-*", 'HEAD:BEO section', "Add BEO section", 0),
    ("cost-control-setup/ccs-01-*", r'Target versions', "Add version", 0),
    ("dashboards-and-approvals-setup/das-02-*", r'Widget library', "Add widget", 0),
    ("dashboards-and-approvals-setup/das-04-*", r'Daily management briefing', "Add briefing section", 0),
    ("engineering-setup/mts-03-*", r'C · Escalation', "Add escalation level", 0),
    ("engineering-setup/mts-07-*", r'Checklist of ', "Add checklist item", 1),
    ("engineering-setup/mts-08-*", r'B · Room PM checklist', "Add check", 0),
    ("engineering-setup/mts-12-*", r'B · Alert recipients', "Add alert", 0),
    ("finance-setup/fns-03-*", r'C · Dunning steps', "Add dunning step", 0),
    ("finance-setup/fns-04-*", r'B · Payment approval levels', "Add approval level", 0),
    ("finance-setup/fns-06-*", r'B · Open debtor invoices', "Add invoice", 0),
    ("finance-setup/fns-06-*", r'C · Open creditor bills', "Add bill", 0),
    ("front-desk-setup/fds-14-*", r'Buy rates', "Add currency", 0),
    ("front-desk-setup/fds-15-*", r'>Encoders<', "Add encoder", 0),
    ("front-desk-setup/fds-21-*", r'>Outlets<', "Add outlet", 0),
    ("front-desk-setup/fds-21-*", r'>Amenities<', "Add amenity", 0),
    ("front-desk-setup/fds-21-*", r'Emergency numbers', "Add number", 0),
    ("general-ledger-setup/acs-04-*", r'B · Approval limits', "Add role limit", 0),
    ("housekeeping-setup/hks-04-*", r'Staff profiles', "Add staff", 0),
    ("hr-and-payroll-setup/hrs-03-*", r'B · Structures by grade', "Add structure", 0),
    ("hr-and-payroll-setup/hrs-04-*", r'C · Professional tax', "Add slab", 0),
    ("hr-and-payroll-setup/hrs-05-*", r'D · Biometric devices', "Add device", 0),
    ("hr-and-payroll-setup/hrs-06-*", r'A · Leave types', "Add leave type", 0),
    ("hr-and-payroll-setup/hrs-07-*", r'C · Approval chains', "Add approval chain", 0),
    ("hr-and-payroll-setup/hrs-08-*", r'B · Letter templates', "Add template", 0),
    ("kitchen-display-setup/kts-03-*", r'B · Target by course', "Add course", 0),
    ("laundry-setup/las-06-*", r'Rates of ', "Add rate", 1),
    ("laundry-setup/las-08-*", r'Chemicals of ', "Add chemical", 1),
    ("linen-and-amenities-setup/lns-06-*", r'A · Discard reasons', "Add reason", 0),
    ("mis-and-budgeting-setup/mss-02-*", 'HEAD:Driver,Unit', "Add driver", 0),
    ("mis-and-budgeting-setup/mss-04-*", r'Budget calendar', "Add milestone", 0),
    ("mis-and-budgeting-setup/mss-04-*", 'HEAD:Order,Role', "Add approver", 0),
    ("mis-and-budgeting-setup/mss-05-*", r'Recipients and order', "Add recipient", 0),
    ("owner-app-and-multi-property-setup/ows-04-*", r'Pack visibility', "Add item", 0),
    ("purchase-setup/prs-03-*", r'A · Approval rules', "Add rule", 0),
    ("purchase-setup/prs-04-*", r'A · Quotations', "Add slab", 0),
    ("restaurant-pos-setup/rts-04-*", r'used by \d+ item', "Add modifier", 1),
    ("restaurant-pos-setup/rts-08-*", r'A · Discount and complimentary types', "Add type", 0),
    ("restaurant-pos-setup/rts-08-*", r'B · Role limits', "Add role limit", 0),
    ("revenue-management-setup/rvs-06-*", r'Group wash by type', "Add group type", 0),
    ("revenue-management-setup/rvs-07-*", r'KPI definitions', "Add KPI", 0),
    ("revenue-management-setup/rvs-07-*", 'HEAD:Alert,Threshold', "Add alert", 0),
    ("tax-setup/txs-04-*", r'A · Room tariff slabs', "Add slab", 0),
    ("tax-setup/txs-06-*", r'C · Lower-deduction certificates', "Add certificate", 0),
]
SKIP_COL = re.compile(r"^(action|actions|edit|employees|used by|users|last test|items|on|active|shown)\b", re.I)


def plain(x):
    x = re.sub(r"<svg\b.*?</svg>", "", x, flags=re.S)
    x = re.sub(r"<small\b.*?</small>", "", x, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def balanced(t, start, tag):
    depth = 0
    for m in re.finditer(rf"<{tag}\b|</{tag}>", t[start:]):
        depth += -1 if m.group(0).startswith("</") else 1
        if depth == 0:
            return start + m.end()
    return len(t)


def fields_of(table, page):
    head = table[table.index("<thead"):table.index("</thead>")]
    heads = []
    for th in re.findall(r"<th\b[^>]*>(.*?)</th>", head, re.S):
        lab = re.search(r'<label class="srt-l srt-l--a"[^>]*>(.*?)</label>', th, re.S)
        heads.append(plain(lab.group(1) if lab else th).rstrip(" *"))
    body = table[table.index("<tbody"):]
    first = re.search(r"<tr\b[^>]*>(.*?)</tr>", body, re.S).group(1)
    cells = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", first, re.S)
    out = []
    for i, h in enumerate(heads):
        if not h or SKIP_COL.match(h) or i >= len(cells):
            continue
        c = cells[i]
        f = {"label": html.escape(h, quote=False)}
        if not out:
            f["req"] = 1
        sel = re.search(r"<select\b.*?</select>", c, re.S)
        inp = re.search(r"<input\b[^>]*>", c)
        text = plain(c)
        if re.search(r"status", h, re.I) or 'class="pill' in c and not sel:
            f.update(type="select", options=["Active", "Inactive"])
        elif sel:
            opts = [plain(o) for o in re.findall(r"<option\b[^>]*>(.*?)</option>", sel.group(0), re.S)]
            f.update(type="select", options=[html.escape(o, quote=False) for o in dict.fromkeys(opts) if o])
        elif inp and re.search(r'type="(checkbox|radio)"', inp.group(0)):
            f.update(type="select", options=["Yes", "No"])
        elif inp:
            ty = re.search(r'type="([a-z-]+)"', inp.group(0))
            val = re.search(r'value="([^"]*)"', inp.group(0))
            f["type"] = ty.group(1) if ty and ty.group(1) in ("number", "time", "date", "email", "tel") else "text"
            if val and val.group(1):
                f["ph"] = "For example " + val.group(1)[:32].replace('"', "")
        elif re.search(r"\bdate\b|valid (from|to)|^validity$", h, re.I):
            f["type"] = "date"
        elif re.fullmatch(r"₹?\s*[\d,]+(\.\d+)?\s*%?", text or "x"):
            f["type"] = "number"
        elif text and text not in ("–", "-"):
            f["ph"] = "For example " + html.escape(text[:32], quote=True)
        out.append(f)
    return out


done = 0
for pattern, rx, label, every in TARGETS:
    dirs = glob.glob(str(ROOT / pattern))
    if not dirs:
        print("NO FOLDER", pattern)
        continue
    p = pathlib.Path(dirs[0]) / "index.html"
    raw = p.read_bytes().decode("utf-8", "surrogateescape")
    t = raw
    start = t.index("<main")
    if rx.startswith("HEAD:"):
        hits = []
        for m in re.finditer(r"<table\b", t[start:]):
            at = start + m.start()
            tb = t[at:balanced(t, at, "table")]
            if "<thead" not in tb:
                continue
            ths = [plain((re.search(r'<label class="srt-l srt-l--a"[^>]*>(.*?)</label>', x, re.S) or [0, x])[1]) for x in re.findall(r"<th\b[^>]*>(.*?)</th>", tb[tb.index("<thead"):tb.index("</thead>")], re.S)]
            if ",".join(ths).startswith(rx[5:]):
                hits = [at]
                break
    else:
        hits = [h.start() + start for h in re.finditer(rx, t[start:])]
    if not hits:
        print("NO TITLE", pattern, rx)
        continue
    code = re.search(r"([a-z]+-[a-z]?\d+)-", p.parent.name).group(1)
    slug = re.sub(r"[^a-z]+", "-", label.lower()).strip("-")
    seen_tables = set()
    n = 0
    for h in (hits if every else hits[:1]):
        tpos = t.find("<table", h)
        if tpos < 0 or tpos in seen_tables:
            continue
        seen_tables.add(tpos)
        n += 1
        mid = f"{code}-{slug}" + (f"-{n}" if every else "")
        if f'id="{mid}"' in t:
            continue
        table = t[tpos:balanced(t, tpos, "table")]
        fields = fields_of(table, t)
        name = plain(t[h:h + 80].split("<")[0]) if every else ""
        print(f"{code:8} {label:22} {mid:32} " + ", ".join(f["label"] + (":" + f.get("type", "text")[:3]) for f in fields))
        if DRY:
            continue
        # the button goes above the list's wrappers
        ins = tpos
        while True:
            back = re.search(r'<div class="(?:s-scroll|pgw)[^"]*"[^>]*>\s*$', t[max(0, ins - 200):ins])
            if not back:
                break
            ins = max(0, ins - 200) + back.start()
        btn = f'<div class="s-toolbar" data-flow="add-row"><a class="btn btn--sm" href="#{mid}" data-flow="opener-add">{PLUS}{label}</a></div>\n'
        mod = modal(mid, label, "A new line in this list. Written to the setup audit log.", "Save", fields, t)
        t = t[:ins] + btn + t[ins:]
        mainend = t.rindex("</main>")
        t = t[:mainend] + mod + "\n" + t[mainend:]
        hits = [x + len(btn) if x > ins else x for x in hits]
        done += 1
    if not DRY and t != raw:
        p.write_bytes(t.encode("utf-8", "surrogateescape"))
print("added", done)
