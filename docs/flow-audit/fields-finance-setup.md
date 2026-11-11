# Setup fields of `finance-setup` and how far each label travels


## fns-01-bank-accounts

Table columns: Bank, account no. and IFSC; Type; GL account; Statement import; Bank payment file; Card and UPI settle here; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Bank and branch *** [text] = ICICI Bank · Marine Drive, Koc → NOWHERE
- **Account number *** [text] → hr-and-payroll:188, general-ledger:1, purchase-setup:1
- **IFSC *** [text] = ICIC0000047 → hr-and-payroll:188, receivables-payables-and-banking:11, front-desk-setup:2, front-desk:1, purchase-setup:1
- **Type *** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **GL account *** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → stores-setup:2, cost-control:1, cost-control-setup:1, finance-setup:1, mis-and-budgeting-setup:1
- **Statement import format *** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank and branch – HDFC Bank · Willingdon Island, Kochi** [text] = HDFC Bank · Willingdon Island, → NOWHERE
- **IFSC: 11 characters, e.g. HDFC0000412** [text] = HDFC0000412 → NOWHERE
- **Account type – HDFC Bank · Willingdon Island, Kochi** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → NOWHERE
- **GL account – HDFC Bank · Willingdon Island, Kochi** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → NOWHERE
- **Statement import format – HDFC Bank · Willingdon Island, Kochi** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank payment file format – HDFC Bank · Willingdon Island, Kochi** [select] {None / HDFC bulk payment (CSV) / SBI CMP bulk file (TXT) / Federal bulk upload (CSV) / ICICI bulk (CSV)} → NOWHERE
- **Card machines – front desk and restaurants** [checkbox] = Card machines – front desk and → NOWHERE
- **UPI QR – front desk** [checkbox] = UPI QR – front desk → general-ledger:7, receivables-payables-and-banking:1
- **UPI QR – restaurants and bar** [checkbox] = UPI QR – restaurants and bar → NOWHERE
- **Bank and branch – State Bank of India · Ernakulam Main Branch** [text] = State Bank of India · Ernakula → NOWHERE
- **Account type – State Bank of India · Ernakulam Main Branch** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → NOWHERE
- **GL account – State Bank of India · Ernakulam Main Branch** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → NOWHERE
- **Statement import format – State Bank of India · Ernakulam Main Branch** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank payment file format – State Bank of India · Ernakulam Main Branch** [select] {None / HDFC bulk payment (CSV) / SBI CMP bulk file (TXT) / Federal bulk upload (CSV) / ICICI bulk (CSV)} → NOWHERE
- **Bank and branch – Federal Bank · Marine Drive, Kochi** [text] = Federal Bank · Marine Drive, K → NOWHERE
- **Account type – Federal Bank · Marine Drive, Kochi** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → NOWHERE
- **GL account – Federal Bank · Marine Drive, Kochi** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → NOWHERE
- **Statement import format – Federal Bank · Marine Drive, Kochi** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank payment file format – Federal Bank · Marine Drive, Kochi** [select] {None / HDFC bulk payment (CSV) / SBI CMP bulk file (TXT) / Federal bulk upload (CSV) / ICICI bulk (CSV)} → NOWHERE
- **Bank and branch – Axis Bank · Panampilly Nagar, Kochi** [text] = Axis Bank · Panampilly Nagar,  → NOWHERE
- **Account type – Axis Bank · Panampilly Nagar, Kochi** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → NOWHERE
- **GL account – Axis Bank · Panampilly Nagar, Kochi** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → NOWHERE
- **Statement import format – Axis Bank · Panampilly Nagar, Kochi** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank payment file format – Axis Bank · Panampilly Nagar, Kochi** [select] {None / HDFC bulk payment (CSV) / SBI CMP bulk file (TXT) / Federal bulk upload (CSV) / ICICI bulk (CSV)} → NOWHERE
- **Bank and branch – ICICI Bank · Marine Drive, Kochi** [text] = ICICI Bank · Marine Drive, Koc → NOWHERE
- **Account type – ICICI Bank · Marine Drive, Kochi** [select] {Current / Overdraft / CC / Fixed deposit / Escrow} → NOWHERE
- **GL account – ICICI Bank · Marine Drive, Kochi** [select] {1201 · Bank – HDFC current / 1202 · Bank – Federal current / 1203 · Bank – ICICI current / 1210 · Fixed deposits / 1215 · Escrow – group deposits / 21} → NOWHERE
- **Statement import format – ICICI Bank · Marine Drive, Kochi** [select] {CSV template / Excel / MT940} → NOWHERE
- **Bank payment file format – ICICI Bank · Marine Drive, Kochi** [select] {None / HDFC bulk payment (CSV) / SBI CMP bulk file (TXT) / Federal bulk upload (CSV) / ICICI bulk (CSV)} → NOWHERE

## fns-02-cash-and-imprest-accounts

