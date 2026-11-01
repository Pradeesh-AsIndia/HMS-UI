# LN flow index – Part F workflows as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/ln-flows.txt` (12 / 12 PASS) and screenshots at 1440 px.

| # | Workflow | Click path | Data that must match | State |
|---|---|---|---|---|
| F1 | Pantry top-up | LN-01 → LN-03 (floor 3 default, tabs #f1 … #f5) → **Issue** → LN-O01 `#f3` · **Issue all floors** `#all-floors` → slips `#all` · LN-02 stock → movements `#p01-ln-101` → transfer `#p03-ln-101` | Issue = pantry par (LNS-05) − current; bath towels short by 4 in the linen room | Passed (phone use HM-P06 skipped) |
| F2 | Linen discard | LA-06 **Discard check** → LN-05 `#p04-new` → Submit `#submitted` · **Approve** `#approved-034` → discard note LN-O03 `#d034` | Value = qty × unit cost (LNS-02); October approved ₹13,320.00 = LN-01 tile | Passed |
| F3 | Count and reorder | LN-06 → count sheet LN-O02 → **Start count** `#started` → **Submit** `#submitted` · LN-07 → **Create purchase request** → PR-02 (coming next) | 3 items below reorder = LN-01 / LN-02 | Passed (Purchase not built) |
| – | VIP amenities | HK-23 **Issue amenities** → LN-04 `#p02-512` (VIP 2 standard) → Save → HK-23 `#amen-issued` | VIP standards of HKS-09 | Passed |
| – | Requisitions, uniforms, reports | LN-08 `#received-0423` · LA-09 → LN-10 `#p05-emp-3063` → `#saved` · LN-11 → LN-R01 `#exported` | Requests = LA-09 | Passed |

Discard lifecycle: Draft, Pending approval, Approved, Rejected on LN-05; Approve / Reject change the status (after-state).
