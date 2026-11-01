# MT flow index – Part F workflows as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/mt-flows.txt` (12 click paths).

| Workflow / step | Click path | Data that must match | State |
|---|---|---|---|
| F1.1 Fault reported | HK-P08 on HK-09 / LA-10 (trades and problem codes of MTS-02) · FD-11 RQ-0422-03 = WO-2232 · MT-P01 (+ New → Work Order) → `#added` | WO-2237 next running number | Passed (phone HM-P02 skipped) |
| F1.2 Queue and assign | MT-02 → Assign (MT-P02) `#p02-2234` → `#assigned-2234` | Vinod P (electrical, free) | Passed |
| F1.3 Technician does the job | MT-14 → Accept & start `#start-2214` → Complete `#done-2214`; parts MT-P03 | Babu Raj, WO-2233 / WO-2214 | Passed |
| F1.4 Verify and close | MT-03 WO-2216 → Verify / close `#verified` | requester Sunita Rao; FD-11 closes for guest jobs | Passed |
| F1.5 Room back in service | MT-03 verified → HK-11 `#hk-p11`; room not usable in MT-P01 → HK-P10 / FD-09 | rooms 214, 513, 411 = HK-11 | Passed |
| F2.1 PM jobs generated | MT-05 Generate jobs `#generated` (MT-X02) | schedules of MTS-07 | Passed |
| F2.2 PM job done | MT-05 → MT-P05 `#p05-1023-01` → `#done-1023-01`; fault found → MT-P01 (WO-2225 from PM-01) | checklist of MTS-07 | Passed |
| F2.3 Room PM with housekeeping | MT-06 Plan `#planned` (HK-P10) → MT-P06 `#p06-311` → `#pmdone-311` (HK-P11) | 90-day rotation of MTS-08 | Passed |
| F2.4 PM compliance | MT-13 → MT-R04 | jobs of MT-05 | Passed |
| F3 Parts, contractor, visit | MT-03 → MT-P03 `#parts` (ST-04) → MT-P04 `#contractor` (approvals RS-20 above ₹25,000) · MT-10 → MT-P07 `#visit-…` | AMC from MTS-10 | Passed (ST, PR, FN placeholders) |
| F4 Utilities and compliance | MT-09 Save `#saved` (water +31 % abnormal, MT-X05) · MT-11 Renew `#renewed-cmp-02` (MT-X06) | thresholds and reminders of MTS-09 / MTS-11 | Passed |

Work order lifecycle: New (WO-2234), Assigned (2214, 2219, 2231, 2235), In progress (2196, 2210, 2233), On hold (2229), Completed (2216, 2230), Verified (2223), Closed (2232 and older), Cancelled (2226); transitions by Assign, Start, Put on hold, Complete, Verify / close, Reopen.
