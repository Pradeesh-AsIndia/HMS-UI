# HRS build tracker – HR & Payroll Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/hrs-builders-2026-11-03/` (hrs_lib.py = the ACS / TXS kit with HRS screens, build_hrs.py, add_setup_nav.py, write_docs.py).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| HRS-01 | Establishment | Main screen | hr-and-payroll-setup/hrs-01-establishment/ | Done | legal entity, PAN, TAN, PF, ESI, PT, S&E, LWF registrations; Add #added, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-02 | Organisation | Main screen | hr-and-payroll-setup/hrs-02-organisation/ | Done | 14 departments (186 staff), 8 grades, 17 designations, 5 employment types; Add, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-03 | Pay Components & Structures | Main screen | hr-and-payroll-setup/hrs-03-pay-components-and-structures/ | Done | 20 components with calculation, tax / PF / ESI wage switches and GL head; structures by grade in all 4 version statuses; Preview CTC #preview; Add component. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-04 | Statutory Settings | Main screen | hr-and-payroll-setup/hrs-04-statutory-settings/ | Done | PF, ESI, PT slabs, LWF, TDS, bonus, gratuity, labour codes note, versions (Draft / Pending approval / Active / Superseded); Save → FC approval. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-05 | Shifts & Attendance | Main screen | hr-and-payroll-setup/hrs-05-shifts-and-attendance/ | Done | 8 shift codes shared with HKS-04 / MTS-04, grace / late / half day, weekly off, minimum staff, 3 devices, mobile punch + geofence; Add shift. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-06 | Leave & Holidays | Main screen | hr-and-payroll-setup/hrs-06-leave-and-holidays/ | Done | 7 leave types, 9 Kerala holidays with work-on-holiday rule; Add holiday. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-07 | Overtime, Advances & Approvals | Main screen | hr-and-payroll-setup/hrs-07-overtime-advances-and-approvals/ | Done | overtime 2× for G1 – G4 with limits, 3 advance types, 4 approval chains; Add advance type. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-08 | Documents, Templates & Numbering | Main screen | hr-and-payroll-setup/hrs-08-documents-templates-and-numbering/ | Done | 6 document types with validity, 7 letter templates, employee number EMP-nnnn; Add document type. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-X01 | Statutory rate switch | Background process | system note HRS-04 | Done | versions switch on their dates. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-X02 | Setup audit logger | Background process | audit panel on every page | Done | old → new values. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| HRS-O01 | Salary structure sheet | Output | hr-and-payroll-setup/hrs-o01-salary-structure-sheet/ | Done | structures by grade with signatures. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 10 / 10 PASS (docs/checks/hrs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |

## Open links
None – HR-02 (Employees) is the real page since prompt 33.

## Decisions
- Employee numbers stay EMP-nnnn (already used by HKS-04 and MTS-04); the GM approval's FKO-nnnn is shown as the proposal that was replaced.
- Shift codes M / E / N / G / OFF / LV are those of HKS-04; K (kitchen early) and S (split) added for kitchen and F&B service.
- Statutory values follow the GM approval and are marked to confirm (payroll adviser); Kerala PT slabs and LWF rates to confirm.
- Payroll GL heads follow ACS-03 (5601 salaries, 5602 employer PF / ESI, 2320 PF and ESI payable, 2310 TDS payable, 2330 salaries payable).
- Sidebar: one item "HR & Payroll Setup" in the Setup group plus the section strip, like the other setup modules.
- Switches use the project's `label.sw` markup (also corrected on TXS-01 / TXS-05).

## Design issues
None open.
