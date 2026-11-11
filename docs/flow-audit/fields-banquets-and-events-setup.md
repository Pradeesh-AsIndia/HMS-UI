# Setup fields of `banquets-and-events-setup` and how far each label travels


## bqs-01-venues-and-set-ups

Table columns: Venue; Theatre; Classroom; U-shape; Boardroom; Banquet rounds; Cocktail; Cluster; Combinable with; Buffer; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Venue *** [text] → user-and-access-management:225, banquets-and-events:33, general-ledger:30, mis-and-budgeting:30, revenue-management:22, integrations:20
- **Area (sq ft)** [number] → housekeeping:14, lost-and-found:13, user-and-access-management:13, front-desk:10, housekeeping-setup:10, engineering-and-maintenance:7
- **Floor** [select] {Ground floor / First floor / Second floor / Sixth floor / Outdoor} → user-and-access-management:220, engineering-and-maintenance:27, housekeeping:24, housekeeping-setup:17, front-desk:13, stores-and-inventory:11
- **Theatre** [number] → banquets-and-events:2, banquets-and-events-setup:1, front-desk:1, front-desk-setup:1
- **Classroom** [number] → banquets-and-events:5, banquets-and-events-setup:1
- **U-shape** [number] → banquets-and-events:2, banquets-and-events-setup:1
- **Boardroom** [number] → banquets-and-events:13, banquets-and-events-setup:2
- **Banquet rounds** [number] → banquets-and-events:5
- **Cocktail** [number] → cost-control:4, restaurant-pos-setup:4, stores-and-inventory:3, stores-setup:3, banquets-and-events:2, banquets-and-events-setup:1
- **Cluster** [number] → banquets-and-events:2, banquets-and-events-setup:1, owner-app-and-multi-property-setup:1, property-administration:1
- **Set-up buffer (hours) *** [number] = 2 → NOWHERE
- **Breakdown buffer (hours) *** [number] = 1 → NOWHERE
- **Photos / floor plan** [file] → NOWHERE
- **Periyar Hall** [checkbox] = Periyar Hall → banquets-and-events:28, receivables-payables-and-banking:7, lost-and-found:6, engineering-and-maintenance:4, dashboards-and-approvals:3, engineering-setup:3
- **Meenachil Hall** [checkbox] = Meenachil Hall → banquets-and-events:19, engineering-setup:3, banquets-and-events-setup:2, engineering-and-maintenance:2, front-desk-setup:2, housekeeping:2
- **Vembanad Boardroom** [checkbox] = Vembanad Boardroom → banquets-and-events:13, banquets-and-events-setup:2
- **Poolside Lawn** [checkbox] = Poolside Lawn → banquets-and-events:18, banquets-and-events-setup:2, dashboards-and-approvals:1
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13

## bqs-02-sessions-and-rental-rates

Table columns: Session; From; To; Venue; Breakfast 07:00–10:00; Lunch 12:00–16:00; Hi-tea 16:00–19:00; Dinner 19:00–23:00; Full day 09:00–18:00; Waived above; Version; Valid; Status; Action

