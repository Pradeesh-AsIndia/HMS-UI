# PR demo data (2026-11-02)

Purchase Manager Sanjay Menon; Financial Controller Lakshmi Iyer; GM Vikram Nair; Accounts George Mathew; Storekeeper Ajith Kumar (new). Business date Thu 22 Oct 2026, 09:42. Vendors, matrix, rules and numbers come from `docs/PRS_DEMO_DATA.md`.

## Purchase requisitions

| PR | Date | Department · requester | Type | Value (est.) | Approval path | Status | PO |
|---|---|---|---|---|---|---|---|
| PR-2026-00404 | 10 Oct 2026 | Laundry · Sunita Rao | Stock items | ₹16,780.00 | HOD | Cancelled |  |
| PR-2026-00405 | 12 Oct 2026 | Kitchen · Biju Mathew | Stock items | ₹18,400.00 | HOD | Closed | PO-2026-00296 |
| PR-2026-00406 | 13 Oct 2026 | Stores · System (reorder, PR-X05) | Stock items | ₹11,840.00 | HOD | Draft |  |
| PR-2026-00407 | 14 Oct 2026 | Housekeeping · Sunita Rao | Stock items | ₹36,400.00 | HOD → Financial Controller | Ordered | PO-2026-00301 |
| PR-2026-00408 | 15 Oct 2026 | Engineering · Rajeev Krishnan | Service | ₹68,500.00 | HOD → Financial Controller | Ordered | PO-2026-00303 |
| PR-2026-00409 | 16 Oct 2026 | Front Office · Meera Pillai | Non-stock / direct | ₹25,000.00 | HOD | Approved |  |
| PR-2026-00410 | 17 Oct 2026 | Banquets · Anjali Varma | Non-stock / direct | ₹57,600.00 | HOD → Financial Controller | Rejected |  |
| PR-2026-00411 | 18 Oct 2026 | Kitchen · Biju Mathew | Stock items | ₹30,800.00 | HOD → Financial Controller | Ordered | PO-2026-00306 |
| PR-2026-00412 | 19 Oct 2026 | Kitchen · Chef Arun Prakash | Capital (asset) | ₹6,85,000.00 | HOD → Financial Controller → GM | Submitted |  |
| PR-2026-00413 | 20 Oct 2026 | Kitchen · Biju Mathew | Stock items | ₹24,360.00 | HOD | Ordered | PO-2026-00310 |
| PR-2026-00414 | 20 Oct 2026 | F&B Service · Nikhil Joseph (Bar supervisor) | Stock items | ₹9,250.00 | HOD | Sent back |  |
| PR-2026-00415 | 21 Oct 2026 | Engineering · Rajeev Krishnan | Non-stock / direct | ₹55,900.00 | HOD → Financial Controller | Approved |  |
| PR-2026-00416 | 21 Oct 2026 | Housekeeping · Sunita Rao | Stock items | ₹1,07,480.00 | HOD → Financial Controller → GM | Submitted |  |
| PR-2026-00417 | 22 Oct 2026 | Kitchen · Biju Mathew | Stock items | ₹38,500.00 | HOD → Financial Controller | Submitted |  |
| PR-2026-00418 | 22 Oct 2026 | Front Office · Anita Menon | Non-stock / direct | ₹15,600.00 | HOD | Submitted |  |

PR-2026-00418 (Front Office, guest umbrellas, ₹15,600) is the after-state of *Submit* on PR-03 / the `#added` row on PR-02.

## Purchase orders

