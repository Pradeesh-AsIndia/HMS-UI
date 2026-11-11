# Setup fields of `laundry-setup` and how far each label travels


## las-01-laundry-setup-home

- **Show: All areas** [radio] → engineering-setup:1, front-desk-setup:1, housekeeping-setup:1, linen-and-amenities-setup:1, lost-and-found-setup:1, minibar-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE

## las-02-service-types

Table columns: Service; Turnaround; Cut-off; Surcharge; Working days; Available for; Status; Edit

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Turnaround *** [text] → laundry:4, dashboards-and-approvals:2, purchase:2, analytics-and-reports:1, analytics-and-reports-setup:1, laundry-setup:1
- **Cut-off time** [time] = 10:00 → reservation:1
- **Surcharge (%)** [number] = 0 → laundry:3, front-desk-setup:1
- **Mon** [checkbox] = Mon → hr-and-payroll:208, user-and-access-management:169, front-desk:48, mis-and-budgeting:32, purchase:26, reservation:24
- **Tue** [checkbox] = Tue → hr-and-payroll:189, front-desk:14, reservation:14, revenue-management:12, housekeeping:5, housekeeping-setup:5
- **Wed** [checkbox] = Wed → hr-and-payroll:190, user-and-access-management:40, banquets-and-events:35, front-desk:32, front-desk-setup:31, cost-control:24
- **Thu** [checkbox] = Thu → hr-and-payroll:197, front-desk:29, housekeeping:20, reservation:19, laundry:12, revenue-management:12
- **Fri** [checkbox] = Fri → hr-and-payroll:189, front-desk:24, engineering-and-maintenance:17, reservation:16, revenue-management:11, housekeeping:6
- **Sat** [checkbox] = Sat → user-and-access-management:216, hr-and-payroll:198, front-desk:24, lost-and-found:20, reservation:18, engineering-and-maintenance:16
- **Sun** [checkbox] = Sun → hr-and-payroll:208, lost-and-found:20, reservation:20, stores-and-inventory:20, front-desk:18, housekeeping:15
- **Guests** [checkbox] = Guests → front-desk:47, reservation:16, front-desk-setup:12, restaurant-pos:10, user-and-access-management:9, setup:7
- **Staff** [checkbox] = Staff → user-and-access-management:196, hr-and-payroll:193, general-ledger:19, housekeeping-setup:15, front-desk:14, housekeeping:13
- **Outside** [checkbox] = Outside → engineering-and-maintenance:12, purchase:7, banquets-and-events:5, banquets-and-events-setup:3, general-ledger:3, housekeeping:3

## las-03-items-and-price-list

Table columns: Item; Wash & press REG; Express +50 %; Same-day +25 %; Press only PRMS; Dry clean DRY; Edit; Gentlemen · 15 items

- **Item name *** [text] → cost-control-setup:2, minibar-setup:1, stores-and-inventory:1, stores-setup:1
- **Category *** [select] {Choose a category / Gentlemen / Ladies / Children / Household} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Wash & press (REG)** [number] → laundry:4, laundry-setup:2
- **Press only (PRMS)** [number] → laundry:6, laundry-setup:2
- **Dry clean (DRY)** [number] → purchase:23, laundry:13, laundry-setup:7, linen-and-amenities:5, tax-and-compliance:3, tax-setup:3
- **Dry-clean only** [checkbox] → NOWHERE
- **Sort order** [number] = 300 → housekeeping-setup:2, front-desk-setup:1
- **Image** [file] → hr-and-payroll:187, front-desk:4, system-and-audit:4, front-desk-setup:2, housekeeping-setup:1

## las-04-posting-and-tax

- **Charge code (laundry) *** [select] {LND · Laundry · SAC 999711 · GST 18 % / MSC · Miscellaneous · SAC 999799 / DRY · Dry cleaning · SAC 999711 · GST 18 % / LND · Laundry} → front-desk-setup:13, front-desk:9, general-ledger:6, minibar-setup:4, restaurant-pos:4, user-and-access-management:4
- **On delivery to the room** [radio] = delivery → NOWHERE
- **When ready** [radio] = ready → front-desk:1, front-desk-setup:1, kitchen-display:1
- **One line per order Item list on the laundry bill (LA-O01)** [radio] = order → NOWHERE
- **One line per item** [radio] = item → engineering-setup:1, purchase:1
- **Late charge window (days) *** [number] = 2 → minibar:1, minibar-setup:1
- **Staff laundry charged** [checkbox] → NOWHERE

## las-05-liability-and-laundry-list-terms

