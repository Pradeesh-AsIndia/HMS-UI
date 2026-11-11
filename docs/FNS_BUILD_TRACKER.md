# FNS build tracker – Finance Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/fns-builders-2026-11-02/`.

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| FNS-01 | Bank Accounts | Main screen | finance-setup/fns-01-bank-accounts/ | Done | 5 accounts (masked numbers, IFSC, type, GL, statement and payment formats, card / UPI settlement), Add #added, Save #saved. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-02 | Cash & Imprest Accounts | Main screen | finance-setup/fns-02-cash-and-imprest-accounts/ | Done | 6 accounts with limit, custodian, GL, balance; Add #added (housekeeping imprest). 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-03 | Credit & Dunning | Main screen | finance-setup/fns-03-credit-and-dunning/ | Done | terms and limits by account type, Warn / Block, 4 dunning steps, 4 templates, Save #saved. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-04 | Matching & Payments | Main screen | finance-setup/fns-04-matching-and-payments/ | Done | tolerances, approval levels, payment days, maker-checker; Save → waiting for GM #saved, GM approves #approved. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-05 | Limits & Numbering | Main screen | finance-setup/fns-05-limits-and-numbering/ | Done | credit note and write-off limits by role, 5 number series; Add #added. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-06 | Opening Balances | Main screen | finance-setup/fns-06-opening-balances/ | Done | debtor and creditor files, bank and cash balances, Validate #validated, Import #imported (journal OB-2026-0001). 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-X02 | Setup audit logger | Background process | (panel on every FNS page) | Done | last changes with old → new. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |
| FNS-X01 | Opening balance check | Background process | System note and result on FNS-06 | Done | Validate result table, Import after-state. 2026-11-02 built, checked 360–2560 px (overflow audit 0 problems), flows PASS, links 0 broken, anchors 0 bad |

## Open links
General Ledger (AC / ACS) and Receivables, Payables & Banking (FN) placeholders `/housekeeping-setup/coming-next/`.

## Decisions
- GL accounts 11xx (cash), 12xx (bank), 2101 (overdraft) are proposed; the chart belongs to ACS.
- FNS-04 changes need the GM's approval (static after-state #saved → #approved).
