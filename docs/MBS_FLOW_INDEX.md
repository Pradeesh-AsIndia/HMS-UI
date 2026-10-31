# MBS flow index – Part F workflow as click paths (2026-10-31)

Checked with `python tools/flow-check.py docs/checks/mbs-flows.txt` (every step is a link or button on the previous page; every `#after-state` exists) and by screenshots at 1440 px.

| # | Step of F1 "Setting up the minibar" | Click path (built pages) | Data that must match | State |
|---|---|---|---|---|
| 1 | Store items → minibar items with price, tax, charge code | MBS-01 card **Items & prices** → MBS-02 → **Add item** `#mbs-p01` → Save → `#added` (MI-16 Trail mix, ST-SNK-271, MB, ₹170.00 in draft MPV-2027-01) · **Edit** `#mbs-p01-mi-06` → `#saved-item` | 15 items, MB (GST 18 %) / BAR (outside GST) from FDS-08; prices of MPV-2026-02 agree with the MB postings on FD-08 | Passed (Stores itself – prompt 23) |
| 1b | GM approves prices | MBS-02 **New price version** → `#pending` (MPV-2027-02) → RS-20 approvals | MPV-2026-04 Pending approval since 21 Oct 16:10; MPV-2026-03 Approved, switches on 01 Nov (MBS-X02) | Passed (DA-03 = RS-20 until built) |
| 2 | Layouts per room type; menu card | MBS-01 → MBS-03 → **Add layout** → `#added` (L-04 Club floor) → **Copy layout** `#copied-l-02` → **Layout chart** MBS-O02 · MBS-02 **Menu card** → MBS-O01 → Export `#exported` | GDLX / PDLX → Standard (rooms 101, 201 without minibar), DLXS / PRMS → Suite, 90 of 92 rooms; the menu card prices = MBS-02 | Passed |
| 3 | Posting, late-charge, complimentary, stock and lock rules | MBS-01 → MBS-04 Save `#saved` · MBS-05 **Add rule** → `#added` (CR-11, pending) → RS-20 · MBS-06 Save `#saved` · MBS-07 **Test connection** `#tested` → Save `#saved` | Grace 30 min, late 2 days, write-off ₹200.00; water 2 per guest per day; expiry 7 days, monthly, 2 %; sensors later | Passed |
| 4 | Validation on MBS-01 | MBS-01 **Validate** → `#validated` → Fix links → MBS-02 / MBS-05 | 3 of 5 checks pass: MI-14 masala peanuts has no price (Suite layout), CR-09 waits for the GM | Passed |

Price-version lifecycle: every status (Draft, Pending approval, Approved, Active, Superseded) is on the MBS-02 timeline with colour + icon + label; New price version creates a pending version (after-state).
