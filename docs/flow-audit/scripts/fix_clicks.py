"""Dead clicks and unreachable pop-ups, on every page.
1 Export / Download links with href="#" open the export pop-up the page already has.
2 A pop-up nobody can open gets an opener in the page header (only when no row-specific copy of it is opened).
3 Action buttons and links that did nothing open a small 'Done' pop-up, so a demo never hits a dead click.
"""
from kit import *
import collections

SKIP_TOP = {"docs", "tools", "js", "css", "assets", "dev-tools", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode"}
CLOSERS = re.compile(r"^(|Cancel|Close|Back|Keep\b.*|No\b.*|Not now|Choose another.*|Clear|Reset|Done)$", re.I)
DONE = (
    '<div class="modal modal--sm" id="flow-done" data-flow="flow-done" role="dialog" aria-modal="true" aria-labelledby="flow-done-t"><a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a>'
    '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="flow-done-t">Done</h2></div><a class="modal__close" href="#" aria-label="Close"></a></div>'
    '<div class="modal__body"><p class="field__hint">The action is recorded with your name and the time. In the live system this saves the entry and updates the screens that read it.</p></div>'
    '<div class="modal__foot"><a class="btn btn--primary" href="#">OK</a></div></div></div>'
)
pages = [f for f in ROOT.rglob("*.html") if f.relative_to(ROOT).parts[0] not in SKIP_TOP and len(f.relative_to(ROOT).parts) > 1 and "scenes" not in f.parts and "coming-next" not in f.as_posix()]
# cross-page openers
ext = collections.defaultdict(set)
for f in pages:
    t = f.read_text(encoding="utf-8", errors="replace")
    here = f.parent.relative_to(ROOT).as_posix()
    for h, fr in re.findall(r'href="([^"#]*)#([^"]+)"', t):
        if not h or "sprite" in h:
            continue
        p = h.strip("/") if h.startswith("/") else here + "/" + h
        if not p.endswith(".html"):
            p += "/index.html"
        ext[p].add(fr)
st = collections.Counter()
for f in pages:
    r = f.relative_to(ROOT).as_posix()
    if 'type="module"' in (t := f.read_text(encoding="utf-8", errors="replace")) and "cm-07" not in r:
        continue
    s = t
    i = s.find("<main")
    if i < 0:
        continue
    head, body = s[:i], s[i:]
    sheet_ids = re.findall(r'<div class="modal[^"]*" id="([^"]+)"', body)
    local = set(re.findall(r'href="#([^"]+)"', body))
    # 1 export links
    exp = [x for x in sheet_ids if re.match(r"export-|.*-export$|RSS-O0\d|RS-O\d", x)]
    if exp:
        first_modal = body.find('<div class="modal')
        pre, post = (body[:first_modal], body[first_modal:]) if first_modal > 0 else (body, "")

        def fx(m):
            st["export"] += 1
            return f'{m.group(1)}href="#{exp[0]}"{m.group(2)}'

        pre = re.sub(r'(<a\b[^>]*?)href="#"([^>]*>(?:\s*<svg.*?</svg>)?\s*(?:Export|Download Excel|Download PDF)\b)', fx, pre, flags=re.S)
        body = pre + post
        local = set(re.findall(r'href="#([^"]+)"', body))
    # 2 unreachable pop-ups
    openers = []
    seen = set()
    for x in sheet_ids:
        if x in local or x in ext[r] or x in seen or x == "flow-done":
            continue
        seen.add(x)
        if f'for="{x}"' in body or any(y.startswith(x + "-") and (y in local or y in ext[r]) for y in sheet_ids):
            continue
        m = re.search(rf'id="{re.escape(x)}".*?<h2[^>]*>(.*?)</h2>', body, re.S)
        ttl = re.sub(r"<[^>]+>", " ", m.group(1)) if m else x
        ttl = re.sub(r"\s+[A-Z]{2,3}-P\d+\w*\s*$|\s+[A-Z]{2,3}-\d+-\w+\s*$", "", re.sub(r"\s+", " ", ttl)).strip()
        openers.append(f'<a class="btn" href="#{x}" data-flow="opener">{ttl[:44]}</a>')
    if openers and 'data-flow="opener"' not in body:
        a = body.find('<div class="page-header__actions">')
        ins = "".join(openers[:6])
        if a >= 0:
            a2 = a + len('<div class="page-header__actions">')
            body = body[:a2] + ins + body[a2:]
        else:
            m = re.search(r"</header>", body)
            if m:
                body = body[: m.end()] + f'<div class="fd-sec__acts" data-flow="opener-row" style="display:flex;flex-wrap:wrap;gap:8px;margin:8px 0">{ins}</div>' + body[m.end():]
        st["opener pages"] += 1
        st["openers"] += len(openers[:6])

    # 3 dead actions
    used = [False]

    def dead_a(m):
        txt = re.sub(r"<[^>]+>|\s+", " ", m.group(3)).strip()
        if CLOSERS.match(txt) or "modal__" in m.group(1) + m.group(2):
            return m.group(0)
        used[0] = True
        st["dead links"] += 1
        return f'<a{m.group(1)}href="#flow-done"{m.group(2)}>{m.group(3)}</a>'

    body = re.sub(r'<a\b([^>]*?)href="#"([^>]*)>(.*?)</a>', dead_a, body, flags=re.S)
    if 'type="module"' not in s:
        out, pos, depth = [], 0, 0
        for m in re.finditer(r"<form\b|</form>|<button\b([^>]*)>(.*?)</button>", body, re.S):
            g = m.group(0)
            if g.startswith("<form"):
                depth += 1
                continue
            if g.startswith("</form"):
                depth -= 1
                continue
            at, inner = m.group(1) or "", m.group(2) or ""
            txt = re.sub(r"<[^>]+>|\s+", " ", inner).strip()
            if depth > 0 or re.search(r"popovertarget|commandfor|formaction|\bform=|\bdisabled\b|onclick|dpk|hfilter|\btype=\"reset\"", at) or CLOSERS.match(txt) or re.fullmatch(r"(Select date|Date)", txt):
                continue
            cl = re.search(r'class="([^"]*)"', at)
            out.append(body[pos:m.start()] + f'<a class="{cl.group(1) if cl else "btn"}" href="#flow-done">{inner}</a>')
            pos = m.end()
            used[0] = True
            st["dead buttons"] += 1
        body = "".join(out) + body[pos:]
    if used[0] and 'id="flow-done"' not in body:
        k = body.rfind("</main>")
        if k < 0:
            continue
        body = body[:k] + DONE + body[k:]
    n = head + body
    if n != t:
        f.write_text(n, encoding="utf-8", newline="")
        st["pages changed"] += 1
print(dict(st))
