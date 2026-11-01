# LFS flow index – Part F workflow as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/lfs-flows.txt` (6 click paths) and screenshots at 1440 / 1280 px.

| Step of F1 "Setting up lost & found" | Click path | Data that must match | State |
|---|---|---|---|
| 1 Categories with value class and retention | LFS-01 → LFS-02 **Add category** `#lfs-p01` → `#added` (Keys & key cards) → **Retention policy sheet** LFS-O01 | Valuable 180 d, general 90 d, perishable 24 h, medicines 72 h (GM approval; FD-23 items) | Passed |
| 2 Locations including the safe | LFS-01 → LFS-03 → **Edit** Valuables safe `#lfs-p02-valuables-safe` → `#saved-rec` | Two-person access on; FD-23 “Front office safe” | Passed |
| 3 Disposal, verification and courier | LFS-04 **Add method** → `#added` · LFS-05 Save `#saved` | IDs and medicines never donated (BR-02); hold 48 h; guest pays | Passed |
| 4 Templates and numbering; FDS-24 linked | LFS-06 **Preview** `#preview` → Save `#saved` · FDS-24 banner → LFS-01 | Next item number LF-2026-0013 = FD-23 | Passed |

Category / location lifecycle Active ↔ Inactive: Active / Inactive pills on LFS-02 (Books & magazines) and LFS-03 (Luggage room 1); the Active switch in LFS-P01 / LFS-P02 changes it (BR-03).
