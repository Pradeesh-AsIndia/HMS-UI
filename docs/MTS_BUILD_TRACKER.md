# MTS build tracker – Engineering Setup (HTML + CSS only)

> Brief: `docs/MTS_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/mts_*.txt` (module MT: `mt_*.txt`) · Demo story: `docs/MTS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MTS-01 | Engineering Setup Home | Main screen | engineering-setup/mts-01-engineering-setup-home/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): setup-home hero 75 % (9 complete / 3 warning), Show filter, 12 cards → MTS-02…12, go-live readiness 3 of 5 (MTS-X01) with Fix links, recently changed (MTS-X02), Validate → #validated, Import assets → MTS-P03, PM plan → MTS-O02. |
| MTS-P03 | Import | Pop-up | engineering-setup/mts-01-engineering-setup-home/#mts-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): template (assets, PM schedules, meters, problem codes), .xlsx file required, template downloads; Validate / Import → #imported toast. |
| MTS-02 | Categories & Problem Codes | Main screen | engineering-setup/mts-02-categories-and-problem-codes/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 11 trades with 36 problem codes (1 inactive) – default priority (colour + icon + label), guest-facing, status; Add problem → MTS-P01 → #added (AC-05); Edit per code → #saved-rec. HK-P08 uses these trades and codes. |
| MTS-P01 | Problem Code Form | Pop-up | engineering-setup/mts-02-categories-and-problem-codes/#mts-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one sheet per code + new – trade, code (pattern), problem, description, default priority radios, guest-facing and active switches; Save / Cancel. |
| MTS-03 | SLA & Escalation | Main screen | engineering-setup/mts-03-sla-and-escalation/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): priority grid (15 / 2, 30 / 4, 120 / 24, 1440 / 168), pause reasons (Guest asked to wait, DND; Waiting parts optional), escalation 80 / 100 / 150 % with roles, auto-verify 24 h; Save → #saved = sent to the GM for approval (BR-02) with a link to the approvals inbox (RS-20). |
| MTS-04 | Technicians | Main screen | engineering-setup/mts-04-technicians/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 13 staff (EMP-3001…3013) with trades, default shift (M / E / N / G), labour rate ₹/h, mobile login (Nikhil Das: no login – warning), inactive Shaji V; Add (HR lookup, trades, shift, rate) → #added; Save → #saved. |
| MTS-05 | Locations | Main screen | engineering-setup/mts-05-locations/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 28 locations by Public / Back of house / Plant with floor select and QR link to MTS-O01 (inactive Business centre: label withdrawn); Add → #added (LOC-029 Rooftop bar); Save. |
| MTS-06 | Assets | Main screen | engineering-setup/mts-06-assets/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 26 assets (AS-ENG-001…024 + laundry AS-LDY-001 / 004) with category, make / model / capacity, location, install / warranty, AMC, fixed asset, critical, status Active / Expired (UPS warranty) / Inactive (old DG); ‘No PM (BR-01)’ on 3 critical assets; Add asset → MTS-P02 → #added; Import, QR labels. |
| MTS-P02 | Asset Form | Pop-up | engineering-setup/mts-06-assets/#mts-p02 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): sheet per asset + new – asset no. (pattern), name, category (20), location, make / model / serial / capacity, install, warranty, AMC (MTS-10), fixed asset, documents, critical and active switches; Save & print QR. |
| MTS-07 | PM Schedules | Main screen | engineering-setup/mts-07-pm-schedules/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): BR-01 warning (3 critical assets), 15 schedules as expandable cards with assets, frequency (incl. every 250 run-hours), window input, done by, checklist grid (item, pass / fail or reading, normal range); Add → #added (PM-16 UPS – warning cleared); Save. |
| MTS-08 | Guest Room PM | Main screen | engineering-setup/mts-08-guest-room-pm/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): rotation 90 days, 2 hours per room, calculated 1.02 rooms a day, 19-item checklist with trades; Save → #saved. |
| MTS-09 | Utility Meters | Main screen | engineering-setup/mts-09-utility-meters/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 15 meters (KSEB HT kVAh MF 200, sub-meters, DG kWh and run hours, water, borewell, LPG, diesel; 1 inactive) with unit, multiplying factor, threshold and tariff; Add → #added (MTR-16 solar); Save. |
| MTS-10 | Contractors & AMC | Main screen | engineering-setup/mts-10-contractors-and-amc/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 9 contracts (7 active ₹12,48,000.00 a year, CCTV Expired, EPABX Inactive) with vendor, period, covered assets, visits / response, value and document; AC / VRV ends in 9 days; Add → #added (renewal AMC-2026-07); fits at 1280 px. |
| MTS-11 | Compliance Items | Main screen | engineering-setup/mts-11-compliance-items/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 11 statutory items with authority, frequency / validity, reminder days (input), owner (select); legal metrology date to confirm; Add → #added (CMP-12). |
| MTS-12 | Limits & Alerts | Main screen | engineering-setup/mts-12-limits-and-alerts/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): contractor job limit ₹25,000, parts per job ₹10,000, other approvals (OOO > 3 nights, PM skip), alert recipients grid 13 alerts × 6 roles; Save → #saved. |
| MTS-X01 | Setup validation | Background process | MTS-01 Go-live readiness + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 5 checks (critical assets have PM ✗, problem codes ✓, logins ✗, SLA approved ✓, AMC assets ✓), Validate toast. |
| MTS-X02 | Setup audit logger | Background process | MTS-01 Recently changed | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 5 recent changes with old → new; every Save says it is logged with old and new values. |
| MTS-O01 | Asset and location QR labels | Output / report | engineering-setup/mts-o01-asset-and-location-qr-labels/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): A4 – 25 asset labels and 27 location labels with QR; a label linked by #a-… / #l-… is outlined; Export → #exported. |
| MTS-O02 | PM plan for the year | Output / report | engineering-setup/mts-o02-pm-plan-for-the-year/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): A4 landscape – 15 schedules + guest room PM × Nov 2026 – Oct 2027, jobs per month calculated from frequency and assets, total 1,105 jobs; critical assets without PM listed. |

## Open links

- **Engineering & Maintenance (MT)** – prompt 13 (next); HK-03 / HK-09 still link the coming-next work order page #MT-03 until MT-03 is built.
- **HR & Payroll** staff lookup (MTS-04), **Purchase** vendor master (MTS-10), **Accounts** fixed assets (MTS-06), **User & Access (LG)** mobile logins – shown as demo values.
- SLA approval goes to the existing approvals inbox **RS-20** until Dashboards & Approvals (DA-03) is built.

## Workflow runs (Part F)

- 2026-11-01 F1 steps 1–5: `python tools/flow-check.py docs/checks/mts-flows.txt` → PASS.

## Pending workflows

- F1 step 5 second half (PM jobs generated for the first month) – shown in Engineering & Maintenance (MT, next prompt).

## Decisions

- 2026-11-01 Engineering staff are new demo people: Chief Engineer Rajeev Krishnan, shift engineers Manoj Varghese (M), Sajan Thomas (E), Faisal K (N), technicians EMP-3005 … 3013; shift codes of HKS-04.
- 2026-11-01 Asset numbers AS-ENG-nnn follow the laundry machines of Laundry Setup (AS-LDY-001 …); two laundry machines appear in the asset master with their LAS numbers.
- 2026-11-01 HK-P08 (HK-09 and LA-10) now lists the 11 trades and the active problem codes of MTS-02 (it had short names: AC, TV / IT, Furniture, Painting, Civil, Pest).
- 2026-11-01 Problem-code prefix for lifts is LT (LF is the Lost & Found item prefix).
- 2026-11-01 MTS-04 / 05 / 09 / 10 / 11 edit their rows inline (selects and number inputs inside one form with Save) and add rows with an inline Add form – no pop-up in the specification.
- 2026-11-01 Vendors (V-2011 …), fixed asset numbers (FA-…) and the KSEB tariff ₹8.90 / kVAh are demo values to be replaced from Purchase, Accounts and the electricity bill (open point of the specification).
- 2026-11-01 Outputs live in their own folders `engineering-setup/mts-o0N-…/` (project layout) instead of `engineering-setup/print/`.
- 2026-11-01 Sidebar: one item **Engineering Setup** (MTS-01, icon wrench) in the Setup group of every page and `js/core/nav.js`.

## Design issues

None open.
