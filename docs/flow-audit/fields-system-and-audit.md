# Setup fields of `system-and-audit` and how far each label travels


## sy-01-system-dashboard


## sy-02-audit-log-search

Table columns: Time Time; User User; Device / IP Device / IP; Module Module; Record Record; Action Action; Field Field; Old value Old value; New value New value; Reason Reason; Approver Approver

- **User All users Anita Mohan Arjun Dev Deepa Thomas Lakshmi Ishaan Meera** [select] {All users / Anita Mohan / Arjun Dev / Deepa Thomas / Lakshmi Ishaan / Meera Prem / Neethu Joseph / Rahul Vijay / Rohit Dev / System} → NOWHERE
- **Module All modules AC AD AN FD IN LG RS RV** [select] {All modules / AC / AD / AN / FD / IN / LG / RS / RV} → NOWHERE
- **Action All actions Create Edit Void Approve Login Export Print Setting** [select] {All actions / Create / Edit / Void / Approve / Login / Export / Print / Setting change} → NOWHERE
- **Sort by Time, lowest or A first** [radio] → front-desk:6, housekeeping:1, integrations:1, reservation:1, system-and-audit:1
- **Sort by Time, highest or Z first** [radio] → front-desk:6, housekeeping:1, integrations:1, reservation:1, system-and-audit:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:28, front-desk:3, user-and-access-management:3, reservation:1, setup:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:28, front-desk:3, user-and-access-management:3, reservation:1, setup:1
- **Sort by Device / IP, lowest or A first** [radio] → NOWHERE
- **Sort by Device / IP, highest or Z first** [radio] → NOWHERE
- **Sort by Module, lowest or A first** [radio] → property-administration:2, user-and-access-management:1
- **Sort by Module, highest or Z first** [radio] → property-administration:2, user-and-access-management:1
- **Sort by Record, lowest or A first** [radio] → setup:1, user-and-access-management:1
- **Sort by Record, highest or Z first** [radio] → setup:1, user-and-access-management:1
- **Sort by Action, lowest or A first** [radio] → front-desk:5, setup:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1, property-administration:1
- **Sort by Action, highest or Z first** [radio] → front-desk:5, setup:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1, property-administration:1
- **Sort by Field, lowest or A first** [radio] → NOWHERE
- **Sort by Field, highest or Z first** [radio] → NOWHERE
- **Sort by Old value, lowest or A first** [radio] → NOWHERE
- **Sort by Old value, highest or Z first** [radio] → NOWHERE
- **Sort by New value, lowest or A first** [radio] → NOWHERE
- **Sort by New value, highest or Z first** [radio] → NOWHERE
- **Sort by Reason, lowest or A first** [radio] → front-desk:2, setup:2, cost-control:1, housekeeping:1, laundry:1, reservation:1
- **Sort by Reason, highest or Z first** [radio] → front-desk:2, setup:2, cost-control:1, housekeeping:1, laundry:1, reservation:1
- **Sort by Approver, lowest or A first** [radio] → front-desk:2
- **Sort by Approver, highest or Z first** [radio] → front-desk:2
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13

## sy-03-retention-schedules

Table columns: Data type; Retention; Unit; Basis; After retention; Approval; What would be removed; Action

- **Retention of Guest profiles** [number] = 3 → NOWHERE
- **After retention for Guest profiles** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of ID document images** [number] = 1 → NOWHERE
- **After retention for ID document images** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Registration cards** [number] = 3 → NOWHERE
- **After retention for Registration cards** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Form C data** [number] = 3 → NOWHERE
- **After retention for Form C data** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Folios and invoices** [number] = 8 → NOWHERE
- **After retention for Folios and invoices** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Payments** [number] = 8 → NOWHERE
- **After retention for Payments** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of POS bills** [number] = 8 → NOWHERE
- **After retention for POS bills** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Payroll** [number] = 8 → NOWHERE
- **After retention for Payroll** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Employee documents** [number] = 3 → NOWHERE
- **After retention for Employee documents** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of CCTV references** [number] = 30 → NOWHERE
- **After retention for CCTV references** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Audit logs** [number] = 8 → NOWHERE
- **After retention for Audit logs** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Integration logs** [number] = 180 → NOWHERE
- **After retention for Integration logs** [select] {Delete / Anonymise / Archive} → NOWHERE
- **Retention of Photos (HK / LF)** [number] = 90 → NOWHERE
- **After retention for Photos (HK / LF)** [select] {Delete / Anonymise / Archive} → NOWHERE

## sy-04-privacy-centre

Table columns: Request Request; Data principal Data principal; Type Type; Received Received; Due by Due by; Identity verified Identity verified; Status Status; Response Response; Action Action; Guest Guest; Purpose Purpose; State State; Time Time; Channel Channel; Incident; Date; What happened; Data affected; People; Actions; Notification; Status

