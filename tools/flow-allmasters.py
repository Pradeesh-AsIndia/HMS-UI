#!/usr/bin/env python3
"""Dead-end audit: every table of every setup screen is taken as a master list and compared with every dropdown.
Reports  A) dropdowns that lack a master value or hold a value the master does not know
         B) setup records that no other screen mentions (a record that goes nowhere)
usage: python tools/flow-allmasters.py    writes docs/flow-audit/allmasters.md and unused-records.md
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/flow-audit"
P = json.load(open(OUT / "pages.json", encoding="utf8"))
SET = {p["module"] for p in P if p["module"].endswith("-setup") or p["module"] in ("setup", "property-administration", "integrations", "user-and-access-management", "system-and-audit")}
FILT = re.compile(r"^(all\b|any\b|select\b|choose\b|–|-|—|none\b|no change|not set|show all|\+ ?add|add new|other\b|others\b|either\b|no \w+|keep\b|same\b)", re.I)
BADLIST = re.compile(r"^(date|when|month|day|from|to|time|no\.?|#|step|row|field|setting|check|scenario|who|what|old|user|screen)\b", re.I)


def n(s):
    return re.sub(r"[^a-z0-9&+]+", " ", s.lower()).strip()


def core(o):
    """option text without code or trailing detail"""
    parts = re.split(r"\s+[·–—-]\s+|\s*\(", o)
    return {n(x) for x in parts[:2] if len(n(x)) > 1} | {n(o)}


lists = []
for p in P:
    if p["module"] not in SET or re.search(r"-o0\d|-r\d\d", p["screen"]):
        continue
    for t in p["tables"]:
        if t["rows"] < 3 or not t["headers"]:
            continue
        h0 = re.sub(r"^(.+) \1$", r"\1", t["headers"][0])
        if BADLIST.match(h0) or not h0:
            continue
        vals = []
        for r in t["cells"]:
            if not r or not r[0] or re.match(r"^(total|₹|\d+$)", r[0], re.I) or len(r[0]) > 70:
                continue
            words = core(r[0])
            words |= {" ".join(n(r[0]).split()[:k]) for k in (1, 2, 3)} if False else set()
            vals.append((r[0], words))
        if 3 <= len(vals) <= 80:
            lists.append({"code": p["code"], "screen": p["screen"], "head": h0, "vals": vals, "text": n(" ".join(v[0] for v in vals))})
# dedupe identical lists (one per page variant)
seen = set()
uniq = []
for l in lists:
    k = (l["code"], l["head"], l["text"][:200])
    if k not in seen:
        seen.add(k)
        uniq.append(l)
print(len(uniq), "master lists")
res = collections.OrderedDict()
for p in P:
    for f in p["fields"]:
        if f["type"] != "select" or len(f["options"]) < 3:
            continue
        opts = [o for o in f["options"] if o and not FILT.match(o)]
        if len(opts) < 2:
            continue
        ncore = [core(o) for o in opts]
        best = None
        for l in uniq:
            if l["screen"] == p["screen"]:
                continue
            hit_o = sum(1 for c in ncore if any(c & w or any(a in b.split() and False for a in c for b in w) for _, w in l["vals"]))
            if hit_o < 2:
                continue
            frac = hit_o / len(opts)
            if frac < 0.6:
                continue
            score = (frac, hit_o / len(l["vals"]))
            if not best or score > best[0]:
                best = (score, l)
        if not best:
            continue
        l = best[1]
        miss = [v for v, w in l["vals"] if not any(c & w for c in ncore)]
        extra = [o for o, c in zip(opts, ncore) if not any(c & w for _, w in l["vals"])]
        if not miss and not extra:
            continue
        key = (p["module"], p["screen"], re.sub(r"\s+(All|ALL|Any)\b.*", "", f["label"])[:40], l["code"], l["head"][:24])
        g = res.setdefault(key, {"miss": miss, "extra": extra, "n": 0})
        g["n"] += 1
lines = ["# Every setup table against every dropdown\n", "module | screen | dropdown | master | lacks | not in master\n"]
cnt = collections.Counter()
for (m, s, lab, code, h), g in res.items():
    cnt[m] += 1
    lines.append(f"{s[:30]} | {lab} ({g['n']}×) | {code} {h} | LACKS {', '.join(g['miss'])[:170]} | EXTRA {', '.join(g['extra'])[:120]}")
(OUT / "allmasters.md").write_text("\n".join(lines), encoding="utf-8")
print(len(res), "dropdown groups differ", cnt.most_common())
# ---- records nobody uses
corp = collections.defaultdict(str)
for p in P:
    if p["module"] not in SET:
        corp[p["module"]] += " " + n(p["text"] + " " + " ".join(o for f in p["fields"] for o in f["options"]))
allop = " ".join(corp.values())
un = []
for l in uniq:
    for v, w in l["vals"]:
        nv = n(v).split()
        probes = {" ".join(nv[:k]) for k in (2, 3) if len(nv) >= k}
        probes |= {n(c) for c in re.findall(r"[A-Z]{2,}[- ]?[A-Z0-9-]*\d+", v)} | {x for x in w if len(x) > 2}
        if not any(f" {x} " in f" {allop} " for x in probes):
            un.append(f"{l['code']} | {l['head'][:28]} | {v[:60]}")
un = list(dict.fromkeys(un))
(OUT / "unused-records.md").write_text("\n".join(un), encoding="utf-8")
print(len(un), "setup records no operating screen mentions")
