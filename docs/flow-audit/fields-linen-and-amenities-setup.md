# Setup fields of `linen-and-amenities-setup` and how far each label travels


## lns-01-linen-and-amenities-setup-home

- **Show: All areas** [radio] → engineering-setup:1, front-desk-setup:1, housekeeping-setup:1, laundry-setup:1, lost-and-found-setup:1, minibar-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE

## lns-02-linen-items

Table columns: Item; Size / colour / material / GSM; Unit cost; Wash life; Store item; Status; Edit; Bed · 7 items

- **Item *** [text] → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Category *** [select] {Choose a category / Bed / Bath / F&B / Spa / pool / Kitchen} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Sub-category** [text] → minibar:3, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1, restaurant-pos-setup:1, stores-and-inventory:1
- **Sub-sub-category** [text] → minibar:3, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1, restaurant-pos-setup:1, stores-and-inventory:1
- **Size / colour / material / GSM** [text] → NOWHERE
- **Unit cost (₹)** [number] → stores-and-inventory:21, linen-and-amenities-setup:1
- **Wash life** [number] = 200 → linen-and-amenities:1, linen-and-amenities-setup:1
- **Store item** [select] {Not linked / ST-LIN-101 / ST-LIN-102 / ST-LIN-103 / ST-LIN-111 / ST-LIN-113 / ST-LIN-114 / ST-LIN-115 / ST-LIN-116 / ST-LIN-117} → engineering-and-maintenance:12, linen-and-amenities-setup:2, lost-and-found:2, minibar-setup:2, minibar:1, stores-setup:1

## lns-03-amenity-and-supply-items

Table columns: Item; Store item; Category; Type · unit; Pack size; Status; Edit; Guest amenities · 18 items

- **Item *** [text] → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Store item *** [select] {Search the Stores items / ST-AMN-201 · Shampoo 30 ml bottle / ST-AMN-202 · Conditioner 30 ml bottle / ST-AMN-203 · Body wash 30 ml bottle / ST-AMN-204} → engineering-and-maintenance:12, linen-and-amenities-setup:2, lost-and-found:2, minibar-setup:2, minibar:1, stores-setup:1
- **Category *** [select] {Choose a category / Food / Beverage / Tobacco / Housekeeping supplies / Guest amenities / Linen / Engineering spares / Printing & stationery / Fuel} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Sub-category *** [select] {Choose a sub-category / Kitchen disposables & packaging / Vegetables & fruits / Meat & seafood / Dairy / Grocery / Snacks & confectionery / Soft drink} → minibar:3, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1, restaurant-pos-setup:1, stores-and-inventory:1
- **Sub-sub-category** [select] {None / Vegetables / Fruit, coconut & herbs / Fish & prawns / Meat & poultry / Milk & curd / Butter, cream & paneer / Rice & flour / Pulses / Oils} → minibar:3, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1, restaurant-pos-setup:1, stores-and-inventory:1
- **Type *** [select] {Choose a type / Bottle / Can / Pack / Bar / Cup / Sachet / Tin / Box / Roll} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Quantity** [number] → purchase:54, cost-control:25, stores-and-inventory:23, engineering-and-maintenance:12, minibar:7, dashboards-and-approvals:6
- **Measuring unit** [select] {Unit / g / kg / ml / litre / m / nos / dozen} → stores-setup:2, minibar-setup:1
- **Pack size** [text] → linen-and-amenities:1, linen-and-amenities-setup:1, stores-setup:1
- **Guest amenity** [checkbox] → NOWHERE

## lns-04-stock-locations

Table columns: Location; Type; Floor; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Location *** [text] → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Type *** [select] {Choose a type / Store / Pantry / Laundry / Department / Virtual} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Floor** [select] {No floor / Ground / 1 / 2 / 3 / 4 / 5} → user-and-access-management:220, engineering-and-maintenance:27, housekeeping:24, housekeeping-setup:17, front-desk:13, stores-and-inventory:11

## lns-05-par-levels

Table columns: Item; GDLX · 48; PDLX · 40; DLXS · 3; PRMS · 1; Hotel par; Daily usage; Lead time (days); Pack size; Reorder point; Floor 1 · 19 rooms; Floor 2 · 19 rooms; Floor 3 · 19 rooms; Floor 4 · 18 rooms; Floor 5 · 17 rooms

