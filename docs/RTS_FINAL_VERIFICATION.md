# RTS final verification – Restaurant POS Setup (2026-11-01)

| Item | Result |
|---|---|
| Tracker rows | **16 / 16 Done** – 10 main screens, 2 pop-ups (RTS-P01 per item, RTS-P03), 3 background processes (static equivalents), 1 output |
| Pages | 11 folders in `restaurant-pos-setup/`, HTML + CSS only (0 `<script`) |
| Links | `tools/check-links.py` 0 broken · `tools/check-anchors.py restaurant-pos-setup` 0 missing |
| Workflow F1 | PASS (`docs/checks/rts-flows.txt`, 10 click paths) |
| Business rules | BR-01 / BR-04 warnings on RTS-01 / 03 · BR-02 series length shown on RTS-10 · BR-03 in the publisher note |
| Navigation map | `docs/RTS_NAVIGATION_MAP.md` |

Open links: Restaurant POS (RT), Kitchen Display (KTS / KT), Tax Setup, Cost Control, DA-03 (RS-20 used).
