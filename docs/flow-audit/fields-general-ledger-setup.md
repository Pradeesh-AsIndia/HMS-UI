# Setup fields of `general-ledger-setup` and how far each label travels


## acs-01-chart-of-accounts

Table columns: Code; Account; Type; USALI line; Department; Status; Edit; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **4 digits, unique** [text] = 5503 → NOWHERE
- **Group / parent *** [select] {Expenses › Undistributed expenses / Expenses › Cost of sales / Income › Revenue – Rooms} → NOWHERE
- **Type *** [select] {Bank / Cash / Receivable control / Payable control / Inventory / Fixed asset / Revenue / Cost of sales / Payroll / Expense} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **USALI line** [text] = Sales and marketing – Commissi → mis-and-budgeting:13, general-ledger-setup:1
- **Postings must carry a department** [checkbox] → NOWHERE

## acs-02-departments-and-cost-centres

Table columns: Code; Department; Type; Head; Accounts; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Department *** [text] = Housekeeping (Rooms sub-depart → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Type *** [select] {Operated / Undistributed / Non-operating} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Head** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → purchase:17, mis-and-budgeting:15, hr-and-payroll:12, banquets-and-events:6, engineering-and-maintenance:5, owner-app-and-multi-property-setup:5
- **Department Rooms** [text] = Rooms → general-ledger:3, general-ledger-setup:1, hr-and-payroll:1, mis-and-budgeting:1
- **Type of Rooms** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Rooms** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department F&B – Travancore Restaurant** [text] = F&B – Travancore Restaurant → NOWHERE
- **Type of F&B – Travancore Restaurant** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of F&B – Travancore Restaurant** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department F&B – Seafood Grill** [text] = F&B – Seafood Grill → NOWHERE
- **Type of F&B – Seafood Grill** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of F&B – Seafood Grill** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department F&B – Cochin Trade Bar** [text] = F&B – Cochin Trade Bar → NOWHERE
- **Type of F&B – Cochin Trade Bar** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of F&B – Cochin Trade Bar** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department F&B – In-room Dining** [text] = F&B – In-room Dining → NOWHERE
- **Type of F&B – In-room Dining** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of F&B – In-room Dining** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Banquets** [text] = Banquets → stores-and-inventory:1
- **Type of Banquets** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Banquets** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Minibar (reported in F&B)** [text] = Minibar (reported in F&B) → stores-and-inventory:2, user-and-access-management:1
- **Type of Minibar (reported in F&B)** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Minibar (reported in F&B)** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Laundry** [text] = Laundry → hr-and-payroll-setup:1, user-and-access-management:1
- **Type of Laundry** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Laundry** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Spa** [text] = Spa → general-ledger:1, general-ledger-setup:1, hr-and-payroll:1, hr-and-payroll-setup:1
- **Type of Spa** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Spa** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Transport** [text] = Transport → NOWHERE
- **Type of Transport** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Transport** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Administration & General** [text] = Administration & General → NOWHERE
- **Type of Administration & General** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Administration & General** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Sales & Marketing** [text] = Sales & Marketing → hr-and-payroll-setup:1
- **Type of Sales & Marketing** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Sales & Marketing** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Property operations & maintenance** [text] = Property operations & maintena → NOWHERE
- **Type of Property operations & maintenance** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Property operations & maintenance** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Utilities** [text] = Utilities → NOWHERE
- **Type of Utilities** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Utilities** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department IT** [text] = IT → front-desk:1, general-ledger:1, general-ledger-setup:1, hr-and-payroll:1, hr-and-payroll-setup:1, stores-and-inventory:1
- **Type of IT** [select] {Operated / Undistributed / Non-operating} → stores-setup:1
- **Head of IT** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department HR** [text] = HR → hr-and-payroll:1, hr-and-payroll-setup:1, mis-and-budgeting-setup:1
- **Type of HR** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of HR** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **Department Non-operating** [text] = Non-operating → NOWHERE
- **Type of Non-operating** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of Non-operating** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE
- **New department** [text] = Housekeeping (Rooms sub-depart → hr-and-payroll:187, hr-and-payroll-setup:1
- **Type of the new department** [select] {Operated / Undistributed / Non-operating} → NOWHERE
- **Head of the new department** [select] {Not appointed / Anita Mohan (Front Office Manager) / Farhan Ali (F&B Manager) / Kiran Prem (Outlet Manager) / Lakshmi Ishaan (Financial Controller) / } → NOWHERE

## acs-03-posting-rules

Table columns: Code; Used in; Postings; Now; Credit account; Source; Debit account; Department; Dr / Cr; Account; Name; Debit; Credit; When; Who; What; Old → new

- **Credit account for BARF** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account for CAKE** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account for GALA** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Source *** [select] {Charge code / Payment mode / Tax code / Item category / Payroll head / Deposit / City ledger / Paid-out / Allowance / Rounding} → general-ledger:89, receivables-payables-and-banking:27, purchase:20, reservation:13, dashboards-and-approvals:11, user-and-access-management:7
- **Debit account *** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → hr-and-payroll:1
- **Credit account *** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Department** [text] = Spa → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Debit account of ROOM** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of ROOM** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of ROOM-GRP** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of ROOM-GRP** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of BF** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of BF** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of TRV** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of TRV** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of SFG** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of SFG** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of BAR** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of BAR** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of IRD** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of IRD** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of MINIBAR** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of MINIBAR** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of LAUNDRY** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of LAUNDRY** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of TRANSFER** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of TRANSFER** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of BANQ** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of BANQ** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Cash** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Cash** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Card** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Card** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of UPI** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of UPI** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of NEFT / RTGS** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of NEFT / RTGS** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Cheque** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Cheque** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of CGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of CGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of SGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of SGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of IGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of IGST** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Food** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Food** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Liquor, beer and wine** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Liquor, beer and wine** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Housekeeping supplies** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Housekeeping supplies** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Basic and allowances** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Basic and allowances** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Employer PF / ESI** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Employer PF / ESI** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Advance deposit** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Advance deposit** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Petty paid-out** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Petty paid-out** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Rebate** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Rebate** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Debit account of Round off** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Credit account of Round off** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE

## acs-04-vouchers-limits-and-periods

Table columns: Voucher type; Numbering; Last used; Next number; Role; Journal; Payment; Receipt; Contra; Period; Status; Note; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Voucher type *** [text] = Debit note voucher → NOWHERE
- **Numbering *** [text] = DV/26-27/00001 → purchase:18, receivables-payables-and-banking:11, user-and-access-management:10, banquets-and-events-setup:7, finance-setup:6, front-desk-setup:4
- **Numbering of Journal** [text] = JV/26-27/00001 → NOWHERE
- **Numbering of Payment** [text] = PV/26-27/00001 → NOWHERE
- **Numbering of Receipt** [text] = RV/26-27/00001 → NOWHERE
- **Numbering of Contra** [text] = CV/26-27/00001 → NOWHERE
- **Accountant limit for Journal** [text] = 25,000 → NOWHERE
- **Accountant limit for Payment** [text] = 25,000 → NOWHERE
- **Accountant limit for Receipt** [text] = 25,000 → NOWHERE
- **Accountant limit for Contra** [text] = 25,000 → NOWHERE
- **Financial Controller limit for Journal** [text] = 500,000 → NOWHERE
- **Financial Controller limit for Payment** [text] = 500,000 → NOWHERE
- **Financial Controller limit for Receipt** [text] = 500,000 → NOWHERE
- **Financial Controller limit for Contra** [text] = 500,000 → NOWHERE
- **GM limit for Journal** [text] = No limit → NOWHERE
- **GM limit for Payment** [text] = No limit → NOWHERE
- **GM limit for Receipt** [text] = No limit → NOWHERE
- **GM limit for Contra** [text] = No limit → NOWHERE
- **Attachment required above (₹) *** [number] = 10000 → general-ledger:1
- **Financial year from *** [date] = 2026-04-01 → banquets-and-events-setup:1, reservation:1
- **Financial year to *** [date] = 2027-03-31 → NOWHERE

## acs-05-asset-classes-and-export-mapping

Table columns: Asset class; Useful life; Method; Residual value; Income tax block; Income tax rate; Ledger; Name in the external software; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5, restaurant-pos-setup:5
- **Asset class *** [text] = Air conditioning plant → user-and-access-management:3, general-ledger:1, mis-and-budgeting:1
- **Useful life (years) *** [number] = 15 → general-ledger:1
- **Method *** [select] {Straight line / Written down value} → user-and-access-management:184, lost-and-found:30, cost-control:21, mis-and-budgeting:10, restaurant-pos:5, lost-and-found-setup:4
- **Residual value (%) *** [number] = 5 → general-ledger:2
- **Income tax block *** [text] = Plant and machinery → general-ledger:1
- **Income tax rate (%) *** [number] = 15 → NOWHERE
- **Useful life of Building** [number] = 60 → NOWHERE
- **Method of Building** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Building** [number] = 5 → NOWHERE
- **Income tax block of Building** [text] = Building (non-residential) → NOWHERE
- **Income tax rate of Building** [number] = 10 → NOWHERE
- **Useful life of Plant and machinery** [number] = 15 → NOWHERE
- **Method of Plant and machinery** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Plant and machinery** [number] = 5 → NOWHERE
- **Income tax block of Plant and machinery** [text] = Plant and machinery → NOWHERE
- **Income tax rate of Plant and machinery** [number] = 15 → NOWHERE
- **Useful life of Furniture and fixtures** [number] = 10 → NOWHERE
- **Method of Furniture and fixtures** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Furniture and fixtures** [number] = 5 → NOWHERE
- **Income tax block of Furniture and fixtures** [text] = Furniture and fittings → NOWHERE
- **Income tax rate of Furniture and fixtures** [number] = 10 → NOWHERE
- **Useful life of Kitchen equipment** [number] = 15 → NOWHERE
- **Method of Kitchen equipment** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Kitchen equipment** [number] = 5 → NOWHERE
- **Income tax block of Kitchen equipment** [text] = Plant and machinery → NOWHERE
- **Income tax rate of Kitchen equipment** [number] = 15 → NOWHERE
- **Useful life of Computers** [number] = 3 → NOWHERE
- **Method of Computers** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Computers** [number] = 5 → NOWHERE
- **Income tax block of Computers** [text] = Computers and software → NOWHERE
- **Income tax rate of Computers** [number] = 40 → NOWHERE
- **Useful life of Vehicles** [number] = 8 → NOWHERE
- **Method of Vehicles** [select] {Straight line / Written down value} → NOWHERE
- **Residual value of Vehicles** [number] = 5 → NOWHERE
- **Income tax block of Vehicles** [text] = Motor cars → NOWHERE
- **Income tax rate of Vehicles** [number] = 15 → NOWHERE
- **External ledger name of 1201** [text] = HDFC Bank A/c → NOWHERE
- **External ledger name of 1401** [text] = Sundry Debtors – City Ledger → NOWHERE
- **External ledger name of 2201** [text] = Sundry Creditors → NOWHERE
- **External ledger name of 4101** [text] = Room Revenue → NOWHERE
- **External ledger name of 4201** [text] = Food Sales → NOWHERE
- **External ledger name of 4202** [text] = Beverage Sales → NOWHERE
- **External ledger name of 5101** [text] = Food Consumed → NOWHERE
- **External ledger name of 5102** [text] = Beverage Consumed → NOWHERE
- **External ledger name of 2301** [text] = Output CGST → NOWHERE
- **External ledger name of 2302** [text] = Output SGST → NOWHERE
- **External ledger name of 2310** [text] = TDS Payable → NOWHERE
- **External ledger name of 6401** [text] = Bank Charges → NOWHERE

## acs-o01-chart-of-accounts-print

Table columns: Code Code; Account Account; Group Group; Type Type; USALI line; Dept; Code; Account; Group; Type; USALI line USALI line; Dept Dept

- **Sort by Code, lowest or A first** [radio] → setup:10, front-desk:1, front-desk-setup:1, housekeeping-setup:1, property-administration:1, reservation:1
- **Sort by Code, highest or Z first** [radio] → setup:10, front-desk:1, front-desk-setup:1, housekeeping-setup:1, property-administration:1, reservation:1
- **Sort by Account, lowest or A first** [radio] → receivables-payables-and-banking:3, cost-control:1, front-desk:1, reservation:1
- **Sort by Account, highest or Z first** [radio] → receivables-payables-and-banking:3, cost-control:1, front-desk:1, reservation:1
- **Sort by Group, lowest or A first** [radio] → reservation:2, setup:2, housekeeping-setup:1
- **Sort by Group, highest or Z first** [radio] → reservation:2, setup:2, housekeeping-setup:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by USALI line, lowest or A first** [radio] → NOWHERE
- **Sort by USALI line, highest or Z first** [radio] → NOWHERE
- **Sort by Dept, lowest or A first** [radio] → NOWHERE
- **Sort by Dept, highest or Z first** [radio] → NOWHERE