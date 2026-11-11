# STS demo data (2026-11-02)

Stores Manager Joseph Chacko (new); Storekeeper Ajith Kumar; Cost Controller Thomas Kurian; Financial Controller Lakshmi Iyer; GM Vikram Nair. Business date Thu 22 Oct 2026. Item codes, rates and units agree with Purchase (PO-2026-00296 … 00310, RC-2026-004 … 013), Minibar (MB-05 costs), Linen (LNS / LN) and Engineering (MT spares).

## Categories and GL (STS-02)

| Category | Sub-category | Code | Inventory GL | Consumption GL | Cost type | Items |
|---|---|---|---|---|---|---|
| Food | Vegetables & fruits | FRP | 1301 Inventory – Food | 5101 Food cost | Food cost | 8 |
| Food | Meat & seafood | MSF | 1301 Inventory – Food | 5101 Food cost | Food cost | 5 |
| Food | Dairy | DRY | 1301 Inventory – Food | 5101 Food cost | Food cost | 5 |
| Food | Grocery | GRO | 1301 Inventory – Food | 5101 Food cost | Food cost | 10 |
| Food | Snacks & confectionery | SNK | 1301 Inventory – Food | 5101 Food cost | Food cost | 9 |
| Beverage | Soft drinks & water | BEV | 1302 Inventory – Beverages | 5102 Beverage cost | Beverage cost | 5 |
| Beverage | Liquor, beer & wine | LIQ | 1303 Inventory – Liquor and wine | 5103 Liquor cost | Beverage cost | 5 |
| Beverage | Bar & F&B consumables | FBC | 1311 Inventory – Bar and F&B consumables | 5105 Bar and F&B consumables | Operating supplies | 3 |
| Tobacco | Tobacco | TOB | 1304 Inventory – Tobacco | 5104 Tobacco cost | Beverage cost | 1 |
| Housekeeping supplies | Cleaning chemicals | HKC | 1305 Inventory – Housekeeping supplies | 5201 Housekeeping supplies consumed | Operating supplies | 5 |
| Housekeeping supplies | Room & washroom supplies | SUP | 1305 Inventory – Housekeeping supplies | 5201 Housekeeping supplies consumed | Operating supplies | 5 |
| Guest amenities | Guest amenities | AMN | 1306 Inventory – Guest amenities | 5202 Guest amenities consumed | Operating supplies | 16 |
| Linen | Linen | LIN | 1307 Inventory – Linen | 5203 Linen consumed | Operating supplies | 18 |
| Engineering spares | Electrical, plumbing & HVAC spares | ENG | 1308 Inventory – Engineering spares | 5301 Repairs and maintenance – spares | Repairs & maintenance | 20 |
| Printing & stationery | Printing & stationery | PRN | 1309 Inventory – Stationery | 5401 Printing and stationery | Operating supplies | 6 |
| Fuel | Diesel & LPG | FUL | 1310 Inventory – Fuel | 5402 Fuel and power | Operating supplies | 2 |

After-state: Food › Kitchen disposables & packaging (KDP) → 1311 / 5105, Operating supplies.

## Units and conversions (STS-03)

- kg (Kilogram), g (Gram), litre (Litre), ml (Millilitre), nos (Numbers (pieces)), bottle (Bottle), can (Can / tin), pair (Pair), roll (Roll), sachet (Sachet), kit (Kit), m (Metre), dozen (Dozen), packet (Packet), case (Case), box (Box)
- Conversions: 1 kg = 1000 g; 1 litre = 1000 ml; 1 dozen = 12 nos. After-states: unit tray; conversion 1 case = 12 bottle.

## Stores (STS-04)