- **Liability limit (× service charge) *** [number] = 10 → laundry:1
- **Claims accepted within (hours) *** [number] = 24 → NOWHERE
- **Laundry count is final** [radio] = laundry → NOWHERE
- **Guest count if signed** [radio] = guest → NOWHERE
- **Not responsible for *** [textarea] = Shrinkage, colour fastness, bu → front-desk:2, front-desk-setup:2, laundry-setup:1
- **Terms text *** [textarea] = The hotel’s liability for loss → NOWHERE

## las-06-laundry-vendors-and-rate-cards

Table columns: Item Item; Rate Rate; Unit; Item (linen / uniform / guest item); Rate (₹)

- **Sort by Item, lowest or A first** [radio] → front-desk:3, reservation:2, cost-control:1, front-desk-setup:1, housekeeping:1, housekeeping-setup:1
- **Sort by Item, highest or Z first** [radio] → front-desk:3, reservation:2, cost-control:1, front-desk-setup:1, housekeeping:1, housekeeping-setup:1
- **Sort by Rate, lowest or A first** [radio] → NOWHERE
- **Sort by Rate, highest or Z first** [radio] → NOWHERE
- **Vendor *** [select] {Choose from the vendor master / V-1021 · Kochi Dry Cleaners / V-1034 · Sparkle Linen Services Pvt Ltd / V-1047 · Royal Uniform Care / V-1052 · Cochin } → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **Linen washing** [checkbox] = Linen washing → laundry:1
- **Dry cleaning** [checkbox] = Dry cleaning → tax-setup:3, front-desk-setup:2, laundry:2, laundry-setup:2, front-desk:1, general-ledger:1
- **Guest laundry** [checkbox] = Guest laundry → laundry:12, laundry-setup:4, user-and-access-management:4, analytics-and-reports:1, analytics-and-reports-setup:1, housekeeping-setup:1
- **Turnaround (days) *** [number] = 1 → laundry:4, dashboards-and-approvals:2, purchase:2, analytics-and-reports:1, analytics-and-reports-setup:1, laundry-setup:1
- **Valid from *** [date] = 2026-11-01 → user-and-access-management:181, laundry-setup:3, minibar-setup:2, banquets-and-events-setup:1, cost-control-setup:1, housekeeping-setup:1
- **Item 1** [text] → purchase:34, linen-and-amenities:2, housekeeping-setup:1, linen-and-amenities-setup:1, setup:1
- **Rate 1** [number] → restaurant-pos:3, receivables-payables-and-banking:2, revenue-management:2, analytics-and-reports:1, finance-setup:1, front-desk:1
- **Unit 1** [select] {piece / kg} → purchase:1, stores-setup:1
- **Item 2** [text] → purchase:21, linen-and-amenities:2, housekeeping-setup:1, restaurant-pos:1
- **Rate 2** [number] → front-desk:2, reservation:2, tax-setup:2, analytics-and-reports:1, laundry:1, revenue-management:1
- **Unit 2** [select] {piece / kg} → stores-setup:1
- **Item 3** [text] → purchase:10, linen-and-amenities:2, housekeeping-setup:1, restaurant-pos-setup:1, tax-and-compliance:1
- **Rate 3** [number] → analytics-and-reports:2, reservation:2, finance-setup:1, integrations:1, receivables-payables-and-banking:1
- **Unit 3** [select] {piece / kg} → stores-setup:1
- **Item 4** [text] → purchase:7, housekeeping-setup:1, linen-and-amenities:1, stores-setup:1, tax-and-compliance:1
- **Rate 4** [number] → minibar:1, reservation:1
- **Unit 4** [select] {piece / kg} → NOWHERE
- **Shortage charge rule** [text] → NOWHERE
- **Item 5** [text] = Trousers → purchase:4, housekeeping-setup:1, setup:1
- **Rate 5** [number] = 140 → front-desk:5, front-desk-setup:2, minibar:1
- **Unit 5** [select] {piece / kg} → NOWHERE
- **Item 6** [text] = Jacket → housekeeping-setup:1
- **Rate 6** [number] = 300 → general-ledger-setup:1
- **Unit 6** [select] {piece / kg} → NOWHERE
- **Item 7** [text] → housekeeping-setup:1
- **Rate 7** [number] → front-desk-setup:1
- **Unit 7** [select] {piece / kg} → NOWHERE

## las-07-machines

