# Setup fields of `engineering-setup` and how far each label travels


## mts-01-engineering-setup-home

- **Show: All areas** [radio] → front-desk-setup:1, housekeeping-setup:1, laundry-setup:1, linen-and-amenities-setup:1, lost-and-found-setup:1, minibar-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE
- **Template *** [select] {Choose a template / Assets / PM schedules / Meters / Problem codes} → hr-and-payroll:188, user-and-access-management:35, lost-and-found:22, purchase:18, front-desk-setup:15, hr-and-payroll-setup:9
- **File *** [file] → hr-and-payroll:217, general-ledger:111, receivables-payables-and-banking:38, cost-control:32, integrations:28, user-and-access-management:24

## mts-02-categories-and-problem-codes

Table columns: Problem / code; Default priority; Guest-facing; Status; Edit; Electrical · 6 codes

- **Category / trade *** [select] {Choose a trade / Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts} → engineering-and-maintenance:2
- **Problem *** [text] → engineering-and-maintenance:29, front-desk-setup:3, user-and-access-management:3, front-desk:2, housekeeping:2, laundry:2
- **Emergency** [radio] = Emergency → hr-and-payroll:189, engineering-and-maintenance:7, front-desk-setup:4, engineering-setup:3, stores-and-inventory:3, housekeeping:2
- **High** [radio] = High → user-and-access-management:222, hr-and-payroll:188, front-desk:66, housekeeping:29, front-desk-setup:28, reservation:25
- **Normal** [radio] = Normal → engineering-and-maintenance:22, purchase:17, front-desk:7, engineering-setup:5, front-desk-setup:3, housekeeping:3
- **Low** [radio] = Low → hr-and-payroll:200, front-desk:80, user-and-access-management:42, purchase:39, housekeeping:33, front-desk-setup:31
- **Guest-facing** [checkbox] → dashboards-and-approvals:1, dashboards-and-approvals-setup:1, engineering-setup:1, integrations:1, setup:1

## mts-03-sla-and-escalation

Table columns: Priority; Response; Completion; Level; Alert; When

- **Emergency response minutes** [number] = 15 → NOWHERE
- **Emergency completion hours** [number] = 2 → NOWHERE
- **High response minutes** [number] = 30 → NOWHERE
- **High completion hours** [number] = 4 → NOWHERE
- **Normal response minutes** [number] = 120 → NOWHERE
- **Normal completion hours** [number] = 24 → NOWHERE
- **Low response minutes** [number] = 1440 → NOWHERE
- **Low completion hours** [number] = 168 → NOWHERE
- **Guest asked to wait** [checkbox] = Guest asked to wait → engineering-and-maintenance:1
- **DND** [checkbox] = DND → engineering-and-maintenance:23, housekeeping:14, housekeeping-setup:6, minibar:2, analytics-and-reports:1, analytics-and-reports-setup:1
- **Waiting parts** [checkbox] = Waiting parts → engineering-and-maintenance:11
- **Level 1 role** [select] {Shift Engineer / Chief Engineer / Duty Manager / GM} → NOWHERE
- **Level 1 at % of time** [number] = 80 → NOWHERE
- **Level 2 role** [select] {Shift Engineer / Chief Engineer / Duty Manager / GM} → NOWHERE
- **Level 2 at % of time** [number] = 100 → NOWHERE
- **Level 3 role** [select] {Shift Engineer / Chief Engineer / Duty Manager / GM} → NOWHERE
- **Level 3 at % of time** [number] = 150 → NOWHERE
- **Auto-verify after (hours) *** [number] = 24 → NOWHERE

## mts-04-technicians

