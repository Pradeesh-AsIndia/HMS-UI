"""Readability check of the project's own code (CSS, JavaScript and the tools).

Lists, per file type:
  * files without an opening comment that says what the file is for,
  * very long lines (over 220 characters) – usually generated rule lists that are hard to read,
  * leftover debugging (console.log, debugger) and TODO / FIXME notes,
  * empty CSS rules.

    python tools/code-audit.py            # summary
    python tools/code-audit.py --list     # every finding
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"docs", "PMS_Claude_Code_Build_Prompts", ".git", "node_modules"}
LONG = 220


def files(ext):
    for p in ROOT.rglob(f"*.{ext}"):
        if not SKIP_DIRS & set(p.relative_to(ROOT).parts):
            yield p


def has_header(text, ext):
    head = text.lstrip()[:400]
    if ext == "css":
        return head.startswith("/*")
    if ext in ("js", "mjs"):
        return head.startswith(("/*", "//"))
    if ext == "py":
        return head.startswith(('"""', "#"))
    return True


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    show = "--list" in sys.argv
    totals = {}
    for ext in ("css", "js", "mjs", "py"):
        no_head, long_lines, debug, empty = [], [], [], []
        n = 0
        for p in files(ext):
            n += 1
            text = p.read_text(encoding="utf-8", errors="replace")
            rel = p.relative_to(ROOT).as_posix()
            if not has_header(text, ext):
                no_head.append(rel)
            k = sum(1 for line in text.splitlines() if len(line) > LONG)
            if k:
                long_lines.append(f"{rel} ({k})")
            if ext in ("js", "mjs") and re.search(r"\bconsole\.log\(|\bdebugger\b", text) and "tools/" not in rel and "dev-tools/" not in rel:
                debug.append(rel)
            if re.search(r"\b(TODO|FIXME)\b", text) and p.name != "code-audit.py":
                debug.append(rel + " (TODO)")
            if ext == "css" and re.search(r"\{\s*\}", text):
                empty.append(rel)
        totals[ext] = (n, no_head, long_lines, debug, empty)
    for ext, (n, no_head, long_lines, debug, empty) in totals.items():
        print(f"{ext}: {n} files · {len(no_head)} without an opening comment · {len(long_lines)} with lines over {LONG} characters · "
              f"{len(debug)} with debug / TODO · {len(empty)} with empty rules")
        if show:
            for title, items in (("no opening comment", no_head), ("long lines", long_lines), ("debug / TODO", debug), ("empty rules", empty)):
                for i in items:
                    print(f"   {title}: {i}")


if __name__ == "__main__":
    main()
