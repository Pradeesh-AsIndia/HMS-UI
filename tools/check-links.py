#!/usr/bin/env python3
"""Check that every internal link, stylesheet, script and image in the project's pages points at a file that exists.

Run it from anywhere:

    python tools/check-links.py

It reads each screen page (common/, reservation/, setup/, front-desk/, front-desk-setup/, housekeeping-setup/, dev-tools/ and the root
index.html), collects every `href`, `src` and `form action`, and checks the target on disk:

* a link ending in `/` must have an `index.html` in that folder,
* a link with `?query` or `#fragment` is checked without them,
* `http(s):`, `mailto:`, `tel:` and `data:` links are skipped.

Exit code 0 = everything resolves, 1 = at least one broken reference.
"""
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

PROJECT = Path(__file__).resolve().parent.parent
# every top-level folder that holds screens (new modules are picked up automatically)
SKIP = {"docs", "tools", "assets", "css", "js", "PMS_Claude_Code_Build_Prompts", "node_modules", "shots"}
PAGE_FOLDERS = tuple(sorted(d.name for d in PROJECT.iterdir() if d.is_dir() and not d.name.startswith(".") and d.name not in SKIP and any(d.rglob("index.html"))))
EXTERNAL = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:")

# `data-action="..."` is not a link, so the attribute name must not be preceded by a letter or a dash.
REFERENCE = re.compile(r'(?<![\w-])(href|src|action|formaction)="([^"]*)"')


def page_files():
    yield PROJECT / "index.html"
    for folder in PAGE_FOLDERS:
        yield from sorted((PROJECT / folder).rglob("*.html"))


def resolve(page: Path, url: str):
    """Return the file a reference points at, or None for references that need no check."""
    url = url.split("#")[0].split("?")[0]
    if not url or url.startswith(EXTERNAL):
        return None
    target = PROJECT / unquote(url[1:]) if url.startswith("/") else page.parent / unquote(url)
    return target / "index.html" if url.endswith("/") else target


def main() -> int:
    broken = Counter()
    pages = checked = 0
    for page in page_files():
        pages += 1
        text = page.read_text(encoding="utf-8")
        for attribute, url in REFERENCE.findall(text):
            target = resolve(page, url)
            if target is None:
                continue
            checked += 1
            if not target.is_file():
                broken[(page.relative_to(PROJECT).as_posix(), attribute, url)] += 1

    print(f"{pages} pages, {checked} references checked, {len(broken)} broken")
    for (page, attribute, url), count in sorted(broken.items())[:50]:
        print(f"  {page}: {attribute}=\"{url}\" ({count}x)")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
