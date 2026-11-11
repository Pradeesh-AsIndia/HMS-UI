# DAS build tracker – Dashboards & Approvals Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/da-builders-2026-11-03/` (da_data.py shared with DA, make_setup_kit.py → das_lib / das_ui, build_das.py).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| DAS-01 | Approval Types & Escalation | Main screen | dashboards-and-approvals-setup/das-01-approval-types-and-escalation/ | Done | 22 approval types with levels, limits link, escalate-after, night routing, quick approve, delegation; common settings and quick limits; Add #added, Save #saved. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/das-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DAS-02 | Dashboards & Widgets | Main screen | dashboards-and-approvals-setup/das-02-dashboards-and-widgets/ | Done | 12 roles with ordered widgets and default period, library of 18 widgets. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/das-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DAS-03 | KPI Definitions & Targets | Main screen | dashboards-and-approvals-setup/das-03-kpi-definitions-and-targets/ | Done | 13 KPIs with department, direction and 12 monthly targets. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/das-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DAS-04 | Alert Rules & Briefing | Main screen | dashboards-and-approvals-setup/das-04-alert-rules-and-briefing/ | Done | 9 alert rules (event, condition, severity, recipients, channels) and 5 briefing sections. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/das-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DAS-X01 | Registry sync | Background process | system notes DAS-01 / 02 / 03 / 04 | Done | new approval types registered from the modules. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 6 / 6 PASS (docs/checks/das-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |

## Open links
None.

## Decisions
- Approval limits stay in each module's setup; DAS-01 links to the screen where they live and shows the levels as a summary (to confirm with the hotel: GM document asks for the list of approvers and limits).
- Escalation: 30 minutes guest-facing, 24 hours for the rest; night routing to the Duty Manager (Meera Pillai) within limits, GM above; quick approve for small items.
- KPI targets are the budget defaults of a model; MIS & Budgeting will replace them.

## Design issues
None open.