- **Requests 5** [radio] → NOWHERE
- **Consents 6** [radio] → NOWHERE
- **Breach register 1** [radio] → NOWHERE
- **Sort by Request, lowest or A first** [radio] → reservation:1, setup:1
- **Sort by Request, highest or Z first** [radio] → reservation:1, setup:1
- **Sort by Data principal, lowest or A first** [radio] → NOWHERE
- **Sort by Data principal, highest or Z first** [radio] → NOWHERE
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Received, lowest or A first** [radio] → reservation:2
- **Sort by Received, highest or Z first** [radio] → reservation:2
- **Sort by Due by, lowest or A first** [radio] → front-desk:3, housekeeping:1
- **Sort by Due by, highest or Z first** [radio] → front-desk:3, housekeeping:1
- **Sort by Identity verified, lowest or A first** [radio] → NOWHERE
- **Sort by Identity verified, highest or Z first** [radio] → NOWHERE
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Response, lowest or A first** [radio] → integrations:1
- **Sort by Response, highest or Z first** [radio] → integrations:1
- **Sort by Action, lowest or A first** [radio] → front-desk:5, setup:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1, property-administration:1
- **Sort by Action, highest or Z first** [radio] → front-desk:5, setup:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1, property-administration:1
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Sort by Guest, lowest or A first** [radio] → front-desk:23, reservation:8, housekeeping:1
- **Sort by Guest, highest or Z first** [radio] → front-desk:23, reservation:8, housekeeping:1
- **Sort by Purpose, lowest or A first** [radio] → receivables-payables-and-banking:1
- **Sort by Purpose, highest or Z first** [radio] → receivables-payables-and-banking:1
- **Sort by State, lowest or A first** [radio] → housekeeping:4, front-desk:3, reservation:1, setup:1
- **Sort by State, highest or Z first** [radio] → housekeeping:4, front-desk:3, reservation:1, setup:1
- **Sort by Time, lowest or A first** [radio] → front-desk:6, housekeeping:1, integrations:1, reservation:1, system-and-audit:1
- **Sort by Time, highest or Z first** [radio] → front-desk:6, housekeeping:1, integrations:1, reservation:1, system-and-audit:1
- **Sort by Channel, lowest or A first** [radio] → reservation:3, setup:3
- **Sort by Channel, highest or Z first** [radio] → reservation:3, setup:3
- **Data principal *** [text] = Mr. Arvind Ranjan → NOWHERE
- **Kind *** [select] {Guest / Employee} → lost-and-found:8, setup:4, housekeeping-setup:3, front-desk:2, dashboards-and-approvals-setup:1, finance-setup:1
- **Request type *** [select] {Access / Correction / Erasure / Grievance / Nominate} → front-desk-setup:3, dashboards-and-approvals:1, system-and-audit:1
- **Received on *** [date] = 2026-10-22 → purchase:17, setup:1
- **Due by *** [date] = 2026-11-05 → engineering-and-maintenance:12, front-desk:5, purchase:5, housekeeping:3, dashboards-and-approvals:2, analytics-and-reports:1
- **Identity verified *** [select] {Not yet / Yes – ID document / Yes – booking + OTP} → NOWHERE
- **Note for the approver *** [textarea] = Identity verified with passpor → NOWHERE
- **Date and time *** [datetime-local] = 2026-10-22T09:45 → stores-and-inventory:23, reservation:3, front-desk:2, laundry:2
- **People affected *** [number] = 1 → NOWHERE
- **What happened *** [textarea] → laundry:2, engineering-and-maintenance:1, reservation:1
- **Data affected *** [textarea] → NOWHERE
- **Actions taken** [textarea] → NOWHERE

## sy-05-backups

Table columns: Time; Type; Size; Status; Location; Date; Restored to; Time taken; Verified by; Result

- **Date *** [date] = 2026-10-22 → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **Restored to *** [text] = test server ZKC-RT → mis-and-budgeting:1, system-and-audit:1
- **Time taken (minutes) *** [number] = 36 → purchase:1
- **Verified by *** [select] {Rohit Dev / Neethu Joseph} → hr-and-payroll:181, engineering-and-maintenance:14, engineering-setup:1, front-desk:1, purchase-setup:1, system-and-audit:1
- **Result *** [textarea] = All modules opened; balances m → housekeeping:7, front-desk:6, reservation:5, restaurant-pos:5, laundry:4, tax-and-compliance:4
- **Backup *** [select] {22-10 01:30 – daily full (42.6 GB) / 21-10 01:30 – daily full (42.4 GB)} → restaurant-pos:6, system-and-audit:4, engineering-and-maintenance:2, kitchen-display-setup:2, restaurant-pos-setup:2, engineering-setup:1
- **Reason *** [textarea] → hr-and-payroll:192, engineering-and-maintenance:26, front-desk:26, lost-and-found:25, purchase:19, restaurant-pos:17

## sy-06-scheduled-jobs

Table columns: Code Code; Job Job; Schedule Schedule; Last run Last run; Duration Duration; Result Result; Next run Next run; Actions Actions

