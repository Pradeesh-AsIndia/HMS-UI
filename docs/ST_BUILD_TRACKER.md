# ST build tracker – Stores & Inventory (HTML + CSS only)

> Brief: `docs/ST_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/st_*.txt` · Demo: `docs/ST_DEMO_DATA.md` · Kit: `../live screens_ARCHIVE/st-builders-2026-11-02/`.

**Last updated:** 2026-11-02

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| ST-01 | Stores Dashboard | Main screen | stores-and-inventory/st-01-stores-dashboard/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: greeting, 5 tiles (deliveries due, MRs pending issue 3, below reorder 16, expiring 10, slow 6), cards for deliveries, requisitions, low stock, expiry, slow stock, value by store, report links; tiles open ST-03 / ST-02 / ST-06. |
| ST-02 | Material Requisitions | Main screen | stores-and-inventory/st-02-material-requisitions/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 13 requisitions with every status, views, HOD Approve / Reject / Submit after-states, Issue → ST-04, Convert to PR → PR-03. |
| ST-P01 | Material Requisition | Pop-up | stores-and-inventory/st-02-material-requisitions/#st-p01 | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: full-screen sheet: MR no., department, store, required by, par-based, 5 lines with stock available; Submit → #added (HK-MR-2026-0426), Save draft → #drafted. |
| ST-03 | Goods Received Note | Main screen | stores-and-inventory/st-03-goods-received-note/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: POs to receive (due today, tomorrow, overdue), 8 GRNs with views, GRN forms for PO-2026-00308 (GRN-2026-00288) and PO-2026-00310 with lines, rejection reasons, batch / expiry, quality check, totals; Save → #saved with stock effect; Print → ST-O01; Return rejected → ST-05. |
| ST-04 | Issue | Main screen | stores-and-inventory/st-04-issue/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: requisitions waiting for issue, 7 issues of October, issue forms SI-2026-0392 / 0393 (FEFO, signature captured, value at cost); Issue → #saved; Print → ST-O02. |
| ST-05 | Transfers & Returns | Main screen | stores-and-inventory/st-05-transfers-and-returns/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: three types (store transfer, return from department, return to vendor) shown by radio, debit note request, Save → #saved, Save and print return note → ST-O03; register of 3 documents. |
| ST-06 | Stock on Hand | Main screen | stores-and-inventory/st-06-stock-on-hand/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 102 stock lines in 5 tracked stores, value ₹35,56,126.70, views (below reorder 16, expiring, slow, per store), Create PR after-states (PR-2026-00419). |
| ST-P02 | Item Ledger | Pop-up | stores-and-inventory/st-06-stock-on-hand/#led-… | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: one ledger per stock line: opening, movements with document links to ST-09, running balance, closing = stock on hand. |
| ST-07 | Physical Verification | Main screen | stores-and-inventory/st-07-physical-verification/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 3 counts, count form CNT-2026-0008 with freeze, variance, reasons above 1 % tolerance; Submit → #submitted (approval within ₹5,000), Post adjustment → #posted (ADJ-2026-0010 −₹484.00). |
| ST-08 | Stores Cash Book | Main screen | stores-and-inventory/st-08-stores-cash-book/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: imprest ₹10,000.00, 6 cash purchases, balance ₹6,060.00; Add entry → #added (CP-2026-0047), Replenishment request → #replenish. |
| ST-09 | Document Detail View | Main screen | stores-and-inventory/st-09-document-detail-view/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: register of 42 documents with type views; one page per document (requisition, GRN, issue, transfer / return, adjustment, count, cash purchase) with details, lines, approvals, linked documents, print / export. |
| ST-10 | Inventory Month Close | Main screen | stores-and-inventory/st-10-inventory-month-close/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: months list, 3-step wizard (checks with acknowledge, valuation with closing stock ₹35,56,126.70 and roll-forward, journal Dr = Cr), Post → #posted, Lock month confirm → #locked. |
| ST-X01 | Valuation engine | Background process | System notes on ST-01 … ST-09 | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: static equivalent – weighted average cost, stock values shown at cost. |
| ST-X02 | Reorder monitor | Background process | System notes on ST-01, ST-06 | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: static equivalent – items at reorder → draft PR-2026-00419 / PR-2026-00406. |
| ST-X03 | Expiry monitor | Background process | System notes on ST-01, ST-03, ST-04, ST-06 | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: static equivalent – batches within 30 days, FEFO suggestion. |
| ST-X04 | Month-end poster | Background process | ST-10 step 3 and System notes | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: static equivalent – journal JV-2026-10-022. |
| ST-O01 | GRN | Output | stores-and-inventory/st-o01-grn/ (one page per GRN) | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 10 print pages with lines, totals and signature boxes. |
| ST-O02 | Issue slip | Output | stores-and-inventory/st-o02-issue-slip/ (one page per issue) | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 9 print pages. |
| ST-O03 | Return to vendor note | Output | stores-and-inventory/st-o03-return-to-vendor-note/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: RTV-2026-0012 and RTV-2026-0013 with debit note request. |
| ST-R01 | Stock summary | Report | stores-and-inventory/st-r01-stock-summary/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: opening, receipts, returns, adjustments, consumption, closing by store and category – adds up to the closing stock. |
| ST-R02 | Consumption by department | Report | stores-and-inventory/st-r02-consumption-by-department/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: ₹6,75,017.70 by 8 departments with September comparison. |
| ST-R03 | GRN register | Report | stores-and-inventory/st-r03-grn-register/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 8 GRNs and receipts by vendor. |
| ST-R04 | Expiry and slow-moving | Report | stores-and-inventory/st-r04-expiry-and-slow-moving/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 10 batches and 6 idle items with value. |
| ST-R05 | Variance (verification) | Report | stores-and-inventory/st-r05-variance-verification/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 3 counts and the lines of CNT-2026-0008. |
| ST-R06 | Reorder report | Report | stores-and-inventory/st-r06-reorder-report/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 16 items with suggested order quantity and value. |
| ST-R07 | Stores cash book | Report | stores-and-inventory/st-r07-stores-cash-book-report/ | Done | 2026-11-02 checked in the browser at 360 – 2560 px (overflow audit 0 problems), links and anchors 0 broken: 6 cash purchases, totals and balance. |

