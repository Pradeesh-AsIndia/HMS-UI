# LAS demo data – Laundry Setup (2026-10-29)

Business date Thu 22 Oct 2026. Laundry Manager **Ajay Menon** (new person); approver of prices and terms **Sunita Rao** (Executive Housekeeper); terms changes also need the GM **Vikram Nair**. Hotel names, staff and charge codes are those of the existing screens. Source of every LAS page: `../live screens_ARCHIVE/hk-builders-2026-10-29/las_data.py`.

| Entity | Records |
|---|---|
| Services (LAS-02) | REG Regular next day 18:00, cut-off 10:00, 0 % · EXP Express 4 h (07:00–18:00), cut-off 14:00, +50 % · SDY Same-day by 19:00, cut-off 10:00, +25 % · PRS Pressing 2 h · DRY Dry clean 48 h (vendor) · OUT Outside customer laundry +20 % – **inactive** since 1 Sep 2026 |
| Items (LAS-03) | 27 items: Gentlemen 15, Ladies 7, Children 3, Household 2. Shirt REG ₹150 / PRS ₹80 / DRY ₹250 (EXP ₹225, SDY ₹187.50 calculated). **No price:** Children · Frock, Household · Shawl (BR-01 warning). Dry-clean only: Suit (2 pc), Blazer, Tie |
| Price versions | PV-2025-01 Superseded · **PV-2026-01 Active from 01 Apr 2026** (approved Sunita Rao 20 Mar 2026) · PV-2026-02 Pending approval (+5 % dry clean from 01 Nov 2026, submitted 20 Oct) · PV-2027-01 Draft (01 Jan 2027). New version demo: PV-2027-02 (copy, from 01 Feb 2027) sent for approval |
| Posting & tax (LAS-04) | FDS-08 codes **LND** Laundry and **DRY** Dry cleaning, SAC 999711, GST 18 % (9 + 9); post on delivery, one line per order; late charge window 2 days (FOM approval); staff laundry not charged. Example: shirt + trousers Regular ₹330.00 + GST ₹59.40 = ₹389.40 |
| Liability (LAS-05) | 10 × service charge · claims 24 h · laundry count final · not responsible for shrinkage, colour fastness, buttons and ornaments, items left in pockets · reworded terms waiting for GM approval since 19 Oct 15:20 |
| Vendors (LAS-06) | V-1021 Kochi Dry Cleaners (dry cleaning, 2 days, per piece: suit ₹420, blazer ₹250, saree ₹280, shirt ₹120, trousers ₹140, jacket ₹300; from 01 Apr 2026) · V-1034 Sparkle Linen Services Pvt Ltd (linen washing, 1 day, per kg: bed linen ₹32, bath ₹36, F&B ₹40, kitchen cloths ₹28; from 01 Jul 2026) · V-1047 Royal Uniform Care – inactive, no rate card · added demo: V-1052 Cochin Wash Hub |
| Machines (LAS-07) | WE-01 25 kg, WE-02 15 kg, WE-03 8 kg (guest laundry), TD-01 35 kg, TD-02 25 kg, FI-01 flatwork ironer, SP-01 steam press, SP-02 form finisher (assets AS-LDY-001…008); DC-01 dry-cleaning 12 kg inactive (not installed). Washing capacity 48 kg active washers; added demo WE-04 12 kg (AS-LDY-009) |
| Programmes (LAS-08) | P1 White cotton 70 °C 55 min … P7 Stain treatment; chemicals CH-101…CH-107 from Stores with dose per kg |
| Locations (LAS-09) | 15 active (floor pantries F1–F5, Travancore Restaurant, Seafood Grill, Cochin Trade Bar, Banquets Periyar & Meenachil, Kitchen, Ayurvedic Centre, Gym, Pool, Front office, Uniform room) with cost centres; Pool towel kiosk inactive |
| Numbering (LAS-10) | LDY-YYYYMMDD-nnn (next LDY-20261022-014), LCH-YYYY-nnnn (next LCH-2026-0412), bill layout Standard (LA-O01), tag printer **not chosen** (LAS-01 Missing), alerts: express 60 min, departing guest with laundry on, challan overdue 1 day |
| LAS-01 status | 5 Complete, 3 Warning (items without price + pending version, terms waiting for GM, vendor without rate card), 1 Missing (tag printer) = 56 %; go-live checks 2 of 5 |
