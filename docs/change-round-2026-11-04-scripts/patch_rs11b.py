"""RS-11, second pass: 4 columns (Night with room + season under it, Rate, GST, Night total)."""
import re
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
PAGE = ROOT / "reservation/rs-11-confirmation-and-voucher/index.html"
CSS = ROOT / "reservation/rs-11-confirmation-and-voucher/rs-11-confirmation-and-voucher.css"
src = open(PAGE, encoding="utf-8", newline="").read()
count = 0


def fix_block(m):
    global count
    b = m.group(0)
    b = b.replace('<th scope="col">Room</th>', "").replace('<th scope="col">Season · plan</th>', "")

    def fix_row(r):
        tds = re.findall(r"<td\b[^>]*>.*?</td>", r.group(0), re.S)
        if len(tds) != 6:
            return r.group(0)
        txt = lambda c: re.sub(r"<[^>]+>", "", c).strip()
        first = tds[0].replace("</td>", f'<small class="rs11-sub">{txt(tds[1])} · {txt(tds[2])}</small></td>')
        return r.group(0).replace(tds[0] + tds[1] + tds[2], first)

    b = re.sub(r"<tr>.*?</tr>", fix_row, b, flags=re.S)
    b = b.replace('colspan="3"', 'colspan="1"').replace('colspan="5"', 'colspan="3"')
    count += 1
    return b


new = re.sub(r'<div class="rs11-nights" data-code="RS-11-nights">.*?</table>', fix_block, src, flags=re.S)
PAGE.write_text(new, encoding="utf-8", newline="")
with open(CSS, "a", encoding="utf-8", newline="") as f:
    f.write(".rs11-sub { display: block; color: var(--ink-3); font-size: 12px; white-space: normal; }\n"
            ".rs11-nights td.dt__td--right { white-space: nowrap; }\n")
print("blocks", count, "6-cell rows left", len(re.findall(r'data-label="Season · plan"', new)))
