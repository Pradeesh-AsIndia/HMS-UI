#!/usr/bin/env python3
"""Every clickable thing on every page that does nothing, or does too little.

  btn-dead   <button> with no pop-up, link, script hook or real submit target (inside or outside a form)
  submit-noop submit button in a form with no action (only reloads the page)
  a-empty    <a> with href="#" / "" / no href that is not a pop-up close
  a-broken   href="#x" where no element on the page has id x
  page-broken href to another page (or its #x) that does not exist
  generic    "Add / New / Edit / Create ..." that opens only the generic flow-done pop-up (should be a form)
  empty-modal an Add / Edit pop-up with no field in it
  done       other actions opening flow-done (acceptable: a message, listed for counting)

usage: python tools/dead-click-scan.py [--json out.json] [--list kind] [folder-prefix ...]
"""
import collections
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_TOP = {"docs", "tools", "js", "css", "assets", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode", "node_modules"}
TOKEN = re.compile(r"<form\b[^>]*>|</form>|<button\b([^>]*)>(.*?)</button>|<a\b([^>]*)>(.*?)</a>", re.S)
STRIP = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", re.S)
TAG = re.compile(r"<[^>]+>|\s+")
CLOSE = re.compile(r"^(|×|✕|Cancel|Close|Back|Keep\b.*|No\b.*|Not now|OK|Done)$", re.I)
ADD = re.compile(r"^(\+\s*)?(Add|New|Edit|Create|Change|Update|Upload|Attach|Import|Register|Assign|Link|Set up|Record|Log|Raise|Issue|Enter)\b", re.I)


def attr(at, name):
    m = re.search(rf'\b{name}="([^"]*)"', at or "")
    return m.group(1) if m else None


def text(s):
    return TAG.sub(" ", s or "").strip()


def pages(prefixes):
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT)
        if rel.parts[0] in SKIP_TOP or len(rel.parts) < 2:
            continue
        p = rel.as_posix()
        if "scenes" in rel.parts or "coming-next" in p:
            continue
        if prefixes and not any(p.startswith(x) for x in prefixes):
            continue
        yield f, p


def target(href, here):
    h = href.split("#")[0].split("?")[0]
    if h.startswith("/"):
        p = ROOT / h.lstrip("/")
    else:
        p = ROOT / here / h
    if p.is_dir() or str(h).endswith("/"):
        p = p / "index.html"
    return p


