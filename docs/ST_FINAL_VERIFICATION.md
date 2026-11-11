# ST final verification (2026-11-02)

**Result: 26 / 26 Done** – 10 main screens, 2 pop-ups (ST-P01, ST-P02 – one ledger per stock line), 4 background processes as static equivalents, 3 outputs (one print page per GRN, issue and return note) and 7 reports. Also built: a document page for every stores document (ST-09), GRN forms and issue forms for the open POs and approved requisitions.

| Check | Result |
|---|---|
| `python tools/check-links.py` | 0 broken |
| `python tools/check-anchors.py stores-and-inventory` | 0 bad |
| `python tools/flow-check.py docs/checks/st-flows.txt` | 17 / 17 PASS |
| No `<script`, `on…=` or `javascript:` in `stores-and-inventory/` | none |
| Device audit (`node tools/overflow-audit.mjs`, 360 / 390 / 768 / 1024 / 1280 / 1440 / 1920 / 2560 px, 33 pages) | no page wider than the screen; wide grids scroll inside their box |
| Sidebar | "Stores" group (10 items) on every page and in `js/core/nav.js` |
| Figures | GRN totals = PO totals (PO-2026-00296, 00302, 00304, 00306 …); stock roll-forward adds up; journal Dr = Cr |

**Static equivalents:** signature capture, valuation and reorder / expiry processes, month-end poster, approval by the HOD / Cost Controller (shown as after-states and banners).

**Open links:** Payables (FN), Cost Control (CC), General Ledger (AC).

Navigation map: `docs/ST_NAVIGATION_MAP.md` · Flow index: `docs/ST_FLOW_INDEX.md` · Demo data: `docs/ST_DEMO_DATA.md`.
