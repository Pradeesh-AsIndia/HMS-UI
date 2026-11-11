#!/usr/bin/env python3
"""Dead-end audit, step 3: mechanical dead ends on every page.

  A  dead buttons / links (button that does nothing, href="#", href="")
  B  placeholder links ("coming next", "coming in the next phase", "not built")
  C  dropdowns with no real choice (0 options, or only a Select… prompt)
  D  pop-ups nobody can open (no link to #id anywhere on the page)
  E  pop-ups with no way forward (no Save / Close / link inside)
  F  pages no other page links to (orphans)
  G  listing tables with a header and no rows
  H  fields with no label

usage: python tools/flow-deadends.py [module ...]    writes docs/flow-audit/deadends.json and prints a summary
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"
STRIP = [
    (re.compile(r'<aside class="sidebar".*?</aside>', re.S), ""),
    (re.compile(r'<header class="topbar".*?</header>', re.S), ""),
    (re.compile(r"<script\b.*?</script>", re.S), ""),
    (re.compile(r"<svg\b.*?</svg>", re.S), ""),
    (re.compile(r"<style\b.*?</style>", re.S), ""),
]
PLACE = re.compile(r"coming[ -]next|coming in the next phase|coming soon|not built|to be built|next phase|placeholder screen|under construction|TBD\b|lorem ipsum", re.I)


def main():
    mods = set(sys.argv[1:])
    P = json.load(open(OUT / "pages.json", encoding="utf8"))
    inbound = collections.Counter()
    rawall = {}
    for p in P:
        raw = (ROOT / p["path"]).read_text(encoding="utf-8", errors="replace")
        for rx, rep in STRIP:
            raw = rx.sub(rep, raw)
        rawall[p["path"]] = raw
        here = "/" + p["path"].rsplit("/", 1)[0] + "/"
        for h in set(re.findall(r'(?:href|action|formaction)="([^"#?]+)', raw)):
            if h.endswith(".css") or h.endswith(".js") or h.startswith("http"):
                continue
            if h.startswith("/"):
                t = h if h.endswith(".html") else h.rstrip("/") + "/index.html"
            else:
                t = here + h
            t = t.replace("/./", "/")
            if t.strip("/") != p["path"]:
                inbound[t.strip("/")] += 1
    res = []
    for p in P:
        if mods and p["module"] not in mods:
            continue
        raw = rawall[p["path"]]
        r = {"path": p["path"], "code": p["code"], "A": [], "B": [], "C": [], "D": [], "E": [], "F": [], "G": [], "H": []}
        # A dead buttons: a <button> outside a form, without popovertarget/commandfor/formaction and without label wrap
        for m in re.finditer(r'<a\b[^>]*href="(#|)"[^>]*>(.*?)</a>', raw, re.S):
            r["A"].append("empty link: " + re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip()[:40])
        pos = 0
        for m in re.finditer(r"<(/?)form\b|<button\b([^>]*)>(.*?)</button>", raw, re.S):
            if m.group(0).startswith("<form"):
                pos += 1
            elif m.group(0).startswith("</form"):
                pos -= 1
            else:
                at = m.group(2) or ""
                if pos <= 0 and not re.search(r"popovertarget|commandfor|formaction|form=|\bdisabled\b|onclick", at):
                    r["A"].append("button outside a form: " + re.sub(r"<[^>]+>|\s+", " ", m.group(3)).strip()[:40])
        # B
        for m in PLACE.finditer(raw):
            s = re.sub(r"<[^>]+>|\s+", " ", raw[max(0, m.start() - 50) : m.end() + 40]).strip()
            r["B"].append(s[:110])
        for h in re.findall(r'href="([^"]*coming-next[^"]*)"', raw):
            r["B"].append("link to " + h)
        # C
        for f in p["fields"]:
            if f["type"] == "select":
                real = [o for o in f["options"] if o and not re.match(r"(select|choose|–|-|—|none)\b", o, re.I)]
                if len(real) == 0:
                    r["C"].append(f"{f['label'][:40]} [{f['sheet'][:24]}] options={f['options'][:3]}")
        # D / E
        ids = set(re.findall(r'href="#([^"]+)"', raw)) | set(re.findall(r'(?:href|action|formaction)="[^"#]*#([^"]+)"', raw))
        for s in p["sheets"]:
            if s["id"] not in ids and not re.search(rf'for="{re.escape(s["id"])}"|popovertarget="{re.escape(s["id"])}"', raw):
                r["D"].append(s["id"] + " – " + s["title"][:40])
        for s in p["sheets"]:
            inside = [l for l in p["links"] if l["sheet"] == s["id"]] + [b for b in p["buttons"] if b["sheet"] == s["id"]]
            if not inside:
                r["E"].append(s["id"] + " – " + s["title"][:40])
        # F
        if inbound[p["path"]] == 0 and p["module"] not in ("dev-tools",):
            r["F"].append("no page links here")
        # G
        for t in p["tables"]:
            if t["headers"] and t["rows"] == 0:
                r["G"].append(t["section"][:40] + " / " + ",".join(t["headers"][:4])[:60])
        # H
        for f in p["fields"]:
            if not f["label"] and f["type"] not in ("hidden", "radio", "checkbox", "search"):
                r["H"].append(f"{f['section'][:30]} [{f['type']}]")
        res.append(r)
    (OUT / "deadends.json").write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
    t = collections.defaultdict(collections.Counter)
    for r in res:
        m = r["path"].split("/")[0]
        for k in "ABCDEFGH":
            t[m][k] += len(r[k])
    print(f"{'module':38}" + "".join(f"{k:>7}" for k in "ABCDEFGH"))
    for m, c in sorted(t.items()):
        print(f"{m:38}" + "".join(f"{c[k]:>7}" for k in "ABCDEFGH"))
    print(f"{'TOTAL':38}" + "".join(f"{sum(c[k] for c in t.values()):>7}" for k in "ABCDEFGH"))


if __name__ == "__main__":
    main()