- **From – Breakfast** [time] = 07:00 → NOWHERE
- **To – Breakfast** [time] = 10:00 → NOWHERE
- **From – Lunch** [time] = 12:00 → NOWHERE
- **To – Lunch** [time] = 16:00 → NOWHERE
- **From – Hi-tea** [time] = 16:00 → NOWHERE
- **To – Hi-tea** [time] = 19:00 → NOWHERE
- **From – Dinner** [time] = 19:00 → NOWHERE
- **To – Dinner** [time] = 23:00 → NOWHERE
- **From – Full day** [time] = 09:00 → NOWHERE
- **To – Full day** [time] = 18:00 → NOWHERE
- **Weekday** [radio] = weekday → banquets-and-events:2, banquets-and-events-setup:1, setup:1
- **Weekend (Fri – Sun) × 1.2** [radio] = weekend → banquets-and-events-setup:1
- **Muhurtham dates × 1.5** [radio] = muhurtham → banquets-and-events-setup:1
- **Periyar Hall – Breakfast – weekday** [number] = 35000 → NOWHERE
- **Periyar Hall – Lunch – weekday** [number] = 75000 → NOWHERE
- **Periyar Hall – Hi-tea – weekday** [number] = 40000 → NOWHERE
- **Periyar Hall – Dinner – weekday** [number] = 100000 → NOWHERE
- **Periyar Hall – Full day – weekday** [number] = 125000 → NOWHERE
- **Meenachil Hall – Breakfast – weekday** [number] = 15000 → NOWHERE
- **Meenachil Hall – Lunch – weekday** [number] = 35000 → NOWHERE
- **Meenachil Hall – Hi-tea – weekday** [number] = 18000 → NOWHERE
- **Meenachil Hall – Dinner – weekday** [number] = 45000 → NOWHERE
- **Meenachil Hall – Full day – weekday** [number] = 55000 → NOWHERE
- **Periyar + Meenachil (combined) – Breakfast – weekday** [number] = 45000 → NOWHERE
- **Periyar + Meenachil (combined) – Lunch – weekday** [number] = 100000 → NOWHERE
- **Periyar + Meenachil (combined) – Hi-tea – weekday** [number] = 52000 → NOWHERE
- **Periyar + Meenachil (combined) – Dinner – weekday** [number] = 135000 → NOWHERE
- **Periyar + Meenachil (combined) – Full day – weekday** [number] = 165000 → NOWHERE
- **Vembanad Boardroom – Breakfast – weekday** [number] = 6000 → NOWHERE
- **Vembanad Boardroom – Lunch – weekday** [number] = 8000 → NOWHERE
- **Vembanad Boardroom – Hi-tea – weekday** [number] = 6000 → NOWHERE
- **Vembanad Boardroom – Dinner – weekday** [number] = 8000 → NOWHERE
- **Vembanad Boardroom – Full day – weekday** [number] = 12000 → NOWHERE
- **Poolside Lawn – Lunch – weekday** [number] = 60000 → NOWHERE
- **Poolside Lawn – Hi-tea – weekday** [number] = 50000 → NOWHERE
- **Poolside Lawn – Dinner – weekday** [number] = 125000 → NOWHERE
- **Periyar Hall – Breakfast – weekend** [number] = 42000 → NOWHERE
- **Periyar Hall – Lunch – weekend** [number] = 90000 → NOWHERE
- **Periyar Hall – Hi-tea – weekend** [number] = 48000 → NOWHERE
- **Periyar Hall – Dinner – weekend** [number] = 120000 → NOWHERE
- **Periyar Hall – Full day – weekend** [number] = 150000 → NOWHERE
- **Meenachil Hall – Breakfast – weekend** [number] = 18000 → NOWHERE
- **Meenachil Hall – Lunch – weekend** [number] = 42000 → NOWHERE
- **Meenachil Hall – Hi-tea – weekend** [number] = 21500 → NOWHERE
- **Meenachil Hall – Dinner – weekend** [number] = 54000 → NOWHERE
- **Meenachil Hall – Full day – weekend** [number] = 66000 → NOWHERE
- **Periyar + Meenachil (combined) – Breakfast – weekend** [number] = 54000 → NOWHERE
- **Periyar + Meenachil (combined) – Lunch – weekend** [number] = 120000 → NOWHERE
- **Periyar + Meenachil (combined) – Hi-tea – weekend** [number] = 62500 → NOWHERE
- **Periyar + Meenachil (combined) – Dinner – weekend** [number] = 162000 → NOWHERE
- **Periyar + Meenachil (combined) – Full day – weekend** [number] = 198000 → NOWHERE
- **Vembanad Boardroom – Breakfast – weekend** [number] = 7000 → NOWHERE
- **Vembanad Boardroom – Lunch – weekend** [number] = 9500 → NOWHERE
- **Vembanad Boardroom – Hi-tea – weekend** [number] = 7000 → NOWHERE
- **Vembanad Boardroom – Dinner – weekend** [number] = 9500 → NOWHERE
- **Vembanad Boardroom – Full day – weekend** [number] = 14500 → NOWHERE
- **Poolside Lawn – Lunch – weekend** [number] = 72000 → NOWHERE
- **Poolside Lawn – Hi-tea – weekend** [number] = 60000 → NOWHERE
- **Poolside Lawn – Dinner – weekend** [number] = 150000 → NOWHERE
- **Periyar Hall – Breakfast – muhurtham** [number] = 52500 → NOWHERE
- **Periyar Hall – Lunch – muhurtham** [number] = 112500 → NOWHERE
- **Periyar Hall – Hi-tea – muhurtham** [number] = 60000 → NOWHERE
- **Periyar Hall – Dinner – muhurtham** [number] = 150000 → NOWHERE
- **Periyar Hall – Full day – muhurtham** [number] = 187500 → NOWHERE
- **Meenachil Hall – Breakfast – muhurtham** [number] = 22500 → NOWHERE
- **Meenachil Hall – Lunch – muhurtham** [number] = 52500 → NOWHERE
- **Meenachil Hall – Hi-tea – muhurtham** [number] = 27000 → NOWHERE
- **Meenachil Hall – Dinner – muhurtham** [number] = 67500 → NOWHERE
- **Meenachil Hall – Full day – muhurtham** [number] = 82500 → NOWHERE
- **Periyar + Meenachil (combined) – Breakfast – muhurtham** [number] = 67500 → NOWHERE
- **Periyar + Meenachil (combined) – Lunch – muhurtham** [number] = 150000 → NOWHERE
- **Periyar + Meenachil (combined) – Hi-tea – muhurtham** [number] = 78000 → NOWHERE
- **Periyar + Meenachil (combined) – Dinner – muhurtham** [number] = 202500 → NOWHERE
- **Periyar + Meenachil (combined) – Full day – muhurtham** [number] = 247500 → NOWHERE
- **Vembanad Boardroom – Breakfast – muhurtham** [number] = 9000 → NOWHERE
- **Vembanad Boardroom – Lunch – muhurtham** [number] = 12000 → NOWHERE
- **Vembanad Boardroom – Hi-tea – muhurtham** [number] = 9000 → NOWHERE
- **Vembanad Boardroom – Dinner – muhurtham** [number] = 12000 → NOWHERE
- **Vembanad Boardroom – Full day – muhurtham** [number] = 18000 → NOWHERE
- **Poolside Lawn – Lunch – muhurtham** [number] = 90000 → NOWHERE
- **Poolside Lawn – Hi-tea – muhurtham** [number] = 75000 → NOWHERE
- **Poolside Lawn – Dinner – muhurtham** [number] = 187500 → NOWHERE
- **Season** [select] {Peak – 1 Oct 2026 to 31 Mar 2027 / Lean – 1 Apr to 30 Sep 2027 (Draft)} → setup:7, user-and-access-management:5, mis-and-budgeting:4, revenue-management:4, reservation:3, revenue-management-setup:3

