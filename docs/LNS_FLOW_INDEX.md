# LNS flow index – Part F workflow as click paths (2026-10-31)

Checked with `python tools/flow-check.py docs/checks/lns-flows.txt` (7 click paths) and screenshots at 1440 px.

| Step of F1 "Setting up linen and amenities" | Click path | Data that must match | State |
|---|---|---|---|
| 1 Linen and amenity items linked to store items | LNS-01 → LNS-02 **Add item** `#lns-p01` → `#added` (LN-143 Spa robe) · LNS-03 → **Edit** Sewing kit `#lns-p01-ln-130` → `#saved-item` | LN-101 … LN-112 = the items of the room standards HKS-09; 2 amenities not linked (BR-01) | Passed |
| 2 Locations | LNS-01 → LNS-04 **Add location** → `#added` | 14 locations = Laundry LAS-09 places + linen room, pantries, virtual | Passed |
| 3 Per-room quantity, multiplier, hotel par, reorder points | LNS-01 → LNS-05 **Recalculate** `#recalc` → Save `#saved` → **Par sheet** LNS-O01 | 92 × 2 × 3 = 552 bath towels; pillow cases 1,104; bath mats 276 (GM approval) | Passed |
| 4 Pantry par, discard reasons, counts, uniforms | LNS-05 `#pantry` · LNS-06 Save · LNS-07 **Add item** `#added` → Save → Laundry LA-09 | Uniform codes = LA-09; 3 sets / 4 chef sets (GM approval) | Passed |
| 5 Opening count in LN-06 | – | – | Pending – Linen & Amenities module (prompt 09) |

Item record lifecycle Active ↔ Inactive: Active / Inactive pills on LNS-02, LNS-03, LNS-04 (beige bath towel, herbal soap, pool towel kiosk); the Active switch in LNS-P01 changes it.
