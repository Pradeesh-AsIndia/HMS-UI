# LNS build tracker – Linen & Amenities Setup (HTML + CSS only)

> Brief: `docs/LNS_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/lns_*.txt` · Demo story: `docs/LNS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-10-31

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LNS-01 | Linen & Amenities Setup Home | Main screen | linen-and-amenities-setup/lns-01-linen-and-amenities-setup-home/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): setup-home hero 57 % (4 complete / 3 warning), Show filter, 7 cards → LNS-02…07 (pantry par card → LNS-05 #pantry), go-live checks 3 of 5 (LNS-X01) with Fix links, recently changed (LNS-X03), Validate → #validated, Par sheet → LNS-O01. |
| LNS-02 | Linen Items | Main screen | linen-and-amenities-setup/lns-02-linen-items/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 19 linen items grouped Bed / Bath / F&B / Spa-pool / Kitchen with size-colour-material-GSM, unit cost, wash life, store item, status (Active + 1 Inactive), HKS-09 items marked; Add item → LNS-P01 → #added (LN-143 Spa robe row); Edit per item. |
| LNS-P01 | Item Form | Pop-up | linen-and-amenities-setup/lns-02-linen-items/#lns-p01 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): full-screen sheet per item (#lns-p01-ln-NNN) and for a new item, linen fields (item, category, size / colour / material / GSM, unit cost, wash life 200 default, store item, active) – the amenity version lives on LNS-03 (store item required, unit / pack, guest amenity); Save → #saved-item / #added, Cancel. |
| LNS-03 | Amenity & Supply Items | Main screen | linen-and-amenities-setup/lns-03-amenity-and-supply-items/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 22 items in guest amenities / housekeeping supplies with store item, unit / pack size, status; 2 not linked flagged (BR-01); Add item → LNS-P01 → #added (LN-144 Hair oil); link HKS-09. |
| LNS-04 | Stock Locations | Main screen | linen-and-amenities-setup/lns-04-stock-locations/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 14 locations (store, 5 pantries with floor, laundry soiled / clean, virtual in rooms / vendor, uniform room, F&B, spa, kiosk inactive); Add location form (type, floor for pantries) → #added (Banquet linen store). |
| LNS-05 | Par Levels | Main screen | linen-and-amenities-setup/lns-05-par-levels/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): multiplier 3 (2–5), per-room quantity grid × 4 room types with calculated hotel par (552 / 1,104 / 276 / 552 / 552 / 552 / 276 / 24 = GM approval) and reorder points (par − usage × lead time), lead time and pack inputs, pantry par grid (5 floors), Save → #saved, Recalculate → #recalc (LNS-X02). |
| LNS-06 | Discard Reasons & Count Settings | Main screen | linen-and-amenities-setup/lns-06-discard-reasons-and-count-settings/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 7 discard reasons with default reuse (rags / donate / destroy), reuse options, linen count Quarterly, amenity count Monthly, tolerance 2 %; Save → #saved. |
| LNS-07 | Uniform Types & Entitlement | Main screen | linen-and-amenities-setup/lns-07-uniform-types-and-entitlement/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 12 uniform items (the same UN codes as Laundry LA-09) with sizes, cost, replacement period; entitlement grid 8 designations × 12 items (Spa therapist empty, flagged); lost-uniform deduction switch shows the amount field (:has); Add item → #added (UN-SP-01 Spa tunic); Save → #saved. |
| LNS-X01 | Setup validation | Background process | LNS-01 Go-live readiness | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – 5 checks (3 pass), System note, Validate toast. |
| LNS-X02 | Par calculator | Background process | LNS-05 calculated columns + System note | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – hotel par and reorder points shown as calculated; Recalculate after-state. |
| LNS-X03 | Setup audit logger | Background process | LNS-01 Recently changed | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – 5 recent changes with old → new; every Save says it is logged. |
| LNS-O01 | Par sheet | Output / report | linen-and-amenities-setup/lns-o01-par-sheet/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 – hotel par per item and room type with reorder points, pantry par per floor; Export → #exported. |

## Open links

- **Stores (ST) items** – the store-item lookups list ST-LIN / ST-AMN / ST-SUP / ST-HKC codes; Stores is prompt 23.
- **HR designations** (LNS-07) – the 8 designations stand in for HR & Payroll (prompt 33).

## Workflow runs (Part F)

- 2026-10-31 F1 steps 1–4: `python tools/flow-check.py docs/checks/lns-flows.txt` → PASS. Step 5 (opening count in LN-06) waits for the Linen & Amenities module (prompt 09).

## Pending workflows

- F1 step 5 – LN-06 opening count (next prompt).

## Decisions

- 2026-10-31 Item codes LN-101 … LN-112 kept from the room standards (HKS-09); new items continue from LN-113. Uniform codes UN-HK-01 … UN-EN-01 are those of Laundry LA-09.
- 2026-10-31 LNS-P01 is one item form per record; the linen version is on LNS-02, the amenity version (store item required, guest amenity) on LNS-03 – both carry data-code LNS-P01.
- 2026-10-31 Daily usage for the reorder point = pieces retired or lost per day (not pieces laundered), so reorder point = par − usage × lead time stays meaningful (BR-02).
- 2026-10-31 Bed sheets are counted as king for every room until the GM confirms the bed types (GM approval section 2) – shown as a warning on LNS-01.
- 2026-10-31 Lost-uniform deduction left Off (GM approval: to confirm); the amount field shows when it is switched on.
- 2026-10-31 Sidebar: one item **Linen Setup** (LNS-01) in the Setup group of every page and `js/core/nav.js`.
- 2026-11-03 LNS-03 "Unit / pack size" split into Type, Unit (quantity + unit) and Pack size, with Category › Sub-category › Sub-sub-category from the Stores tree; LNS-02 gets Sub-category and Sub-sub-category under the linen Category (Bed, Bath …).

## Design issues

None open.
