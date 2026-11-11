# PRS final verification (2026-11-02)

**Result: 8 / 8 Done** – 5 main screens, 1 pop-up (PRS-P01, one sheet for a new vendor and one per vendor), 2 background processes shown as static equivalents (PRS-X01 GSTIN / PAN validation, PRS-X02 setup audit logger). No outputs or reports in this setup.

| Check | Result |
|---|---|
| `python tools/check-links.py` | 0 broken |
| `python tools/check-anchors.py purchase-setup` | 0 bad |
| `python tools/flow-check.py docs/checks/prs-flows.txt` | 10 / 10 PASS (F1 vendor onboarding, F2 setup chain) |
| No `<script`, `on…=` or `javascript:` in `purchase-setup/` | none |
| One `<h1>`, `<title>`, `data-screen` / `data-code` on every page; labels on every input | yes |
| Device audit (iframes at 390 / 768 / 1024 / 1280 px) | no page wider than the screen, nothing cut at the edge; wide grids scroll inside their box |
| Laptop view | PRS-01 list fits 1280 px without sideways scrolling |
| Sidebar | "Purchase Setup" in the Setup group of every page (602 pages) and in `js/core/nav.js` |

**Workflows:** F1 Vendor onboarding (create → approve; hold, blacklist, release, edit) and the setup chain PRS-02 → 03 → 04 → 05 – passed by clicking. The PR side of F1 ("only approved vendors appear on RFQs and POs") is checked when Purchase (prompt 21) is built.

**Static equivalents:** GSTIN / PAN checks shown as a result line in each vendor sheet and in the add toast; audit log written note on every save; the matrix test shows a pre-computed approval chain; GM approval of matrix changes shown as a banner with a link to the approvals inbox (RS-20).

**Open links:** Purchase (PR), Payables (FN), Tax Setup (TXS), Stores Setup (STS – item master), DA-03 approvals (RS-20 used meanwhile).

Navigation map: `docs/PRS_NAVIGATION_MAP.md` · Flow index: `docs/PRS_FLOW_INDEX.md` · Demo data: `docs/PRS_DEMO_DATA.md`.

Also fixed in this round: LAS-07 and LAS-09 showed their "added just now" row before anything was added (their tables became sortable grids on 2026-10-31); the hidden-row rule now covers grid rows.
