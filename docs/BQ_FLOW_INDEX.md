# BQ flow index (2026-11-02)

| Workflow | Click path | Data at the step | State |
|---|---|---|---|
| F1 Enquiry to definite | BQ-01 New enquiry → BQ-02 `#bq-p01` Save `#enq-saved` → BQ-03 → BQ-02 Proposal `#pp-0` → BQ-O01 `#sent` → BQ-04 New → BQ-05 new `#saved` → BQ-05 Send contract → BQ-O02 → Record advance `#bq-p04` → Rooms → RS-14 | ENQ-2026-0222; PRP-2026-0233 ₹9,35,740.00; EVT-2026-0158 Tentative; CON-2026-0137; RC-26-27-00125 ₹9,43,543.00; GRP-0001 | Passed |
| F2 BEO and event day | BQ-05 Create BEO → BQ-06 `#new-0141` → `#b-3` Acknowledge `#ak-3-3` → Revise → BQ-O04 → Issue → KT-06 → BQ-07 | BEO-2026-0418 v2 (110 → 120); KT-06 Infosys lunch 18 kg chicken stew | Passed |
| F3 Billing | BQ-07 Close function → BQ-08 `#closed` → Generate invoice → BQ-O05 → Settle `#settled` / Transfer → FD-17 | 124 billed (> 120); IGST ₹61,128.00; balance ₹1,07,793.00 | Passed (refund via FN pending) |
| F4 Cancellation | BQ-05 Cancel event `#bq-p05` → `#ev-cancelled` → BQ-R07 | 50 % slab ₹9,43,542.75; refund nil | Passed (approval DA-03 pending) |
