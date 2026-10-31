# LNS final verification – Linen & Amenities Setup (2026-10-31)

| Item | Result |
|---|---|
| Tracker rows | **12 / 12 Done** – 7 main screens, 1 pop-up (LNS-P01, one sheet per item on LNS-02 and LNS-03), 3 background processes (static equivalents), 1 output |
| Pages | 8 folders in `linen-and-amenities-setup/` (7 screens + LNS-O01), HTML + CSS only (0 `<script`) |
| Links | `tools/check-links.py` 0 broken · `tools/check-anchors.py linen-and-amenities-setup` 0 missing |
| Workflow F1 | steps 1–4 PASS (`docs/checks/lns-flows.txt`); step 5 waits for LN-06 |
| Navigation map | `docs/LNS_NAVIGATION_MAP.md` |
| Data | item codes of HKS-09, uniform codes of LA-09, par figures of the GM approval |

Open links: Stores items (ST, prompt 23), HR designations (prompt 33). `site-map.html` does not exist – the navigation maps cover it.
