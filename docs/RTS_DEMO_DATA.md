# RTS demo data – Restaurant POS Setup (2026-11-01)

F&B Manager Farhan Ali, Chef Arun Prakash, Outlet Manager Kiran Pillai, Accounts Priya Menon, GM Vikram Nair. Source: `../live screens_ARCHIVE/rts-builders-2026-11-01/`.

## Outlets

| Code | Outlet | Type | Hours | Charge codes | Licence | Level | Status |
|---|---|---|---|---|---|---|---|
| TRV | Travancore Restaurant | Restaurant | Breakfast 06:30–10:30; Lunch 12:30–15:00; Dinner 19:00–23:00 | TRV · Food 5 %, BF · Breakfast ₹799 (CP), CAKE · Cake, GALA · Gala dinner | – | Normal | Active |
| SFG | Seafood Grill | Restaurant | Dinner 19:00–23:00 | SFG · Food 5 % | – | Normal | Active |
| BAR | Cochin Trade Bar | Bar | All-day 11:00–23:00 | BAR · Liquor – outside GST, BARF · Bar food 5 % (new – add in FDS-08) | FL-3 EKM/2026/0412 · valid to 31 Mar 2027 | Normal | Active |
| IRD | In-room Dining | IRD | All-day 00:00–23:59 | IRD · Food 5 % | – | Room service | Active |
| PCF | Pool Café | Cafe / counter | All-day 10:00–19:00 | TRV · Food 5 % | – | Normal | Inactive |

## Items

| Code | Item | Category | Outlets | Diet | Price | Tax | Station | Status |
|---|---|---|---|---|---|---|---|---|
| MN-095 | Breakfast buffet (non-resident) | Breakfast | TRV | V | ₹799 | F | Hot kitchen | Active |
| MN-096 | Masala omelette | Breakfast | TRV, IRD | E | ₹220 | F | Hot kitchen | Active |
| MN-097 | Idli and vada | Breakfast | TRV, IRD | V | ₹240 | F | Hot kitchen | Active |
| MN-098 | Puttu and kadala curry | Breakfast | TRV, IRD | V | ₹260 | F | Hot kitchen | Active |
| MN-099 | Continental breakfast | Breakfast | IRD | V | ₹650 | F | Cold kitchen / pastry | Active |
| MN-101 | Tomato rasam soup | Soups | TRV, IRD | V | ₹320 | F | Hot kitchen | Active |
| MN-102 | Kozhi clear soup | Soups | TRV, IRD | N | ₹360 | F | Hot kitchen | Active |
| MN-110 | Kerala beef fry | Starters | TRV, BAR, IRD | N | ₹520 | F | Hot kitchen | Active |
| MN-111 | Chilli paneer | Starters | TRV, BAR, IRD | V | ₹460 | F | Hot kitchen | Active |
| MN-112 | Prawn tempura | Starters | SFG, BAR | N | ₹690 | F | Grill | Active |
| MN-120 | Karimeen pollichathu | Mains – Kerala | TRV, SFG | N | ₹780 | F | Hot kitchen | Active |
| MN-121 | Kerala chicken stew | Mains – Kerala | TRV, IRD | N | ₹540 | F | Hot kitchen | Active |
| MN-122 | Malabar fish curry | Mains – Kerala | TRV, IRD | N | ₹620 | F | Hot kitchen | Active |
| MN-123 | Vegetable stew | Mains – Kerala | TRV, IRD | V | ₹420 | F | Hot kitchen | Active |
| MN-124 | Kerala sadya (Sunday lunch) | Mains – Kerala | TRV | V | ₹950 | F | Hot kitchen | Active |
| MN-130 | Paneer butter masala | Mains – Indian | TRV, IRD | V | ₹480 | F | Hot kitchen | Active |
| MN-131 | Butter chicken | Mains – Indian | TRV, IRD | N | ₹560 | F | Tandoor | Active |
| MN-140 | Grilled chicken, herb jus | Mains – Continental | TRV, IRD | N | ₹640 | F | Grill | Active |
| MN-141 | Spaghetti aglio olio | Mains – Continental | TRV, IRD | V | ₹460 | F | Hot kitchen | Active |
| MN-142 | Fish and chips | Mains – Continental | TRV | N | ₹590 | F | Hot kitchen | Inactive |
| MN-145 | Grilled tiger prawns | Mains – Continental | SFG | N | ₹1,450 | F | Grill | Active |
| MN-146 | Catch of the day (per 100 g) | Mains – Continental | SFG | N | ₹380 | F | Grill | 86'd |
| MN-150 | Malabar parotta | Breads | TRV, BAR, IRD | V | ₹90 | F | Hot kitchen | Active |
| MN-151 | Appam (2) | Breads | TRV, IRD | V | ₹120 | F | Hot kitchen | Active |
| MN-152 | Butter naan | Breads | TRV, IRD | V | ₹110 | F | Tandoor | Active |
| MN-160 | Kerala matta rice | Rice | TRV, IRD | V | ₹180 | F | Hot kitchen | Active |
| MN-161 | Thalassery chicken biryani | Rice | TRV, IRD | N | ₹620 | F | Hot kitchen | Active |
| MN-170 | Palada payasam | Desserts | TRV, IRD | V | ₹280 | F | Cold kitchen / pastry | Active |
| MN-171 | Tender coconut pudding | Desserts | TRV, SFG, IRD | V | ₹320 | F | Cold kitchen / pastry | 86'd |
| MN-180 | Fresh lime soda | Beverages | TRV, SFG, BAR, IRD | V | ₹180 | F | Beverage counter | Active |
| MN-181 | South Indian filter coffee | Beverages | TRV, IRD | V | ₹150 | F | Beverage counter | Active |
| MN-182 | Masala chai | Beverages | TRV, IRD | V | ₹130 | F | Beverage counter | Active |
| MN-190 | Kingfisher Premium beer 650 ml | Liquor | BAR, SFG | V | ₹420 | L | Bar | Active |
| MN-191 | Old Monk rum 60 ml | Liquor | BAR | V | ₹340 | L | Bar | Active |
| MN-192 | House red wine (glass) | Liquor | BAR, SFG, TRV | V | ₹650 | L | Bar | Active |
| MN-193 | Cochin Sunset (cocktail) | Liquor | BAR | V | ₹520 | L | – | Active |

