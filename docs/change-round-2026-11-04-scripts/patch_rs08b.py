"""RS-08 extend panel, second pass: only the first card sits beside "Changes"; the rate table and
the guests card take the full width (8 columns do not fit next to the side panel at 1280 px)."""
import re
from pathlib import Path

P = Path(r"D:\PMS (OR) HMS\live screens\reservation\rs-08-modify-reservation\index.html")
src = open(P, encoding="utf-8", newline="").read()
pat = re.compile(
    r'(<form class="rs08x stack".*?)<div class="s-split">\s*<div class="stack">\s*(<section class="card">.*?</section>)\s*'
    r'(<section class="card">.*?)\s*</div>\s*(<aside class="card rs08-chg" data-code="RS-08-X-C".*?</aside>)\s*</div>\s*</form>',
    re.S)
new, n = pat.subn(lambda m: (m.group(1) + '<div class="s-split"><div class="stack">' + m.group(2) + '</div>' + m.group(4)
                             + '</div>' + m.group(3) + '</form>'), src)
print("moved", n)
P.write_text(new, encoding="utf-8", newline="")
