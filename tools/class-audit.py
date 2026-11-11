"""Find classes used in pages / scripts with no CSS rule, and form controls that would fall back to browser defaults."""
import re, sys, os, collections
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", "node_modules", "docs", "tools", "PMS_Claude_Code_Build_Prompts", ".claude", ".vscode"}
CLASS_RE = re.compile(r"\.(-?[_a-zA-Z][\w-]*)")


def strip_css(t):
    t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)
    return t


def css_classes(path, cache={}):
    if path in cache:
        return cache[path]
    try:
        t = strip_css(open(path, encoding="utf-8", errors="replace").read())
    except OSError:
        cache[path] = None
        return None
    found = set()
    # only selector text: everything before a "{"
    for sel in re.findall(r"([^{}]+)\{", t):
        if sel.strip().startswith("@") and "layer" not in sel:
            continue
        sel = re.sub(r"\[[^\]]*\]", " ", sel)
        found |= set(CLASS_RE.findall(sel))
    cache[path] = found
    return found


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.els = []
        self.inline = []
        self._st = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "stylesheet" in (a.get("rel") or ""):
            self.links.append(a.get("href") or "")
        if tag == "style":
            self._st = True
        if a.get("class") is not None or tag in ("button", "select", "textarea", "input"):
            self.els.append((tag, (a.get("class") or "").split(), a.get("type")))

    def handle_endtag(self, tag):
        if tag == "style":
            self._st = False

    def handle_data(self, d):
        if self._st:
            self.inline.append(d)


all_css = set()
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP]
    for f in fn:
        if f.endswith(".css"):
            all_css |= css_classes(os.path.join(dp, f)) or set()

# ---------- HTML pages: judged against the sheets the page really links
missing_page = collections.Counter()      # class -> pages, no rule in the page's own sheets
elsewhere = collections.Counter()         # ... but the rule exists in a sheet the page does not link
ctrl_bare = collections.Counter()         # (tag, class) control whose classes have no rule at all
examples = {}
broken_links = collections.Counter()
pages = 0
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP]
    for f in fn:
        if not f.endswith(".html"):
            continue
        path = os.path.join(dp, f)
        p = P()
        try:
            p.feed(open(path, encoding="utf-8", errors="replace").read())
        except Exception as e:
            print("parse error", path, e)
            continue
        pages += 1
        have = set()
        for t in p.inline:
            for sel in re.findall(r"([^{}]+)\{", strip_css(t)):
                have |= set(CLASS_RE.findall(re.sub(r"\[[^\]]*\]", " ", sel)))
        for h in p.links:
            h = h.split("?")[0]
            if h.startswith("http"):
                continue
            target = os.path.join(ROOT, h.lstrip("/")) if h.startswith("/") else os.path.normpath(os.path.join(dp, h))
            c = css_classes(target)
            if c is None:
                broken_links[h] += 1
            else:
                have |= c
        rel = os.path.relpath(path, ROOT)
        for tag, cls, typ in p.els:
            for c in cls:
                if c not in have:
                    key = (tag, c)
                    if c in all_css:
                        elsewhere[key] += 1
                    else:
                        missing_page[key] += 1
                    examples.setdefault(key, rel)
            if tag in ("button", "select", "textarea") or (tag == "input" and typ not in ("hidden", "radio", "checkbox")):
                if not any(c in have for c in cls):
                    ctrl_bare[(tag, typ, " ".join(cls))] += 1
                    examples.setdefault((tag, typ, " ".join(cls)), rel)

# ---------- scripts: class strings in JS
js_used = collections.defaultdict(set)
js_ctrl = collections.defaultdict(set)
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP and d not in ("test", "verify")]
    for f in fn:
        if not f.endswith(".js"):
            continue
        path = os.path.join(dp, f)
        t = open(path, encoding="utf-8", errors="replace").read()
        rel = os.path.relpath(path, ROOT)
        for m in re.finditer(r"""\bclass(?:Name)?\s*[:=]\s*(?:"([^"]*)"|'([^']*)'|`([^`]*)`)""", t):
            s = m.group(1) or m.group(2) or m.group(3) or ""
            s = re.sub(r"\$\{[^}]*\}", " ", s)
            for c in s.split():
                if re.fullmatch(r"-?[_a-zA-Z][\w-]*", c):
                    js_used[c].add(rel)
        for m in re.finditer(r"""h\("(button|select|input|textarea)",\s*\{\s*(?:[^{}]*?)class:\s*(?:"([^"]*)"|`([^`]*)`)""", t):
            s = re.sub(r"\$\{[^}]*\}", " ", m.group(2) or m.group(3) or "")
            cl = s.split()
            if cl and not any(c in all_css for c in cl):
                js_ctrl[(m.group(1), " ".join(cl))].add(rel)

print("html pages:", pages, " css classes known:", len(all_css))
print("\n=== broken stylesheet links ===")
for k, v in broken_links.most_common():
    print(v, k)
print("\n=== HTML controls with no styled class in the sheets the page links ===")
for k, v in ctrl_bare.most_common(80):
    print(v, k, "e.g.", examples[k])
print("\n=== HTML: class rule exists but in a sheet the page does NOT link (top 80) ===")
for k, v in elsewhere.most_common(80):
    print(v, k, "e.g.", examples[k])
print("\n=== HTML: classes with no rule anywhere, BUTTON/SELECT/INPUT/A/TABLE-ish tags only ===")
for k, v in missing_page.most_common():
    if k[0] in ("button", "select", "input", "textarea", "a", "label", "table", "th", "summary"):
        print(v, k, "e.g.", examples[k])
print("\n=== JS: control elements whose classes have no rule anywhere ===")
for k, v in sorted(js_ctrl.items()):
    print(k, sorted(v)[:4])
print("\n=== JS: classes with no rule anywhere ===")
for c in sorted(js_used):
    if c not in all_css:
        print(c, sorted(js_used[c])[:3])
