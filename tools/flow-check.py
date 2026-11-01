#!/usr/bin/env python3
"""Checks workflow click paths: every step must be reachable by a link on the previous step's page,
and every '#fragment' must exist as an id on the target page.

usage: python tools/flow-check.py docs/checks/<code>-flows.txt

Flow file format (one workflow per line, '#' starts a comment line):
    F1 Guest laundry: /laundry/la-02-guest-laundry-orders/ -> #la-p01 -> /laundry/la-02-guest-laundry-orders/#received-008
A step that starts with '#' stays on the page of the previous step. A step written as '~/path/' is
checked to exist but is not required to be linked from the previous step (a step done on another device or by the system).
"""
import re, sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
_cache = {}


def page(path):
    if path not in _cache:
        f = ROOT / path.strip("/") if path.endswith(".html") else ROOT / path.strip("/") / "index.html"
        _cache[path] = f.read_text(encoding="utf-8") if f.exists() else None
    return _cache[path]


def main():
    spec = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    bad = 0
    for line in spec.splitlines():
        if not line.strip() or line.lstrip().startswith("#") and not re.match(r"\s*#\S+\s*->", line):
            continue
        name, _, steps = line.partition(":")
        steps = [s.strip() for s in steps.split("->")]
        cur, problems = None, []
        for i, st in enumerate(steps):
            loose = st.startswith("~")
            st = st.lstrip("~")
            path, _, frag = st.partition("#")
            if not path:
                path = cur
            html = page(path)
            if html is None:
                problems.append(f"step {i+1}: page {path} missing")
                cur = path
                continue
            if frag and not re.search(rf'id="{re.escape(frag)}"', html):
                problems.append(f"step {i+1}: #{frag} not found on {path}")
            if cur and not loose and i:
                prev = page(cur) or ""
                target = (path if path != cur else "") + (f"#{frag}" if frag else "")
                full = path + (f"#{frag}" if frag else "")
                if not any(f'{attr}="{t}"' in prev for attr in ("href", "formaction", "action") for t in (target, full)):
                    problems.append(f"step {i+1}: no link to {target} on {cur}")
            cur = path
        print(("PASS " if not problems else "FAIL ") + name.strip() + f" ({len(steps)} steps)")
        for p in problems:
            print("   - " + p)
        bad += bool(problems)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