## bqs-03-menus-and-packages

Table columns: Package; Per plate; Valid; Min pax; Status; Action; Course; Choices; Dish list (recipes in Cost Control Setup – CCS)

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Package *** [text] → stores-and-inventory:13, user-and-access-management:9, banquets-and-events-setup:7, banquets-and-events:5, front-desk:5, stores-setup:4
- **Type *** [select] {Veg / Non-veg / Mixed} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Per-plate price (₹) *** [number] → banquets-and-events:1, banquets-and-events-setup:1
- **Minimum pax** [number] = 50 → NOWHERE
- **Valid from *** [date] = 2026-11-01 → user-and-access-management:181, laundry-setup:4, minibar-setup:2, cost-control-setup:1, housekeeping-setup:1, purchase:1
- **Valid to *** [date] = 2027-03-31 → user-and-access-management:182, receivables-payables-and-banking:11, front-desk:5, cost-control-setup:1, engineering-and-maintenance:1, engineering-setup:1
- **Choices – Soup** [number] = 2 → NOWHERE
- **Choices – Starters** [number] = 3 → NOWHERE
- **Choices – Mains** [number] = 4 → NOWHERE
- **Choices – Breads** [number] = 2 → NOWHERE
- **Choices – Rice** [number] = 2 → NOWHERE
- **Choices – Desserts** [number] = 2 → NOWHERE
- **Choices – Tea break × 2** [number] = 2 → NOWHERE
- **Choices – Lunch buffet – mains** [number] = 4 → NOWHERE
- **Choices – Fixed sadya – 24 items on banana leaf** [number] = 1 → NOWHERE
- **Choices – Live counter** [number] = 2 → NOWHERE
- **Choices – Biryani** [number] = 1 → NOWHERE

## bqs-04-extras-and-vendor-charges

