# Setup fields of `kitchen-display-setup` and how far each label travels


## kts-01-stations-and-screens

Table columns: Station; Screen; Bump bar; Backup printer; Outlets served; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Station *** [text] → general-ledger:9, kitchen-display:9, user-and-access-management:7, front-desk:6, mis-and-budgeting:6, restaurant-pos:6
- **Screen device *** [text] → NOWHERE
- **Backup printer *** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → restaurant-pos:5, kitchen-display-setup:1, restaurant-pos-setup:1
- **Bump bar** [checkbox] → NOWHERE
- **Travancore Restaurant** [checkbox] = Travancore Restaurant → general-ledger:98, restaurant-pos:18, front-desk:14, kitchen-display:7, lost-and-found:7, restaurant-pos-setup:7
- **Seafood Grill** [checkbox] = Seafood Grill → general-ledger:91, restaurant-pos:14, restaurant-pos-setup:9, kitchen-display:7, cost-control:6, front-desk:5
- **Cochin Trade Bar** [checkbox] = Cochin Trade Bar → general-ledger:93, restaurant-pos:14, restaurant-pos-setup:9, kitchen-display:7, cost-control:6, front-desk:4
- **In-room Dining** [checkbox] = In-room Dining → general-ledger:95, restaurant-pos:14, kitchen-display:9, restaurant-pos-setup:9, cost-control:6, front-desk:5
- **Bump bar – Hot kitchen** [checkbox] → NOWHERE
- **Backup printer – Hot kitchen** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Tandoor** [checkbox] → NOWHERE
- **Backup printer – Tandoor** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Cold kitchen / pastry** [checkbox] → NOWHERE
- **Backup printer – Cold kitchen / pastry** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Grill** [checkbox] → NOWHERE
- **Backup printer – Grill** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Bar** [checkbox] → NOWHERE
- **Backup printer – Bar** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Beverage counter** [checkbox] → NOWHERE
- **Backup printer – Beverage counter** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Expo** [checkbox] → NOWHERE
- **Backup printer – Expo** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE
- **Bump bar – Chinese / wok** [checkbox] → NOWHERE
- **Backup printer – Chinese / wok** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-2} → NOWHERE

## kts-02-routing-rules

Table columns: Outlet; Category / item; Station; Also show at expo

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Outlet *** [select] {All outlets / Travancore Restaurant / Seafood Grill / Cochin Trade Bar / In-room Dining} → user-and-access-management:217, general-ledger:29, restaurant-pos:29, front-desk:12, restaurant-pos-setup:10, kitchen-display:7
- **Category / item *** [select] {MN-193 · Cochin Sunset (cocktail) – not routed / Category · Breakfast / Category · Soups / Category · Starters / Category · Mains – Kerala / Category } → NOWHERE
- **Station *** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → general-ledger:9, kitchen-display:9, user-and-access-management:7, front-desk:6, mis-and-budgeting:6, restaurant-pos:6
- **Also show at expo** [checkbox] → NOWHERE
- **Station for Breakfast** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Breakfast** [checkbox] → NOWHERE
- **Station for Soups** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Soups** [checkbox] → NOWHERE
- **Station for Starters** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Starters** [checkbox] → NOWHERE
- **Station for Mains – Kerala** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Mains – Kerala** [checkbox] → NOWHERE
- **Station for Mains – Indian** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Mains – Indian** [checkbox] → NOWHERE
- **Station for Mains – Continental** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Mains – Continental** [checkbox] → NOWHERE
- **Station for Breads** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Breads** [checkbox] → NOWHERE
- **Station for Rice** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Rice** [checkbox] → NOWHERE
- **Station for Desserts** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Desserts** [checkbox] → NOWHERE
- **Station for Beverages** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Beverages** [checkbox] → NOWHERE
- **Station for Liquor** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Liquor** [checkbox] → NOWHERE
- **Station for Butter chicken** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Butter chicken** [checkbox] → NOWHERE
- **Station for Butter naan** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Butter naan** [checkbox] → NOWHERE
- **Station for Grilled chicken, herb jus** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Grilled chicken, herb jus** [checkbox] → NOWHERE
- **Station for Grilled tiger prawns** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Grilled tiger prawns** [checkbox] → NOWHERE
- **Station for Prawn tempura** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Prawn tempura** [checkbox] → NOWHERE
- **Station for Catch of the day** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Catch of the day** [checkbox] → NOWHERE
- **Station for Continental breakfast** [select] {Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter / Expo} → NOWHERE
- **Also show at expo – Continental breakfast** [checkbox] → NOWHERE

## kts-03-timers-and-rules

Table columns: Course; Target

- **Amber after (minutes) *** [number] = 8 → NOWHERE
- **Red after (minutes) *** [number] = 15 → front-desk:5, hr-and-payroll:1
- **Alert sous chef when red** [checkbox] → NOWHERE
- **Target minutes – Starter** [number] = 10 → NOWHERE
- **Target minutes – Main** [number] = 18 → NOWHERE
- **Target minutes – Dessert** [number] = 8 → NOWHERE
- **Target minutes – Beverage** [number] = 5 → NOWHERE
- **Bump ticket** [radio] = ticket → kitchen-display:1
- **Bump item** [radio] = item → NOWHERE
- **Recall window (hours) *** [number] = 2 → kitchen-display:1
- **Expo required** [checkbox] → NOWHERE