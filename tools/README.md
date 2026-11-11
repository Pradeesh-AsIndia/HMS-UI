# tools/

Small maintenance scripts. None of them is needed to run the app.

| Script | Purpose |
|---|---|
| `nav-map.py` | `python tools/nav-map.py <folder> <CODE> "<name>"` writes `docs/<CODE>_NAVIGATION_MAP.md` (every link / trigger / submit inside `<main>` of each page). |
| `flow-check.py` | `python tools/flow-check.py docs/checks/<code>-flows.txt` checks workflow click paths: each step linked from the previous page, each `#after-state` present. |
| `design-audit.mjs` | `node tools/design-audit.mjs <base-url> 1440x900 8 out.json [pathPrefix]` – every page with every tab, add panel and pop-up open: clipped text, cut field values, boxes touching, tight panels, half-empty strips, split fields, cut outlines, lone form fields. Use with `fast-serve.mjs` (`python -m http.server` falls behind and pages load unstyled). |
| `add-option-scan.mjs` | `node tools/add-option-scan.mjs <base-url> out.json setup` – every list and whether a way to add an entry sits with it. |
| `overflow-audit.mjs` | `node tools/overflow-audit.mjs <base-url> <pages.txt> <WxH,WxH,…> [parallel]` – headless Chrome over many pages and screen sizes; lists any text that sticks out past the right edge (phone / tablet / laptop / large-monitor check). |
| `check-links.py` | Verifies that every `href`, `src` and form `action` in every page points at an existing file. Run it after moving or renaming a screen. |
| `theme-audit.mjs` | `node tools/theme-audit.mjs menus / bar / pages / themes / studio / shot / eval <base-url> …` – headless Chrome checks of the horizontal menu (every panel at every size, bar fit, all pages in horizontal mode), every colour preset, and a functional test of the Theme Studio. See `docs/THEME.md`. |
| `add-theme.py` | Adds the theme layer (boot script, `theme.css`, Theme Studio script) to every page; idempotent – run after adding pages. |
| `add-responsive.py` | Adds `responsive.css` and the slide-in menu markup to new pages; idempotent. |
| `add-table-sort.py` | Makes listing tables sortable without script (`--refresh` after editing a table's rows). |
| `add-mobile-cards.py` | Prepares every table for the phone card view (column names on the cells, "More details" switch). Run after `add-table-sort.py`; `--refresh` rebuilds a page. See `docs/RESPONSIVE.md`. |
| `phone-audit.mjs` | `node tools/phone-audit.mjs http://127.0.0.1:5501 390x844 8` – every page at phone width: page wider than the screen, boxes that scroll sideways, tables still shown as tables. |
| `code-audit.py` | Readability check: files without an opening comment, very long lines, leftover debugging, empty CSS rules. |
| `flow-extract.py`, `flow-verify.py`, `flow-masters.py`, `flow-reverse.py`, `flow-allmasters.py`, `flow-deadends.py`, `flow-setup-fields.py` | Dead-end audit: index all pages, check each setup field has its place, compare dropdowns with setup lists, find options with no setup source, dead clicks. See `docs/flow-audit/`. |
| `doc-coverage.py` | Checks that every code in every build tracker (screens, tabs, pop-ups, outputs, reports, background processes) exists in the pages. |
| `build-progress.py` | Ticks `PMS_Claude_Code_Build_Prompts/BUILD_PROGRESS.md` from the trackers. |
| `check-anchors.py`, `check-housekeeping.py` | Every `#fragment` link has its target; Housekeeping page structure check. |
| `contrast-scan.js`, `dark-scan.js`, `hero-scan.js` | Browser snippets run by `theme-audit.mjs`. |

## Retired scripts

Removed from this folder on 2026-11-04 and kept in `../live screens_ARCHIVE/tools-retired-2026-11-04/`. Their one-time work is already in the pages, and new pages copied from an existing page inherit it.

| Script | Why it was retired |
|---|---|
| `remove-topbar-items.py` | Removed the "Open · Counter 1" link and the Reservation Setup "+ New" button. Finds nothing left to remove. |
| `add-reservation-nav.py` | Added the RS-25, RS-26 and RS-27 sidebar items. Every page already has them. |
| `card-pairs.py` | Corrected old `data-w` marks. `add-mobile-cards.py` now applies the same rule when it marks a table. |

## Earlier page generators

Until 2026-10-28 the pages were produced by Python generators (`docs/tools/…`) and a Node "stamper" that wrapped each
page body in the sidebar, top bar and head. They have been retired: **the HTML files in the screen folders are now the
source of truth and are edited directly.** The old generators, their input fragments (`static-src/`) and the screenshots
they produced were moved out of the project to `../live screens_ARCHIVE/`. They still describe the old flat file layout
(`reservation/rs-05-new-reservation.html`), so running them would recreate the old structure – do not.

## Page builder kits

Every module was first written with a small Python kit (one per module, e.g. `ad-builders-2026-11-03/`) kept **outside** the project in `../live screens_ARCHIVE/`. The HTML in the project is the source of truth; never re-run a kit over pages edited afterwards.