Table columns: Extra; Rate (₹); Unit; In-house or vendor; Outside vendor fee

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Extra *** [text] → banquets-and-events:28, front-desk:21, housekeeping:16, engineering-and-maintenance:13, laundry:12, reservation:12
- **Rate (₹) *** [number] → hr-and-payroll:202, stores-and-inventory:67, purchase:63, front-desk:41, user-and-access-management:30, integrations:29
- **Unit *** [text] → hr-and-payroll:38, stores-and-inventory:36, lost-and-found:20, linen-and-amenities:14, housekeeping:11, purchase:11
- **Outside vendor fee (₹)** [number] → banquets-and-events-setup:1
- **In-house** [radio] = in → front-desk:32, restaurant-pos:10, engineering-and-maintenance:9, front-desk-setup:4, analytics-and-reports:3, restaurant-pos-setup:3
- **Vendor** [radio] = vendor → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **Rate – Stage (16 × 12 ft, skirting)** [number] = 15000 → NOWHERE
- **Rate – Backdrop with name board** [number] = 12000 → NOWHERE
- **Rate – Flower decor – standard** [number] = 25000 → NOWHERE
- **Rate – DJ with sound (4 h)** [number] = 18000 → NOWHERE
- **Rate – LED wall 12 × 8 ft** [number] = 35000 → NOWHERE
- **Rate – Projector and screen** [number] = 4500 → NOWHERE
- **Rate – Cordless microphone** [number] = 1000 → NOWHERE
- **Rate – Podium** [number] = 1500 → NOWHERE
- **Rate – Photography and video** [number] = 30000 → NOWHERE
- **Rate – Valet parking** [number] = 6000 → NOWHERE
- **Rate – Celebration cake** [number] = 1600 → NOWHERE
- **Rate – Welcome drinks** [number] = 180 → NOWHERE
- **Rate – Live counter (dosa / appam / chaat)** [number] = 250 → NOWHERE

## bqs-05-policies

Table columns: Instalment; Percent; Due; Days before the event; Charge

- **Percent – First advance – on booking** [number] = 25 → NOWHERE
- **Percent – Second advance** [number] = 50 → NOWHERE
- **Percent – Balance** [number] = 25 → NOWHERE
- **Signed contract** [checkbox] = Signed contract → banquets-and-events:20
- **First advance** [checkbox] = First advance → banquets-and-events:21
- **Option period (days) *** [number] = 7 → NOWHERE
- **Guarantee cut-off (hours before) *** [number] = 72 → banquets-and-events:3
- **Over-set (%) *** [number] = 5 → banquets-and-events:2, banquets-and-events-setup:1
- **Higher of guaranteed and actual** [radio] = higher → banquets-and-events:3, banquets-and-events-setup:2
- **Actual covers** [radio] = actual → banquets-and-events:1, banquets-and-events-setup:1
- **Music cut-off** [time] = 22:00 → NOWHERE
- **Charge – More than 60 days** [number] = 10 → NOWHERE
- **Charge – 30 – 60 days** [number] = 50 → NOWHERE
- **Charge – Less than 30 days** [number] = 100 → NOWHERE

## bqs-06-templates

Table columns: BEO section; Recipient role; Person today; Send BEO

- **Proposal text *** [textarea] = Dear {{client_name}}, Thank yo → NOWHERE
- **Contract text *** [textarea] = BANQUET CONTRACT {{contract_no → NOWHERE
- **Send BEO** [checkbox] → NOWHERE

## bqs-07-codes-and-numbering

Table columns: Document; Format; Next number; Resets; Charged as; Charge code; SAC; GST; Posts under (FDS-08)

- **Format – Event** [text] = EVT-YYYY-nnnn → NOWHERE
- **Format – Banquet event order (BEO)** [text] = BEO-YYYY-nnnn → NOWHERE
- **Format – Proposal** [text] = PRP-YYYY-nnnn → NOWHERE
- **Format – Contract** [text] = CON-YYYY-nnnn → NOWHERE
- **Format – Banquet invoice** [text] = BQI/YY-YY/nnnn → NOWHERE

## bqs-o01-banquet-kit

Table columns: Venue; Theatre; Classroom; U-shape; Boardroom; Rounds; Cocktail; Cluster; Breakfast; Lunch; Hi-tea; Dinner; Full day; Package; Per plate; Min pax; Choices; Extra; Rate; Unit

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13