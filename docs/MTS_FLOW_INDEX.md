# MTS flow index – Part F workflow as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/mts-flows.txt` (12 click paths) and screenshots at 1440 / 1280 px.

| Step of F1 "Setting up engineering" | Click path | Data that must match | State |
|---|---|---|---|
| 1 Categories, problem codes; SLA approved | MTS-01 → MTS-02 **Add problem** (MTS-P01) → `#added` · MTS-03 **Save** → `#saved` (to the GM) → approvals RS-20 | 11 trades; HK-P08 shows the same codes; SLA = GM approval | Passed |
| 2 Technicians and locations | MTS-04 **Add** → `#added` · MTS-05 **Add** → `#added` | Shift codes of HKS-04; public areas of HKS-07 | Passed |
| 3 Assets with QR, PM for critical assets, room PM | MTS-01 **Import assets** (MTS-P03) → `#imported` · MTS-06 **Add asset** (MTS-P02) → `#added` → MTS-O01 · MTS-07 **Add** → `#added` · MTS-08 **Save** | BR-01: 3 critical assets without PM until PM-16 is added | Passed |
| 4 Meters, contracts, compliance, limits | MTS-09 / 10 / 11 **Add** → `#added` · MTS-12 **Save** | AMC assets exist in the asset master; ₹25,000 / ₹10,000 | Passed |
| 5 Validation; PM jobs for the first month | MTS-01 **Validate** → `#validated` → MTS-07 → plan MTS-O02 | 1,105 PM jobs in the year | Passed (jobs themselves in MT) |

Asset / contract lifecycle Active → Expired → Active (renewed) / Inactive: UPS warranty Expired, CCTV AMC Expired, AC / VRV renewal added as a new Active contract, DG set 3 and EPABX Inactive.