| PO | Date | Vendor | Type | Taxable | Total (with GST) | Delivery | Received / billed | Status |
|---|---|---|---|---|---|---|---|---|
| PO-2026-00296 | 12 Oct 2026 | V-3009 Ernakulam Regional Co-operative Milk Producers' Union | Goods | ₹18,400.00 | ₹18,930.00 | 13 Oct 2026 | 100 % / 100 % | Closed |
| PO-2026-00297 | 13 Oct 2026 | V-3015 Spice Coast Traders | Goods | ₹60,000.00 | ₹63,000.00 | 16 Oct 2026 | 0 % / 0 % | Cancelled |
| PO-2026-00298 | 13 Oct 2026 | V-2031 PCI Pest Control Pvt Ltd | Service | ₹7,000.00 | ₹8,260.00 | 20 Oct 2026 | 100 % / 0 % | Received |
| PO-2026-00299 | 14 Oct 2026 | V-3015 Spice Coast Traders | Goods | ₹1,19,020.00 | ₹1,24,971.00 | 16 Oct 2026 | 97 % / 97 % | Short-closed |
| PO-2026-00300 | 14 Oct 2026 | V-2022 Kerala Fire Protection Services | Service | ₹14,400.00 | ₹16,992.00 | 20 Oct 2026 | 100 % / 100 % | Closed |
| PO-2026-00301 | 15 Oct 2026 | V-3040 Cochin Hotel Supplies | Goods | ₹36,400.00 | ₹38,220.00 | 19 Oct 2026 | 82 % / 0 % | Part received |
| PO-2026-00302 | 15 Oct 2026 | V-3001 Ernakulam Fresh Farms | Goods | ₹22,500.00 | ₹22,500.00 | 16 Oct 2026 | 100 % / 100 % | Closed |
| PO-2026-00303 | 16 Oct 2026 | V-2020 Daikin Airconditioning India Pvt Ltd | Service | ₹68,500.00 | ₹80,830.00 | 21 Oct 2026 | 0 % / 0 % | Ordered |
| PO-2026-00304 | 17 Oct 2026 | V-3022 Kerala State Beverages (M & M) Corporation Ltd | Goods | ₹1,24,600.00 | ₹1,24,600.00 | 18 Oct 2026 | 100 % / 100 % | Closed |
| PO-2026-00305 | 17 Oct 2026 | V-2040 Hotel Kitchen Systems Kochi | Goods | ₹8,880.00 | ₹10,478.00 | 24 Oct 2026 | 0 % / 0 % | Draft |
| PO-2026-00306 | 18 Oct 2026 | V-3004 Malabar Seafoods & Meats Pvt Ltd | Goods | ₹30,800.00 | ₹30,800.00 | 19 Oct 2026 | 100 % / 0 % | Received |
| PO-2026-00307 | 19 Oct 2026 | V-2014 Sree Gokulam Power Systems | Service | ₹18,600.00 | ₹21,948.00 | 24 Oct 2026 | 0 % / 0 % | Ordered |
| PO-2026-00308 | 20 Oct 2026 | V-3040 Cochin Hotel Supplies | Goods | ₹32,260.00 | ₹38,067.00 | 22 Oct 2026 | 0 % / 0 % | Ordered |
| PO-2026-00309 | 21 Oct 2026 | V-2011 Kone Elevator India Pvt Ltd | Service | ₹2,45,000.00 | ₹2,89,100.00 | 05 Nov 2026 | 0 % / 0 % | Pending approval |
| PO-2026-00310 | 21 Oct 2026 | V-3001 Ernakulam Fresh Farms | Goods | ₹24,360.00 | ₹24,360.00 | 23 Oct 2026 | 0 % / 0 % | Ordered |
| PO-2026-00311 | 22 Oct 2026 | V-2035 Aqua Enviro Solutions | Goods | ₹21,600.00 | ₹25,488.00 | 26 Oct 2026 | 0 % / 0 % | Approved |
| PO-2026-00312 | 22 Oct 2026 | V-3012 Bharat Electricals Kochi | Goods | ₹54,520.00 | ₹64,334.00 | 28 Oct 2026 | 0 % / 0 % | Draft |

PO-2026-00312 (Draft, Bharat Electricals Kochi, from RFQ-2026-00096) is the after-state of *Select and create PO*. The blank new PO form is PO-2026-00313 (next number).

## RFQ-2026-00096 (PR-2026-00415)

| Vendor | LED rate | Contactor rate | Freight | Taxable | GST 18 % | Total landed | Delivery | Terms |
|---|---|---|---|---|---|---|---|---|
| V-3012 Bharat Electricals Kochi | ₹1,150.00 | ₹1,420.00 | ₹0.00 | ₹54,520.00 | ₹9,813.60 | **₹64,333.60** | 3 days | 30 days |
| V-3018 Lumen Lighting Solutions Pvt Ltd | ₹1,090.00 | ₹1,560.00 | ₹1,800.00 | ₹54,760.00 | ₹9,856.80 | **₹64,616.80** | 7 days | 45 days |
| V-2014 Sree Gokulam Power Systems | ₹1,240.00 | ₹1,390.00 | ₹0.00 | ₹57,940.00 | ₹10,429.20 | **₹68,369.20** | 5 days | 30 days |