def main():
    args = sys.argv[1:]
    out = None
    want = None
    if "--json" in args:
        i = args.index("--json")
        out = args[i + 1]
        del args[i : i + 2]
    if "--list" in args:
        i = args.index("--list")
        want = args[i + 1]
        del args[i : i + 2]
    res = []
    scripted = []
    cache = {}
    for f, p in pages(args):
        raw = f.read_text(encoding="utf-8", errors="replace")
        is_mod = 'type="module"' in raw
        if is_mod:
            scripted.append(p)
        here = f.parent.relative_to(ROOT).as_posix()
        ids = set(re.findall(r'\bid="([^"]+)"', raw)) | set(re.findall(r'\bname="([^"]+)"', raw))
        s = STRIP.sub("", raw)
        i = s.find("<main")
        body = s[i:] if i >= 0 else s
        stack = []
        for m in TOKEN.finditer(body):
            g = m.group(0)
            if g.startswith("<form"):
                stack.append(g)
                continue
            if g == "</form>":
                if stack:
                    stack.pop()
                continue
            line = body.count("\n", 0, m.start())
            if g.startswith("<button"):
                at, tx = m.group(1), text(m.group(2))
                # dpk-f = calendar field, its pop-up opens by CSS focus; cm-07 Remove picture is handled by the page's script
                if re.search(r"popovertarget|commandfor|formaction|\bdisabled\b|\bonclick|\bdata-action|\bdata-js|\bhfilter\b|\bdpk-f\b", at) or "cm-07" in p:
                    continue
                ty = attr(at, "type") or ("submit" if stack or attr(at, "form") else "button")
                if ty == "reset":
                    continue
                if is_mod:
                    continue
                if ty == "submit" and (stack or attr(at, "form")):
                    fm = stack[-1] if stack else ""
                    act = attr(fm, "action")
                    meth = attr(fm, "method")
                    if act or meth == "dialog":
                        continue
                    res.append(dict(k="submit-noop", p=p, t=tx, c=attr(at, "class") or ""))
                    continue
                res.append(dict(k="btn-dead", p=p, t=tx, c=attr(at, "class") or "", inform=bool(stack)))
            else:
                at, tx = m.group(3), text(m.group(4))
                href = attr(at, "href")
                cl = attr(at, "class") or ""
                if "modal__" in cl or "pg-" in cl:
                    continue
                if href is None:
                    if re.search(r"\bbtn\b", cl) and not is_mod:
                        res.append(dict(k="a-empty", p=p, t=tx, c=cl))
                    continue
                if href in ("#", ""):
                    if not CLOSE.match(tx) and not is_mod:
                        res.append(dict(k="a-empty", p=p, t=tx, c=cl))
                    continue
                if href.startswith("#"):
                    fr = href[1:]
                    if fr not in ids:
                        res.append(dict(k="a-broken", p=p, t=tx, c=cl, to=href))
                    elif fr == "flow-done":
                        # a pop-up's own Save / Add ends on Done on purpose; only an opener on the page is a finding
                        last = body.rfind('<div class="modal', 0, m.start())
                        in_modal = last >= 0 and "modal__foot" in body[last : m.start()]
                        res.append(dict(k="generic" if ADD.match(tx) and not in_modal else "done", p=p, t=tx, c=cl))
                    continue
                if re.match(r"(https?:|mailto:|tel:|javascript:|data:|blob:)", href) or "{" in href:
                    continue
                if href.endswith((".css", ".js", ".svg", ".png", ".jpg", ".pdf", ".xlsx", ".csv", ".zip")):
                    continue
                t = target(href, here)
                if not t.exists():
                    res.append(dict(k="page-broken", p=p, t=tx, c=cl, to=href))
                elif "#" in href:
                    fr = href.split("#", 1)[1]
                    if t not in cache:
                        tr = t.read_text(encoding="utf-8", errors="replace")
                        cache[t] = set(re.findall(r'\bid="([^"]+)"', tr)) | set(re.findall(r'\bname="([^"]+)"', tr))
                    if fr and fr not in cache[t]:
                        res.append(dict(k="page-broken", p=p, t=tx, c=cl, to=href))
        # modals titled Add / Edit with no field
        for mm in re.finditer(r'<div class="modal[^"]*" id="([^"]+)"(.*?)(?=<div class="modal[ "]|</main>|$)', body, re.S):
            mid, inner = mm.group(1), mm.group(2)
            tm = re.search(r"<h2[^>]*>(.*?)</h2>", inner, re.S)
            title = text(tm.group(1)) if tm else ""
            if ADD.match(title) and not re.search(r"<(input|select|textarea)\b", inner):
                res.append(dict(k="empty-modal", p=p, t=title, c=mid))
    if out:
        pathlib.Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
    c = collections.Counter(r["k"] for r in res)
    print("pages with module scripts (not scanned for buttons):", len(scripted))
    for k, v in c.most_common():
        print(f"{k:12} {v:7}  on {len({r['p'] for r in res if r['k'] == k})} pages")
    by = collections.defaultdict(collections.Counter)
    for r in res:
        by[r["k"]][r["p"].split("/")[0]] += 1
    mods = sorted({r["p"].split("/")[0] for r in res})
    print()
    print(f"{'module':38}" + "".join(f"{k[:10]:>11}" for k in c))
    for mod in mods:
        print(f"{mod:38}" + "".join(f"{by[k][mod]:>11}" for k in c))
    if want:
        print()
        lab = collections.defaultdict(list)
        for r in res:
            if r["k"] == want:
                lab[r["t"]].append(r["p"])
        for t, v in sorted(lab.items(), key=lambda kv: -len(kv[1])):
            print(f"{len(v):6}  {t[:60]:60}  {v[0]}")


if __name__ == "__main__":
    main()
