# Final verification – Front Desk build (2026-10-27)

| Item | Result |
|---|---|
| Tracker rows | **346 of 346 Done** (71 main screens; sub-screens, pop-ups, outputs, 31 processes with a static effect) – `docs/SCREEN_COVERAGE.md` |
| Static check (`check.py`) | 142 Front Desk pages: 0 failures, 0 open links; no `<script>` / `on*` / `javascript:`; sidebar identical; every tracker code present as `data-code` |
| `check.py --all` | 2 known scripts (CM-02 search, RSS-01 – existing JavaScript pages, user decision); 10 placeholders on old Reservation Setup pages (earlier phase) |
| Browser check (`cdp-check.mjs`) | 426 combinations (142 pages × 3 widths): no console errors, no overflow |
| Journeys (`journeys.mjs`) | All 13 Part G journeys driven in headless Chrome: 70 steps, 0 problems – `docs/checks/journeys.md` |
| Cross-module links (C3) | RS-01 tiles → FD-02 / FD-14 / FD-07, RS-07 → FD-03 / FD-08 / FD-15, RS-10 → FD-35 |
| Deliverables | `docs/NAVIGATION_MAP.md`, `site-map.html` (linked from CM-04), `docs/FLOW_INDEX.md`, `docs/SCREEN_COVERAGE.md`, `docs/DESIGN_AUDIT.md` |

## Not done – required before saying “complete” (brief final gate)
1. A person looking through the journeys on screen (the automated run checks flow and content, not appearance).
2. Design review of every page side by side (`docs/DESIGN_AUDIT.md`).
3. Line-by-line re-read of the specification against each screen (fields were taken from the spec per screen; a second full pass was not done).

How to run: serve the folder on http://localhost:5500; `sh docs/tools/fd/rebuild-fd.sh`; `python docs/tools/fd/check.py`; `node docs/tools/fd/cdp-check.mjs`; `python docs/tools/fd/deliverables.py`.
