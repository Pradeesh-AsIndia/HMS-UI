# Hotel PMS – Claude Code Build Prompts (HTML + CSS only, front-end UI)

One prompt per module and per setup – 47 files. Each one is complete on its own.

## How to use each prompt
1. Open your existing PMS project in VS Code (with the Reservation and Front Desk screens already built) and start Live Server.
2. Copy that module's three PDFs (`-01` Functional Specification, `-02` Screen Inventory & Flows, `-03` GM Approval) into the project's `docs/` folder. For a module, also copy its setup's PDFs; for a setup, also copy its module's PDFs.
3. Start Claude Code, attach the prompt and say: **"Follow this file exactly, from Part A."**
4. Let it finish the whole prompt (all screens Done, final gate passed) before starting the next one.
5. If a session ends midway, open a new one and say: **"Continue the build from docs/<CODE>_BUILD_TRACKER.md."**

## Build order
- Always build a **setup before its module** (HKS before HK, LAS before LA, and so on).
- Then follow the numbers below: Housekeeping, then Department, then Management, then Super Admin.
- Links to modules that are not built yet go to a "Coming next" page; they are listed in each tracker and get connected when that module is built.

## What every prompt contains
- **Part A:** how to work – hard rules, start-up and memory, demo data story, one-screen-at-a-time build loop, Chrome verification, Screen Gate
- **Part B:** HTML + CSS techniques with no JavaScript (pop-ups, tabs, forms, toasts, boards, print pages, phone screens, static equivalents)
- **Part C:** sidebar entries and links to other modules
- **Part D:** usability standards, so every screen is easy to understand and pleasant to use
- **Part E:** every screen with its fields, displayed items, buttons and where they go, tabs, pop-ups and data flow
- **Part F:** workflows to click end to end, and status lifecycles
- **Part G:** background processes and outputs / reports
- **Parts H–J:** design audit, final deliverables and final gate, tracker list

## Files in build order
| # | Group | File |
|---|---|---|
| 01 | Housekeeping | `01_HKS_Housekeeping_Setup_Build_Prompt.md` |
| 02 | Housekeeping | `02_HK_Housekeeping_Module_Build_Prompt.md` |
|
| 04 | Housekeeping | `04_LAS_Laundry_Setup_Build_Prompt.md` |
| 05 | Housekeeping | `05_LA_Laundry_Module_Build_Prompt.md` |
| 06 | Housekeeping | `06_MBS_Minibar_Setup_Build_Prompt.md` |
| 07 | Housekeeping | `07_MB_Minibar_Module_Build_Prompt.md` |
| 08 | Housekeeping | `08_LNS_Linen_and_Amenities_Setup_Build_Prompt.md` |
| 09 | Housekeeping | `09_LN_Linen_and_Amenities_Module_Build_Prompt.md` |
| 10 | Housekeeping | `10_LFS_Lost_and_Found_Setup_Build_Prompt.md` |
| 11 | Housekeeping | `11_LF_Lost_and_Found_Module_Build_Prompt.md` |
| 12 | Department | `12_MTS_Engineering_Setup_Build_Prompt.md` |
| 13 | Department | `13_MT_Engineering_and_Maintenance_Module_Build_Prompt.md` |
| 14 | Department | `14_RTS_Restaurant_POS_Setup_Build_Prompt.md` |
| 15 | Department | `15_RT_Restaurant_POS_Module_Build_Prompt.md` |
| 16 | Department | `16_KTS_Kitchen_Display_Setup_Build_Prompt.md` |
| 17 | Department | `17_KT_Kitchen_Display_Module_Build_Prompt.md` |
| 18 | Department | `18_BQS_Banquets_and_Events_Setup_Build_Prompt.md` |
| 19 | Department | `19_BQ_Banquets_and_Events_Module_Build_Prompt.md` |
| 20 | Department | `20_PRS_Purchase_Setup_Build_Prompt.md` |
| 21 | Department | `21_PR_Purchase_Module_Build_Prompt.md` |
| 22 | Department | `22_STS_Stores_Setup_Build_Prompt.md` |
| 23 | Department | `23_ST_Stores_and_Inventory_Module_Build_Prompt.md` |
| 24 | Department | `24_CCS_Cost_Control_Setup_Build_Prompt.md` |
| 25 | Department | `25_CC_Cost_Control_Module_Build_Prompt.md` |
| 26 | Department | `26_FNS_Finance_Setup_Build_Prompt.md` |
| 27 | Department | `27_FN_Receivables,_Payables_and_Banking_Module_Build_Prompt.md` |
| 28 | Department | `28_ACS_General_Ledger_Setup_Build_Prompt.md` |
| 29 | Department | `29_AC_General_Ledger_Module_Build_Prompt.md` |
| 30 | Department | `30_TXS_Tax_Setup_Build_Prompt.md` |
| 31 | Department | `31_TX_Tax_and_Compliance_Module_Build_Prompt.md` |
| 32 | Department | `32_HRS_HR_and_Payroll_Setup_Build_Prompt.md` |
| 33 | Department | `33_HR_HR_and_Payroll_Module_Build_Prompt.md` |
| 34 | Management | `34_RVS_Revenue_Management_Setup_Build_Prompt.md` |
| 35 | Management | `35_RV_Revenue_Management_Module_Build_Prompt.md` |
| 36 | Management | `36_DAS_Dashboards_and_Approvals_Setup_Build_Prompt.md` |
| 37 | Management | `37_DA_Dashboards_and_Approvals_Module_Build_Prompt.md` |
| 38 | Management | `38_ANS_Analytics_and_Reports_Setup_Build_Prompt.md` |
| 39 | Management | `39_AN_Analytics_and_Reports_Module_Build_Prompt.md` |
| 40 | Management | `40_MSS_MIS_and_Budgeting_Setup_Build_Prompt.md` |
| 41 | Management | `41_MS_MIS_and_Budgeting_Module_Build_Prompt.md` |
| 42 | Management | `42_OWS_Owner_App_and_Multi-property_Setup_Build_Prompt.md` |
| 43 | Management | `43_OW_Owner_App_and_Multi-property_Module_Build_Prompt.md` |
| 44 | Super Admin | `44_LG_User_and_Access_Management_Module_Build_Prompt.md` |
| 45 | Super Admin | `45_AD_Property_Administration_Module_Build_Prompt.md` |
| 46 | Super Admin | `46_IN_Integrations_Module_Build_Prompt.md` |
| 47 | Super Admin | `47_SY_System_and_Audit_Module_Build_Prompt.md` |
