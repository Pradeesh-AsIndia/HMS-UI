# ANS build tracker – Analytics & Reports Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/an-builders-2026-11-03/` (an_data.py scans the project for the registry, make_setup_kit.py → ans_lib / ans_ui, build_ans.py).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| ANS-01 | Report Registry | Main screen | analytics-and-reports-setup/ans-01-report-registry/ | Done | 299 reports and outputs scanned from the project (module folders, FD-R01 … R28, RS-R01 … R22) with category, description, enabled / hidden; category views; Add #added, Save #saved. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| ANS-02 | Report Access | Main screen | analytics-and-reports-setup/ans-02-report-access/ | Done | 11 roles × 13 categories (run, schedule, export) and property scope. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| ANS-03 | Distribution & Default Schedules | Main screen | analytics-and-reports-setup/ans-03-distribution-and-default-schedules/ | Done | 4 distribution lists with external emails, 5 default schedules. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| ANS-04 | Layouts & Branding | Main screen | analytics-and-reports-setup/ans-04-layouts-and-branding/ | Done | header, footer, GSTIN, logo, paper, layouts, preview. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| ANS-05 | Data Sets & Export Rules | Main screen | analytics-and-reports-setup/ans-05-data-sets-and-export-rules/ | Done | 7 data sets with fields and roles, export formats, guest-data permission, watermark. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| ANS-X01 | Registry sync | Background process | system notes | Done | modules register their reports. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/ans-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |

## Open links
FDS-23 (Report Distribution) still has its own lists; the new lists are in ANS-03.

## Decisions
- The registry is generated from the project: every report / output folder of every module, FD-R01 … R28 (Front Desk report library) and RS-R01 … R22; 6 reports are shown as Hidden to cover the Enabled / Hidden lifecycle.
- Access is by category (13) × role (11), not by each of the 299 reports.

## Design issues
None open.
