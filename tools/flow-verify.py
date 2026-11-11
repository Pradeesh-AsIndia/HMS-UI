#!/usr/bin/env python3
"""Dead-end audit, step 5: checks that each setup field has its place on the screens that should show it.

Rule file docs/flow-audit/rules-<module>.txt, one rule per line:
    <setup code> | <setup field> | <screen folder prefix>[, <prefix> ...] | <scope> | <regex>
scope: f field labels · c table column headings · o dropdown options · t anything on the page (text, labels, options)
       combine letters, e.g. fc = a field label or a column heading.
Every target is checked on its own (all pages of that screen folder, pop-ups included).

usage: python tools/flow-verify.py <module-code> [--fails]     e.g. python tools/flow-verify.py rss --fails
Needs an up-to-date docs/flow-audit/pages.json (python tools/flow-extract.py).
"""
import json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"


def load():
    P = json.load(open(OUT / "pages.json", encoding="utf8"))
    idx = {}
    for p in P:
        key = p["screen"]
        s = idx.setdefault(key, {"f": [], "c": [], "o": [], "t": [], "n": 0})
        s["n"] += 1
        s["f"].append(" | ".join(f["label"] for f in p["fields"]))
        s["c"].append(" | ".join(h for t in p["tables"] for h in t["headers"]))
        o = " | ".join(x for f in p["fields"] for x in f["options"])
        s["o"].append(o)
        s["t"].append(p["text"] + " | " + o + " | " + s["f"][-1] + " | " + " | ".join(str(f["value"]) for f in p["fields"] if f["value"]))
    return idx


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fails_only = "--fails" in sys.argv
    idx = load()
    files = [OUT / f"rules-{a}.txt" for a in args] or sorted(OUT.glob("rules-*.txt"))
    tot = bad = 0
    report = []
    for fp in files:
        for raw in fp.read_text(encoding="utf-8").splitlines():
            if not raw.strip() or raw.startswith("#"):
                continue
            parts = [x.strip() for x in raw.split(" | ", 4)]
            if len(parts) < 5:
                print("BAD RULE", raw)
                continue
            code, field, targets, scope, rx = parts
            r = re.compile(rx, re.I)
            for t in [x.strip() for x in targets.split(",")]:
                keys = [k for k in idx if k.startswith(t)]
                tot += 1
                if not keys:
                    bad += 1
                    report.append(("MISSING-SCREEN", code, field, t, rx))
                    continue
                ok = any(r.search(hay) for k in keys for sc in scope for hay in idx[k][sc])
                if not ok:
                    bad += 1
                    report.append(("DEAD", code, field, t, rx))
                elif not fails_only:
                    report.append(("ok", code, field, t, rx))
    for st, code, field, t, rx in report:
        print(f"{st:5} {code:8} {field[:46]:46} -> {t[:34]:34} /{rx[:50]}/")
    print(f"{tot} checks, {bad} dead ends")


if __name__ == "__main__":
    main()
