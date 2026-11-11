#!/usr/bin/env python3
"""tools/add-phone-dropdowns.py - a rail of "what to show" chips becomes a dropdown on a phone.

A chip cloud such as the sheet picker of HKS-O02 ("Standard room departure v2 | Standard room stayover v1 | ...")
is a long wrapping mess on a phone. This script puts, in front of such a rail, an HTML-only popover:

    <div class="dd-m"><button class="dd-btn" popovertarget="dd-x">Choose the sheet to print</button>
                     <div class="dd-list" popover id="dd-x"> ... a copy of the chips ... </div></div>
    <nav class="hks-views"> ... the chips (unchanged) ... </nav>

The dropdown (.dd-m) is hidden on laptops and tablets; on a phone it replaces the chip rail, the list opens as a
panel and closes when the user taps outside it. The chips of the laptop view are not touched.

    python tools/add-phone-dropdowns.py          (safe to run again)
"""
import glob
import re
import sys

RAILS = ('hks-views',)
PAT = re.compile(r'<(nav|div)\b([^>]*class="(?:%s)(?: [^"]*)?"[^>]*)>(.*?)</\1>' % '|'.join(RAILS), re.S)
IDS = re.compile(r'\s+(?:id|data-leads-to)="[^"]*"')


def process(path):
    t = open(path, encoding='utf-8', newline='').read()
    if not any(r in t for r in RAILS) or 'class="dd-m' in t:
        return False
    n = [0]

    def fix(m):
        attrs, inner = m.group(2), m.group(3)
        if inner.count('<a ') < 4:          # two or three views stay as they are
            return m.group(0)
        n[0] += 1
        label = re.search(r'aria-label="([^"]*)"', attrs)
        text = label.group(1) if label else 'Choose a view'
        ident = 'dd-%s-%d' % (re.sub(r'[^a-z0-9]+', '-', path.lower())[-24:].strip('-'), n[0])
        copy = IDS.sub('', inner)
        return ('<div class="dd-m no-print"><button class="dd-btn" type="button" popovertarget="%s">%s</button>'
                '<div class="dd-list" popover id="%s">%s</div></div>%s' % (ident, text, ident, copy, m.group(0)))

    out = PAT.sub(fix, t)
    if out != t:
        open(path, 'w', encoding='utf-8', newline='').write(out)
        return True
    return False


def main():
    pages = sys.argv[1:] or [p for p in glob.glob('./**/index.html', recursive=True)
                             if not re.match(r'.[\\/](docs|node_modules|\.git)[\\/]', p)]
    n = sum(process(p) for p in pages)
    print('pages changed:', n)


if __name__ == '__main__':
    main()
