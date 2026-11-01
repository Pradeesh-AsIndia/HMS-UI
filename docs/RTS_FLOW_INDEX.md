# RTS flow index – Part F workflow as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/rts-flows.txt` (10 click paths).

| Step of F1 "Setting up an outlet" | Click path | Data that must match | State |
|---|---|---|---|
| 1 Outlet with hours and charge codes | RTS-01 → RTS-02 **Add** → `#added` | charge codes of FDS-08 | Passed |
| 2 Items imported / entered, modifiers | RTS-01 **Import menu** (RTS-P03) `#imported` → RTS-03 **Add item** (RTS-P01) `#added` → RTS-04 **Add** | BR-01 price, tax, station | Passed |
| 3 Tables drawn, printers tested | RTS-06 **Add** `#added` · RTS-07 **Test print** `#test-kp-03` | KOT routing per station | Passed |
| 4 Discounts, payments, series, layouts | RTS-08 Save `#saved` (to the GM) · RTS-09 Save · RTS-10 **Preview bill** `#preview` → Save | limits 10 / 20 / 30 % / any; series TRV/26-27/ (BR-02) | Passed |
| 5 Validation; test order | RTS-01 **Validate** `#validated` → Fix → RTS-03 | test order in Restaurant POS (next prompt) | Passed (test order pending) |

Menu item lifecycle Active / 86'd / Inactive: tender coconut pudding and catch of the day 86'd, fish and chips Inactive; the Available (86) and Active switches in RTS-P01 change them.
