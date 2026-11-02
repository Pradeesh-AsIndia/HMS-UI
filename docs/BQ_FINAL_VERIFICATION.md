# BQ final verification (2026-11-02)

38 / 38 Done – 9 screens, 6 tabs, 5 pop-ups, 5 background processes (static), 5 outputs, 8 reports. 0 broken links, 0 bad anchors, 0 `<script`. F1 – F4 PASS. Phone / tablet audit at 390, 768 and 1024 px. Navigation map `docs/BQ_NAVIGATION_MAP.md`.

## Phone, tablet and laptop (2026-11-02)

- Device audit: every BQ page, the five pop-ups, plus the BQS and Kitchen Display pages (60 pages) loaded in frames of 390, 768 and 1024 px wide (headless Chrome); for each, every element inside `main` (or the open pop-up) is checked for running past the screen edge outside its own scroll box (the page body's sideways clipping does not count as a scroll box). Result: 0 findings at all three widths. A control run with a deliberately wrong frame width reported the overflow, so the check does detect it.
- Visual check in the browser pane at 375 × 812 (phone) and 768 × 1024 (tablet): BQ-03 diary scrolls sideways with the venue column fixed; BQ-05 header folds behind “Edit event details and contacts”; BQ-07 event-day sheet one column with a full-width Close function button; tab strips scroll sideways.
- Laptop (1280 px): BQ-01, 02 + BQ-P02, 03, 04, 05, 06, 08 screenshots reviewed. Note: headless Chrome cannot render a window narrower than about 500 px, so phone screenshots must come from the browser pane or the frame audit, not `--window-size=390`.
