# LA build tracker – Laundry Module (HTML + CSS only)

> Brief: `docs/LA_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/la_*.txt` · Demo story: `docs/LA_DEMO_DATA.md`. Continue from the first row that is not `Done`.
> Pages follow the project layout (one folder per screen, `laundry/la-NN-name/index.html` + css; outputs and reports `laundry/la-oNN-…/`, `laundry/la-rNN-…/`) instead of the brief's flat file names.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-10-31

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LA-01 | Laundry Dashboard | Main screen | laundry/la-01-laundry-dashboard/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): hero with open-orders ring (18 = LA-02 Open view), 6 status tiles → LA-02 #v-pick…#v-dlv, due-in-2-h and departing cards → LA-03 per order, Not billed → LA-05 #la-05-2, claims → LA-02 #v-claim, house linen table (889 / 883), vendor + machine cards → LA-08 / LA-10, New order → LA-03 #new, Production board / Linen exchange / Vendor challans buttons. Screenshots 1440 and 1024 read. |
| LA-02 | Guest Laundry Orders | Main screen | laundry/la-02-guest-laundry-orders/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 23 orders (every status), views by :target (Open default 18, Due today, Departing, each status, Damage claims, All 23) – also opened from LA-01 tiles; Service ticks filter rows (CSS :has); search + date range + status in the Filter panel (GET); sortable columns (tools/add-table-sort.py); Open / order no. → LA-03 #o<no>; Receive bags → LA-P01; Print tags → LA-O02; tick boxes + bulk bar. |
| LA-03 | Guest Laundry Order | Main screen | laundry/la-03-guest-laundry-order/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): one form per order (#o20261022-003 default … 23 orders) + #new; header (order no., room lookup, guest, source, bag tag, service, due, departure warning, guest list, photo), item lines with guest / laundry count (difference flagged), rate, amount, condition, photo; category tabs Gentlemen / Ladies / Children / Household with the PV-2026-01 price list; instructions, pockets, condition notes; charges (sub-total, surcharge, discount / complimentary with limits, CGST / SGST, total), bill to, status, status log; buttons enabled by status with the reason on disabled ones: Save → #saved-, Count difference → LA-P02, Mark damage → LA-P03, Move to production → LA-04 #moved-, Mark ready → LA-O04, Deliver → LA-P04, Post to folio → LA-O01 #posted-, Hold → #held-, Cancel → confirmation (before processing) or FD-08 #FD-P11-<folio> (billed), Print bill → LA-O01. |
| LA-P02 | Count Difference | Pop-up | laundry/la-03-guest-laundry-order/#la-p02 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): order 003 Shirt guest 5 / laundry 4; action radios, informed by, guest message switch; Save → LA-O06 #count-o20261022-003. |
| LA-P03 | Damage / Loss Claim | Pop-up | laundry/la-03-guest-laundry-order/#la-p03 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): one modal, a marker per order (#p03-<id>) shows that order and its lines; type, description, photos, guest informed + time, settlement, amount (10 × service charge limit), status; Save → approvals RS-20 (DA-03 not built). |
| LA-P04 | Delivery | Pop-up | laundry/la-03-guest-laundry-order/#la-p04 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): markers per deliverable order (#p04-<id>, also opened from LA-05); order / room scan, delivered to, time, signature; Confirm → LA-05 #delivered-<id> (row highlighted, posted toast). |
| LA-P01 | Laundry Pickup / Receive | Pop-up | laundry/la-02-guest-laundry-orders/#la-p01 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): two modes – #la-p01 at the laundry (Save → #received-008: row 008 Received now + toast) and #la-p01-room at the room (from HK-03 Laundry pickup; Save → #picked-new: new row LDY-20261022-014 + toast); Next bag → #p01-next (form stays open + toast); bag tag pattern BT-nnnn, room, pieces, service radios, photo captured, picked up by / at automatic. |
| LA-04 | Production Board | Main screen | laundry/la-04-production-board/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 7 stage columns fitted at 1440 px, 11 cards (oldest / express first, red within 1 h or late), notes, stage time, views (All, Express & same-day, Due within 1 h), next-stage buttons → #next-<id> (card moves to the next column + toast), #moved-<id> from LA-03, Rewash → LA-P05, Open → LA-03, To valet / Late charge → LA-05. |
| LA-P05 | Rewash / Stain Record | Pop-up | laundry/la-04-production-board/#la-p05 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): marker per order (#p05-<id>), item ticks from the order lines, reason, note; Save → LA-R04 #rewash-new. |
| LA-05 | Delivery & Billing | Main screen | laundry/la-05-delivery-and-billing/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): hero, three :target tabs, run sheet (#run-sheet) + toast; Deliver → LA-03 #p04-<id>. |
| LA-05-1 | Ready to deliver tab | Sub-screen | laundry/la-05-delivery-and-billing/#la-05-1 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 3 orders by floor (F2 007, F3 304, F4 409 with valet); #delivered-<id> after-state from LA-P04. |
| LA-05-2 | Delivered – not billed tab | Sub-screen | laundry/la-05-delivery-and-billing/#la-05-2 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 2 orders: 408 routing problem (ticked) and 515 complimentary waiting for approval (locked, Approval → RS-20); Post selected → #posted-sel (row Billed now + toast). |
| LA-05-3 | Late charges tab | Sub-screen | laundry/la-05-delivery-and-billing/#la-05-3 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 102 Mr Ajay Reddy ₹849.60 and 411 Mr Sanjay Joseph ₹1,026.60; Late charge menu → FD-08 #FD-P09 / FD-17 company / write-off confirmation → RS-20. |
| LA-06 | House Linen Exchange | Main screen | laundry/la-06-house-linen-exchange/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): new exchange LEX-20261022-09 (Banquets) with location, type, item lines (soiled / stained / clean / difference), signatures; Save → #saved-09 (row + toast, LN stock), Print slip → LA-O05 #lex-09, Send to batch → LA-07 #from-lex; today's 8 exchanges (889 / 883). |
| LA-07 | Washing Batches | Main screen | laundry/la-07-washing-batches/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): new batch WB-20261022-07 (machine, programme, kg ≤ capacity, items, chemicals from dosage), Start batch → LA-10 #started-07; running WB-05 / WB-06 with result + End batch → #ended-05/06; machine views #m-WE-01 … (#m-WE-02 empty state). |
| LA-08 | Vendor Laundry Challans | Main screen | laundry/la-08-vendor-laundry-challans/ | Verifying | 2026-10-31 built (views, challans 0405–0411, receipt / new challan / match bill pop-ups, after-states); screenshot not yet reviewed. |
| LA-P06 | Challan Receipt | Pop-up | laundry/la-08-vendor-laundry-challans/#la-p06 | Verifying | 2026-10-31 built – marker per open challan #p06-<nnnn>; Save → #received-<nnnn>; screenshot not yet reviewed. |
| LA-09 | Uniform Exchange | Main screen | laundry/la-09-uniform-exchange/ | Not started |  |
| LA-10 | Machines & Run Log | Main screen | laundry/la-10-machines-and-run-log/ | Not started |  |
| LA-11 | Laundry Reports | Main screen | laundry/la-11-laundry-reports/ | Not started |  |
| LA-X01 | Due time calculator | Background process |  | Not started |  |
| LA-X02 | Folio posting | Background process |  | Not started |  |
| LA-X03 | Overdue and departure alerts | Background process |  | Not started |  |
| LA-X04 | Vendor challan reconciliation | Background process |  | Not started |  |
| LA-X05 | Linen stock update | Background process |  | Not started |  |
| LA-O01 | Laundry bill / voucher | Output / report | laundry/la-o01-laundry-bill-voucher/ | Not started |  |
| LA-O02 | Bag and item tags | Output / report | laundry/la-o02-bag-and-item-tags/ | Not started |  |
| LA-O03 | Vendor challan | Output / report | laundry/la-o03-vendor-challan/ | Not started |  |
| LA-O04 | Delivery slip | Output / report | laundry/la-o04-delivery-slip/ | Not started |  |
| LA-O05 | Linen exchange slip | Output / report | laundry/la-o05-linen-exchange-slip/ | Not started |  |
| LA-O06 | Guest message | Output / report | laundry/la-o06-guest-message/ | Not started |  |
| LA-R01 | Guest laundry sales | Output / report | laundry/la-r01-guest-laundry-sales/ | Not started |  |
| LA-R02 | Turnaround and late deliveries | Output / report | laundry/la-r02-turnaround-and-late-deliveries/ | Not started |  |
| LA-R03 | Not billed / late charges | Output / report | laundry/la-r03-not-billed-late-charges/ | Not started |  |
| LA-R04 | Rewash and damage | Output / report | laundry/la-r04-rewash-and-damage/ | Not started |  |
| LA-R05 | House linen processed | Output / report | laundry/la-r05-house-linen-processed/ | Not started |  |
| LA-R06 | Vendor challans | Output / report | laundry/la-r06-vendor-challans/ | Not started |  |
| LA-R07 | Machine utilisation | Output / report | laundry/la-r07-machine-utilisation/ | Not started |  |
| LA-R08 | Chemical consumption | Output / report | laundry/la-r08-chemical-consumption/ | Not started |  |
| LA-R09 | Cost per kg | Output / report | laundry/la-r09-cost-per-kg/ | Not started |  |