| Code | Store | Type | Responsible | Tracked |
|---|---|---|---|---|
| MAIN | Main store | Main | Joseph Chacko (Stores Manager) | Yes |
| KIT | Kitchen store | Sub-store (department) | Arun Prakash (Executive Chef) – to confirm | No (issues expensed) |
| BAR | Bar store | Sub-store (department) | Rahul Varghese (Bar Manager) – to confirm | Yes |
| MBR | Minibar store | Sub-store (department) | Rahul Varghese (Minibar Manager) | Yes |
| ENG | Engineering store | Sub-store (department) | Rajeev Krishnan (Chief Engineer) | Yes |
| HKL | Housekeeping / linen store | Sub-store (department) | Sunita Rao (Executive Housekeeper) | Yes |

After-state: BQT Banquet store (Sub-store, Anjali Varma, issues expensed).

## Levels (STS-05) – 111 rows

Stores: Main store 40, Kitchen store 14, Bar store 11, Minibar store 14, Engineering store 20, Housekeeping / linen store 12. Minibar levels = MB-05 min / max; linen levels = LNS par table (hotel par, reorder); engineering levels sized to the MT stock counts.

## Valuation and close (STS-06)

- Weighted average; negative stock blocked; receipt tolerance 0 %; count variance tolerance 1 %; month close day 5; valuation change only at financial-year start (BR-03).
- Numbering: MR next HK-MR-2026-0426; GRN next GRN-2026-00288; ISS next SI-2026-0392; TRF next TRF-2026-0048; RTV next RTV-2026-0013; ADJ next ADJ-2026-0010.

## Items (STS-01) – 123 items, 5 inactive (ST-GRO-040, ST-SNK-235, ST-TOB-501, ST-AMN-216, ST-LIN-127), 1 HSN missing (ST-PRN-006)

