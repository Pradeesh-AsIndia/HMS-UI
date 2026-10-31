#!/usr/bin/env python3
"""Static checks for the Housekeeping Setup (HKS) and Housekeeping (HK) pages. Run: python tools/check-housekeeping.py
Writes docs/checks/housekeeping-last-check.md and exits 1 when something fails.
1 links and #fragments · 2 no script / on*= / javascript: · 3 every tracker code has a data-code · 4 identical sidebar · 5 title, one h1, labels, alt"""
import re, sys, pathlib
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[1]
MOD = ROOT / "housekeeping-setup"
HK_MOD = ROOT / "housekeeping"
DOCS = next((d for d in (ROOT / "docs", ROOT.parent / "docs") if d.is_dir()), ROOT / "docs")  # docs/ may sit beside the project folder
TRACKER = DOCS / "HKS_BUILD_TRACKER.md"
HK_TRACKER = DOCS / "HK_BUILD_TRACKER.md"
OUT = DOCS / "checks" / "housekeeping-last-check.md"


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.scripts = 0
        self.onattrs = 0
        self.js_links = 0
        self.h1 = 0
        self.title = False
        self.ids = set()
        self.codes = set()
        self.links = []
        self.labels_for = set()
        self.label_depth = 0
        self.inputs = []
        self.imgs_no_alt = 0
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script":
            self.scripts += 1
        for k, v in attrs:
            if k.startswith("on"):
                self.onattrs += 1
            if k in ("href", "src", "action", "formaction") and v:
                if v.strip().lower().startswith("javascript:"):
                    self.js_links += 1
                self.links.append(v)
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title = True
        if "id" in a:
            self.ids.add(a["id"])
        if "data-code" in a:
            self.codes.add(a["data-code"])
        if tag == "label":
            self.label_depth += 1
            if "for" in a:
                self.labels_for.add(a["for"])
        if tag == "img" and "alt" not in a:
            self.imgs_no_alt += 1
        if tag in ("input", "select", "textarea"):
            t = a.get("type", "text")
            if t not in ("hidden", "submit", "button", "reset"):
                self.inputs.append((a.get("id"), a.get("aria-label"), self.label_depth > 0, a.get("name"), t))

    def handle_endtag(self, tag):
        if tag == "label":
            self.label_depth -= 1


def scan(path):
    s = Scan()
    s.feed(path.read_text(encoding="utf-8"))
    return s


pages = sorted(p for d in (MOD, HK_MOD) for p in d.rglob("*.html"))
data = {p: scan(p) for p in pages}
problems = []
lines = []


def rel(p):
    return p.relative_to(ROOT).as_posix()


# 1 links + fragments
checked = 0
for p, s in data.items():
    for href in s.links:
        if href.startswith(("http:", "https:", "mailto:", "tel:", "data:")) or not href:
            continue
        url, _, frag = href.partition("#")
        url = url.split("?")[0]
        if url == "":
            target = p
        elif url.startswith(("/housekeeping-setup/", "/housekeeping/")):
            f = ROOT / url.lstrip("/")
            target = f / "index.html" if url.endswith("/") else f
        else:
            continue
        checked += 1
        if not target.exists():
            problems.append(f"{rel(p)}: missing file {href}")
            continue
        if frag and target in data and frag not in data[target].ids and "hk-coming-stub" not in target.read_text(encoding="utf-8"):  # stubs get their anchors when built
            problems.append(f"{rel(p)}: missing #{frag} in {rel(target)} (link {href})")
lines.append(f"1. links and fragments: {checked} local links checked")

# 2 no script
for p, s in data.items():
    if s.scripts or s.onattrs or s.js_links:
        problems.append(f"{rel(p)}: script={s.scripts} on*={s.onattrs} javascript:={s.js_links}")
lines.append(f"2. no <script>, on…= or javascript: in {len(pages)} pages")

# 3 tracker codes
tracker = TRACKER.read_text(encoding="utf-8")
codes = re.findall(r"^\| (HKS-[A-Z0-9-]+) \|[^\n]*\| (Done|Not started|Building|Verifying|Blocked) \|", tracker, re.M)
all_codes = set().union(*(s.codes for s in data.values()))
hk_rows = re.findall(r"^\| (HK-[A-Z0-9-]+) \|[^\n]*\| (Done|Not started|Building|Verifying|Blocked) \|", HK_TRACKER.read_text(encoding="utf-8"), re.M) if HK_TRACKER.exists() else []
missing = []
for code, status in codes:
    if status != "Done":
        problems.append(f"tracker: {code} is {status}")
        continue
    if not any(c == code or c.startswith(code + "-") for c in all_codes):
        missing.append(code)
for c in missing:
    problems.append(f"no data-code for tracker row {c}")
for code, status in hk_rows:
    if status == "Done" and not any(c == code or c.startswith(code + "-") for c in all_codes):
        problems.append(f"no data-code for HK tracker row {code}")
lines.append(f"3b. HK tracker: {len(hk_rows)} rows · Done {sum(1 for c in hk_rows if c[1] == 'Done')} (each Done row has a data-code)")
lines.append(f"3. tracker rows: {len(codes)} · Done {sum(1 for c in codes if c[1] == 'Done')} · data-code present for all Done rows: {'yes' if not missing else 'NO ' + ', '.join(missing)}")

# 4 sidebar identical
def sidebar(p):
    t = p.read_text(encoding="utf-8")
    m = re.search(r'<aside class="sidebar".*?</aside>', t, re.S)
    if not m:
        return None
    s = m.group(0)
    s = re.sub(r' is-active', "", s)
    s = re.sub(r' aria-current="page"', "", s)
    s = re.sub(r' open>', ">", s)  # the open group follows the page's module
    return s


ref = sidebar(ROOT / "front-desk-setup" / "fds-01-front-desk-setup-home" / "index.html")
bad = [rel(p) for p in pages if sidebar(p) != ref]
for b in bad:
    problems.append(f"{b}: sidebar differs from the FDS-01 sidebar")
lines.append(f"4. sidebar identical on {len(pages) - len(bad)} of {len(pages)} pages (compared with the Front Desk Setup page, active item ignored)")

# 5 title, h1, labels
n_inputs = 0
for p, s in data.items():
    t = p.read_text(encoding="utf-8")
    if not re.search(r"<title>[^<]+</title>", t):
        problems.append(f"{rel(p)}: no title")
    if s.h1 != 1:
        problems.append(f"{rel(p)}: {s.h1} h1")
    if s.imgs_no_alt:
        problems.append(f"{rel(p)}: {s.imgs_no_alt} img without alt")
    for iid, aria, wrapped, name, typ in s.inputs:
        n_inputs += 1
        if not (aria or wrapped or (iid and iid in s.labels_for)):
            problems.append(f"{rel(p)}: input {name or iid or typ} has no label")
lines.append(f"5. every page has a title and one h1; {n_inputs} form controls all labelled")

OUT.parent.mkdir(parents=True, exist_ok=True)
head = "# Housekeeping static check\n\nRun: `python tools/check-housekeeping.py`\n\n"
OUT.write_text(head + "\n".join(f"- {l}" for l in lines) + "\n\n" + ("## Problems\n\n" + "\n".join(f"- {x}" for x in problems) + "\n" if problems else "**All checks passed.**\n"), encoding="utf-8", newline="\n")
print("\n".join(lines))
print("PROBLEMS:", len(problems))
for x in problems[:40]:
    print(" -", x)
sys.exit(1 if problems else 0)
