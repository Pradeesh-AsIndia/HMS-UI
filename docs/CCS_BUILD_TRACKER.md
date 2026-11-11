# CCS build tracker – Cost Control Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/ccs-builders-2026-11-02/`.

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| CCS-01 | Targets & Tolerances | Main screen | cost-control-setup/ccs-01-targets-and-tolerances/ | Done | target versions (Draft / Active / Superseded, send #sent, approve #activated), outlet × category grid with 'was' notes, Add outlet #added, variance tolerance + 3 exceptions (Add #xadded), recost basis, recipe review. 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |
| CCS-02 | Yield Standards | Main screen | cost-control-setup/ccs-02-yield-standards/ | Done | 13 yields, trim loss calculated, chef agreement status, Add #added (Lemon 40 %). 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |
| CCS-03 | Credit Types | Main screen | cost-control-setup/ccs-03-credit-types/ | Done | 7 credit types with GL account and approver, month-to-date values, Add #added (Banquet tasting). 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |
| CCS-04 | Bar Control Settings | Main screen | cost-control-setup/ccs-04-bar-control-settings/ | Done | peg sizes, bottle sizes with calculated pegs, open bottle measure, worked example, Add #added-peg / #added-bottle. 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |
| CCS-05 | Cost Periods & Store Mapping | Main screen | cost-control-setup/ccs-05-cost-periods-and-store-mapping/ | Done | calendar month, stores counted as F&B cost, sales sources, periods list, Add #added (Nov 2026). 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |
| CCS-X01 | Setup audit logger | Background process | (panel on every CCS page) | Done | collapsible 'System' panel with last changes, old → new. 2026-11-02 built, checked at 360–2560 px (overflow audit 0 problems), flows PASS, anchors 0 bad |

## Open links
CC-02, CC-06, CC-07 (Cost Control module, prompt 25) – built next.

## Decisions
- Targets grid is outlet × category with a hotel-standard row from the GM approval (food 30, soft 20, liquor 28, beer & wine 35); spec default 'Food 30, Beverage 25' mentioned in the note.
- The approval of a target version (BR-01) is shown as a static after-state (#sent, #activated).
- GL accounts 6101–6203 (staff welfare, officers' mess, entertainment, promotion, guest complimentary) are proposed; the chart belongs to ACS.