| Code | Item | Stock unit | Buy by | HSN · tax | Batch | Vendor | Last rate | Storage | Status |
|---|---|---|---|---|---|---|---|---|---|
| ST-FRP-001 | Onion | kg | – | HSN 0703 · GST 0 % | yes, 30 d | V-3001 Ernakulam Fresh Farms | ₹38.00 / kg | Dry | Active |
| ST-FRP-002 | Tomato | kg | – | HSN 0702 · GST 0 % | yes, 7 d | V-3001 Ernakulam Fresh Farms | ₹44.00 / kg | Chilled | Active |
| ST-FRP-003 | Potato | kg | – | HSN 0701 · GST 0 % | yes, 30 d | V-3001 Ernakulam Fresh Farms | ₹34.00 / kg | Dry | Active |
| ST-FRP-004 | Green chilli | kg | – | HSN 0709 · GST 0 % | yes, 7 d | V-3001 Ernakulam Fresh Farms | ₹80.00 / kg | Chilled | Active |
| ST-FRP-005 | Coconut | nos | – | HSN 0801 · GST 0 % | yes, 14 d | V-3001 Ernakulam Fresh Farms | ₹27.00 / nos | Dry | Active |
| ST-FRP-006 | Raw banana (nendran) | kg | – | HSN 0803 · GST 0 % | yes, 7 d | V-3001 Ernakulam Fresh Farms | ₹56.00 / kg | Dry | Active |
| ST-FRP-007 | Curry leaves | kg | – | HSN 1211 · GST 0 % | yes, 3 d | V-3001 Ernakulam Fresh Farms | ₹120.00 / kg | Chilled | Active |
| ST-FRP-008 | Lemon | kg | – | HSN 0805 · GST 0 % | yes, 14 d | V-3001 Ernakulam Fresh Farms | ₹90.00 / kg | Chilled | Active |
| ST-MSF-011 | Karimeen (pearl spot) | kg | – | HSN 0302 · GST 0 % | yes, 2 d | V-3004 Malabar Seafoods & Meats | ₹680.00 / kg | Chilled | Active |
| ST-MSF-012 | Tiger prawns 16/20 | kg | – | HSN 0306 · GST 0 % | yes, 180 d | V-3004 Malabar Seafoods & Meats | ₹920.00 / kg | Frozen | Active |
| ST-MSF-013 | Chicken (curry cut) | kg | – | HSN 0207 · GST 0 % | yes, 3 d | V-3004 Malabar Seafoods & Meats | ₹235.00 / kg | Chilled | Active |
| ST-MSF-014 | Mutton | kg | – | HSN 0204 · GST 0 % | yes, 3 d | V-3004 Malabar Seafoods & Meats | ₹780.00 / kg | Chilled | Active |
| ST-MSF-015 | Seer fish (neymeen) | kg | – | HSN 0302 · GST 0 % | yes, 2 d | V-3004 Malabar Seafoods & Meats | ₹1,150.00 / kg | Chilled | Active |
| ST-DRY-021 | Milk 1 litre pack | packet | – | HSN 0401 · GST 0 % | yes, 3 d | V-3009 Ernakulam Milk Producers' Union | ₹52.00 / packet | Chilled | Active |
| ST-DRY-022 | Curd 1 kg pack | packet | – | HSN 0403 · GST 5 % | yes, 7 d | V-3009 Ernakulam Milk Producers' Union | ₹68.00 / packet | Chilled | Active |
| ST-DRY-023 | Butter 500 g | packet | – | HSN 0405 · GST 5 % | yes, 180 d | V-3009 Ernakulam Milk Producers' Union | ₹265.00 / packet | Chilled | Active |
| ST-DRY-024 | Paneer | kg | – | HSN 0406 · GST 0 % | yes, 10 d | V-3009 Ernakulam Milk Producers' Union | ₹390.00 / kg | Chilled | Active |
| ST-DRY-025 | Fresh cream 1 litre | packet | – | HSN 0401 · GST 5 % | yes, 21 d | V-3009 Ernakulam Milk Producers' Union | ₹310.00 / packet | Chilled | Active |
| ST-GRO-031 | Basmati rice 1121 | kg | – | HSN 1006 · GST 5 % | yes, 365 d | V-3015 Spice Coast Traders | ₹200.00 / kg | Dry | Active |
| ST-GRO-032 | Toor dal | kg | – | HSN 0713 · GST 5 % | yes, 365 d | V-3015 Spice Coast Traders | ₹142.00 / kg | Dry | Active |
| ST-GRO-033 | Sunflower oil 15 litre tin | can | – | HSN 1512 · GST 5 % | yes, 270 d | V-3015 Spice Coast Traders | ₹2,150.00 / can | Dry | Active |
| ST-GRO-034 | Sugar | kg | – | HSN 1701 · GST 5 % | yes, 730 d | V-3015 Spice Coast Traders | ₹44.00 / kg | Dry | Active |
| ST-GRO-035 | Jaggery | kg | – | HSN 1701 · GST 5 % | yes, 180 d | V-3015 Spice Coast Traders | ₹78.00 / kg | Dry | Active |
| ST-GRO-036 | Coconut oil 15 litre tin | can | – | HSN 1513 · GST 5 % | yes, 270 d | V-3015 Spice Coast Traders | ₹3,150.00 / can | Dry | Active |
| ST-GRO-037 | Wheat flour (atta) | kg | – | HSN 1101 · GST 0 % | yes, 90 d | V-3015 Spice Coast Traders | ₹41.00 / kg | Dry | Active |
| ST-GRO-038 | Matta rice (Kerala red rice) | kg | – | HSN 1006 · GST 5 % | yes, 365 d | V-3015 Spice Coast Traders | ₹62.00 / kg | Dry | Active |
| ST-GRO-039 | Black pepper | kg | – | HSN 0904 · GST 5 % | yes, 540 d | V-3015 Spice Coast Traders | ₹690.00 / kg | Dry | Active |
| ST-GRO-040 | Cardamom (green) | kg | – | HSN 0908 · GST 5 % | yes, 540 d | V-3015 Spice Coast Traders | ₹2,650.00 / kg | Dry | Inactive |
| ST-SNK-201 | Potato chips 52 g | packet | case of 48 | HSN 2005 · GST 18 % | yes, 120 d | V-3015 Spice Coast Traders | ₹2,400.00 / case | Dry | Active |
| ST-SNK-211 | Cashew nuts salted 50 g | packet | case of 48 | HSN 2008 · GST 18 % | yes, 180 d | V-3015 Spice Coast Traders | ₹3,600.00 / case | Dry | Active |
| ST-SNK-221 | Kerala banana chips 100 g | packet | case of 36 | HSN 2008 · GST 18 % | yes, 60 d | V-3015 Spice Coast Traders | ₹1,620.00 / case | Dry | Active |
| ST-SNK-231 | Milk chocolate bar 40 g | nos | case of 60 | HSN 1806 · GST 18 % | yes, 270 d | V-3015 Spice Coast Traders | ₹3,000.00 / case | Dry | Active |
| ST-SNK-235 | Dark chocolate 100 g | nos | case of 30 | HSN 1806 · GST 18 % | yes, 270 d | V-3015 Spice Coast Traders | ₹3,300.00 / case | Dry | Inactive |
| ST-SNK-241 | Butter cookies 75 g | packet | case of 48 | HSN 1905 · GST 18 % | yes, 180 d | V-3015 Spice Coast Traders | ₹1,920.00 / case | Dry | Active |
| ST-SNK-251 | Instant noodles cup 70 g | nos | case of 24 | HSN 1902 · GST 18 % | yes, 240 d | V-3015 Spice Coast Traders | ₹1,560.00 / case | Dry | Active |
| ST-SNK-261 | Masala peanuts 50 g | packet | case of 48 | HSN 2008 · GST 18 % | yes, 120 d | V-3015 Spice Coast Traders | ₹1,440.00 / case | Dry | Active |
| ST-SNK-271 | Trail mix 50 g | packet | case of 48 | HSN 2008 · GST 18 % | yes, 120 d | V-3015 Spice Coast Traders | ₹2,640.00 / case | Dry | Active |
| ST-BEV-011 | Packaged drinking water 500 ml | bottle | case of 24 | HSN 2201 · GST 18 % | yes, 365 d | V-3015 Spice Coast Traders | ₹432.00 / case | Dry | Active |
| ST-BEV-014 | Sparkling water 330 ml | bottle | case of 24 | HSN 2201 · GST 18 % | yes, 365 d | V-3015 Spice Coast Traders | ₹1,680.00 / case | Dry | Active |
| ST-BEV-021 | Soft drink can 330 ml (cola / lemon) | can | case of 24 | HSN 2202 · GST 18 % | yes, 270 d | V-3015 Spice Coast Traders | ₹1,080.00 / case | Dry | Active |
| ST-BEV-031 | Fruit juice tetra pack 200 ml | packet | case of 27 | HSN 2009 · GST 18 % | yes, 180 d | V-3015 Spice Coast Traders | ₹1,485.00 / case | Dry | Active |
| ST-BEV-041 | Energy drink can 250 ml | can | case of 24 | HSN 2202 · GST 18 % | yes, 365 d | V-3015 Spice Coast Traders | ₹2,040.00 / case | Dry | Active |
| ST-LIQ-101 | Beer can 330 ml (lager) | can | case of 24 | HSN 2203 · Outside GST | yes, 180 d | V-3022 Kerala State Beverages Corp. | ₹3,840.00 / case | Bar | Active |
| ST-LIQ-102 | Beer bottle 650 ml (lager) | bottle | case of 12 | HSN 2203 · Outside GST | yes, 180 d | V-3022 Kerala State Beverages Corp. | ₹1,980.00 / case | Bar | Active |
| ST-LIQ-111 | Whisky miniature 50 ml | bottle | case of 120 | HSN 2208 · Outside GST | no | V-3022 Kerala State Beverages Corp. | ₹25,200.00 / case | Bar | Active |
| ST-LIQ-121 | Red wine 750 ml | bottle | case of 12 | HSN 2204 · Outside GST | no | V-3022 Kerala State Beverages Corp. | ₹7,800.00 / case | Bar | Active |
| ST-LIQ-131 | Brandy 750 ml | bottle | case of 12 | HSN 2208 · Outside GST | no | V-3022 Kerala State Beverages Corp. | ₹8,960.00 / case | Bar | Active |
| ST-FBC-001 | Paper straws | nos | packet of 1000 | HSN 3923 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹900.00 / packet | Dry | Active |
| ST-FBC-002 | Cocktail napkins | nos | packet of 1000 | HSN 4818 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹700.00 / packet | Dry | Active |
| ST-FBC-003 | Coasters | nos | packet of 500 | HSN 4823 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹4,000.00 / packet | Dry | Active |
| ST-TOB-501 | Cigarettes king size (pack of 20) | packet | box of 50 | HSN 2402 · GST 40 % | yes, 365 d | V-3015 Spice Coast Traders | ₹21,000.00 / box | Dry | Inactive |
| ST-HKC-401 | Bathroom cleaner 5 litre | can | – | HSN 3402 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹585.00 / can | Dry | Active |
| ST-HKC-402 | Glass cleaner 5 litre | can | – | HSN 3402 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹610.00 / can | Dry | Active |
| ST-HKC-403 | Floor cleaner 5 litre | can | – | HSN 3402 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹495.00 / can | Dry | Active |
| ST-HKC-404 | Liquid detergent 20 litre | can | – | HSN 3402 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,790.00 / can | Dry | Active |
| ST-HKC-405 | Fabric softener 20 litre | can | – | HSN 3809 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,380.00 / can | Dry | Active |
| ST-SUP-301 | Toilet roll | roll | packet of 48 | HSN 4818 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,296.00 / packet | Dry | Active |
| ST-SUP-302 | Facial tissue box | box | packet of 36 | HSN 4818 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,008.00 / packet | Dry | Active |
| ST-SUP-303 | Garbage bag 19 x 21 in | nos | packet of 100 | HSN 3923 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹380.00 / packet | Dry | Active |
| ST-SUP-304 | Mop head (cotton) | nos | – | HSN 9603 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹165.00 / nos | Dry | Active |
| ST-SUP-305 | Disposable gloves (box of 100) | box | – | HSN 4015 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹280.00 / box | Dry | Active |
| ST-AMN-201 | Shampoo 30 ml bottle | bottle | packet of 200 | HSN 3305 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹2,800.00 / packet | Dry | Active |
| ST-AMN-202 | Conditioner 30 ml bottle | bottle | packet of 200 | HSN 3305 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹2,800.00 / packet | Dry | Active |
| ST-AMN-203 | Body wash 30 ml bottle | bottle | packet of 200 | HSN 3401 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹2,800.00 / packet | Dry | Active |
| ST-AMN-204 | Soap 40 g | nos | packet of 250 | HSN 3401 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹2,000.00 / packet | Dry | Active |
| ST-AMN-205 | Dental kit | kit | packet of 100 | HSN 9603 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹2,200.00 / packet | Dry | Active |
| ST-AMN-206 | Shaving kit | kit | packet of 100 | HSN 3307 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,800.00 / packet | Dry | Active |
| ST-AMN-207 | Comb | nos | packet of 200 | HSN 9615 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹600.00 / packet | Dry | Active |
| ST-AMN-208 | Sewing kit | kit | packet of 100 | HSN 6308 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹900.00 / packet | Dry | Active |
| ST-AMN-209 | Shower cap | nos | packet of 200 | HSN 3926 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹1,200.00 / packet | Dry | Active |
| ST-AMN-210 | Vanity kit | kit | packet of 100 | HSN 3307 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,500.00 / packet | Dry | Active |
| ST-AMN-211 | Slippers (pair) | pair | packet of 50 | HSN 6405 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹1,900.00 / packet | Dry | Active |
| ST-AMN-212 | Laundry bag | nos | packet of 100 | HSN 6305 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹800.00 / packet | Dry | Active |
| ST-AMN-213 | Tea / coffee tray set | kit | packet of 50 | HSN 0902 · GST 5 % | yes, 180 d | V-3040 Cochin Hotel Supplies | ₹1,750.00 / packet | Dry | Active |
| ST-AMN-214 | Sugar sachet | sachet | packet of 500 | HSN 1701 · GST 5 % | yes, 365 d | V-3040 Cochin Hotel Supplies | ₹450.00 / packet | Dry | Active |
| ST-AMN-215 | Creamer sachet | sachet | packet of 500 | HSN 0402 · GST 5 % | yes, 180 d | V-3040 Cochin Hotel Supplies | ₹900.00 / packet | Dry | Active |
| ST-AMN-216 | Herbal soap 50 g | nos | packet of 100 | HSN 3401 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,100.00 / packet | Dry | Inactive |
| ST-LIN-101 | Bath towel 70 x 140 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹520.00 / nos | Dry | Active |
| ST-LIN-102 | Hand towel 50 x 90 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹210.00 / nos | Dry | Active |
| ST-LIN-103 | Bath mat 50 x 80 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹260.00 / nos | Dry | Active |
| ST-LIN-111 | Bathrobe (L / XL) | nos | – | HSN 6307 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹1,450.00 / nos | Dry | Active |
| ST-LIN-113 | Bed sheet king 274 x 297 cm | nos | packet of 10 | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹11,800.00 / packet | Dry | Active |
| ST-LIN-114 | Bed sheet single 183 x 274 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹720.00 / nos | Dry | Active |
| ST-LIN-115 | Duvet cover king | nos | packet of 10 | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹16,500.00 / packet | Dry | Active |
| ST-LIN-116 | Duvet king (microfibre) | nos | – | HSN 9404 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹3,200.00 / nos | Dry | Active |
| ST-LIN-117 | Pillow case 50 x 75 cm | nos | packet of 20 | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹4,800.00 / packet | Dry | Active |
| ST-LIN-118 | Pillow (hollow fibre) | nos | – | HSN 9404 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹650.00 / nos | Dry | Active |
| ST-LIN-119 | Mattress protector king | nos | – | HSN 9404 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,900.00 / nos | Dry | Active |
| ST-LIN-120 | Face towel 30 x 30 cm | nos | packet of 24 | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹1,680.00 / packet | Dry | Active |
| ST-LIN-121 | Pool towel 90 x 180 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹690.00 / nos | Dry | Active |
| ST-LIN-122 | Table cloth 180 x 180 cm | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹980.00 / nos | Dry | Active |
| ST-LIN-123 | Napkin 50 x 50 cm | nos | dozen of 12 | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹1,140.00 / dozen | Dry | Active |
| ST-LIN-125 | Kitchen apron (pool) | nos | – | HSN 6211 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹180.00 / nos | Dry | Active |
| ST-LIN-126 | Spa sheet single | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹540.00 / nos | Dry | Active |
| ST-LIN-127 | Bath towel – beige (old design) | nos | – | HSN 6302 · GST 5 % | no | V-3040 Cochin Hotel Supplies | ₹480.00 / nos | Dry | Inactive |
| ST-PRN-001 | Key card RFID (blank) | nos | box of 500 | HSN 8523 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹9,500.00 / box | Dry | Active |
| ST-PRN-002 | Registration card pad (100 sheets) | packet | – | HSN 4820 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹165.00 / packet | Dry | Active |
| ST-PRN-003 | Letterhead A4 (500 sheets) | packet | – | HSN 4911 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,450.00 / packet | Dry | Active |
| ST-PRN-004 | POS paper roll 80 mm | roll | box of 50 | HSN 4823 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹2,750.00 / box | Dry | Active |
| ST-PRN-005 | Ball pen blue | nos | box of 50 | HSN 9608 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹350.00 / box | Dry | Active |
| ST-PRN-006 | A4 copier paper 75 GSM (ream) | packet | box of 5 | HSN missing · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹1,375.00 / box | Dry | Active |
| ST-FUL-001 | Diesel (DG sets) | litre | – | HSN 2710 · Outside GST | no | V-3022 Kerala State Beverages Corp. | ₹93.00 / litre | Engineering | Active |
| ST-FUL-002 | LPG cylinder 19 kg (commercial) | can | – | HSN 2711 · GST 18 % | no | V-3040 Cochin Hotel Supplies | ₹2,150.00 / can | Engineering | Active |
| ST-ENG-009 | Bedside switch panel | nos | – | HSN 8536 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹1,650.00 / nos | Engineering | Active |
| ST-ENG-018 | Refrigerant R-410A (kg) | kg | can of 11 | HSN 2903 · GST 18 % | no | V-2020 Daikin Airconditioning India | ₹9,790.00 / can | Engineering | Active |
| ST-ENG-027 | Flush valve kit | nos | – | HSN 8481 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹1,180.00 / nos | Engineering | Active |
| ST-ENG-031 | Thermostat (VRV wired) | nos | – | HSN 9032 · GST 18 % | no | V-2020 Daikin Airconditioning India | ₹3,450.00 / nos | Engineering | Active |
| ST-ENG-035 | Mixer cartridge 35 mm | nos | – | HSN 8481 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹980.00 / nos | Engineering | Active |
| ST-ENG-036 | Solar / heat pump thermostat | nos | – | HSN 9032 · GST 18 % | no | V-2020 Daikin Airconditioning India | ₹2,850.00 / nos | Engineering | Active |
| ST-ENG-044 | AA batteries (4) | packet | box of 25 | HSN 8506 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹3,250.00 / box | Engineering | Active |
| ST-ENG-047 | LED lamp 7 W E14 | nos | – | HSN 9405 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹95.00 / nos | Engineering | Active |
| ST-ENG-052 | Wi-Fi access point | nos | – | HSN 8517 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹7,800.00 / nos | Engineering | Active |
| ST-ENG-061 | Curtain track bracket | nos | – | HSN 8302 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹85.00 / nos | Engineering | Active |
| ST-ENG-074 | Gypsum board 6 x 4 ft | nos | – | HSN 6809 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹640.00 / nos | Engineering | Active |
| ST-ENG-081 | Door gasket – cold room (m) | m | – | HSN 4016 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹420.00 / m | Engineering | Active |
| ST-ENG-090 | Anti-skid floor tile 300 mm | nos | box of 10 | HSN 6907 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹1,650.00 / box | Engineering | Active |
| ST-ENG-101 | LED panel 2 x 2 ft 36 W | nos | – | HSN 9405 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹1,180.00 / nos | Engineering | Active |
| ST-ENG-102 | Contactor 32 A 3-pole | nos | – | HSN 8536 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹1,450.00 / nos | Engineering | Active |
| ST-ENG-103 | Brass burner 4 inch | nos | – | HSN 7321 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹1,520.00 / nos | Engineering | Active |
| ST-ENG-104 | Thermocouple | nos | – | HSN 9025 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹380.00 / nos | Engineering | Active |
| ST-ENG-105 | AHU pre-filter 24 x 24 in | nos | – | HSN 8421 · GST 18 % | no | V-2020 Daikin Airconditioning India | ₹640.00 / nos | Engineering | Active |
| ST-ENG-106 | MCB 16 A 2-pole | nos | – | HSN 8536 · GST 18 % | no | V-3012 Bharat Electricals Kochi | ₹395.00 / nos | Engineering | Active |
| ST-ENG-107 | Ball valve 1/2 in (brass) | nos | – | HSN 8481 · GST 18 % | no | V-2040 Hotel Kitchen Systems Kochi | ₹240.00 / nos | Engineering | Active |

After-states: Add item → ST-GRO-041 Black tea powder (CTC) 1 kg (#added); Import items-oct-2026.xlsx → ST-ENG-110, ST-ENG-111, ST-ENG-112, ST-ENG-113, ST-ENG-114 added, ST-ENG-105 skipped (#imported).