Table columns: Staff; Trades / skills; Default shift; Labour rate; Mobile login; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Staff *** [select] {Search HR staff / EMP-3014 · Arun George · Electrician / EMP-3015 · Midhun P · Plumber (joins 1 Nov)} → user-and-access-management:196, hr-and-payroll:193, general-ledger:19, housekeeping-setup:15, front-desk:14, housekeeping:13
- **Default shift *** [select] {Choose a shift / M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → housekeeping-setup:2
- **Labour rate per hour (₹)** [number] → NOWHERE
- **Electrical** [checkbox] = Electrical → purchase:26, engineering-and-maintenance:15, receivables-payables-and-banking:6, tax-and-compliance:5, engineering-setup:4, housekeeping:4
- **Plumbing** [checkbox] = Plumbing → engineering-and-maintenance:12, engineering-setup:3, purchase-setup:2, stores-setup:2, front-desk:1, front-desk-setup:1
- **HVAC** [checkbox] = HVAC → engineering-and-maintenance:17, engineering-setup:4, hr-and-payroll:4, stores-setup:2, user-and-access-management:2, housekeeping:1
- **Carpentry** [checkbox] = Carpentry → engineering-and-maintenance:12, engineering-setup:2, housekeeping:1
- **Civil / painting** [checkbox] = Civil / painting → engineering-and-maintenance:8, engineering-setup:2, housekeeping:1, laundry:1
- **IT / TV / Wi-Fi** [checkbox] = IT / TV / Wi-Fi → engineering-and-maintenance:6, engineering-setup:2, housekeeping:1
- **Kitchen equipment** [checkbox] = Kitchen equipment → engineering-and-maintenance:20, general-ledger:14, engineering-setup:4, general-ledger-setup:4, housekeeping:1, mis-and-budgeting:1
- **Laundry equipment** [checkbox] = Laundry equipment → engineering-and-maintenance:7, engineering-setup:2, housekeeping:1, laundry:1
- **Lifts** [checkbox] = Lifts → engineering-and-maintenance:10, housekeeping:5, lost-and-found:5, engineering-setup:4, housekeeping-setup:4, front-desk:3
- **Fire & safety** [checkbox] = Fire & safety → engineering-and-maintenance:4, engineering-setup:4, housekeeping:1
- **Pest control** [checkbox] = Pest control → purchase:23, engineering-and-maintenance:20, engineering-setup:5, housekeeping:4, purchase-setup:2, housekeeping-setup:1
- **Default shift of Rajeev Krishnan** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Rajeev Krishnan** [number] = 650 → NOWHERE
- **Default shift of Manoj Varghese** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Manoj Varghese** [number] = 420 → NOWHERE
- **Default shift of Sajan Thomas** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Sajan Thomas** [number] = 420 → NOWHERE
- **Default shift of Faisal K** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Faisal K** [number] = 400 → NOWHERE
- **Default shift of Vinod P** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Vinod P** [number] = 280 → NOWHERE
- **Default shift of Shibu M** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Shibu M** [number] = 280 → NOWHERE
- **Default shift of Babu Raj** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Babu Raj** [number] = 260 → NOWHERE
- **Default shift of Renjith R** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Renjith R** [number] = 300 → NOWHERE
- **Default shift of Sooraj S** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Sooraj S** [number] = 300 → NOWHERE
- **Default shift of Jose Antony** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Jose Antony** [number] = 250 → NOWHERE
- **Default shift of Suresh K** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Suresh K** [number] = 260 → NOWHERE
- **Default shift of Nikhil Dev** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Nikhil Dev** [number] = 320 → NOWHERE
- **Default shift of Shaji V** [select] {M 07:00–15:30 / E 15:00–23:30 / N 23:00–07:30 / G 09:00–18:00} → NOWHERE
- **Labour rate of Shaji V** [number] = 260 → NOWHERE

## mts-05-locations

Table columns: Location; Type; Floor; QR; Status; Public · 12

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Location *** [text] → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Type *** [select] {Choose a type / Public / Back of house / Plant} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Floor** [select] {No floor / B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → user-and-access-management:220, engineering-and-maintenance:27, housekeeping:24, housekeeping-setup:17, front-desk:13, stores-and-inventory:11
- **Floor of Lobby** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Front desk** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Travancore Restaurant** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Cochin Trade Bar** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Seafood Grill (pool side)** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Periyar hall** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Meenachil hall** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Pool deck** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Gym / fitness centre** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Ayurvedic Centre** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Car park** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Business centre** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Main kitchen** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Laundry** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Linen room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Main store** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Staff cafeteria** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Locker rooms** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Security and fire control room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of DG room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of HT yard and LT panel room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Pump room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of STP** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of WTP and softener** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Fire pump room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Heat pump room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Terrace – VRV yard and water tanks** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE
- **Floor of Lift machine room** [select] {B-1 / G / 1 / 2 / 3 / 4 / 5 / Terrace} → NOWHERE

## mts-06-assets

Table columns: Asset no.; Name / category / make; Location; Installed / warranty; AMC; Status; Edit

- **Asset no. *** [text] = AS-ENG-025 → engineering-and-maintenance:1, general-ledger:1, laundry-setup:1
- **Category *** [select] {Choose a category / DG set / Transformer / Panel / UPS / Chiller / VRV outdoor / AHU / FCU / Split AC / Pump / Boiler / heat pump} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Location *** [select] {Location or room / Lobby / Front desk / Travancore Restaurant / Cochin Trade Bar / Seafood Grill (pool side) / Periyar hall / Meenachil hall / Pool de} → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Make / model / serial / capacity** [text] → NOWHERE
- **Install date** [text] → NOWHERE
- **Warranty until** [text] → NOWHERE
- **AMC contract** [select] {No AMC / AMC-2026-01 · Lift AMC / AMC-2026-02 · DG AMC / AMC-2025-07 · AC / VRV AMC / AMC-2026-03 · Fire system AMC / AMC-2026-04 · Pest control / AMC} → engineering-and-maintenance:29, engineering-setup:2
- **Fixed asset link** [text] → NOWHERE
- **Documents** [file] → hr-and-payroll:191, stores-and-inventory:52, user-and-access-management:48, engineering-and-maintenance:26, banquets-and-events:21, front-desk:19
- **Critical** [checkbox] → engineering-and-maintenance:17, engineering-setup:4, housekeeping:4, dashboards-and-approvals:3, front-desk:3, front-desk-setup:2

## mts-07-pm-schedules

Table columns: Checklist item; Type; Normal range

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Schedule *** [text] → engineering-and-maintenance:40, integrations:20, front-desk:18, receivables-payables-and-banking:15, restaurant-pos:12, laundry:10
- **Frequency *** [select] {Choose / Daily / Weekly / Monthly / Quarterly / Half-yearly / Yearly / Every N run-hours} → analytics-and-reports:3, engineering-setup:3, engineering-and-maintenance:2, housekeeping-setup:2, analytics-and-reports-setup:1, front-desk:1
- **Window (± days) *** [number] = 3 → front-desk:13, housekeeping:9, front-desk-setup:7, housekeeping-setup:6, laundry:6, user-and-access-management:4
- **In-house** [radio] = In-house → front-desk:32, restaurant-pos:10, engineering-and-maintenance:9, front-desk-setup:4, analytics-and-reports:3, restaurant-pos-setup:3
- **AMC contractor** [radio] = AMC contractor → engineering-and-maintenance:12, engineering-setup:1
- **DG set 1** [checkbox] = DG set 1 → engineering-and-maintenance:10, engineering-setup:3
- **DG set 2** [checkbox] = DG set 2 → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Transformer** [checkbox] = Transformer → engineering-and-maintenance:6, engineering-setup:4, general-ledger:2
- **Main LT panel** [checkbox] = Main LT panel → engineering-and-maintenance:5, engineering-setup:4, general-ledger:2
- **UPS – front office and IT** [checkbox] = UPS – front office and IT → engineering-and-maintenance:5, engineering-setup:4
- **VRV outdoor bank A (floors 1–3)** [checkbox] = VRV outdoor bank A (floors 1–3 → engineering-and-maintenance:8, engineering-setup:3, general-ledger:2
- **VRV outdoor bank B (floors 4–5)** [checkbox] = VRV outdoor bank B (floors 4–5 → engineering-and-maintenance:5, engineering-setup:3, general-ledger:2
- **AHU – lobby** [checkbox] = AHU – lobby → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Split AC – Ayurvedic Centre** [checkbox] = Split AC – Ayurvedic Centre → engineering-and-maintenance:5, engineering-setup:3
- **Domestic transfer pump 1** [checkbox] = Domestic transfer pump 1 → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Heat pump water heater** [checkbox] = Heat pump water heater → engineering-and-maintenance:5, engineering-setup:4, general-ledger:2
- **Lift 1 (guest)** [checkbox] = Lift 1 (guest) → engineering-and-maintenance:5, engineering-setup:3, general-ledger:2, mis-and-budgeting:1
- **Checklist *** [textarea] = Battery voltage · reading · 2. → front-desk-setup:13, housekeeping-setup:10, front-desk:7, user-and-access-management:7, housekeeping:5, property-administration:5

## mts-08-guest-room-pm

Table columns: Check; Trade; Result

- **Rotation (days) *** [number] = 90 → housekeeping:5, housekeeping-setup:3, user-and-access-management:3, engineering-and-maintenance:1
- **Hours per room *** [number] = 2 → NOWHERE
- **Lights and switches** [checkbox] = Lights and switches → engineering-and-maintenance:1
- **Trade for Lights and switches** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **AC and thermostat** [checkbox] = AC and thermostat → engineering-and-maintenance:1
- **Trade for AC and thermostat** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **TV and channels** [checkbox] = TV and channels → engineering-and-maintenance:1
- **Trade for TV and channels** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Wi-Fi** [checkbox] = Wi-Fi → engineering-and-maintenance:17, front-desk:7, front-desk-setup:5, setup:3, stores-setup:3, engineering-setup:2
- **Trade for Wi-Fi** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Phone** [checkbox] = Phone → lost-and-found:34, engineering-and-maintenance:28, integrations:27, housekeeping:22, front-desk:19, housekeeping-setup:18
- **Trade for Phone** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Door lock and closer** [checkbox] = Door lock and closer → engineering-and-maintenance:1
- **Trade for Door lock and closer** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Peephole** [checkbox] = Peephole → housekeeping:2, housekeeping-setup:2, engineering-and-maintenance:1
- **Trade for Peephole** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Safe** [checkbox] = Safe → lost-and-found:31, engineering-and-maintenance:17, front-desk:13, user-and-access-management:12, engineering-setup:6, lost-and-found-setup:5
- **Trade for Safe** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Minibar fridge** [checkbox] = Minibar fridge → engineering-and-maintenance:1
- **Trade for Minibar fridge** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Taps and shower** [checkbox] = Taps and shower → engineering-and-maintenance:1
- **Trade for Taps and shower** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **WC flush** [checkbox] = WC flush → engineering-and-maintenance:6, engineering-setup:1, housekeeping:1
- **Trade for WC flush** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Drain** [checkbox] = Drain → engineering-and-maintenance:14, housekeeping:4, cost-control:2, engineering-setup:2, housekeeping-setup:2, reservation:1
- **Trade for Drain** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Sealant and grout** [checkbox] = Sealant and grout → engineering-and-maintenance:1
- **Trade for Sealant and grout** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Exhaust fan** [checkbox] = Exhaust fan → engineering-and-maintenance:1
- **Trade for Exhaust fan** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Water heater** [checkbox] = Water heater → engineering-and-maintenance:6, engineering-setup:5, general-ledger:2
- **Trade for Water heater** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Curtains** [checkbox] = Curtains → housekeeping-setup:4, housekeeping:2, engineering-and-maintenance:1, engineering-setup:1
- **Trade for Curtains** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Furniture** [checkbox] = Furniture → general-ledger:11, general-ledger-setup:4, housekeeping:4, housekeeping-setup:4, engineering-and-maintenance:3, mis-and-budgeting:2
- **Trade for Furniture** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Smoke detector** [checkbox] = Smoke detector → engineering-and-maintenance:3, engineering-setup:1, housekeeping:1
- **Trade for Smoke detector** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE
- **Sprinkler head clear** [checkbox] = Sprinkler head clear → engineering-and-maintenance:1
- **Trade for Sprinkler head clear** [select] {Electrical / Plumbing / HVAC / Carpentry / Civil / painting / IT / TV / Wi-Fi / Kitchen equipment / Laundry equipment / Lifts / Fire & safety} → NOWHERE

## mts-09-utility-meters

Table columns: Meter; Unit; Multiplying factor; Abnormal threshold; Tariff / cost per unit; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Meter *** [text] → engineering-and-maintenance:27, property-administration:11, user-and-access-management:7, engineering-setup:3, setup:3, mis-and-budgeting-setup:2
- **Unit *** [select] {Choose / kWh / kVAh / hours / kL / kg / litres} → hr-and-payroll:38, stores-and-inventory:36, lost-and-found:20, linen-and-amenities:14, housekeeping:11, purchase:11
- **Multiplying factor** [number] = 1 → engineering-and-maintenance:1
- **Abnormal threshold (%) *** [number] = 20 → NOWHERE
- **Tariff / cost per unit (₹)** [number] → NOWHERE
- **Unit of KSEB main HT** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of KSEB main HT** [number] = 200 → NOWHERE
- **Threshold of KSEB main HT** [number] = 20 → NOWHERE
- **Unit of Sub-meter – kitchen** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Sub-meter – kitchen** [number] = 1 → NOWHERE
- **Threshold of Sub-meter – kitchen** [number] = 20 → NOWHERE
- **Unit of Sub-meter – laundry** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Sub-meter – laundry** [number] = 1 → NOWHERE
- **Threshold of Sub-meter – laundry** [number] = 20 → NOWHERE
- **Unit of Sub-meter – rooms block (floors 1–3)** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Sub-meter – rooms block (floors 1–3)** [number] = 1 → NOWHERE
- **Threshold of Sub-meter – rooms block (floors 1–3)** [number] = 15 → NOWHERE
- **Unit of Sub-meter – HVAC plant** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Sub-meter – HVAC plant** [number] = 40 → NOWHERE
- **Threshold of Sub-meter – HVAC plant** [number] = 20 → NOWHERE
- **Unit of DG 1 kWh** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of DG 1 kWh** [number] = 1 → NOWHERE
- **Threshold of DG 1 kWh** [number] = 25 → NOWHERE
- **Unit of DG 1 run hours** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of DG 1 run hours** [number] = 1 → NOWHERE
- **Threshold of DG 1 run hours** [number] = 25 → NOWHERE
- **Unit of DG 2 kWh** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of DG 2 kWh** [number] = 1 → NOWHERE
- **Threshold of DG 2 kWh** [number] = 25 → NOWHERE
- **Unit of DG 2 run hours** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of DG 2 run hours** [number] = 1 → NOWHERE
- **Threshold of DG 2 run hours** [number] = 25 → NOWHERE
- **Unit of Water inlet (KWA)** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Water inlet (KWA)** [number] = 1 → NOWHERE
- **Threshold of Water inlet (KWA)** [number] = 20 → NOWHERE
- **Unit of Borewell** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Borewell** [number] = 1 → NOWHERE
- **Threshold of Borewell** [number] = 20 → NOWHERE
- **Unit of LPG bank** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of LPG bank** [number] = 1 → NOWHERE
- **Threshold of LPG bank** [number] = 20 → NOWHERE
- **Unit of Diesel tank** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of Diesel tank** [number] = 1 → NOWHERE
- **Threshold of Diesel tank** [number] = 30 → NOWHERE
- **Unit of DG 3 run hours (old)** [select] {kWh / kVAh / hours / kL / kg / litres} → NOWHERE
- **Multiplying factor of DG 3 run hours (old)** [number] = 1 → NOWHERE
- **Threshold of DG 3 run hours (old)** [number] = 25 → NOWHERE

## mts-10-contractors-and-amc

Table columns: Contract / status; Vendor; Period; Covered assets; Visits / response; Value / document

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Contract *** [text] → hr-and-payroll:192, engineering-and-maintenance:58, purchase:38, banquets-and-events:21, receivables-payables-and-banking:11, user-and-access-management:7
- **Vendor *** [select] {Vendor master (Purchase) / V-2020 · Daikin Airconditioning India / V-2011 · Kone Elevator India / V-2014 · Sree Gokulam Power Systems / V-2022 · Keral} → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **Period from *** [date] = 2026-11-01 → banquets-and-events:1, cost-control-setup:1, engineering-and-maintenance:1, kitchen-display:1, linen-and-amenities:1, revenue-management:1
- **Period to *** [date] = 2027-10-31 → dashboards-and-approvals:2, banquets-and-events:1, dashboards-and-approvals-setup:1, system-and-audit:1
- **Visit frequency *** [select] {Choose / Monthly / Quarterly / On call} → NOWHERE
- **Response time** [text] → NOWHERE
- **Contract value (₹)** [number] → NOWHERE
- **Contract document** [file] → NOWHERE
- **DG set 1** [checkbox] = DG set 1 → engineering-and-maintenance:10, engineering-setup:3
- **DG set 2** [checkbox] = DG set 2 → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Transformer** [checkbox] = Transformer → engineering-and-maintenance:6, engineering-setup:4, general-ledger:2
- **Main LT panel** [checkbox] = Main LT panel → engineering-and-maintenance:5, engineering-setup:4, general-ledger:2
- **UPS – front office and IT** [checkbox] = UPS – front office and IT → engineering-and-maintenance:5, engineering-setup:4
- **VRV outdoor bank A (floors 1–3)** [checkbox] = VRV outdoor bank A (floors 1–3 → engineering-and-maintenance:8, engineering-setup:3, general-ledger:2
- **VRV outdoor bank B (floors 4–5)** [checkbox] = VRV outdoor bank B (floors 4–5 → engineering-and-maintenance:5, engineering-setup:3, general-ledger:2
- **AHU – lobby** [checkbox] = AHU – lobby → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Split AC – Ayurvedic Centre** [checkbox] = Split AC – Ayurvedic Centre → engineering-and-maintenance:5, engineering-setup:3
- **Domestic transfer pump 1** [checkbox] = Domestic transfer pump 1 → engineering-and-maintenance:7, engineering-setup:3, general-ledger:2
- **Heat pump water heater** [checkbox] = Heat pump water heater → engineering-and-maintenance:5, engineering-setup:4, general-ledger:2
- **Lift 1 (guest)** [checkbox] = Lift 1 (guest) → engineering-and-maintenance:5, engineering-setup:3, general-ledger:2, mis-and-budgeting:1
- **Lift 2 (guest)** [checkbox] = Lift 2 (guest) → engineering-and-maintenance:9, engineering-setup:3, front-desk:2, general-ledger:2
- **Lift 3 (service)** [checkbox] = Lift 3 (service) → engineering-and-maintenance:5, engineering-setup:3, general-ledger:2

## mts-11-compliance-items

Table columns: Item; Authority; Frequency / validity; Reminder days; Owner

- **Show the form** [checkbox] → hr-and-payroll-setup:7, cost-control-setup:5, engineering-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Item *** [text] → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Authority *** [text] → engineering-and-maintenance:2, front-desk:2, reservation:2, setup:2, front-desk-setup:1, hr-and-payroll-setup:1
- **Frequency / validity *** [text] → NOWHERE
- **Reminder days *** [text] = 60, 30, 7 → finance-setup:1, tax-setup:1
- **Owner *** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → user-and-access-management:227, banquets-and-events:28, integrations:21, lost-and-found:21, owner-app-and-multi-property:15, property-administration:7
- **Reminder days for Fire NOC** [text] = 60, 30, 7 → NOWHERE
- **Owner of Fire NOC** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Lift licence** [text] = 60, 30, 7 → NOWHERE
- **Owner of Lift licence** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Electrical installation inspection** [text] = 60, 30, 7 → NOWHERE
- **Owner of Electrical installation inspection** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for PCB consent to operate – air** [text] = 90, 60, 30 → NOWHERE
- **Owner of PCB consent to operate – air** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for PCB consent to operate – water** [text] = 90, 60, 30 → NOWHERE
- **Owner of PCB consent to operate – water** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for STP treated water analysis** [text] = 7 → NOWHERE
- **Owner of STP treated water analysis** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Water potability test** [text] = 30, 7 → NOWHERE
- **Owner of Water potability test** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Fire drill** [text] = 30, 7 → NOWHERE
- **Owner of Fire drill** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Fire extinguisher refill** [text] = 60, 30, 7 → NOWHERE
- **Owner of Fire extinguisher refill** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Legal metrology – scales and diesel meter** [text] = 60, 30, 7 → NOWHERE
- **Owner of Legal metrology – scales and diesel meter** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE
- **Reminder days for Pest control certificate** [text] = 7 → NOWHERE
- **Owner of Pest control certificate** [select] {Rajeev Krishnan / Anil Dev – Security / Executive Chef / Sunita Ranjan} → NOWHERE

## mts-12-limits-and-alerts

Table columns: Alert; Shift Engineer; Chief Engineer; Duty Manager; Rooms Division Manager; Executive Housekeeper; GM; Emergency job raised

- **Contractor job limit without approval *** [number] = 25000 → NOWHERE
- **Parts value per job without approval *** [number] = 10000 → NOWHERE
- **Emergency job raised – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Emergency job raised – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Emergency job raised – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Emergency job raised – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Emergency job raised – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Emergency job raised – GM** [checkbox] = GM → NOWHERE
- **SLA level 1 (80 %) – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **SLA level 1 (80 %) – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **SLA level 1 (80 %) – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **SLA level 1 (80 %) – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **SLA level 1 (80 %) – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **SLA level 1 (80 %) – GM** [checkbox] = GM → NOWHERE
- **SLA level 2 (100 %) – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **SLA level 2 (100 %) – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **SLA level 2 (100 %) – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **SLA level 2 (100 %) – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **SLA level 2 (100 %) – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **SLA level 2 (100 %) – GM** [checkbox] = GM → NOWHERE
- **SLA level 3 (150 %) – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **SLA level 3 (150 %) – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **SLA level 3 (150 %) – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **SLA level 3 (150 %) – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **SLA level 3 (150 %) – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **SLA level 3 (150 %) – GM** [checkbox] = GM → NOWHERE
- **Room out of order > 3 nights – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Room out of order > 3 nights – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Room out of order > 3 nights – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Room out of order > 3 nights – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Room out of order > 3 nights – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Room out of order > 3 nights – GM** [checkbox] = GM → NOWHERE
- **Meter reading abnormal – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Meter reading abnormal – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Meter reading abnormal – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Meter reading abnormal – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Meter reading abnormal – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Meter reading abnormal – GM** [checkbox] = GM → NOWHERE
- **PM overdue – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **PM overdue – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **PM overdue – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **PM overdue – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **PM overdue – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **PM overdue – GM** [checkbox] = GM → NOWHERE
- **PM skipped (approval) – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **PM skipped (approval) – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **PM skipped (approval) – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **PM skipped (approval) – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **PM skipped (approval) – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **PM skipped (approval) – GM** [checkbox] = GM → NOWHERE
- **AMC expiring (30 days) – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **AMC expiring (30 days) – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **AMC expiring (30 days) – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **AMC expiring (30 days) – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **AMC expiring (30 days) – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **AMC expiring (30 days) – GM** [checkbox] = GM → NOWHERE
- **Compliance due – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Compliance due – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Compliance due – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Compliance due – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Compliance due – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Compliance due – GM** [checkbox] = GM → NOWHERE
- **Contractor job above limit – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Contractor job above limit – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Contractor job above limit – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Contractor job above limit – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Contractor job above limit – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Contractor job above limit – GM** [checkbox] = GM → NOWHERE
- **Parts above limit – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Parts above limit – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Parts above limit – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Parts above limit – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Parts above limit – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Parts above limit – GM** [checkbox] = GM → NOWHERE
- **Critical asset breakdown – Shift Engineer** [checkbox] = Shift Engineer → NOWHERE
- **Critical asset breakdown – Chief Engineer** [checkbox] = Chief Engineer → NOWHERE
- **Critical asset breakdown – Duty Manager** [checkbox] = Duty Manager → NOWHERE
- **Critical asset breakdown – Rooms Division Manager** [checkbox] = Rooms Division Manager → NOWHERE
- **Critical asset breakdown – Executive Housekeeper** [checkbox] = Executive Housekeeper → NOWHERE
- **Critical asset breakdown – GM** [checkbox] = GM → NOWHERE

## mts-o01-asset-and-location-qr-labels


## mts-o02-pm-plan-for-the-year

Table columns: Schedule; Frequency; Nov 26; Dec 26; Jan 27; Feb 27; Mar 27; Apr 27; May 27; Jun 27; Jul 27; Aug 27; Sep 27; Oct 27; Year

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13