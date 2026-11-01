# RT flow index – Part F workflows (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/rt-flows.txt` (12 click paths).

| Workflow | Click path | Data that must match | State |
|---|---|---|---|
| F1 Dine-in to settlement | RT-02 → RT-P01 (T1) → RT-03 → item → Send KOT (RT-X01, KT-02) → Print bill RT-05 → Settle (room → FD-08) · discount RT-P04 | prices of RTS-03, GST 5 %, series TRV/26-27/ | Passed (kitchen ready in KT pending) |
| F2 In-room dining | RT-06 New order → `#ordered` → Delivered `#dlv-4606` (RT-X02 → FD-08) → Tray cleared | room 104 order 4602 ₹1,113.00 = FD-08 | Passed |
| F3 Void and cancellation control | RT-P03 `#voided` · RT-P06 `#reopened` · RT-P07 · RT-R04 | void 4604, re-open 4611 | Passed |
| F4 Outlet day close | RT-09 → RT-10 steps → Close shift (RT-O03, FD-P58) → Close outlet day (RT-X06) | cash ₹6,678.00, difference ₹0.00 | Passed |

Check / bill lifecycle: Open (4608, 4609, 4610), Bill printed (4607), Settled (4601, 4603, 4605), Re-opened (4611), Void (4604).