- **Hotel par multiplier *** [number] = 3 → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Bed sheet king per GDLX room** [number] = 2 → NOWHERE
- **Bed sheet king per PDLX room** [number] = 2 → NOWHERE
- **Bed sheet king per DLXS room** [number] = 2 → NOWHERE
- **Bed sheet king per PRMS room** [number] = 2 → NOWHERE
- **Lead time Bed sheet king** [number] = 14 → NOWHERE
- **Pack size Bed sheet king** [number] = 10 → NOWHERE
- **Pillow case per GDLX room** [number] = 4 → NOWHERE
- **Pillow case per PDLX room** [number] = 4 → NOWHERE
- **Pillow case per DLXS room** [number] = 4 → NOWHERE
- **Pillow case per PRMS room** [number] = 4 → NOWHERE
- **Lead time Pillow case** [number] = 14 → NOWHERE
- **Pack size Pillow case** [number] = 20 → NOWHERE
- **Duvet cover king per GDLX room** [number] = 1 → NOWHERE
- **Duvet cover king per PDLX room** [number] = 1 → NOWHERE
- **Duvet cover king per DLXS room** [number] = 1 → NOWHERE
- **Duvet cover king per PRMS room** [number] = 1 → NOWHERE
- **Lead time Duvet cover king** [number] = 14 → NOWHERE
- **Pack size Duvet cover king** [number] = 10 → NOWHERE
- **Bath towel per GDLX room** [number] = 2 → NOWHERE
- **Bath towel per PDLX room** [number] = 2 → NOWHERE
- **Bath towel per DLXS room** [number] = 2 → NOWHERE
- **Bath towel per PRMS room** [number] = 2 → NOWHERE
- **Lead time Bath towel** [number] = 14 → NOWHERE
- **Pack size Bath towel** [number] = 12 → NOWHERE
- **Hand towel per GDLX room** [number] = 2 → NOWHERE
- **Hand towel per PDLX room** [number] = 2 → NOWHERE
- **Hand towel per DLXS room** [number] = 2 → NOWHERE
- **Hand towel per PRMS room** [number] = 2 → NOWHERE
- **Lead time Hand towel** [number] = 14 → NOWHERE
- **Pack size Hand towel** [number] = 12 → NOWHERE
- **Face towel per GDLX room** [number] = 2 → NOWHERE
- **Face towel per PDLX room** [number] = 2 → NOWHERE
- **Face towel per DLXS room** [number] = 2 → NOWHERE
- **Face towel per PRMS room** [number] = 2 → NOWHERE
- **Lead time Face towel** [number] = 14 → NOWHERE
- **Pack size Face towel** [number] = 24 → NOWHERE
- **Bath mat per GDLX room** [number] = 1 → NOWHERE
- **Bath mat per PDLX room** [number] = 1 → NOWHERE
- **Bath mat per DLXS room** [number] = 1 → NOWHERE
- **Bath mat per PRMS room** [number] = 1 → NOWHERE
- **Lead time Bath mat** [number] = 14 → NOWHERE
- **Pack size Bath mat** [number] = 12 → NOWHERE
- **Bathrobe per GDLX room** [number] = 0 → NOWHERE
- **Bathrobe per PDLX room** [number] = 0 → NOWHERE
- **Bathrobe per DLXS room** [number] = 2 → NOWHERE
- **Bathrobe per PRMS room** [number] = 2 → NOWHERE
- **Lead time Bathrobe** [number] = 21 → NOWHERE
- **Pack size Bathrobe** [number] = 5 → NOWHERE
- **Bed sheet king – pantry floor 1** [number] = 38 → NOWHERE
- **Bed sheet king – pantry floor 2** [number] = 38 → NOWHERE
- **Bed sheet king – pantry floor 3** [number] = 38 → NOWHERE
- **Bed sheet king – pantry floor 4** [number] = 36 → NOWHERE
- **Bed sheet king – pantry floor 5** [number] = 34 → NOWHERE
- **Pillow case – pantry floor 1** [number] = 76 → NOWHERE
- **Pillow case – pantry floor 2** [number] = 76 → NOWHERE
- **Pillow case – pantry floor 3** [number] = 76 → NOWHERE
- **Pillow case – pantry floor 4** [number] = 72 → NOWHERE
- **Pillow case – pantry floor 5** [number] = 68 → NOWHERE
- **Duvet cover king – pantry floor 1** [number] = 19 → NOWHERE
- **Duvet cover king – pantry floor 2** [number] = 19 → NOWHERE
- **Duvet cover king – pantry floor 3** [number] = 19 → NOWHERE
- **Duvet cover king – pantry floor 4** [number] = 18 → NOWHERE
- **Duvet cover king – pantry floor 5** [number] = 17 → NOWHERE
- **Bath towel – pantry floor 1** [number] = 38 → NOWHERE
- **Bath towel – pantry floor 2** [number] = 38 → NOWHERE
- **Bath towel – pantry floor 3** [number] = 38 → NOWHERE
- **Bath towel – pantry floor 4** [number] = 36 → NOWHERE
- **Bath towel – pantry floor 5** [number] = 34 → NOWHERE
- **Hand towel – pantry floor 1** [number] = 38 → NOWHERE
- **Hand towel – pantry floor 2** [number] = 38 → NOWHERE
- **Hand towel – pantry floor 3** [number] = 38 → NOWHERE
- **Hand towel – pantry floor 4** [number] = 36 → NOWHERE
- **Hand towel – pantry floor 5** [number] = 34 → NOWHERE
- **Bath mat – pantry floor 1** [number] = 19 → NOWHERE
- **Bath mat – pantry floor 2** [number] = 19 → NOWHERE
- **Bath mat – pantry floor 3** [number] = 19 → NOWHERE
- **Bath mat – pantry floor 4** [number] = 18 → NOWHERE
- **Bath mat – pantry floor 5** [number] = 17 → NOWHERE
- **Shampoo 30 ml – pantry floor 1** [number] = 38 → NOWHERE
- **Shampoo 30 ml – pantry floor 2** [number] = 38 → NOWHERE
- **Shampoo 30 ml – pantry floor 3** [number] = 38 → NOWHERE
- **Shampoo 30 ml – pantry floor 4** [number] = 36 → NOWHERE
- **Shampoo 30 ml – pantry floor 5** [number] = 34 → NOWHERE
- **Soap 40 g – pantry floor 1** [number] = 38 → NOWHERE
- **Soap 40 g – pantry floor 2** [number] = 38 → NOWHERE
- **Soap 40 g – pantry floor 3** [number] = 38 → NOWHERE
- **Soap 40 g – pantry floor 4** [number] = 36 → NOWHERE
- **Soap 40 g – pantry floor 5** [number] = 34 → NOWHERE
- **Dental kit – pantry floor 1** [number] = 19 → NOWHERE
- **Dental kit – pantry floor 2** [number] = 19 → NOWHERE
- **Dental kit – pantry floor 3** [number] = 19 → NOWHERE
- **Dental kit – pantry floor 4** [number] = 18 → NOWHERE
- **Dental kit – pantry floor 5** [number] = 17 → NOWHERE
- **Water bottle 500 ml – pantry floor 1** [number] = 76 → NOWHERE
- **Water bottle 500 ml – pantry floor 2** [number] = 76 → NOWHERE
- **Water bottle 500 ml – pantry floor 3** [number] = 76 → NOWHERE
- **Water bottle 500 ml – pantry floor 4** [number] = 72 → NOWHERE
- **Water bottle 500 ml – pantry floor 5** [number] = 68 → NOWHERE
- **Bathrobe – pantry floor 1** [number] = 0 → NOWHERE
- **Bathrobe – pantry floor 2** [number] = 0 → NOWHERE
- **Bathrobe – pantry floor 3** [number] = 0 → NOWHERE
- **Bathrobe – pantry floor 4** [number] = 0 → NOWHERE
- **Bathrobe – pantry floor 5** [number] = 8 → NOWHERE

