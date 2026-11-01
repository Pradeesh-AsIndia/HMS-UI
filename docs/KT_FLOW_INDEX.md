# KT flow index (2026-11-01)

| Step | Click path | Data at the step | State |
|---|---|---|---|
| 1 KOT sent from the POS, split to stations (KT-X01) | RT-03 check 4609 → Kitchen display → KT-02 | KOT HOT-261022-049, T4, Joseph K | Passed |
| 2 Station sees modifiers, notes, allergens; timers colour | KT-02 | 049 amber 9 min, coconut allergy in red; 053 green | Passed |
| 3 Cook starts / bumps | KT-02 tap item `#tap-049-1` → Cooking/Ready; Bump `#bump-053` | ticket leaves the station, toast | Passed |
| 4 Expo sees the whole order; Ready calls steward / room service (KT-X04) | KT-03 `#ready-1` | IRD 4614 → Ready for delivery (RT-06) | Passed |
| 5 Cancellations struck through, logged as wastage | KT-02 053 line · KT-R02 | idli and vada 1 cancelled 09:43 | Passed |
