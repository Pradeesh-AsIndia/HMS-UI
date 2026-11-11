# Setup fields of `minibar-setup` and how far each label travels


## mbs-01-minibar-setup-home

- **Show: All areas** [radio] → engineering-setup:1, front-desk-setup:1, housekeeping-setup:1, laundry-setup:1, linen-and-amenities-setup:1, lost-and-found-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE

## mbs-02-minibar-items-and-prices

Table columns: Item; Category; Store item; Selling price; Tax; Code; Shelf life; Alcohol; Status; Edit

- **All items 15** [radio] → NOWHERE
- **Beverages 5** [radio] → NOWHERE
- **Snacks 8** [radio] → NOWHERE
- **Liquor 2** [radio] → cost-control:1, cost-control-setup:1
- **No price 1** [radio] → NOWHERE
- **Inactive 1** [radio] → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Item name *** [text] → cost-control-setup:2, laundry-setup:1, stores-and-inventory:1, stores-setup:1
- **Picture** [file] → common:1, minibar-setup:1, restaurant-pos-setup:1
- **Store item *** [select] {Search the Stores items / ST-BEV-011 · Packaged drinking water 500 ml / ST-BEV-014 · Sparkling water 330 ml / ST-BEV-021 · Soft drink can 330 ml (cola} → engineering-and-maintenance:12, linen-and-amenities-setup:3, lost-and-found:2, minibar:1, minibar-setup:1, stores-setup:1
- **Category *** [select] {Choose a category / Food / Beverage / Tobacco / Housekeeping supplies / Guest amenities / Linen / Engineering spares / Printing & stationery / Fuel} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Sub-category *** [select] {Choose a sub-category / Kitchen disposables & packaging / Vegetables & fruits / Meat & seafood / Dairy / Grocery / Snacks & confectionery / Soft drink} → minibar:3, linen-and-amenities-setup:2, stores-setup:2, restaurant-pos-setup:1, stores-and-inventory:1
- **Sub-sub-category** [select] {None / Vegetables / Fruit, coconut & herbs / Fish & prawns / Meat & poultry / Milk & curd / Butter, cream & paneer / Rice & flour / Pulses / Oils} → minibar:3, linen-and-amenities-setup:2, stores-setup:2, restaurant-pos-setup:1, stores-and-inventory:1
- **Type *** [select] {Choose a type / Bottle / Can / Pack / Bar / Cup / Sachet / Tin / Box / Roll} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Quantity** [number] → purchase:54, cost-control:25, stores-and-inventory:23, engineering-and-maintenance:12, minibar:7, dashboards-and-approvals:6
- **Measuring unit** [select] {Unit / g / kg / ml / litre / m / nos / dozen} → stores-setup:2, linen-and-amenities-setup:1
- **Selling price (₹) *** [number] → cost-control:22, minibar:1
- **Excluding tax** [radio] = excl → NOWHERE
- **Including tax** [radio] = incl → setup:1
- **Tax category *** [select] {GST 18 % · HSN from the charge code (MB) / Liquor – state excise, outside GST (BAR)} → NOWHERE
- **Charge code *** [select] {MB · Minibar · SAC 996331 · GST 18 % / BAR · Cochin Trade Bar (liquor) · outside GST} → front-desk-setup:13, front-desk:9, general-ledger:6, restaurant-pos:4, user-and-access-management:4, minibar-setup:3
- **Shelf life (days)** [number] → stores-and-inventory:2, minibar-setup:1, purchase-setup:1, stores-setup:1
- **Alcohol** [checkbox] → user-and-access-management:6, minibar-setup:5, minibar:3, tax-setup:3, banquets-and-events-setup:1, front-desk-setup:1

## mbs-03-minibar-layouts

Table columns: Item; Shelf / position; Par quantity; Par; Price

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Layout name *** [text] → NOWHERE
- **Rooms without minibar** [text] → NOWHERE
- **Layout picture** [file] → NOWHERE
- **GDLX Garden Deluxe Room · 48 rooms** [checkbox] = GDLX → NOWHERE
- **PDLX Pool Deluxe Room · 40 rooms** [checkbox] = PDLX → NOWHERE
- **DLXS Deluxe Suite · 3 rooms** [checkbox] = DLXS → NOWHERE
- **PRMS Premium Suite · 1 rooms** [checkbox] = PRMS → NOWHERE
- **Item, line 1** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Beer can 330 ml / } → laundry:3, minibar-setup:1
- **Shelf, line 1** [select] {Door – top / Door – middle / Shelf 1 / Shelf 2 / Tray / Top of fridge} → NOWHERE
- **Par, line 1** [number] = 2 → NOWHERE
- **Item, line 2** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Beer can 330 ml / } → laundry:3, minibar-setup:1
- **Shelf, line 2** [select] {Door – top / Door – middle / Shelf 1 / Shelf 2 / Tray / Top of fridge} → NOWHERE
- **Par, line 2** [number] → NOWHERE
- **Item, line 3** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Beer can 330 ml / } → laundry:2, minibar-setup:1
- **Shelf, line 3** [select] {Door – top / Door – middle / Shelf 1 / Shelf 2 / Tray / Top of fridge} → NOWHERE
- **Par, line 3** [number] → NOWHERE
- **Item, line 4** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Beer can 330 ml / } → NOWHERE
- **Shelf, line 4** [select] {Door – top / Door – middle / Shelf 1 / Shelf 2 / Tray / Top of fridge} → NOWHERE
- **Par, line 4** [number] → NOWHERE

