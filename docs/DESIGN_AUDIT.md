# Design audit – Front Desk, Front Desk Setup, common pages

> Status 2026-10-27. Automated: 426 page × width combinations (142 pages × 1440 / 1280 / 1024 px) opened in headless Chrome – no console errors, no page-level horizontal overflow (one FD-08 @1024 flag was a load-time flake; re-run clean). Manual review: screenshots of the main screens of Stages 3C–3E and the common pages at 1440 px, a sample at 1024 px. **Not yet done:** a side-by-side review of every one of the 142 pages (brief H1) – recommended before client sign-off.

## Issues found and fixed during the build
| Page | Issue | Fix |
|---|---|---|
| FD-14 | Table wider than the window, tall cells | Express merged into the Departure column, short sub-lines, icon-only secondary actions |
| All lists | Action buttons wrapped into a vertical stack in narrow cells (`.fo-act`) | `flex-wrap: nowrap` in `css/fd.css` |
| FD-15 step 2 | Balance value and its note overlapped | Note moved to the field hint |
| FD-18-3 / FD-18 | Buttons inside a read-only display field | Buttons placed above the fields |
| FD-17 | “Approve / reject” button cut off | Shorter label “Review” (title explains) |
| FD-21 | 11-step bar overlapped | Grid of 11 equal columns, status icon under the label |
| FD-21-11 | Finished state still showed “locked” panel and red steps | Separate done panel and green step bar |
| FD-01 | One payer name differed from the folio | Corrected to Ms Nandini Joshi, room 313 |
| All pages | Help box turned “FD-03 (steps 2–7)” into a broken link | Stamper links only the leading code |

## Known limits (static equivalents, see tracker Decisions)
Pages with one variant per in-house guest are large (≈ 1 MB). Wide tables scroll inside their own container at 1024 px. Calculations (balances, variances, countdowns) are pre-computed demo values.
