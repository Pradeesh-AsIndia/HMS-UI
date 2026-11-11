# Setup fields of `cost-control-setup` and how far each label travels


## ccs-01-targets-and-tolerances

Table columns: Version Version; Status Status; Valid from; Valid to Valid to; Proposed / approved Proposed / approved; Next step Next step; Outlet; Food; Soft beverages; Liquor; Beer & wine; Ingredient; Tolerance; Why; When; Who; What; Old → new

- **Sort by Version, lowest or A first** [radio] → property-administration:1
- **Sort by Version, highest or Z first** [radio] → property-administration:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Valid to, lowest or A first** [radio] → NOWHERE
- **Sort by Valid to, highest or Z first** [radio] → NOWHERE
- **Sort by Proposed / approved, lowest or A first** [radio] → NOWHERE
- **Sort by Proposed / approved, highest or Z first** [radio] → NOWHERE
- **Sort by Next step, lowest or A first** [radio] → NOWHERE
- **Sort by Next step, highest or Z first** [radio] → NOWHERE
- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Outlet *** [select] {Pool Café (PCF)} → user-and-access-management:217, general-ledger:29, restaurant-pos:29, front-desk:12, restaurant-pos-setup:10, kitchen-display:7
- **Food % *** [number] = 30 → general-ledger:106, hr-and-payroll:62, purchase:28, mis-and-budgeting:23, restaurant-pos:21, stores-and-inventory:15
- **Soft beverages %** [number] = 20 → general-ledger:3, cost-control:1
- **Liquor %** [number] → purchase:20, general-ledger:13, banquets-and-events:6, minibar:5, mis-and-budgeting:5, restaurant-pos:5
- **Beer & wine %** [number] → minibar:3, stores-setup:2, cost-control:1, linen-and-amenities-setup:1, minibar-setup:1, stores-and-inventory:1
- **Travancore Restaurant – Food target %** [number] = 30 → NOWHERE
- **Travancore Restaurant – Soft beverages target %** [number] = 20 → NOWHERE
- **Travancore Restaurant – Liquor target %** [number] → NOWHERE
- **Travancore Restaurant – Beer & wine target %** [number] → NOWHERE
- **Seafood Grill – Food target %** [number] = 31 → NOWHERE
- **Seafood Grill – Soft beverages target %** [number] = 20 → NOWHERE
- **Seafood Grill – Liquor target %** [number] → NOWHERE
- **Seafood Grill – Beer & wine target %** [number] = 35 → NOWHERE
- **Cochin Trade Bar – Food target %** [number] = 30 → NOWHERE
- **Cochin Trade Bar – Soft beverages target %** [number] = 20 → NOWHERE
- **Cochin Trade Bar – Liquor target %** [number] = 28 → NOWHERE
- **Cochin Trade Bar – Beer & wine target %** [number] = 35 → NOWHERE
- **In-room Dining – Food target %** [number] = 32 → NOWHERE
- **In-room Dining – Soft beverages target %** [number] = 22 → NOWHERE
- **In-room Dining – Liquor target %** [number] = 28 → NOWHERE
- **In-room Dining – Beer & wine target %** [number] = 35 → NOWHERE
- **Banquets (Periyar, Meenachil) – Food target %** [number] = 30 → NOWHERE
- **Banquets (Periyar, Meenachil) – Soft beverages target %** [number] = 20 → NOWHERE
- **Banquets (Periyar, Meenachil) – Liquor target %** [number] = 28 → NOWHERE
- **Banquets (Periyar, Meenachil) – Beer & wine target %** [number] = 35 → NOWHERE
- **Pool Café – Food target %** [number] = 30 → NOWHERE
- **Pool Café – Soft beverages target %** [number] = 20 → NOWHERE
- **Pool Café – Liquor target %** [number] → NOWHERE
- **Pool Café – Beer & wine target %** [number] → NOWHERE
- **Variance tolerance per ingredient (%) *** [number] = 2 → NOWHERE
- **Variance tolerance for Tiger prawns 16/20** [number] = 3 → NOWHERE
- **Variance tolerance for Karimeen (pearl spot)** [number] = 3 → NOWHERE
- **Variance tolerance for Coconut** [number] = 4 → NOWHERE
- **Variance tolerance for Curry leaves** [number] = 5 → NOWHERE
- **Ingredient *** [text] = Curry leaves → cost-control:24
- **Tolerance % *** [number] = 5 → user-and-access-management:9, stores-and-inventory:5, cost-control:4, purchase:3, dashboards-and-approvals-setup:2, linen-and-amenities:2
- **Latest rate** [radio] = Latest rate → cost-control:4
- **Average rate** [radio] = Average rate → NOWHERE
- **Review every (months) *** [number] = 6 → NOWHERE