## lns-06-discard-reasons-and-count-settings

Table columns: Discard reason *; Default reuse

- **Discard reason 1** [text] = Stain → NOWHERE
- **Default reuse for Stain** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 2** [text] = Tear → NOWHERE
- **Default reuse for Tear** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 3** [text] = Worn / thin → NOWHERE
- **Default reuse for Worn / thin** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 4** [text] = Colour faded → NOWHERE
- **Default reuse for Colour faded** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 5** [text] = Lost → NOWHERE
- **Default reuse for Lost** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 6** [text] = Wash-life reached → NOWHERE
- **Default reuse for Wash-life reached** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Discard reason 7** [text] = Burn → NOWHERE
- **Default reuse for Burn** [select] {Rags / Donate / Destroy / –} → NOWHERE
- **Rags** [checkbox] = Rags → linen-and-amenities:3, linen-and-amenities-setup:1
- **Donate** [checkbox] = Donate → lost-and-found:17, lost-and-found-setup:4, linen-and-amenities:3, front-desk-setup:2, front-desk:1
- **Destroy** [checkbox] = Destroy → lost-and-found:5, linen-and-amenities:3, lost-and-found-setup:3
- **Linen count frequency *** [select] {Monthly / Quarterly} → NOWHERE
- **Amenity count frequency *** [select] {Monthly / Quarterly} → NOWHERE
- **Variance tolerance (%) *** [number] = 2 → cost-control-setup:1, minibar-setup:1, stores-setup:1