Lowest landed cost: V-3012 Bharat Electricals Kochi.

## Rate contracts

- **RC-2026-004** Ernakulam Regional Co-operative Milk Producers' Union · Dairy · Quarterly · 01 Jul – 30 Sep 2026 · Expired · Lakshmi Iyer, 28 Jun 2026 – Milk 1 L ₹52.00/pack, Curd 1 kg ₹68.00/pack, Butter 500 g ₹265.00/pack, Paneer 1 kg ₹390.00/kg
- **RC-2026-009** Malabar Seafoods & Meats Pvt Ltd · Meat & seafood · Monthly · 01 – 31 Oct 2026 · Active · Lakshmi Iyer, 30 Sep 2026 – Karimeen (pearl spot) ₹680.00/kg, Tiger prawns 16/20 ₹920.00/kg, Chicken (curry cut) ₹235.00/kg, Mutton ₹780.00/kg
- **RC-2026-010** Spice Coast Traders · Dry groceries · Monthly · 01 – 31 Oct 2026 · Active · Lakshmi Iyer, 30 Sep 2026 – Basmati rice 1121 ₹200.00/kg, Toor dal ₹142.00/kg, Sunflower oil 15 L ₹2,150.00/tin, Sugar ₹44.00/kg, Jaggery ₹78.00/kg
- **RC-2026-011** Cochin Hotel Supplies · Bar & F&B consumables · Yearly · 01 Apr 2026 – 31 Mar 2027 · Active · Lakshmi Iyer and Vikram Nair, 25 Mar 2026 – Paper straws ₹0.90/pc, Cocktail napkins ₹0.70/pc, Coasters ₹8.00/pc
- **RC-2026-012** Ernakulam Fresh Farms · Fresh produce · Weekly · 19 – 25 Oct 2026 · Active · Lakshmi Iyer, 17 Oct 2026 – Onion ₹38.00/kg, Tomato ₹42.00/kg, Potato ₹34.00/kg, Coconut ₹28.00/nos, Green chilli ₹84.00/kg
- **RC-2026-013** Cochin Hotel Supplies · Housekeeping supplies · Yearly · 01 Apr 2026 – 31 Mar 2027 · Active · Lakshmi Iyer and Vikram Nair, 25 Mar 2026 – Glass cleaner 5 L ₹610.00/can, Floor cleaner 5 L ₹495.00/can, Liquid detergent 20 L ₹1,790.00/can, Fabric softener 20 L ₹1,380.00/can
- **RC-2026-014** Ernakulam Fresh Farms · Fresh produce · Weekly · 26 Oct – 01 Nov 2026 · Pending approval · Sent to Lakshmi Iyer just now – Onion ₹37.00/kg, Tomato ₹44.00/kg, Potato ₹34.00/kg, Coconut ₹28.00/nos, Green chilli ₹86.00/kg

## Budget October 2026 (budget, used + committed)

- Kitchen: ₹4,20,000 / ₹3,96,200
- Housekeeping: ₹2,40,000 / ₹1,52,300
- Engineering: ₹3,00,000 / ₹2,08,400
- F&B Service: ₹1,80,000 / ₹1,31,800
- Front Office: ₹40,000 / ₹6,200
- Banquets: ₹1,50,000 / ₹42,000
- Laundry: ₹60,000 / ₹38,600
- Stores: ₹30,000 / ₹11,800

## Service billing (PR-09)

- PO-2026-00298 · October pest control treatment – kitchen, stores, garbage room and 92 rooms · 20 Oct 2026 · ₹7,000.00 · Certified SR-2026-0039
- PO-2026-00300 · 24 fire extinguishers refilled and tagged (floors 1 – 5, kitchen, basement) · 18 – 20 Oct 2026 · ₹14,400.00 · Certified SR-2026-0040
- PO-2026-00303 · ODU-3 compressor replaced, gas charged, test run 6 h – rooms 301–319 back on VRV · 20 – 21 Oct 2026 · ₹68,500.00 · Work done SR-2026-0041
- PO-2026-00307 · DG-2 250-hour oil and filter change · 24 Oct 2026 (planned) · ₹18,600.00 · Open 
- PO-2026-00309 · Lift L2 hoist rope replacement · after approval · ₹2,45,000.00 · Not started 