## mbs-04-posting-and-late-charge-rules

- **Grace period (minutes) *** [number] = 30 → minibar:3, minibar-setup:1
- **Charge** [radio] = charge → purchase:37, front-desk:36, lost-and-found:36, general-ledger:30, banquets-and-events:26, engineering-and-maintenance:25
- **Do not charge** [radio] = no → NOWHERE
- **Departure check required** [checkbox] → NOWHERE
- **Post on departure check** [checkbox] → NOWHERE
- **Late charge window (days) *** [number] = 2 → laundry-setup:1, minibar:1
- **Card on file** [checkbox] = card → minibar:3, reservation:2, minibar-setup:1
- **Company billing** [checkbox] = company → user-and-access-management:9, front-desk:2, minibar:2, reservation:1
- **Payment link** [checkbox] = link → lost-and-found:25, front-desk:13, front-desk-setup:4, lost-and-found-setup:4, reservation:4, setup:4
- **Write-off limit without approval (₹) *** [number] = 200 → NOWHERE

## mbs-05-complimentary-rules

Table columns: Item; Quantity; Per; Rule; Applies to; Items and quantity; Valid; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Rule *** [text] → user-and-access-management:195, hr-and-payroll:192, front-desk-setup:23, purchase:18, dashboards-and-approvals:14, housekeeping-setup:13
- **Valid from** [date] = 2026-11-01 → user-and-access-management:181, laundry-setup:4, banquets-and-events-setup:1, cost-control-setup:1, housekeeping-setup:1, minibar-setup:1
- **Valid to** [date] → user-and-access-management:182, receivables-payables-and-banking:11, front-desk:5, banquets-and-events-setup:1, cost-control-setup:1, engineering-and-maintenance:1
- **Owner / General Manager guest** [checkbox] = Owner / General Manager guest → setup:1
- **Government dignitary** [checkbox] = Government dignitary → minibar:1, setup:1
- **Repeat guest (5+ stays)** [checkbox] = Repeat guest (5+ stays) → analytics-and-reports:2, dashboards-and-approvals:2, reservation:2, setup:2, front-desk:1
- **Travel media / influencer** [checkbox] = Travel media / influencer → setup:1
- **GDLX** [checkbox] = GDLX → front-desk:34, reservation:25, housekeeping:19, setup:11, housekeeping-setup:8, revenue-management:6
- **PDLX** [checkbox] = PDLX → front-desk:35, reservation:25, housekeeping:19, setup:10, housekeeping-setup:8, revenue-management:6
- **DLXS** [checkbox] = DLXS → reservation:23, front-desk:22, housekeeping:14, housekeeping-setup:10, setup:10, minibar-setup:4
- **PRMS** [checkbox] = PRMS → front-desk:31, reservation:23, housekeeping:12, setup:10, housekeeping-setup:9, laundry:4
- **CLUB** [checkbox] = CLUB → front-desk:29, reservation:16, setup:9, restaurant-pos:5, front-desk-setup:4, analytics-and-reports:3
- **COMP** [checkbox] = COMP → hr-and-payroll:203, user-and-access-management:57, front-desk:47, engineering-and-maintenance:42, purchase:29, integrations:22
- **PKG-AYUR** [checkbox] = PKG-AYUR → reservation:3, setup:3, analytics-and-reports:1, front-desk:1, housekeeping-setup:1, revenue-management:1
- **ROMANCE** [checkbox] = ROMANCE → minibar-setup:1, setup:1
- **Item, line 1** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Potato chips 52 g } → laundry:3, minibar-setup:1
- **Quantity, line 1** [number] = 2 → NOWHERE
- **Per, line 1** [select] {per guest per day / per day / per stay} → NOWHERE
- **Item, line 2** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Potato chips 52 g } → laundry:3, minibar-setup:1
- **Quantity, line 2** [number] → NOWHERE
- **Per, line 2** [select] {per guest per day / per day / per stay} → NOWHERE
- **Item, line 3** [select] {Choose an item / Mineral water 500 ml / Sparkling water 330 ml / Soft drink can 330 ml / Fruit juice 200 ml / Energy drink 250 ml / Potato chips 52 g } → laundry:2, minibar-setup:1
- **Quantity, line 3** [number] → NOWHERE
- **Per, line 3** [select] {per guest per day / per day / per stay} → NOWHERE