## lns-07-uniform-types-and-entitlement

Table columns: Uniform item; Sizes; Cost; Replacement (months); Designation; HK-01; HK-02; HK-03; FO-01; FO-02; FB-01; FB-02; FB-03; KT-01; KT-02; KT-03; EN-01

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Uniform item *** [text] → laundry:1, linen-and-amenities:1, linen-and-amenities-setup:1
- **Sizes *** [text] → cost-control-setup:1, linen-and-amenities:1, stores-setup:1
- **Replacement period (months)** [number] = 12 → linen-and-amenities:2, linen-and-amenities-setup:1
- **Replacement period Housekeeping tunic** [number] = 12 → NOWHERE
- **Replacement period Housekeeping trousers** [number] = 12 → NOWHERE
- **Replacement period Housekeeping apron** [number] = 12 → NOWHERE
- **Replacement period Front office saree** [number] = 12 → NOWHERE
- **Replacement period Front office blazer** [number] = 18 → NOWHERE
- **Replacement period F&B shirt** [number] = 12 → NOWHERE
- **Replacement period F&B trousers** [number] = 12 → NOWHERE
- **Replacement period F&B waistcoat** [number] = 18 → NOWHERE
- **Replacement period Chef coat** [number] = 12 → NOWHERE
- **Replacement period Chef trousers** [number] = 12 → NOWHERE
- **Replacement period Chef cap** [number] = 12 → NOWHERE
- **Replacement period Engineering coverall** [number] = 12 → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Housekeeping supervisor – Housekeeping tunic sets** [number] = 3 → NOWHERE
- **Housekeeping supervisor – Housekeeping trousers sets** [number] = 3 → NOWHERE
- **Housekeeping supervisor – Housekeeping apron sets** [number] → NOWHERE
- **Housekeeping supervisor – Front office saree sets** [number] → NOWHERE
- **Housekeeping supervisor – Front office blazer sets** [number] → NOWHERE
- **Housekeeping supervisor – F&B shirt sets** [number] → NOWHERE
- **Housekeeping supervisor – F&B trousers sets** [number] → NOWHERE
- **Housekeeping supervisor – F&B waistcoat sets** [number] → NOWHERE
- **Housekeeping supervisor – Chef coat sets** [number] → NOWHERE
- **Housekeeping supervisor – Chef trousers sets** [number] → NOWHERE
- **Housekeeping supervisor – Chef cap sets** [number] → NOWHERE
- **Housekeeping supervisor – Engineering coverall sets** [number] → NOWHERE
- **Engineering technician – Housekeeping tunic sets** [number] → NOWHERE
- **Engineering technician – Housekeeping trousers sets** [number] → NOWHERE
- **Engineering technician – Housekeeping apron sets** [number] → NOWHERE
- **Engineering technician – Front office saree sets** [number] → NOWHERE
- **Engineering technician – Front office blazer sets** [number] → NOWHERE
- **Engineering technician – F&B shirt sets** [number] → NOWHERE
- **Engineering technician – F&B trousers sets** [number] → NOWHERE
- **Engineering technician – F&B waistcoat sets** [number] → NOWHERE
- **Engineering technician – Chef coat sets** [number] → NOWHERE
- **Engineering technician – Chef trousers sets** [number] → NOWHERE
- **Engineering technician – Chef cap sets** [number] → NOWHERE
- **Engineering technician – Engineering coverall sets** [number] = 3 → NOWHERE
- **Lost-uniform deduction** [checkbox] → linen-and-amenities:1
- **Deduction per lost piece (₹)** [number] → NOWHERE

## lns-o01-par-sheet

Table columns: Item; Code; GDLX; PDLX; DLXS; PRMS; Hotel par; Reorder at; Floor 1; Floor 2; Floor 3; Floor 4; Floor 5

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13