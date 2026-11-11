"""tools/flaw-summary.py <phone-flaws.json> [kinds…] – groups the findings of tools/phone-flaws.mjs by kind and element,
with the number of pages, one example page and the text. Ignores the 'gap' and 'overlap' kinds unless named."""
import json, sys
from collections import Counter, defaultdict

d = json.load(open(sys.argv[1], encoding="utf-8"))
want = sys.argv[2:] or ["wordsplit", "labelwrap", "btnoverflow", "narrow", "stacked", "tiny", "offscreen", "clipped", "pagewidth"]
by = defaultdict(lambda: defaultdict(set)); ex = {}; kinds = Counter()
for r in d["results"]:
    for f in r.get("flaws", []):
        if f["k"] not in want:
            continue
        if f["k"] == "clipped" and "modal" in f["s"]:
            continue
        if f["state"].startswith("#") is False and f["state"] == "details-open" and False:
            continue
        by[f["k"]][f["s"]].add(r["page"]); ex[(f["k"], f["s"])] = (f["t"][:34], f["d"], f["state"]); kinds[f["k"]] += 1
print(d["pages"], "pages,", d["problems"], "with findings;", dict(kinds))
for k in want:
    if not by[k]:
        continue
    print("=====", k)
    for s, l in sorted(by[k].items(), key=lambda x: -len(x[1]))[:int(__import__("os").environ.get("TOP", "25"))]:
        print(len(l), s, "|", sorted(l)[0], "|", ex[(k, s)])