Table columns: Account; Limit; Custodian; GL account; Balance on 22-10-2026; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Account *** [text] = Housekeeping imprest → user-and-access-management:226, hr-and-payroll:199, general-ledger:136, receivables-payables-and-banking:38, front-desk:27, integrations:27
- **Limit (₹) *** [number] = 15000 → user-and-access-management:217, receivables-payables-and-banking:27, front-desk:26, purchase:20, general-ledger:12, front-desk-setup:10
- **Custodian *** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → lost-and-found-setup:2, lost-and-found:1
- **GL account *** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → stores-setup:2, cost-control:1, cost-control-setup:1, finance-setup:1, mis-and-budgeting-setup:1
- **Account name – Main cash** [text] = Main cash → NOWHERE
- **Limit of Main cash** [number] = 500000 → NOWHERE
- **Custodian of Main cash** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Main cash** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – Front office float** [text] = Front office float → NOWHERE
- **Limit of Front office float** [number] = 150000 → NOWHERE
- **Custodian of Front office float** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Front office float** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – Outlet floats** [text] = Outlet floats → NOWHERE
- **Limit of Outlet floats** [number] = 60000 → NOWHERE
- **Custodian of Outlet floats** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Outlet floats** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – Stores imprest** [text] = Stores imprest → NOWHERE
- **Limit of Stores imprest** [number] = 10000 → NOWHERE
- **Custodian of Stores imprest** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Stores imprest** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – Engineering imprest** [text] = Engineering imprest → NOWHERE
- **Limit of Engineering imprest** [number] = 30000 → NOWHERE
- **Custodian of Engineering imprest** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Engineering imprest** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – HR imprest** [text] = HR imprest → NOWHERE
- **Limit of HR imprest** [number] = 20000 → NOWHERE
- **Custodian of HR imprest** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of HR imprest** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE
- **Account name – Housekeeping imprest** [text] = Housekeeping imprest → NOWHERE
- **Limit of Housekeeping imprest** [number] = 15000 → NOWHERE
- **Custodian of Housekeeping imprest** [select] {Priya Mohan (Accounts) / Anita Mohan (Front Office Manager) / Kiran Prem (Outlet Manager) / Joseph Chacko (Stores Manager) / Rajeev Krishnan (Chief En} → NOWHERE
- **GL account of Housekeeping imprest** [select] {1101 · Cash – main cash / 1102 · Cash – front office float / 1103 · Cash – outlet floats / 1104 · Cash – stores imprest / 1105 · Cash – engineering im} → NOWHERE

## fns-03-credit-and-dunning

Table columns: Account type; Credit terms; Default credit limit; Accounts; Step; Day offset; Channel; Template; Escalate to

- **Credit terms of Corporate in days** [number] = 30 → NOWHERE
- **Default credit limit of Corporate** [number] = 500000 → NOWHERE
- **Credit terms of Travel agent in days** [number] = 15 → NOWHERE
- **Default credit limit of Travel agent** [number] = 200000 → NOWHERE
- **Credit terms of OTA (collect) in days** [number] = 30 → NOWHERE
- **Default credit limit of OTA (collect)** [number] = 1000000 → NOWHERE
- **Credit terms of Government in days** [number] = 45 → NOWHERE
- **Default credit limit of Government** [number] = 300000 → NOWHERE
- **Warn** [radio] = Warn → user-and-access-management:183, front-desk:25, front-desk-setup:7, purchase:6, dashboards-and-approvals:4, minibar-setup:4
- **Block (manager override)** [radio] = Block → front-desk:20, front-desk-setup:12, banquets-and-events:8, reservation:8, user-and-access-management:7, engineering-and-maintenance:6
- **Days after the due date, e.g. +7** [text] = 0 → NOWHERE
- **Channel of Statement** [select] {Email / Email and WhatsApp / Email and phone call / Email and registered letter} → NOWHERE
- **Template of Statement** [select] {Statement email / Reminder 1 / Reminder 2 / Final reminder} → NOWHERE
- **Escalate Statement to** [select] {Accounts Executive / Financial Controller / GM} → NOWHERE
- **Channel of Reminder 1** [select] {Email / Email and WhatsApp / Email and phone call / Email and registered letter} → NOWHERE
- **Template of Reminder 1** [select] {Statement email / Reminder 1 / Reminder 2 / Final reminder} → NOWHERE
- **Escalate Reminder 1 to** [select] {Accounts Executive / Financial Controller / GM} → NOWHERE
- **Channel of Reminder 2** [select] {Email / Email and WhatsApp / Email and phone call / Email and registered letter} → NOWHERE
- **Template of Reminder 2** [select] {Statement email / Reminder 1 / Reminder 2 / Final reminder} → NOWHERE
- **Escalate Reminder 2 to** [select] {Accounts Executive / Financial Controller / GM} → NOWHERE
- **Channel of Final reminder** [select] {Email / Email and WhatsApp / Email and phone call / Email and registered letter} → NOWHERE
- **Template of Final reminder** [select] {Statement email / Reminder 1 / Reminder 2 / Final reminder} → NOWHERE
- **Escalate Final reminder to** [select] {Accounts Executive / Financial Controller / GM} → NOWHERE
- **Subject *** [text] = Statement of account – {accoun → front-desk-setup:3, front-desk:2, setup:2, common:1, dashboards-and-approvals:1, purchase-setup:1
- **Message *** [textarea] = Dear {contact_name}, Please fi → integrations:27, lost-and-found:27, front-desk:16, user-and-access-management:11, reservation:10, front-desk-setup:9

## fns-04-matching-and-payments

Table columns: Value from; Value up to; Approver; Rule; When; Who; What; Old → new

- **Quantity tolerance (%) *** [number] = 0 → NOWHERE
- **Rate tolerance (%) *** [number] = 1 → NOWHERE
- **Level 1 from** [text] = 0 → NOWHERE
- **Level 1 up to** [text] = 5,00,000 → NOWHERE
- **Approver of level 1** [select] {Accounts Manager / Financial Controller / GM} → NOWHERE
- **Level 2 from** [text] = 5,00,000 → NOWHERE
- **Level 2 up to** [text] = No limit → NOWHERE
- **Approver of level 2** [select] {Accounts Manager / Financial Controller / GM} → NOWHERE
- **Monday** [checkbox] = Monday → analytics-and-reports:4, analytics-and-reports-setup:1, banquets-and-events:1, cost-control:1, hr-and-payroll-setup:1, owner-app-and-multi-property-setup:1
- **Tuesday** [checkbox] = Tuesday → analytics-and-reports:1, banquets-and-events:1, cost-control:1
- **Wednesday** [checkbox] = Wednesday → analytics-and-reports:6, banquets-and-events:1, cost-control:1, revenue-management:1
- **Thursday** [checkbox] = Thursday → analytics-and-reports:2, hr-and-payroll:2, banquets-and-events:1, cost-control:1, revenue-management:1
- **Friday** [checkbox] = Friday → analytics-and-reports:2, housekeeping-setup:2, receivables-payables-and-banking:2, setup:2, stores-and-inventory:2, banquets-and-events:1
- **Saturday** [checkbox] = Saturday → revenue-management:4, setup:2, analytics-and-reports:1, banquets-and-events:1, cost-control:1
- **Creator cannot approve * On. Switched off only with the GM’s written a** [checkbox] = 1 → NOWHERE

## fns-05-limits-and-numbering

Table columns: Role; Limit; What it means; Series; Document; Printed format; Last used; Next number; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Role *** [select] {Accounts Executive / Accounts Manager / Financial Controller / GM} → user-and-access-management:225, hr-and-payroll:129, receivables-payables-and-banking:11, front-desk-setup:7, banquets-and-events:6, front-desk:6
- **Credit note limit (₹) *** [number] = 5000 → NOWHERE
- **Role of Accounts Executive** [select] {Accounts Executive / Accounts Manager / Financial Controller / GM} → NOWHERE
- **A number, or No limit** [text] = 0 → NOWHERE
- **Role of Financial Controller** [select] {Accounts Executive / Accounts Manager / Financial Controller / GM} → NOWHERE
- **Role of GM** [select] {Accounts Executive / Accounts Manager / Financial Controller / GM} → NOWHERE
- **Role of Accounts Manager** [select] {Accounts Executive / Accounts Manager / Financial Controller / GM} → NOWHERE
- **e.g. RCT-2026-nnnnn** [text] = RCT-2026-nnnnn → NOWHERE

## fns-06-opening-balances

Table columns: Account; Invoice no.; Date; Amount; Balance; Vendor; TDS; Balance on 31-03-2026; Item; Total of the file; Trial balance account; Trial balance; Difference; Result

- **Open debtor invoices *** [file] → NOWHERE
- **Open creditor bills *** [file] → NOWHERE
- **Balance of HDFC Bank · current ••••4821 on 31-03-2026** [number] = 1842650 → NOWHERE
- **Balance of State Bank of India · overdraft ••••7305 on 31-03-2026** [number] = -685200 → NOWHERE
- **Balance of Federal Bank · current ••••1196 on 31-03-2026** [number] = 415320 → NOWHERE
- **Balance of HDFC Bank · fixed deposit ••••6650 on 31-03-2026** [number] = 2500000 → NOWHERE
- **Balance of Axis Bank · escrow ••••3342 on 31-03-2026** [number] = 250000 → NOWHERE
- **Balance of Main cash on 31-03-2026** [number] = 218400 → NOWHERE
- **Balance of Front office float on 31-03-2026** [number] = 150000 → NOWHERE
- **Balance of Outlet floats on 31-03-2026** [number] = 60000 → NOWHERE
- **Balance of Stores imprest on 31-03-2026** [number] = 10000 → NOWHERE
- **Balance of Engineering imprest on 31-03-2026** [number] = 30000 → NOWHERE
- **Balance of HR imprest on 31-03-2026** [number] = 20000 → NOWHERE