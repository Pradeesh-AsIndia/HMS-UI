# OW final verification – Owner App & Multi-property (2026-11-03)

| Type | Built | Verified |
|---|---|---|
| Main screens | 9 (OW-01 … 09) | 9 |
| Background processes (static equivalents) | 4 (OW-X01 … X04) | 4 |
| Outputs and reports | 6 (OW-O01, OW-R01 … R05) | 6 |

- Static checks: `tools/check-links.py` 0 broken (1,421 pages); `tools/check-anchors.py owner-app-and-multi-property` 0 bad; no `<script>` except the shared theme scripts; one `<h1>` and a `data-code` on every page.
- Workflows: `docs/checks/ow-flows.txt` 17 / 17 PASS; approve, reject / ask, comment, download, export, hotel switch, ranking and view switch checked in the browser.
- Responsive: overflow audit 360 – 2560 px (8 sizes) 0 problems; phone checked at 375 px in the browser; report papers widen to 1,180 px and print A4 landscape.
- Theme: `theme-audit pages` (1366 / 1100, horizontal menu) and `themes` (all presets) 0 problems; new dark banners registered in theme.css.
- Data: Kochi equals AN-03, MS-05, RV-02, FN-01 / FN-09, BQ-04, DA-03; group totals are sums of the hotel rows.
- Decisions: docs/OW_BUILD_TRACKER.md. Navigation map: docs/OW_NAVIGATION_MAP.md.
