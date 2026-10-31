# tools/

Small maintenance scripts. None of them is needed to run the app.

| Script | Purpose |
|---|---|
| `nav-map.py` | `python tools/nav-map.py <folder> <CODE> "<name>"` writes `docs/<CODE>_NAVIGATION_MAP.md` (every link / trigger / submit inside `<main>` of each page). |
| `flow-check.py` | `python tools/flow-check.py docs/checks/<code>-flows.txt` checks workflow click paths: each step linked from the previous page, each `#after-state` present. |
| `check-links.py` | Verifies that every `href`, `src` and form `action` in every page points at an existing file. Run it after moving or renaming a screen. |

## Earlier page generators

Until 2026-10-28 the pages were produced by Python generators (`docs/tools/…`) and a Node "stamper" that wrapped each
page body in the sidebar, top bar and head. They have been retired: **the HTML files in the screen folders are now the
source of truth and are edited directly.** The old generators, their input fragments (`static-src/`) and the screenshots
they produced were moved out of the project to `../live screens_ARCHIVE/`. They still describe the old flat file layout
(`reservation/rs-05-new-reservation.html`), so running them would recreate the old structure – do not.

## Housekeeping Setup helper (2026-10-28)

`hks/hks_lib.py` wraps the app shell (sidebar, top bar, breadcrumb, closing tags – copied from the FDS-01 page) around the body of a **new** Housekeeping Setup page and writes it to `housekeeping-setup/<folder>/index.html`. Use it only to create a page; after that the page is edited by hand – never re-run it over an existing page. `href(code)` returns the real page when its folder exists, otherwise the static placeholder `/housekeeping-setup/coming-next/#CODE`.