## Open links

- Payables (FN-AP) bill passing and debit notes: GRN and return documents name the bill / debit note; the FN screens are built in prompt 27.
- Cost Control (CC), General Ledger (AC): consumption and the month-end journal are shown as results (JV-2026-10-022); the AC screens come in prompts 25 / 29.

## Workflow runs (Part F)

- 2026-11-02 F1 Receiving goods, F2 Requisition and issue, F3 Month close: `python tools/flow-check.py docs/checks/st-flows.txt` → 17 / 17 PASS.

## Pending workflows

- None.

## Decisions

- 2026-11-02 Files follow the project layout (folder per screen). GRN forms (ST-03) and issue forms (ST-04) are one page per open PO / approved requisition; every stores document has a page under ST-09 (42 + 8 documents that exist only as after-states).
- 2026-11-02 Stores go on screen with the quantities of Minibar (MB-05), Engineering (MT spares), Purchase (PO-2026-00296 … 00310) and Linen (LN) – GRN totals agree with the PO totals; the weighted average cost of minibar items equals the MB-05 cost.
- 2026-11-02 The Kitchen store is not tracked (STS-04): its issues are consumption and it is not in the stock list.
- 2026-11-02 Month Close (ST-10): business date is 22 Oct, so the wizard shows October as a month-to-date preview; Post and Lock show what happens on 01 – 05 Nov. Month-to-date flows (opening, receipts, consumption) are shares that add up to the stock list.
- 2026-11-02 Item ledger (ST-P02) lists the documents of this demo plus a summary line for the daily documents so that the balance reaches today's stock.
- 2026-11-02 Numbers: MR with department code (HK-MR-2026-0426 next), GRN-2026-00288, SI-2026-0392, TRF-2026-0048, RTV-2026-0013, ADJ-2026-0010 as in STS-06; the cash GRN of a cash purchase is the CP document itself.

## Design issues

None open.
