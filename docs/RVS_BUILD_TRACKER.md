# RVS build tracker – Revenue Management Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/rvs-builders-2026-11-03/` (rvs_lib.py = the HRS kit copy, rvs_ui.py, rvs_data.py = demo story shared with RV, build_rvs.py, write_docs.py).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| RVS-01 | Segments & Channel Groups | Main screen | revenue-management-setup/rvs-01-segments-and-channel-groups/ | Done | 8 segment groups mapped to the 10 RSS segments with room nights, 6 channel groups mapped to the 14 RSS sources, mapping check (X01); Add #added, Save #saved. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-02 | Competitor Set & Rate Shopper | Main screen | revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/ | Done | 6 competitors with stars, distance, comparable room, weight 100 %, rate today and median; shopper provider (Manual), API key, schedule 07:00 / 15:00, 90 days, shop parameters. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-03 | Events Calendar | Main screen | revenue-management-setup/rvs-03-events-calendar/ | Done | 9 events in all four impacts with dates and recurring switch, impact → occupancy lift. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-04 | BAR Floors & Ceilings | Main screen | revenue-management-setup/rvs-04-bar-floors-and-ceilings/ | Done | 16 limits (4 room types × 4 seasons) in all four statuses, GM Approve / Return per pending row, daily change limit 20 %. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-05 | Pricing Rules | Main screen | revenue-management-setup/rvs-05-pricing-rules/ | Done | 5 rules with condition and action builder, priority, on / off, status; rule check on 5 sample dates. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-06 | Forecast & Overbooking | Main screen | revenue-management-setup/rvs-06-forecast-and-overbooking/ | Done | history 8 weeks, group wash 15 % and by type, no-show 3 %, overbooking limit 2; suggested overbooking per room type against RSS-11. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-07 | KPIs & Alerts | Main screen | revenue-management-setup/rvs-07-kpis-and-alerts/ | Done | occupancy, revenue, house use and TRevPAR scope, KPI formulas, 4 alert thresholds, briefing recipients and 08:00. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-X01 | Mapping check | Background process | RVS-01 mapping check panel | Done | 0 unmapped codes (03:00 daily). 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| RVS-X02 | Setup audit logger | Background process | audit panel on every page | Done | old → new values. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 8 / 8 PASS (docs/checks/rvs-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |

## Open links
The Revenue Management module (RV) is built next (prompt 35); it uses all these settings.

## Decisions
- Revenue Manager is Arjun Das (the name already shown in RSS-16); GM Vikram Nair approves limits and rules.
- Floors and ceilings are 80 % and 150 % of the seasonal BAR-CP double (to confirm); the GM document lists them as 'to confirm'.
- Competitor names (Taj Malabar, Casino Hotel, Crowne Plaza, Gateway, Grand Hyatt Bolgatty, Le Meridien) and their rates are demo values the hotel must confirm; the rate shopper is Manual.
- The Crew segment group has no RSS segment of its own: it maps through the account type AIR (RS-19). The GDS / CRS channel group has no source in RSS-15 and is shown with a warning.
- Rule check examples use the Garden Deluxe BAR of RSS-08 and the limits of RVS-04; rule 3 is Pending approval so it is only suggested.
- Setup audit logger and mapping check are static panels with the result.
- Fixed in passing: the active Setup sidebar link of the HRS and TXS pages had lost its href (control character) – restored.

## Design issues
None open.
