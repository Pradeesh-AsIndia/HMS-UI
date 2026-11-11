# ST demo data (2026-11-02)

Stores Manager Joseph Chacko; Storekeeper Ajith Kumar; Receiving clerk Prasad Nair (new); Sous chef Biju Mathew; Cost Controller Thomas Kurian; Financial Controller Lakshmi Iyer. Business date Thu 22 Oct 2026, 09:42. Items, stores and levels: `docs/STS_DEMO_DATA.md`.

## GRNs

| GRN | Date | Vendor | PO | Store | Invoice | Value (incl. GST) | Bill |
|---|---|---|---|---|---|---|---|
| GRN-2026-00271 | 13 Oct 2026 | V-3009 Ernakulam Regional Co-operative Milk Producers' Union | PO-2026-00296 | Main store | EMP/2026/1342 | ₹18,930.00 | VB-2026-0498 (15 Oct, bill passed) |
| GRN-2026-00276 | 15 Oct 2026 | V-3009 Ernakulam Regional Co-operative Milk Producers' Union | direct | Main store | EMP/2026/1371 | ₹6,985.00 | not yet billed |
| GRN-2026-00279 | 16 Oct 2026 | V-3001 Ernakulam Fresh Farms | PO-2026-00302 | Main store | EFF-8841 | ₹22,500.00 | VB-2026-0511 (17 Oct, bill passed) |
| GRN-2026-00281 | 16 Oct 2026 | V-3015 Spice Coast Traders | PO-2026-00299 | Main store | SCT/1190 | ₹1,21,695.00 | VB-2026-0509 (17 Oct, bill passed, paid 21 Oct) |
| GRN-2026-00283 | 18 Oct 2026 | V-3022 Kerala State Beverages (M & M) Corporation Ltd | PO-2026-00304 | Bar store | KSBC/B-41/2026 | ₹1,24,600.00 | VB-2026-0516 (18 Oct, bill passed; advance ADV-2026-0044) |
| GRN-2026-00285 | 19 Oct 2026 | V-3040 Cochin Hotel Supplies | PO-2026-00301 | Main store | CHS/2026/3302 | ₹31,290.00 | no bill yet |
| GRN-2026-00286 | 20 Oct 2026 | V-3009 Ernakulam Regional Co-operative Milk Producers' Union | direct | Main store | EMP/2026/1402 | ₹8,096.40 | not yet billed |
| GRN-2026-00287 | 19 Oct 2026 | V-3004 Malabar Seafoods & Meats Pvt Ltd | PO-2026-00306 | Main store | MSM/2610/884 | ₹30,800.00 | VB-2026-0531 (21 Oct, bill passed, due 28 Oct) |

To receive: PO-2026-00308 (Cochin Hotel Supplies, due 22 Oct 2026, ₹38,067.00) → GRN-2026-00288; PO-2026-00310 (Ernakulam Fresh Farms, due 23 Oct 2026, ₹24,360.00) → GRN-2026-00289. Overdue: PO-2026-00301 dental kits (300), promised 24 Oct.

## Requisitions

| MR | Date | Department | Status | Lines |
|---|---|---|---|---|
| BQ-MR-2026-0034 | 22 Oct 2026 | Banquets | Submitted | Coasters 300 (issued 0), Cocktail napkins 1000 (issued 0) |
| HK-MR-2026-0425 | 22 Oct 2026 | Housekeeping | Draft | Slippers (pair) 100 (issued 0) |
| HK-MR-2026-0424 | 22 Oct 2026 | Housekeeping | Submitted | Toilet roll 192 (issued 0), Garbage bag 19 x 21 in 500 (issued 0) |
| EN-MR-2026-0061 | 22 Oct 2026 | Engineering | Approved | Mixer cartridge 35 mm 2 (issued 0), Flush valve kit 1 (issued 0) |
| KT-MR-2026-0156 | 22 Oct 2026 | Kitchen | Closed | Basmati rice 1121 100 (issued 0), Toor dal 60 (issued 0), Sunflower oil 15 litre tin 4 (issued 0) |
| MR-2026-0412 | 22 Oct 2026 | Minibar | Issued | Packaged drinking water 500 ml 120 (issued 120), Soft drink can 330 ml (cola / lemon) 72 (issued 72), Sparkling water 330 ml 48 (issued 48), Energy drink can 250 ml 24 (issued 24) |
| HK-MR-2026-0423 | 21 Oct 2026 | Housekeeping | Approved | Packaged drinking water 500 ml 480 (issued 0), Facial tissue box 72 (issued 0) |
| HK-MR-2026-0421 | 21 Oct 2026 | Housekeeping | Part issued | Dental kit 300 (issued 150), Shower cap 200 (issued 200) |
| BR-MR-2026-0088 | 21 Oct 2026 | F&B Service (Bar) | Issued | Beer can 330 ml (lager) 48 (issued 48), Soft drink can 330 ml (cola / lemon) 48 (issued 48) |
| KT-MR-2026-0155 | 21 Oct 2026 | Kitchen | Issued | Onion 40 (issued 40), Tomato 25 (issued 25), Potato 40 (issued 40), Coconut 60 (issued 60) |
| HK-MR-2026-0419 | 20 Oct 2026 | Housekeeping | Rejected | Bathroom cleaner 5 litre 10 (issued 0) |
| HK-MR-2026-0418 | 20 Oct 2026 | Housekeeping | Issued | Shampoo 30 ml bottle 400 (issued 400), Soap 40 g 500 (issued 500), Tea / coffee tray set 500 (issued 500) |
| HK-MR-2026-0417 | 19 Oct 2026 | Housekeeping | Issued | Bathroom cleaner 5 litre 10 (issued 10) |