Table columns: Machine Machine; Type Type; Capacity (kg) Capacity (kg); Asset no. Asset no.; Status Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Machine *** [text] → engineering-and-maintenance:15, general-ledger:11, user-and-access-management:7, laundry:5, engineering-setup:4, front-desk-setup:4
- **Type *** [select] {Choose / Washer / Dryer / Ironer / Press / Dry-cleaning} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Capacity (kg)** [number] → setup:4, laundry:3, laundry-setup:2, revenue-management:2, banquets-and-events-setup:1, engineering-setup:1
- **Asset no.** [select] {No asset / AS-LDY-009 · new washer (Engineering) / AS-LDY-010} → engineering-and-maintenance:1, engineering-setup:1, general-ledger:1
- **Sort by Machine, lowest or A first** [radio] → laundry:2
- **Sort by Machine, highest or Z first** [radio] → laundry:2
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Capacity (kg), lowest or A first** [radio] → NOWHERE
- **Sort by Capacity (kg), highest or Z first** [radio] → NOWHERE
- **Sort by Asset no., lowest or A first** [radio] → general-ledger:1
- **Sort by Asset no., highest or Z first** [radio] → general-ledger:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3

## las-08-wash-programmes-and-dosage

Table columns: Chemical (Stores) Chemical (Stores); Dose Dose; Chemical (Stores); Dose

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Programme *** [text] → front-desk:5, front-desk-setup:4, user-and-access-management:4, laundry:2, laundry-setup:2, mis-and-budgeting:1
- **Temperature (°C)** [number] → engineering-and-maintenance:10, stores-and-inventory:8, engineering-setup:2, housekeeping-setup:2, housekeeping:1
- **Time (minutes)** [number] → hr-and-payroll:221, user-and-access-management:197, general-ledger:140, stores-and-inventory:59, front-desk:43, receivables-payables-and-banking:42
- **Chemical *** [select] {Choose from Stores / CH-101 · Heavy-duty detergent / CH-102 · Alkali booster / CH-103 · Oxygen bleach / CH-104 · Neutraliser (sour) / CH-105 · Fabric } → laundry:5, housekeeping-setup:2, linen-and-amenities:2, purchase:2, stores-setup:2, analytics-and-reports:1
- **Dose per kg *** [number] → NOWHERE
- **Suitable items** [text] → NOWHERE
- **Sort by Chemical (Stores), lowest or A first** [radio] → NOWHERE
- **Sort by Chemical (Stores), highest or Z first** [radio] → NOWHERE
- **Sort by Dose, lowest or A first** [radio] → NOWHERE
- **Sort by Dose, highest or Z first** [radio] → NOWHERE

## las-09-linen-exchange-locations

Table columns: Location Location; Department / cost centre Department / cost centre; Exchange days / times Exchange days / times; Status Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Location *** [text] → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Department / cost centre *** [select] {Choose / Banquets · CC-BQ-01 / F&B – Bar · CC-FB-03 / F&B – Kitchen · CC-KT-01 / F&B – Restaurant · CC-FB-01 / F&B – Seafood Grill · CC-FB-02 (Oct–Mar} → purchase:16, stores-and-inventory:3, general-ledger:2
- **Exchange days / times** [text] = Daily 09:00 → NOWHERE
- **Sort by Location, lowest or A first** [radio] → front-desk:1, front-desk-setup:1, laundry:1, user-and-access-management:1
- **Sort by Location, highest or Z first** [radio] → front-desk:1, front-desk-setup:1, laundry:1, user-and-access-management:1
- **Sort by Department / cost centre, lowest or A first** [radio] → NOWHERE
- **Sort by Department / cost centre, highest or Z first** [radio] → NOWHERE
- **Sort by Exchange days / times, lowest or A first** [radio] → NOWHERE
- **Sort by Exchange days / times, highest or Z first** [radio] → NOWHERE
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3

## las-10-numbering-prints-and-alerts

- **Order number format *** [text] = LDY-YYYYMMDD-nnn → NOWHERE
- **Challan number format *** [text] = LCH-YYYY-nnnn → NOWHERE
- **Tag printer** [select] {Not chosen / PRN-07 · Laundry office label printer / PRN-02 · Front office printer} → laundry-setup:1
- **Bill layout *** [select] {Standard (LA-O01) / Short – no item lines} → restaurant-pos-setup:1
- **Alert: express due in (minutes) *** [number] = 60 → NOWHERE
- **Alert: challan overdue after (days) *** [number] = 1 → NOWHERE
- **Alert: guest departing with laundry** [checkbox] → NOWHERE

## las-o01-guest-laundry-list-room-form

Table columns: Item; Wash & press; Press only; Dry clean; Guest count; Laundry count; Gentlemen


## las-o02-price-list

Table columns: Item; Wash & press; Express (+50 %); Same-day (+25 %); Press only; Dry clean; Gentlemen
