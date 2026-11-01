# RT build tracker – Restaurant POS (HTML + CSS only)

> Brief: `docs/RT_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/rt_*.txt` · Demo story: `docs/RT_DEMO_DATA.md` · Settings: `docs/RTS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| RT-01 | POS Home | Main screen | restaurant-pos/rt-01-pos-home/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): outlet greeting (Travancore breakfast, shift opened 06:20 by Asha Thomas, float ₹5,000), outlet / shift / opening float form (Open shift → RT-02), outlet status (open tables, checks, covers 18, sales ₹4,930.00), messages (86’d items, special, bookings, printer), buttons to RT-02 / 06 / 07 / 09 / 10. |
| RT-02 | Table Layout | Main screen | restaurant-pos/rt-02-table-layout/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): sections as :target tabs, 23 Travancore tables coloured by status (Free, Seated, Ordered, Food served, Bill printed, Paid – to clear, Reserved, Blocked) with covers, steward, time; free → RT-P01, occupied → RT-03 of its check, reserved / blocked → RT-08, Paid → clear after-state; Transfer table → RT-P02. |
| RT-P01 | Open Table | Pop-up | restaurant-pos/rt-02-table-layout/#p01-t1 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): per free table: covers (1 – seats × 2), steward, guest type radios, room no. with live guest check, booking (RT-08) by :has; Open → RT-03 #opened. |
| RT-P02 | Transfer / Merge Tables | Pop-up | restaurant-pos/rt-02-table-layout/#rt-p02 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): from / to table, action Transfer / Merge / Move items, reason; Apply → #transferred. |
| RT-03 | Order Entry | Main screen | restaurant-pos/rt-03-order-entry/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one page per open check (index = 4609): categories as :target tabs with item buttons (veg / non-veg mark, 86’d and lunch items greyed), modifier pop-ups for items with groups, check lines grouped with notes and KOT state, totals with CGST / SGST / round-off; Send KOT (#sent → RT-O01, KT-02), Hold / Fire, Print bill → RT-05, Reprint KOT, Back to tables, item after-states. |
| RT-P03 | Void / Cancel Item | Pop-up | restaurant-pos/rt-03-order-entry/#rt-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): lines, quantity, reason, prepared already, approver PIN; Confirm → #voided. |
| RT-P04 | Discount / Complimentary | Pop-up | restaurant-pos/rt-03-order-entry/#rt-p04 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): type, applies to, value within role limit, reason / authorised by, approver PIN, remote approval (RS-20 for DA-03); Apply → #discounted. |
| RT-P05 | Split Bill | Pop-up | restaurant-pos/rt-03-order-entry/#rt-p05 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): by seat / item / equal parts / amount, parts, result; Apply → #split. |
| RT-05 | Bill & Settlement | Main screen | restaurant-pos/rt-05-bill-and-settlement/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one page per check with a bill (9; index = 4607): GST invoice number, lines, discount, CGST / SGST, round-off, B2B GSTIN, reprint count; settlement lines (mode, amount, ref, room, company account, tip) → #settled (room posting → FD-08), Print bill → RT-O02, Send e-bill, today’s bills. |
| RT-P06 | Re-open Settled Bill | Pop-up | restaurant-pos/rt-05-bill-and-settlement/check-4605.html#rt-p06 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): on settled bills: bill, reason, manager PIN; Re-open → #reopened. |
| RT-P07 | Void Bill | Pop-up | restaurant-pos/rt-05-bill-and-settlement/#rt-p07 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): bill, reason, manager PIN; Void → #void. |
| RT-06 | Room Service Orders | Main screen | restaurant-pos/rt-06-room-service-orders/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 orders with tracking status (Ordered, In kitchen, Ready, Out for delivery, Delivered, Tray to clear, Tray cleared), promised time, amounts (room 104 breakfast ₹1,113.00 = FD-08); Assign delivery / Delivered / Tray cleared after-states; New order (room check with VIP and allergies, items, notes, requested time, promised time) → #ordered; tray slip RT-O04. |
| RT-07 | Takeaway / Counter Order | Main screen | restaurant-pos/rt-07-takeaway-counter-order/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): customer, phone, order type, items, token T-015; Send KOT and settle → RT-05; today’s tokens. |
| RT-08 | Table Booking | Main screen | restaurant-pos/rt-08-table-booking/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 bookings / waitlist with statuses Booked, Confirmed, Seated, No-show, Cancelled, Waitlist; Seat → RT-P01; No-show / Cancel after-states; New booking → #booked. |
| RT-09 | Open Checks | Main screen | restaurant-pos/rt-09-open-checks/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 5 open dine-in checks + 4 open room-service orders with amount and status; Open → RT-03, Settle → RT-05. |
| RT-10 | Day Close | Main screen | restaurant-pos/rt-10-day-close/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): wizard as :target steps – checks (5 open must be zero, not-billed KOT explained), cash count by denomination (expected ₹6,678.00 = counted, difference ₹0.00), summary by mode, covers, discounts, voids, card batch total; Close shift → RT-O03 + FD-P58; Close outlet day → #dayclosed (RT-X06). |
| RT-11 | Outlet Reports | Main screen | restaurant-pos/rt-11-outlet-reports/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): report library RT-R01 … R10 with Run, PDF / Excel, Schedule. |
| RT-X01 | KOT router | Background process | RT-03 Send KOT toast + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – KOT to KDS-HOT / KP-01, beverages to BL-TRV-2, backup when the KDS is offline. |
| RT-X02 | Room posting | Background process | RT-05 settle after-state, RT-06 delivered toast, RT-R07 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – posting to the folio with the outlet charge code (FD-08). |
| RT-X03 | Price engine | Background process | RT-01 System note, totals on RT-03 / RT-05 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – price level, discounts, GST 5 % (CGST / SGST). |
| RT-X04 | Offline sync | Background process | RT-01 System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – status online; room posting blocked while offline. |
| RT-X05 | Not-billed KOT monitor | Background process | RT-10 step 1 + System note, RT-R06 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – KOT HOT-261022-044 of void check 4604. |
| RT-X06 | Day-close poster | Background process | RT-10 Close outlet day after-state + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – revenue, tax and payments to the GL, item sales to Cost Control. |
| RT-O01 | KOT / BOT | Output / report | restaurant-pos/rt-o01-kot-bot/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 80 mm KOTs per check (#kNNNN) with table, covers, steward, items, notes, station. |
| RT-O02 | Bill (GST invoice) | Output / report | restaurant-pos/rt-o02-bill-gst-invoice/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 80 mm GST bills per check (#bNNNN) with GSTIN, SAC, CGST / SGST, round-off, UPI QR, DUPLICATE / VOID marks. |
| RT-O03 | Shift report | Output / report | restaurant-pos/rt-o03-shift-report/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): A4 – sales by mode, cash (float, expected, counted, difference), control figures, signatures. |
| RT-O04 | Room service tray slip | Output / report | restaurant-pos/rt-o04-room-service-tray-slip/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): slip per order (#sNNNN) with items, tray charge, total, server, guest signature. |
| RT-R01 | Outlet sales summary | Output / report | restaurant-pos/rt-r01-outlet-sales-summary/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): sales by mode – same as the day close. |
| RT-R02 | Item sales (menu engineering) | Output / report | restaurant-pos/rt-r02-item-sales-menu-engineering/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): quantity, revenue, class per item. |
| RT-R03 | Covers and average check | Output / report | restaurant-pos/rt-r03-covers-and-average-check/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): covers and average check per cover. |
| RT-R04 | Voids and cancellations | Output / report | restaurant-pos/rt-r04-voids-and-cancellations/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): void 4604, re-open 4611 with reasons and approver. |
| RT-R05 | Discounts and complimentary | Output / report | restaurant-pos/rt-r05-discounts-and-complimentary/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): corporate 10 % on 4607. |
| RT-R06 | Not-billed KOTs | Output / report | restaurant-pos/rt-r06-not-billed-kots/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): KOT of the void check. |
| RT-R07 | Room postings | Output / report | restaurant-pos/rt-r07-room-postings/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): bar 4519 ₹3,420.00, Seafood Grill ₹2,740.50, Travancore ₹546.00, IRD ₹1,113.00 – as on FD-08. |
| RT-R08 | Steward performance | Output / report | restaurant-pos/rt-r08-steward-performance/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): checks, covers, sales per steward. |
| RT-R09 | Room service timing | Output / report | restaurant-pos/rt-r09-room-service-timing/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): orders with promised time; 4602 52 min late. |
| RT-R10 | GST outlet sales register | Output / report | restaurant-pos/rt-r10-gst-outlet-sales-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): invoices with customer GSTIN, taxable, CGST, SGST. |

## Open links

- **Kitchen Display KT-02** – coming-next placeholder `#KT-02` (prompt 17).
- **DA-03** approvals → RS-20; **General Ledger / Cost Control** postings of the day close shown as after-state; **AN-P02** schedule placeholder.