After-state: HK-MR-2026-0426 (facial tissue box × 36, Submitted).

## Issues

| Issue | Date | MR | To | Value at cost |
|---|---|---|---|---|
| SI-2026-0385 | 18 Oct 2026 | direct | Engineering store | ₹570.00 |
| SI-2026-0386 | 19 Oct 2026 | HK-MR-2026-0417 | Housekeeping / linen store | ₹5,850.00 |
| SI-2026-0387 | 20 Oct 2026 | HK-MR-2026-0418 | Housekeeping / linen store | ₹27,100.00 |
| SI-2026-0388 | 21 Oct 2026 | BR-MR-2026-0088 | Bar store | ₹9,840.00 |
| SI-2026-0389 | 21 Oct 2026 | KT-MR-2026-0155 | Kitchen store | ₹5,600.00 |
| SI-2026-0390 | 21 Oct 2026 | HK-MR-2026-0421 | Housekeeping / linen store | ₹4,500.00 |
| SI-2026-0391 | 22 Oct 2026 | MR-2026-0412 | Minibar store | ₹10,800.00 |

To issue: SI-2026-0392 (HK-MR-2026-0423, ₹10,656.00), SI-2026-0393 (EN-MR-2026-0061).

## Transfers and returns

- TRF-2026-0046 21 Oct 2026 Store transfer: Beer cans and whisky miniatures for the minibar
- TRF-2026-0047 22 Oct 2026 Return from department: Ordered twice – 2 cans of bathroom cleaner not needed
- RTV-2026-0012 20 Oct 2026 Return to vendor: Temperature above 5 °C at receipt (GRN-2026-00286)
- After-states: TRF-2026-0048 (water 120, soft drink 48 to the Bar store), RTV-2026-0013 (shampoo 24, DNR-2026-0008).

## Stock – 102 lines, value ₹35,56,126.70

- Below reorder level: 16 (4 out of stock) – Dental kit (Main store), Basmati rice 1121 (Main store), Toor dal (Main store), Sunflower oil 15 litre tin (Main store), Glass cleaner 5 litre (Main store), Toilet roll (Main store), Sparkling water 330 ml (Minibar store), Energy drink can 250 ml (Minibar store), Milk chocolate bar 40 g (Minibar store), Butter cookies 75 g (Minibar store), Masala peanuts 50 g (Minibar store), Thermostat (VRV wired) (Engineering store), Solar / heat pump thermostat (Engineering store), Wi-Fi access point (Engineering store), Door gasket – cold room (m) (Engineering store), Anti-skid floor tile 300 mm (Engineering store)
- Expiring within 30 days: 10 batches, ₹24,486.00
- Slow / non-moving: 6 lines

## Counts

- CNT-2026-0006 30 Sep 2026 Minibar store Full count – Posted: Approved by Thomas Kurian 01 Oct · adjustment ADJ-2026-0009 posted 01 Oct
- CNT-2026-0007 22 Oct 2026 Minibar store Full count (store, carts, rooms) – Submitted: 2 lines above 2 % need a reason (MB-08) · waiting for the Cost Controller
- CNT-2026-0008 22 Oct 2026 Main store Cycle count – Grocery – Counting: Frozen 22 Oct 08:00 · counted by Ajith Kumar
- CNT-2026-0008 lines: Basmati rice 1121 system 62 counted 62; Toor dal system 38 counted 36; Sunflower oil 15 litre tin system 2 counted 2; Sugar system 175 counted 174; Jaggery system 50 counted 48; Wheat flour (atta) system 120 counted 120; Matta rice (Kerala red rice) system 115 counted 115; Black pepper system 12 counted 12 → variance −₹484.00.

## Cash book

Imprest ₹10,000.00; spent ₹3,940.00; balance ₹6,060.00. Entries: CP-2026-0041 Karthika Stores, Willingdon Island Candles and matchboxes for the lobby ₹360.00; CP-2026-0042 Ernakulam Market – lemon stall Lemon ₹540.00; CP-2026-0043 Ernakulam Market – leaf vendor Curry leaves ₹360.00; CP-2026-0044 Sri Ganesh Hardware, Mattancherry Ball valve 1/2 in (brass) ₹1,008.00; CP-2026-0045 Cochin Print House Registration card pads ₹1,000.00; CP-2026-0046 Ernakulam Market – banana stall Raw banana (nendran) ₹672.00. After-state: CP-2026-0047 black tea powder ₹840.00.

## Month close (October 2026, month to date)

Opening ₹30,84,500.00 + receipts ₹11,48,200.00 + returns −₹285.60 + adjustments −₹1,270.00 − consumption ₹6,75,017.70 = closing ₹35,56,126.70. Journal JV-2026-10-022 after Post.