## ccs-02-yield-standards

Table columns: Item; Yield %; Trim loss; How it is worked out; Chef’s agreement; Used in recipes; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Item *** [text] = Lemon → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Yield % *** [number] = 40 → cost-control:23, cost-control-setup:4, user-and-access-management:2
- **How it is worked out** [text] = Juice by weight of the whole f → NOWHERE
- **Yield % of Onion** [number] = 90 → NOWHERE
- **Yield % of Tomato** [number] = 95 → NOWHERE
- **Yield % of Potato** [number] = 85 → NOWHERE
- **Yield % of Green chilli** [number] = 92 → NOWHERE
- **Yield % of Coconut** [number] = 52 → NOWHERE
- **Yield % of Raw banana (nendran)** [number] = 70 → NOWHERE
- **Yield % of Curry leaves** [number] = 85 → NOWHERE
- **Yield % of Karimeen (pearl spot)** [number] = 62 → NOWHERE
- **Yield % of Tiger prawns 16/20** [number] = 55 → NOWHERE
- **Yield % of Chicken (curry cut)** [number] = 70 → NOWHERE
- **Yield % of Mutton** [number] = 68 → NOWHERE
- **Yield % of Seer fish (neymeen)** [number] = 60 → NOWHERE
- **Yield % of Paneer** [number] = 98 → NOWHERE
- **Yield % of Lemon** [number] = 40 → NOWHERE

## ccs-03-credit-types