## Modifier groups

- Spice level (mandatory, 1–1): Mild ₹0, Medium ₹0, Kerala hot ₹0
- Cooking level (mandatory, 1–1): Medium rare ₹0, Medium ₹0, Well done ₹0
- Choice of side (mandatory, 1–1): Malabar parotta ₹0, Appam ₹0, Kerala matta rice ₹0, Ghee rice ₹60
- Add-ons (optional, 0–3): Extra prawns ₹250, Extra cheese ₹60, Fried egg ₹40
- Egg style (mandatory, 1–1): Fried ₹0, Omelette ₹0, Scrambled ₹0, Poached ₹0
- Milk choice (optional, 0–1): Regular ₹0, Oat milk ₹60, Almond milk ₹80
- Ice cream flavour (mandatory, 1–1): Vanilla ₹0, Chocolate ₹0 – inactive

## Price levels

- Normal: Menu price · TRV, SFG, BAR, PCF · always
- Room service: +10 % on Normal · IRD · Every day 11:00–06:30
- Happy hour: −30 % on liquor · BAR · Mon–Fri 17:00–19:00
- Staff: −50 % on food · TRV · Every day 15:00–17:00
- Member: −10 % on Normal · TRV, SFG, BAR · always
- Festival: Fixed sadya price · TRV · 1–15 Sep 12:00–15:00 – inactive

## Tables

- Travancore Restaurant · Indoor: T1 (4), T2 (4), T3 (2), T4 (4), T5 (4), T6 (2), T7 (4), T8 (4), T9 (2), T10 (4), T11 (4), T12 (2), T13 (4), T14 (4), T15 (6), T16 (6)
- Travancore Restaurant · Outdoor – verandah: V1 (4), V2 (4), V3 (4), V4 (4), V5 (4), V6 (4)
- Travancore Restaurant · Private dining: PD1 (12)
- Seafood Grill · Outdoor – pool side: G1 (4), G2 (4), G3 (4), G4 (4), G5 (4), G6 (4), G7 (4), G8 (4), G9 (6), G10 (6)
- Cochin Trade Bar · Bar counter: B1 (1), B2 (1), B3 (1), B4 (1), B5 (1), B6 (1), B7 (1), B8 (1)
- Cochin Trade Bar · Lounge: L1 (4), L2 (4), L3 (4), L4 (4), L5 (4), L6 (4)

## Printers

- KP-01 Hot kitchen printer – Main kitchen – hot line – 22 Oct 07:05 – OK
- KP-02 Tandoor printer – Main kitchen – tandoor – 22 Oct 07:05 – OK
- KP-03 Pastry printer – Main kitchen – cold kitchen / pastry – 21 Oct 18:30 – paper jam
- KP-04 Grill printer – Seafood Grill – live grill – 21 Oct 18:40 – OK
- BP-01 Bar printer – Cochin Trade Bar – 22 Oct 11:00 – OK
- BL-TRV-1 Bill printer – Travancore 1 – Travancore cashier – 22 Oct 06:25 – OK
- BL-TRV-2 Bill printer – Travancore 2 – Travancore captain station – 22 Oct 06:25 – OK
- BL-SFG-1 Bill printer – Seafood Grill – Seafood Grill counter – 21 Oct 18:40 – OK
- BL-BAR-1 Bill printer – Bar – Cochin Trade Bar counter – 22 Oct 11:00 – OK
- BL-IRD-1 Bill printer – In-room Dining – IRD order desk – 22 Oct 00:05 – OK

## Invoice series

- TRV: TRV/26-27/ next TRV/26-27/00412 · float ₹5,000
- SFG: SFG/26-27/ next SFG/26-27/00098 · float ₹3,000
- BAR: BAR/26-27/ next BAR/26-27/00655 · float ₹3,000
- IRD: IRD/26-27/ next IRD/26-27/00287 · float ₹2,000
- PCF: PCF/26-27/ next PCF/26-27/00001 · float ₹2,000