## Open links

Links to modules that are not built yet go to `/housekeeping-setup/coming-next/#CODE` (placeholder with the code and name) or to the nearest existing screen:

- **DA-03 approvals inbox** → the existing approvals screen `/reservation/rs-20-approvals/` (damage claim above the limit, complimentary above ₹500.00, late-charge write-off).
- **AN-P02 Report schedule** (LA-11) → `/housekeeping-setup/coming-next/#AN-P02`.
- **LN-02 Linen stock by location** (LA-06, LA-08) → `/housekeeping-setup/coming-next/#LN-02`.
- **FN bill passing / Accounts Payable** (LA-08) → `/housekeeping-setup/coming-next/#FN-AP`.
- **ST chemical stock** (LA-07) → `/housekeeping-setup/coming-next/#ST-STOCK`.
- **HM-P04 mobile pickup** – the Housekeeping Mobile App was skipped by the user (2026-10-29); pickups are recorded with LA-P01.

## Pending workflows

- F1 step 1 on the phone (HM-P04) – HM skipped; the same step runs through LA-P01 (Receive bags → At the room).
- F3 step 3 FD-P10 allowance posting after GM approval – the approval opens RS-20; the allowance itself is on FD-08 (FD-P10).

## Decisions

- 2026-10-31 Folder layout per CLAUDE.md (one folder per screen) instead of the brief's flat `laundry/la-NN-….html`; outputs as `laundry/la-oNN-…/` and reports `laundry/la-rNN-…/`.
- 2026-10-31 Order numbers: `LDY-YYYYMMDD-nnn` (LAS-10, next LDY-20261022-014). The page anchor of an order is `#o<YYYYMMDD-nnn>` (e.g. `/laundry/la-03-guest-laundry-order/#o20261022-003`).
- 2026-10-31 SAC 999711 and the GST rate 18 % come from LAS-04 (the spec says ‘SAC 9971 … to confirm’). Charge code LND.
- 2026-10-31 Surcharge is shown once in the charges panel (Express +50 %, Same-day +25 % of the sub-total) – item rates are the Regular price list rates.
- 2026-10-31 Billed orders reuse the four LND postings already on FD-08 (POS checks 4153, 4395, 4462, 4844) so the folio and the laundry agree; the orders delivered or posted in the after-states show their posting in toasts (FD-08 itself is not changed).
- 2026-10-31 Views and tabs are `:target` links (not radios) so that the dashboard tiles and other screens open a list already filtered (e.g. `/laundry/la-02-guest-laundry-orders/#v-ready`). The free-text search and the date range are GET filters for the backend; the Service ticks filter with CSS.
- 2026-10-31 Drag and drop on the production board is shown by a grip on each card plus a next-stage button (B6).
- 2026-10-31 DA-03 approvals: the existing Reservation approvals screen RS-20 is used until the Department module is built (same as LAS).
- 2026-10-31 Laundry sidebar group (9 entry screens) added after Housekeeping on every page and in `js/core/nav.js`.

## Design issues

None open.
