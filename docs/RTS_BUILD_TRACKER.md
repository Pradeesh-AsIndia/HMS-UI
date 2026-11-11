# RTS build tracker – Restaurant POS Setup (HTML + CSS only)

> Brief: `docs/RTS_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/rts_*.txt` (module RT: `rt_*.txt`) · Demo story: `docs/RTS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| RTS-01 | POS Setup Home | Main screen | restaurant-pos-setup/rts-01-pos-setup-home/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): setup-home hero 70 % (7 complete / 3 warning), Show filter, 10 cards → RTS-02 … 10, go-live readiness 3 of 5 (RTS-X01) with Fix links, recently changed (RTS-X03), System note RTS-X02, Validate → #validated, Import menu → RTS-P03, Printed menu → RTS-O01. |
| RTS-P03 | Menu Import | Pop-up | restaurant-pos-setup/rts-01-pos-setup-home/#rts-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): template download, .xlsx file required; Validate / Import → #imported (32 rows, published). |
| RTS-02 | Outlets | Main screen | restaurant-pos-setup/rts-02-outlets/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 5 outlets (TRV, SFG, BAR, IRD active; Pool Café inactive) with hours / meal periods, charge codes of FDS-08, liquor licence (bar FL-3), room posting switch, default price level; Add (licence field by :has) → #added (Rooftop Bar); Save. |
| RTS-03 | Menu & Items | Main screen | restaurant-pos-setup/rts-03-menu-and-items/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 30 items by category with veg / non-veg symbol, allergens, outlets, Normal and IRD price, station and tax (5 % · 996331 / liquor outside GST), status Active / 86'd / Inactive, BR-01 (no station) and BR-04 (liquor at Travancore) warnings; Add item → RTS-P01 → #added; Copy to outlet → #copied. |
| RTS-P01 | Item Form | Pop-up | restaurant-pos-setup/rts-03-menu-and-items/#rts-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): sheet per item + new: code, name, description, category, price, tax class / HSN-SAC, station, recipe, picture, veg / non-veg / egg, outlets, allergens, modifier groups, available (86), active; Save / Cancel. |
| RTS-04 | Modifier Groups | Main screen | restaurant-pos-setup/rts-04-modifier-groups/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 groups (1 inactive) as cards with mandatory switch, min / max and modifier grid (name, price), items using each; Add → #added; Save. |
| RTS-05 | Price Levels & Happy Hours | Main screen | restaurant-pos-setup/rts-05-price-levels-and-happy-hours/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 6 price levels (Normal, Room service +10 %, Happy hour Mon–Fri 17:00–19:00 −30 % liquor, Staff, Member, Festival inactive) with schedule input and outlets; Add → #added; Save. |
| RTS-06 | Sections & Tables | Main screen | restaurant-pos-setup/rts-06-sections-and-tables/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 54 tables in 6 sections drawn as tiles by shape and seats (layout canvas static equivalent); Add → #added (T17); Save. |
| RTS-07 | Printers & KOT Routing | Main screen | restaurant-pos-setup/rts-07-printers-and-kot-routing/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 10 printers with last test (KP-03 paper jam) and Test print after-state per printer, KOT routing grid outlet × station → KDS / printer / backup, bill printer per terminal (6 terminals); Add; Save. |
| RTS-08 | Discounts & Complimentary | Main screen | restaurant-pos-setup/rts-08-discounts-and-complimentary/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 8 discount types (kind, applies to, reason required, status; Corporate 12 % pending), role limits Captain 10 % / Outlet Manager 20 % / F&B Manager 30 % / GM any; Save → sent to the GM (approvals RS-20). |
| RTS-09 | Payment Modes per Outlet | Main screen | restaurant-pos-setup/rts-09-payment-modes-per-outlet/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): outlet × 9 payment modes grid, card machine / UPI QR (FDS-12), tips switch; Save. |
| RTS-10 | Bills, Numbering & Day Close | Main screen | restaurant-pos-setup/rts-10-bills-numbering-and-day-close/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): invoice series per outlet (TRV/26-27/ … next number, 15 of 16 characters – BR-02), opening float, KOT numbering, bill layout, service charge off (% by :has), tray charge, card batch tolerance, day close 02:00, e-bill on request, room posting; Preview bill → #preview (sample with CGST / SGST and UPI QR); Save. |
| RTS-X01 | Setup validation | Background process | RTS-01 Go-live readiness | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 5 checks (BR-01 station ✗, BR-04 liquor ✗, series ✓, routing ✓, payments ✓), Validate toast. |
| RTS-X02 | Menu publisher | Background process | RTS-01 System note + save toasts of RTS-03 / 04 / 05 / 06 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – ‘pushed to the 6 POS terminals’. |
| RTS-X03 | Setup audit logger | Background process | RTS-01 Recently changed | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 5 recent changes with old → new. |
| RTS-O01 | Printed menu export | Output / report | restaurant-pos-setup/rts-o01-printed-menu-export/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): menu per outlet (#m-trv / sfg / bar / ird) by category with veg / non-veg mark, allergens and prices (IRD +10 %); Export → #exported. |

## Open links

- **Restaurant POS (RT)** and **Kitchen Display (KTS / KT)** – next prompts; stations KDS-HOT / KDS-GRILL / KDS-PASTRY stand in for KTS.
- **Tax Setup (TXS)** tax classes and **Cost Control** recipes (REC-…) are demo values; **DA-03** approvals → RS-20.

## Workflow runs (Part F)

- 2026-11-01 F1: `python tools/flow-check.py docs/checks/rts-flows.txt` → PASS.

## Pending workflows

- F1 step 5 (test order end to end) – Restaurant POS (RT, next prompt).

## Decisions

- 2026-11-01 Outlets and charge codes are those of FDS-08 (TRV, SFG, BAR, IRD, BF); bar food needs a new charge code BARF (shown as ‘add in FDS-08’). Pool Café (GM approval: to confirm) is Inactive.
- 2026-11-01 New people: F&B Manager Farhan Ali, Outlet Manager Kiran Pillai, Accounts Priya Menon; Executive Chef Arun Prakash (already the requester of WO-2235).
- 2026-11-01 Restaurant printers, terminals and card machines HDFC-03 / 04 / 05 are new devices for FDS-16 / FDS-12 (those screens list only front desk devices today).
- 2026-11-01 Item price per level: the item stores the Normal price; Room service +10 %, Member −10 %, Happy hour −30 % on liquor, Staff −50 % on food are level rules (RTS-05) – shown as calculated IRD price on RTS-03.
- 2026-11-01 Table positions (drag on the layout canvas) are shown as tiles per section – static equivalent.
- 2026-11-01 Outputs live in `restaurant-pos-setup/rts-o01-…/` (project layout) instead of `print/`. Sidebar: one item **Restaurant POS Setup** (RTS-01, icon utensils) in the Setup group.
- 2026-11-03 RTS-03: optional Sub-sub-category on every menu item (type or pick, shown as a chip in the list).

## Design issues

None open.