- **Sort by Code, lowest or A first** [radio] → setup:10, front-desk:1, front-desk-setup:1, general-ledger-setup:1, housekeeping-setup:1, property-administration:1
- **Sort by Code, highest or Z first** [radio] → setup:10, front-desk:1, front-desk-setup:1, general-ledger-setup:1, housekeeping-setup:1, property-administration:1
- **Sort by Job, lowest or A first** [radio] → housekeeping:1, housekeeping-setup:1
- **Sort by Job, highest or Z first** [radio] → housekeeping:1, housekeeping-setup:1
- **Sort by Schedule, lowest or A first** [radio] → NOWHERE
- **Sort by Schedule, highest or Z first** [radio] → NOWHERE
- **Sort by Last run, lowest or A first** [radio] → NOWHERE
- **Sort by Last run, highest or Z first** [radio] → NOWHERE
- **Sort by Duration, lowest or A first** [radio] → front-desk:1
- **Sort by Duration, highest or Z first** [radio] → front-desk:1
- **Sort by Result, lowest or A first** [radio] → laundry:3, housekeeping:1, reservation:1, user-and-access-management:1
- **Sort by Result, highest or Z first** [radio] → laundry:3, housekeeping:1, reservation:1, user-and-access-management:1
- **Sort by Next run, lowest or A first** [radio] → NOWHERE
- **Sort by Next run, highest or Z first** [radio] → NOWHERE
- **Sort by Actions, lowest or A first** [radio] → general-ledger:2, property-administration:2, banquets-and-events:1, integrations:1, user-and-access-management:1
- **Sort by Actions, highest or Z first** [radio] → general-ledger:2, property-administration:2, banquets-and-events:1, integrations:1, user-and-access-management:1

## sy-07-licence-and-releases

Table columns: Component; Version; Since; Date; Time; What; State

- **Date *** [date] = 2026-11-22 → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **What *** [text] = Security patches → user-and-access-management:222, hr-and-payroll:196, front-desk:102, stores-and-inventory:58, engineering-and-maintenance:45, purchase:43

## sy-08-announcements

Table columns: Message; Audience; From; To; Type; Status

- **Message *** [textarea] = Security patches on Sun 22 Nov → integrations:27, lost-and-found:27, front-desk:16, user-and-access-management:11, reservation:10, front-desk-setup:9
- **Type *** [select] {Banner / Login pop-up} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **All roles** [checkbox] = All roles → front-desk:1, front-desk-setup:1, housekeeping:1, housekeeping-setup:1, setup:1, user-and-access-management:1
- **Front Office** [checkbox] = Front Office → hr-and-payroll:199, user-and-access-management:193, front-desk:29, general-ledger:26, purchase:24, front-desk-setup:19
- **Reservations** [checkbox] = Reservations → user-and-access-management:217, reservation:26, front-desk:25, dashboards-and-approvals:8, front-desk-setup:6, analytics-and-reports:5
- **Housekeeping** [checkbox] = Housekeeping → user-and-access-management:219, hr-and-payroll:203, purchase:44, housekeeping:43, stores-and-inventory:35, lost-and-found:28
- **F&B** [checkbox] = F&B → user-and-access-management:217, hr-and-payroll:201, purchase:25, general-ledger:22, cost-control:11, mis-and-budgeting:9
- **Finance** [checkbox] = Finance → user-and-access-management:218, receivables-payables-and-banking:44, general-ledger:27, front-desk:9, finance-setup:6, front-desk-setup:6
- **Managers** [checkbox] = Managers → user-and-access-management:182, analytics-and-reports-setup:2, cost-control:2, owner-app-and-multi-property-setup:2, analytics-and-reports:1, cost-control-setup:1
- **ZKC · Kochi** [checkbox] = ZKC → property-administration:2
- **ZMN · Munnar** [checkbox] = ZMN → property-administration:1
- **ZAL · Alleppey** [checkbox] = ZAL → property-administration:1
- **ZCB · Coimbatore** [checkbox] = ZCB → property-administration:1
- **ZTV · Thiruvananthapuram** [checkbox] = ZTV → property-administration:2

## sy-o01-audit-extract

Table columns: Time; User; Module; Record; Action; Old; New; Approver

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13

## sy-o02-data-access-report

Table columns: Where; What we hold


## sy-o03-backup-and-restore-report

Table columns: Time; Type; Size; Status; Date; Restored to; Verified by


## sy-r01-audit-summary

Table columns: Action; Events

- **Period** [select] {Today / This month / Last month} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8

## sy-r02-privacy-requests

Table columns: Request; Type; Received; Due; Status; On time

- **Period** [select] {This year / This quarter} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8

## sy-r03-job-failures

Table columns: Date; Job; Problem; Fixed

- **Period** [select] {This month / Last month} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8

## sy-r04-backup-compliance

Table columns: Check; Target; Result

- **Period** [select] {This month / This quarter} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8