#!/usr/bin/env python3
"""Dead-end audit, step 2: for each setup module, lists every distinct field of every screen and how far
its label travels: on which other pages of the same module, of the paired operating module, and of other modules.

usage: python tools/flow-setup-fields.py setup [front-desk-setup ...]   writes docs/flow-audit/fields-<module>.md
Run tools/flow-extract.py first.
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"
STOP = set("the a an of for to and or in on at by is are per each any all this that with from it as be if no not yes after before when use used new add name code type".split())
GENERIC = {"search", "menu", "show", "filter", "from", "to", "status", "show filters", "name", "code", "notes", "remarks", "description", "active", "search", "format", "columns"}


def key(label):
    l = re.sub(r"\(.*?\)", " ", label.lower())
    l = re.sub(r"[*:₹%]", " ", l)
    return re.sub(r"\s+", " ", l).strip()


def toks(label):
    return [t for t in re.findall(r"[a-z0-9]+", key(label)) if t not in STOP and len(t) > 1]


def main():
    P = json.load(open(OUT / "pages.json", encoding="utf8"))
    # one search corpus per page
    corpus = []
    for p in P:
        labels = " | ".join(f["label"] for f in p["fields"])
        heads = " | ".join(h for t in p["tables"] for h in t["headers"])
        corpus.append((p, (labels + " | " + heads + " | " + p["text"]).lower()))
    for mod in sys.argv[1:]:
        lines = [f"# Setup fields of `{mod}` and how far each label travels\n"]
        screens = collections.OrderedDict()
        for p in P:
            if p["module"] == mod:
                screens.setdefault(p["screen"], []).append(p)
        for sc, ps in screens.items():
            lines.append(f"\n## {sc}\n")
            seen = collections.OrderedDict()
            for p in ps:
                for f in p["fields"]:
                    k = key(f["label"])
                    if not k or k in GENERIC or f["type"] == "search":
                        continue
                    e = seen.setdefault(k, {"label": f["label"], "type": f["type"], "n": 0, "opts": collections.OrderedDict(), "val": f["value"]})
                    e["n"] += 1
                    for o in f["options"]:
                        e["opts"][o] = 1
            hdr = collections.OrderedDict()
            for p in ps:
                for t in p["tables"]:
                    for h in t["headers"]:
                        if h:
                            hdr[h] = 1
            if hdr:
                lines.append("Table columns: " + "; ".join(list(hdr)[:60]) + "\n")
            for k, e in seen.items():
                want = re.sub(r"\s+", " ", k)
                own, other = 0, collections.Counter()
                for p, c in corpus:
                    if p["screen"] == sc and p["module"] == mod:
                        continue
                    if want in c:
                        other[p["module"]] += 1
                ext = ", ".join(f"{m}:{n}" for m, n in other.most_common(6))
                o = " / ".join(list(e["opts"])[:10])
                lines.append(f"- **{e['label'][:70]}** [{e['type']}]" + (f" = {e['val'][:30]}" if e["val"] else "") + (f" {{{o[:150]}}}" if o else "") + f" → {ext or 'NOWHERE'}")
        (OUT / f"fields-{mod}.md").write_text("\n".join(lines), encoding="utf-8")
        print(mod, sum(1 for l in lines if l.startswith("- ")), "fields;", sum(1 for l in lines if l.endswith("NOWHERE")), "label found nowhere else")


if __name__ == "__main__":
    main()