## mbs-06-stock-levels-expiry-and-count

Table columns: Item; Minimum *; Maximum *; Type; Unit; Shelf life (days)

- **Minimum for Mineral water 500 ml** [number] = 240 → NOWHERE
- **Maximum for Mineral water 500 ml** [number] = 600 → NOWHERE
- **Minimum for Sparkling water 330 ml** [number] = 40 → NOWHERE
- **Maximum for Sparkling water 330 ml** [number] = 120 → NOWHERE
- **Minimum for Soft drink can 330 ml** [number] = 120 → NOWHERE
- **Maximum for Soft drink can 330 ml** [number] = 360 → NOWHERE
- **Minimum for Fruit juice 200 ml** [number] = 100 → NOWHERE
- **Maximum for Fruit juice 200 ml** [number] = 300 → NOWHERE
- **Minimum for Energy drink 250 ml** [number] = 12 → NOWHERE
- **Maximum for Energy drink 250 ml** [number] = 40 → NOWHERE
- **Minimum for Beer can 330 ml** [number] = 60 → NOWHERE
- **Maximum for Beer can 330 ml** [number] = 180 → NOWHERE
- **Minimum for Miniature spirits 50 ml** [number] = 12 → NOWHERE
- **Maximum for Miniature spirits 50 ml** [number] = 40 → NOWHERE
- **Minimum for Potato chips 52 g** [number] = 90 → NOWHERE
- **Maximum for Potato chips 52 g** [number] = 240 → NOWHERE
- **Minimum for Salted cashew nuts 50 g** [number] = 90 → NOWHERE
- **Maximum for Salted cashew nuts 50 g** [number] = 240 → NOWHERE
- **Minimum for Banana chips 100 g** [number] = 60 → NOWHERE
- **Maximum for Banana chips 100 g** [number] = 180 → NOWHERE
- **Minimum for Chocolate bar 40 g** [number] = 90 → NOWHERE
- **Maximum for Chocolate bar 40 g** [number] = 240 → NOWHERE
- **Minimum for Cookies 75 g** [number] = 90 → NOWHERE
- **Maximum for Cookies 75 g** [number] = 240 → NOWHERE
- **Minimum for Instant noodles cup** [number] = 40 → NOWHERE
- **Maximum for Instant noodles cup** [number] = 120 → NOWHERE
- **Minimum for Masala peanuts 50 g** [number] = 30 → NOWHERE
- **Maximum for Masala peanuts 50 g** [number] = 90 → NOWHERE
- **Expiry warning days *** [number] = 7 → NOWHERE
- **Count frequency *** [select] {Monthly / Quarterly} → linen-and-amenities-setup:1
- **Variance tolerance (%) *** [number] = 2 → cost-control-setup:1, linen-and-amenities-setup:1, stores-setup:1

## mbs-07-locks-and-sensors

- **Auto-lock when no deposit / credit** [checkbox] → NOWHERE
- **Auto alcohol-free when the guest is under 25 / minors only** [checkbox] → NOWHERE
- **Sensor minibars installed** [checkbox] → NOWHERE
- **Sensor vendor** [text] → NOWHERE
- **Endpoint** [url] → integrations:20
- **Key** [password] → front-desk:27, integrations:25, front-desk-setup:12, user-and-access-management:12, engineering-and-maintenance:11, housekeeping:8
- **Disable sensor charges after check-out** [checkbox] → NOWHERE

## mbs-o01-minibar-menu-card

Table columns: Item; Price


## mbs-o02-layout-chart

Table columns: Shelf / position; Item; Par