Table columns: Credit type; Effect; GL account; Approval by; 1 – 21 Oct 2026; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Credit type *** [text] = Banquet tasting → user-and-access-management:2, cost-control:1
- **GL account *** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → finance-setup:2, stores-setup:2, cost-control:1, mis-and-budgeting-setup:1
- **Approval by *** [select] {Executive Chef / F&B Manager / GM} → hr-and-payroll:187, purchase:19, banquets-and-events:1, cost-control:1, front-desk:1, front-desk-setup:1
- **What it is for** [text] = Menu tasting for a wedding or  → front-desk:102, front-desk-setup:36, reservation:26, setup:26, housekeeping-setup:25, common:5
- **Credit type name – Staff meal** [text] = Staff meal → NOWHERE
- **GL account – Staff meal** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Staff meal** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Officers' meal** [text] = Officers' meal → NOWHERE
- **GL account – Officers' meal** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Officers' meal** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Entertainment** [text] = Entertainment → NOWHERE
- **GL account – Entertainment** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Entertainment** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Complimentary** [text] = Complimentary → NOWHERE
- **GL account – Complimentary** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Complimentary** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Promotion** [text] = Promotion → NOWHERE
- **GL account – Promotion** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Promotion** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Food to bar** [text] = Food to bar → NOWHERE
- **GL account – Food to bar** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Food to bar** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Bar to kitchen** [text] = Bar to kitchen → NOWHERE
- **GL account – Bar to kitchen** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Bar to kitchen** [select] {Executive Chef / F&B Manager / GM} → NOWHERE
- **Credit type name – Banquet tasting** [text] = Banquet tasting → NOWHERE
- **GL account – Banquet tasting** [select] {6101 · Staff welfare – staff meals / 6102 · Officers' mess expense / 6201 · Entertainment expense / 6202 · Sales promotion expense / 6203 · Guest comp} → NOWHERE
- **Approval – Banquet tasting** [select] {Executive Chef / F&B Manager / GM} → NOWHERE

## ccs-04-bar-control-settings

Table columns: Size; Name; Used for; Pegs in a 750 ml bottle; Status; Pegs of 30 ml; Pegs of 60 ml; One tenth; Step; Bottles; Millilitres; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Peg size (ml) *** [number] = 90 → NOWHERE
- **Bottle size (ml) *** [number] = 650 → NOWHERE
- **Peg size Small peg in ml** [number] = 30 → NOWHERE
- **Peg size Large peg in ml** [number] = 60 → NOWHERE
- **Peg size Triple peg in ml** [number] = 90 → NOWHERE
- **Bottle size Quarter in ml** [number] = 180 → NOWHERE
- **Bottle size Pint in ml** [number] = 375 → NOWHERE
- **Bottle size Bottle in ml** [number] = 750 → NOWHERE
- **Bottle size Litre in ml** [number] = 1000 → NOWHERE
- **Bottle size Large beer bottle in ml** [number] = 650 → NOWHERE
- **Tenths** [radio] = Tenths → cost-control:2
- **ml by weight** [radio] = ml by weight → NOWHERE

## ccs-05-cost-periods-and-store-mapping

Table columns: Store; Count it; What it means; Period Period; From; To To; Status Status; Close by; Note Note; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Period *** [text] = November 2026 → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8
- **Calendar month** [radio] = Calendar month → NOWHERE
- **Four-week periods** [radio] = Four weeks → NOWHERE
- **Count Kitchen store as F&B cost** [checkbox] = KIT → NOWHERE
- **Count Bar store as F&B cost** [checkbox] = BAR → NOWHERE
- **Count Minibar store as F&B cost** [checkbox] = MBR → NOWHERE
- **Count Main store as F&B cost** [checkbox] = MAIN → NOWHERE
- **Count Engineering store as F&B cost** [checkbox] = ENG → NOWHERE
- **Count Housekeeping / linen store as F&B cost** [checkbox] = HKL → NOWHERE
- **Travancore Restaurant** [checkbox] = TRV → general-ledger:98, restaurant-pos:18, front-desk:14, kitchen-display:7, lost-and-found:7, restaurant-pos-setup:7
- **Seafood Grill** [checkbox] = SFG → general-ledger:91, restaurant-pos:14, restaurant-pos-setup:9, kitchen-display:7, cost-control:6, front-desk:5
- **Cochin Trade Bar** [checkbox] = BAR → general-ledger:93, restaurant-pos:14, restaurant-pos-setup:9, kitchen-display:7, cost-control:6, front-desk:4
- **In-room Dining** [checkbox] = IRD → general-ledger:95, restaurant-pos:14, kitchen-display:9, restaurant-pos-setup:9, cost-control:6, front-desk:5
- **Banquets (BQ)** [checkbox] = BNQ → general-ledger:93, user-and-access-management:53, banquets-and-events:42, purchase:24, receivables-payables-and-banking:17, analytics-and-reports:9
- **Minibar (MB)** [checkbox] = MBR → general-ledger:93, user-and-access-management:76, stores-and-inventory:25, minibar:19, analytics-and-reports:9, minibar-setup:9
- **Sort by Period, lowest or A first** [radio] → NOWHERE
- **Sort by Period, highest or Z first** [radio] → NOWHERE
- **Sort by To, lowest or A first** [radio] → housekeeping:1, setup:1
- **Sort by To, highest or Z first** [radio] → housekeeping:1, setup:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:28, front-desk:5, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:28, front-desk:5, housekeeping:1