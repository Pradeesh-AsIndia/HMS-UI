# ST flow index (2026-11-02)

| Step | Click path | Data at the step | State |
|---|---|---|---|
| F1.1 Delivery arrives | ST-03 *Receive* → GRN form GRN-2026-00288 (PO-2026-00308) | 4 lines, ₹38,067.00 (round-off ₹0.20), Cochin Hotel Supplies | Passed |
| F1.2 Save, print, return | *Save GRN* `#saved` → ST-O01; *Return rejected* → ST-05 | stock 6 → 16 glass cleaner …; PO 100 % received | Passed |
| F1.3 Vendor return | ST-05 *Return to vendor* → *Save and print return note* → ST-O03 `#printed` | RTV-2026-0013, shampoo 24, debit note DNR-2026-0008 | Passed |
| F2.1 Requisition | ST-02 *New MR* `#st-p01` → *Submit* `#added`; HOD *Approve* `#ap-…` | HK-MR-2026-0426; BQ-MR-2026-0034 approved | Passed |
| F2.2 Issue | ST-02 *Issue* → ST-04 SI-2026-0392 `#saved` → ST-O02 | ₹10,656.00 at cost, HK-MR-2026-0423 Issued | Passed |
| F2.3 Not in stock | ST-02 *Convert to PR* → PR-03; ST-06 *Create PR* `#prall` | PR-2026-00419 drafted (16 items) | Passed |
| F3.1 Count | ST-07 *Submit* `#submitted` → *Post adjustment* `#posted` | CNT-2026-0008 −₹484.00 → ADJ-2026-0010 | Passed |
| F3.2 Month close | ST-10 checks → valuation → *Post* `#posted` → *Lock month* `#lock` → `#locked` | closing ₹35,56,126.70; JV-2026-10-022 ₹6,76,287.70 Dr = Cr | Passed |
