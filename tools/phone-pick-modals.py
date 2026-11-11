"""tools/phone-pick-modals.py <listfile> <count> – writes a list of pop-up URLs (page#id) for tools/phone-shots.mjs:
count pop-ups spread over all pages that have a .modal (or drawer) opened through its #id."""
import re, sys
from pathlib import Path

root = Path(".")
skip = {"docs", "tools", "dev-tools", "assets", "css", "js", "PMS_Claude_Code_Build_Prompts"}
out_file, count = sys.argv[1], int(sys.argv[2])
items = []
for p in sorted(root.rglob("index.html")):
    if p.relative_to(root).parts[0] in skip:
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    ids = re.findall(r'<(?:div|aside|section|dialog)[^>]*class="[^"]*\b(?:modal|drawer|offcanvas)\b[^"]*"[^>]*\bid="([^"]+)"', s)
    ids += re.findall(r'<(?:div|aside|section|dialog)[^>]*\bid="([^"]+)"[^>]*class="[^"]*\b(?:modal|drawer|offcanvas)\b[^"]*"', s)
    if ids:
        url = "/" + str(p.parent.relative_to(root)).replace("\\", "/") + "/"
        items.append((url, ids[0], len(ids)))
step = max(1, len(items) / count)
pick = [items[int(i * step)] for i in range(min(count, len(items)))]
Path(out_file).write_text("\n".join(f"{u}#{i}" for u, i, n in pick), encoding="utf-8")
print(len(items), "pages with pop-ups;", len(pick), "picked")