## Workflow runs (Part F)

- 2026-11-01 F1–F4: `python tools/flow-check.py docs/checks/rt-flows.txt` → PASS.

## Pending workflows

- F1 step 3 / F2 step 2 – the kitchen marks the KOT ready on the Kitchen Display (KT, prompt 17).

## Decisions

- 2026-11-01 Check numbers continue the POS running numbers already on folios (POS check 4139 / 4187 / 4519): today 4601 – 4615; bills use the GST series of RTS-10 (TRV/26-27/00402 …).
- 2026-11-01 Room 104 Mr Shibu Kurup’s postings on FD-08 are kept: bar 4519 ₹3,420.00, Seafood Grill ₹2,610.00 + GST, IRD breakfast 4602 ₹1,060.00 + GST = ₹1,113.00 (delivered 52 min late; the folio already has the service-recovery allowance, so the tray charge was waived).
- 2026-11-01 Room-service price level +10 % applies from 11:00; breakfast in the room is at menu price (RTS-05 schedule updated) – needed for the folio amount above.
- 2026-11-01 Breakfast items MN-095 … MN-099 added to Restaurant POS Setup (RTS-03) because the business time 09:44 is breakfast service.
- 2026-11-01 RT-03 and RT-05 are one page per check (5 open checks, 9 bills); RT-03 item buttons add a line by a :target after-state (static equivalent of tapping); drag of tables is the Transfer pop-up.
- 2026-11-01 New people: cashier Asha Thomas, stewards Vipin R and Anju M (captain Joseph K exists), room-service server Rahul S.
- 2026-11-01 Sidebar group **Restaurant** after Engineering; + New → Room Service Order.

## Design issues

None open.
