# ACS build tracker – General Ledger Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/acs-builders-2026-11-02/`.

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| ACS-01 | Chart of Accounts | Main screen | general-ledger-setup/acs-01-chart-of-accounts/ | Done | 75 accounts with USALI lines, 6 views, edit sheet per account, Add #added, Import #imported, Load USALI template #loaded. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-02 | Departments & Cost Centres | Main screen | general-ledger-setup/acs-02-departments-and-cost-centres/ | Done | 17 departments with type and head, Add #added. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-03 | Posting Rules | Main screen | general-ledger-setup/acs-03-posting-rules/ | Done | 29 rules, unmapped codes (Map #mapped), Add #added, Test posting #tested. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-04 | Vouchers, Limits & Periods | Main screen | general-ledger-setup/acs-04-vouchers-limits-and-periods/ | Done | voucher numbering, approval limits, attachment above ₹10,000, financial year and 12 periods. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-05 | Asset Classes & Export Mapping | Main screen | general-ledger-setup/acs-05-asset-classes-and-export-mapping/ | Done | 6 asset classes (Schedule II), 12 export names. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-X01 | Mapping completeness | Background process | System note and unmapped list on ACS-03 | Done | daily 06:00, 3 codes found. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-X02 | Setup audit logger | Background process | panel on every ACS page | Done | old → new values. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |
| ACS-O01 | Chart of accounts print | Output | general-ledger-setup/acs-o01-chart-of-accounts-print/ | Done | tree with USALI mapping. 2026-11-02 built; checked 360–2560 px (overflow audit 0 problems), flows 7 / 7 PASS, links 0 broken, anchors 0 bad |

## Open links
None (the General Ledger module AC is built next).

## Decisions
- The chart contains every account code the other modules already show (11xx cash, 12xx banks, 13xx stock, 1401 debtors, 2201 creditors, 51xx–54xx cost, 61xx–62xx credits); revenue 4xxx accounts are proposed.
- Banquets, laundry, spa and transport are 'other operated' in the USALI – type Operated, marked to confirm with the hotel (GM approval).
