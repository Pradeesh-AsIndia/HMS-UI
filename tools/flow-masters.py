#!/usr/bin/env python3
"""Dead-end audit, step 4: compares every dropdown that uses a setup master list with that master.

For each master (rate plans, sources, reason codes ...) finds every <select> on any screen whose label or options
show that it draws on that list, then reports the master values it lacks (the setup entry never reaches this screen)
and the values it has that the master does not know (a value with no setup behind it).

usage: python tools/flow-masters.py [master-name-part]      writes docs/flow-audit/masters.md
Masters live in docs/flow-audit/masters.json: {name: {source, label: regex, values: [[match words...]...], min: overlap}}
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"
FILTER_WORD = re.compile(r"^(all\b|any\b|select\b|choose\b|–|-|—|none\b|no change|not set|show all|\+ ?add|add new|other\b|others\b|either\b|everyone$|same\b|keep\b)", re.I)


def n(s):
    return re.sub(r"[^a-z0-9+&]+", " ", s.lower()).strip()


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    M = json.load(open(OUT / "masters.json", encoding="utf8"))
    P = json.load(open(OUT / "pages.json", encoding="utf8"))
    lines = ["# Setup master lists against every dropdown that should use them\n"]
    total = 0
    for name, m in M.items():
        if only and only.lower() not in name.lower():
            continue
        vals = m["values"]
        lab = re.compile(m["label"], re.I) if m.get("label") else None
        minov = m.get("min", 2)
        skip = re.compile(m["skip"], re.I) if m.get("skip") else None
        groups = collections.OrderedDict()
        for p in P:
            if p["code"] and any(p["code"].startswith(s) for s in m.get("source", [])):
                continue
            for f in p["fields"]:
                if f["type"] != "select" or not f["options"]:
                    continue
                opts = [o for o in f["options"] if o]
                nopts = [n(o) for o in opts]
                hit = set()
                for i, words in enumerate(vals):
                    for w in words:
                        w2 = n(w)
                        if any(o == w2 or o.startswith(w2 + " ") or o.endswith(" " + w2) or (" " + w2 + " ") in (" " + o + " ") for o in nopts):
                            hit.add(i)
                            break
                lab_ok = bool(lab and lab.search(re.sub(r"\s.*", "", f["label"]) if False else f["label"]))
                if len(hit) < minov and not (lab_ok and len(hit) >= 1):
                    continue
                if skip and skip.search(f["label"]):
                    continue
                missing = [vals[i][0] for i in range(len(vals)) if i not in hit]
                extras = []
                for o, no in zip(opts, nopts):
                    if FILTER_WORD.match(o):
                        continue
                    if not any(any(no == n(w) or no.startswith(n(w) + " ") or no.endswith(" " + n(w)) or (" " + n(w) + " ") in (" " + no + " ") for w in words) for words in vals):
                        extras.append(o)
                base = re.sub(r"-[a-z0-9]+\.html$", "", p["path"])
                key = (p["screen"], re.sub(r"\s+", " ", f["label"])[:40], tuple(missing), tuple(extras))
                g = groups.setdefault(key, {"n": 0, "pages": set(), "sheet": f["sheet"]})
                g["n"] += 1
                g["pages"].add(p["path"])
        lines.append(f"\n## {name} ({len(vals)} values; source {', '.join(m.get('source', []))})\n")
        ok = 0
        for (sc, label, miss, ext), g in sorted(groups.items()):
            if not miss and not ext:
                ok += 1
                continue
            total += 1
            lines.append(f"- `{sc}` **{label}** ({g['n']}×)" + (f" LACKS: {', '.join(miss)}" if miss else "") + (f" · NOT IN MASTER: {', '.join(ext)[:200]}" if ext else ""))
        lines.append(f"\n{ok} dropdown groups match the master in full.")
    (OUT / "masters.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines) if only else f"{total} dropdown groups differ from their master; see docs/flow-audit/masters.md")


if __name__ == "__main__":
    main()
