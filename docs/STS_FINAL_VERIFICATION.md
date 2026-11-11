# STS final verification (2026-11-02)

**Result: 9 / 9 Done** – 6 main screens, 1 pop-up (STS-P01, one sheet for a new item and one per item), 2 background processes shown as static equivalents (STS-X01 item validation, STS-X02 setup audit logger). No outputs or reports in this setup.

| Check | Result |
|---|---|
| `python tools/check-links.py` | 0 broken (after Stores & Inventory is built) |
| `python tools/check-anchors.py stores-setup` | 0 bad |
| `python tools/flow-check.py docs/checks/sts-flows.txt` | PASS (F1 setting up stores) |
| No `<script`, `on…=` or `javascript:` in `stores-setup/` | none |
| One `<h1>`, `<title>`, `data-screen` / `data-code` on every page; labels on every input | yes |
| Device audit (`node tools/overflow-audit.mjs`, 360 / 390 / 768 / 1024 / 1280 / 1440 / 1920 / 2560 px) | no page wider than the screen; wide grids scroll inside their box |
| Sidebar | "Stores Setup" in the Setup group of every page and in `js/core/nav.js` |

**Workflow:** F1 Setting up stores passed by clicking (categories → units → items → stores → levels → valuation).

**Static equivalents:** Excel import shows its result (rows added / skipped) as a toast with highlighted rows; item validation (STS-X01) shown as a result line in each item sheet and as an attention banner; valuation change warning shown with `:has()` when FIFO is chosen.

**Open links:** Stores & Inventory (ST-07), General Ledger Setup (ACS), Tax Setup (TXS).

Navigation map: `docs/STS_NAVIGATION_MAP.md` · Flow index: `docs/STS_FLOW_INDEX.md` · Demo data: `docs/STS_DEMO_DATA.md`.
