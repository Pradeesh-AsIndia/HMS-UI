"""Do the documents and the pages agree? For every build tracker in docs/ (one row per screen, pop-up, tab,
output, report and background process of a module) check that its code appears in the pages as
data-code / data-screen (screens, tabs, pop-ups, outputs) or in a System note (background processes, X codes).

    python tools/doc-coverage.py          # summary per tracker + every missing code
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"docs", "PMS_Claude_Code_Build_Prompts", "tools", ".git"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    found = set()
    for p in ROOT.rglob("*.html"):
        if SKIP & set(p.relative_to(ROOT).parts):
            continue
        s = p.read_text(encoding="utf-8", errors="replace")
        found.update(re.findall(r'data-(?:code|screen|leads-to|opens)="([A-Z]{2,4}-[A-Z0-9]+(?:-[A-Za-z0-9]+)*)"', s))
        found.update(re.findall(r'\b([A-Z]{2,4}-X\d{2})\b', s))          # background processes named in System notes
        found.update(re.findall(r'id="([A-Z]{2,4}-[A-Z]?\d{2}[a-z0-9-]*)"', s))
    # the JavaScript screens of the Reservation phase (CM-01, CM-02, RSS-01, the shell) render their codes from script
    for p in (ROOT / "js").rglob("*.js"):
        found.update(re.findall(r"\b([A-Z]{2,4}-[A-Z0-9]+(?:-[0-9A-Z]+)*)\b", p.read_text(encoding="utf-8", errors="replace")))
    # the Front Desk build recorded where each background process shows its effect in this document
    processes = ROOT / "docs" / "FD_PROCESSES.md"
    if processes.exists():
        found.update(re.findall(r"^\|\s*([A-Z]{2,4}-X\d{2})\s*\|.*\|\s*Done\s*\|", processes.read_text(encoding="utf-8"), re.M))
    total = missing_total = 0
    for t in sorted((ROOT / "docs").glob("*BUILD_TRACKER.md")):
        # the code is the first cell that looks like one (FD rows start with a number and a part letter)
        rows = re.findall(r"^\|(?:[^|\n]*\|){0,2}?\s*([A-Z]{2,4}-[A-Z0-9]+(?:-[0-9A-Z]+)*)\s*\|", t.read_text(encoding="utf-8", errors="replace"), re.M)
        codes = sorted(set(rows))
        missing = [c for c in codes if c not in found and not any(f.startswith(c + "-") for f in found)]
        total += len(codes)
        missing_total += len(missing)
        print(f"{t.name:34} {len(codes):4} codes · {len(missing)} not found" + (f": {', '.join(missing[:12])}{' …' if len(missing) > 12 else ''}" if missing else ""))
    print(f"\nall trackers: {total} codes, {missing_total} not found in the pages")


if __name__ == "__main__":
    main()
