# HR flow index – click paths of Part F

Each path is checked by `python tools/flow-check.py docs/checks/hr-flows.txt` (19 / 19 PASS).

## F1 Monthly payroll
1. HR-01 → HR-06 → Regularise (HR-P03) → #reg-sent; Approve overtime (HR-P04) → #ot-ok-0176 / #ot-no-0177 (OT-2026-0176 / 0177 – Faisal K 2 h, Joseph Mathew 1.5 h).
2. HR-06 → Import punches (HR-X01) → #imported (312 punches; BIO-03 offline); Lock month → #locked.
3. HR-09 Payroll Run – September 2026 Locked: net ₹48,26,400 (GL 2330) · October preview (HR-X02) → #calculated (net ₹47,84,091).
4. HR-09 → Payslips HR-O01 → #exported; → Bank file HR-O02 (179 payees) → #exported.
5. HR-10 Statutory: PF ₹5,17,912 + ESI ₹69,074 = ₹5,86,986 (GL 2320) → Export ECR #exp-ecr → HR-O04 → #exported; Send TDS to TX → #sent (24Q Q2 ₹4,49,700 in TX-07).

## F2 Joining and exit
1. HR-02 → New employee → HR-04#joining → Complete joining → #joined (Arun George, EMP-3014; queue row Joining → Active).
2. HR-02 → HR-03 emp-3013 (Shaji V) → Start exit → HR-04#exit → Complete exit → #exited (full and final ₹72,454); Letters HR-O03 → #relieving.

## F3 Leave
1. HR-11 (Anitha P) Leave tab → Send to my HOD → #applied.
2. HR-01 → HR-07 → Approve LV-2026-0421 (#lv-ok-0421) / Reject LV-2026-0422 (#lv-no-0422) → HR-05 roster → Publish #published.

## Other paths
- F1a Monthly payroll – regularise: /hr-and-payroll/hr-01-hr-dashboard/ -> /hr-and-payroll/hr-06-attendance/ -> #hr-p03 -> /hr-and-payroll/hr-06-attendance/#reg-sent
- F1b Monthly payroll – overtime: /hr-and-payroll/hr-06-attendance/ -> #hr-p04 -> #ot-ok-0176 -> #ot-no-0177
- F1c Monthly payroll – import and lock: /hr-and-payroll/hr-06-attendance/ -> #hr-x01 -> #imported -> #hr-lock -> /hr-and-payroll/hr-06-attendance/#locked
- F1d Monthly payroll – calculate: /hr-and-payroll/hr-01-hr-dashboard/ -> /hr-and-payroll/hr-09-payroll-run/ -> #hr-x02 -> /hr-and-payroll/hr-09-payroll-run/#calculated
- F1e Monthly payroll – payslips: /hr-and-payroll/hr-09-payroll-run/ -> /hr-and-payroll/hr-o01-payslip/ -> #exported
- F1f Monthly payroll – bank file: /hr-and-payroll/hr-09-payroll-run/ -> /hr-and-payroll/hr-o02-bank-salary-file/ -> #exported
- F1g Monthly payroll – statutory files: /hr-and-payroll/hr-09-payroll-run/ -> /hr-and-payroll/hr-10-statutory/ -> #exp-ecr -> /hr-and-payroll/hr-o04-statutory-files/ -> #exported
- F1h Monthly payroll – TDS to TX: /hr-and-payroll/hr-10-statutory/ -> #sent
- F2a Joining: /hr-and-payroll/hr-02-employees/ -> /hr-and-payroll/hr-04-joining-and-exit/#joining -> /hr-and-payroll/hr-04-joining-and-exit/#joined
- F2b Exit: /hr-and-payroll/hr-02-employees/ -> /hr-and-payroll/hr-03-employee-profile/emp-3013.html -> /hr-and-payroll/hr-04-joining-and-exit/#exit -> /hr-and-payroll/hr-04-joining-and-exit/#exited
- F2c Letters: /hr-and-payroll/hr-04-joining-and-exit/ -> /hr-and-payroll/hr-o03-letters/ -> #relieving -> #exported
- F3a Leave – apply: /hr-and-payroll/hr-11-employee-self-service/ -> /hr-and-payroll/hr-11-employee-self-service/#applied
- F3b Leave – approve: /hr-and-payroll/hr-01-hr-dashboard/ -> /hr-and-payroll/hr-07-leave/ -> #lv-ok-0421 -> #lv-no-0422
- F3c Leave – roster: /hr-and-payroll/hr-07-leave/ -> /hr-and-payroll/hr-05-duty-roster/ -> /hr-and-payroll/hr-05-duty-roster/#published
- P1 Profile – salary revision: /hr-and-payroll/hr-02-employees/ -> /hr-and-payroll/hr-03-employee-profile/emp-2008.html -> #hr-p01 -> /hr-and-payroll/hr-03-employee-profile/emp-2008.html#revision-sent
- P2 Profile – job change: /hr-and-payroll/hr-03-employee-profile/emp-2008.html -> #hr-p02 -> /hr-and-payroll/hr-03-employee-profile/emp-2008.html#job-sent
- A1 Advances: /hr-and-payroll/hr-01-hr-dashboard/ -> /hr-and-payroll/hr-08-advances-and-loans/ -> #ad-ok-0048 -> /hr-and-payroll/hr-08-advances-and-loans/#requested
- R1 Reports: /hr-and-payroll/hr-12-hr-reports/ -> /hr-and-payroll/hr-r05-payroll-register/ -> #exported
- R2 Reports: /hr-and-payroll/hr-12-hr-reports/ -> /hr-and-payroll/hr-r09-document-expiry/ -> #exported
