# PRS flow index (2026-11-02)

| Step | Click path | Data at the step | State |
|---|---|---|---|
| F1.1 Purchase creates the vendor with GSTIN, PAN, MSME, bank and documents | PRS-01 *Add vendor* → PRS-P01 `#prs-p01` → *Save vendor* `#added` | V-3044 Vembanad Florists, Pending approval, GSTIN / PAN checked (PRS-X01) | Passed |
| F1.2 The Financial Controller verifies and approves | PRS-01 callout or row *Approve* `#ap-v1052` | V-1052 Cochin Wash Hub → Approved, bank Verified, by Lakshmi Iyer | Passed |
| F1.3 Only approved vendors appear on RFQs and POs | PRS-01 legend; *Hold* `#hold-v2011` → `#hd-v2011`; *Blacklist* `#black-v1047` → `#bk-v1047` | Kone → On hold; Royal Uniform Care → Blacklisted | Passed (PR side when prompt 21 is built) |
| F2 Setup chain | PRS-02 `#added` → PRS-03 *Test* `#test` / *Save* `#saved` → PRS-04 `#saved` → PRS-05 `#added` | Flowers & decor; PO ₹1,45,000 → Sanjay Menon → Lakshmi Iyer; GM approval banner; 21 days term | Passed |
