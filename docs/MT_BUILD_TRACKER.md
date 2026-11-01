# MT build tracker – Engineering & Maintenance (HTML + CSS only)

> Brief: `docs/MT_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/mt_*.txt` · Demo story: `docs/MT_DEMO_DATA.md` · Settings: `docs/MTS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MT-01 | Engineering Dashboard | Main screen | engineering-and-maintenance/mt-01-engineering-dashboard/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): navy hero with actions, emergency callout (WO-2235), 7 tiles (open WOs by priority + overdue, guest complaints, rooms OOO → HK-11, PM due / overdue, technicians on duty, utilities today, compliance due) each opening its screen, most urgent jobs, technicians on duty, System note X01 / X03 / X04 / X07. |
| MT-02 | Work Queue | Main screen | engineering-and-maintenance/mt-02-work-queue/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): board New / Assigned / In progress / On hold / Completed – to verify with 11 open cards (priority, location + guest-in flag, SLA countdown, technician, source), swimlanes by trade view, filters trade / location type / priority, drag handle with Assign as the static equivalent. |
| MT-P01 | New Work Order | Pop-up | engineering-and-maintenance/mt-02-work-queue/#mt-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): WO no. WO-2237 (running number), location type radios with room / area / asset by :has(), trade, problem code (MTS-02), description, priority, source, guest request link, photos, room usable (No → HK-P10 / FD-09 in the toast), preferred time; Save → #added card; also on MT-04, MT-01, MT-14, MT-08, + New. |
| MT-P02 | Assign Technician | Pop-up | engineering-and-maintenance/mt-02-work-queue/#p02-2234 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): technicians of the trade with shift and current load, due by from SLA, note; Assign → #assigned-NNNN (WO-2234 moves to Assigned); on every open MT-03 as #mt-p02. |
| MT-03 | Work Order Detail | Main screen | engineering-and-maintenance/mt-03-work-order-detail/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one page per work order (23; index = WO-2210): header status / priority / SLA, Details, Work (hold reason, root cause, action taken required to complete, after photos), Parts & labour with calculated cost, Verification (verified by, guest satisfied, signature), timeline; Assign, Issue parts, Put on hold, Send to contractor, Complete, Verify / close (→ HK-P11 for out-of-order rooms), Reopen within 7 days, Print job card. |
| MT-P03 | Parts Issue | Pop-up | engineering-and-maintenance/mt-03-work-order-detail/#mt-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): engineering store items with stock, quantity, returned; Request issue → #parts (ST-04 placeholder, part row added). |
| MT-P04 | Contractor Job | Pop-up | engineering-and-maintenance/mt-03-work-order-detail/#mt-p04 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): contractor / AMC vendor, under AMC (from the asset’s AMC), estimate required when not AMC (above ₹25,000 → approvals RS-20 for DA-03), expected visit; Send → #contractor. |
| MT-04 | Work Orders | Main screen | engineering-and-maintenance/mt-04-work-orders/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 23 work orders with created / source, location / problem, priority / SLA met-missed, status / technician, calculated cost; views Open / Guest complaints / SLA missed-overdue / Closed / Cancelled / All; filters date, status, trade, priority, source, technician; New → MT-P01; Export → #exported. |
| MT-14 | Technician – My Jobs | Main screen | engineering-and-maintenance/mt-14-technician-my-jobs/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): phone frame (390 px) for Babu Raj: WO-2233 in progress (action taken / root cause form, Complete), WO-2214 assigned (Accept & start); Pause, Photo, Parts (MT-P03), Raise new job (MT-P01); 44 px buttons; after-states per job. |
| MT-05 | Preventive Maintenance Calendar | Main screen | engineering-and-maintenance/mt-05-preventive-maintenance-calendar/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): week 19–25 Oct (default) and October list (#v-month) of 14 PM jobs with asset, frequency, due ± window, assigned, status Due / In progress / Done / Overdue / Skipped; Generate jobs → #generated (MT-X02); Reschedule → #moved-…; Open → MT-P05. |
| MT-P05 | PM Job | Pop-up | engineering-and-maintenance/mt-05-preventive-maintenance-calendar/#p05-1023-01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): per PM job: checklist of MTS-07 (pass / fail and readings with normal range), fault found switch (→ MT-P01), hours, parts; Complete → #done-…; Paper checklist → MT-O03. |
| MT-06 | Guest Room PM | Main screen | engineering-and-maintenance/mt-06-guest-room-pm/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 92 rooms by floor with last PM / next due / overdue / planned and OOO flags (214, 513, 411); figures; Plan → #planned (5 rooms on low-occupancy days, HK-P10); room tile → MT-P06. |
| MT-P06 | Room PM Checklist | Pop-up | engineering-and-maintenance/mt-06-guest-room-pm/#p06-311 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): per room: 19 checks of MTS-08 (Pass / Fix / Fail), fixes done, faults needing work order; Complete → #pmdone-NNN (next due, OOS ended HK-P11). |
| MT-07 | Asset Register | Main screen | engineering-and-maintenance/mt-07-asset-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 26 assets with location, make / model / serial, install / warranty / AMC (UPS warranty ended, AC / VRV AMC ending flagged), condition Good / Fair / Poor / Out of service, cost / book value; filter; Add asset → MTS-P02; Print QR labels → MT-O02. |
| MT-08 | Asset Detail | Main screen | engineering-and-maintenance/mt-08-asset-detail/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one page per asset (26; index = AS-ENG-001): QR (→ MT-O02), condition, warranty, AMC, cost; Change condition → #cond-saved; New work order → MT-P01. |
| MT-08-1 | PM plan tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail/#mt-08-1 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): schedules of MTS-07 with next due job; critical assets without PM say so (BR-01). |
| MT-08-2 | History tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail/#mt-08-2 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): work orders and PM jobs with status and cost. |
| MT-08-3 | Readings tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail/#mt-08-3 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): run hours (DG 1 4,982 h, DG 2), cold room temperatures, STP MLSS. |
| MT-08-4 | Documents tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail/#mt-08-4 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): manual, warranty card, AMC contract, test certificates. |
| MT-09 | Utility Meter Readings | Main screen | engineering-and-maintenance/mt-09-utility-meter-readings/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): date / shift, 14 meters with previous, current (input), consumption × multiplying factor, vs 7-day average (water +31 % abnormal, row tinted, callout), per occupied room (63 rooms from FD), diesel received / consumed; Save → #saved; Upload bill → #bill. |
| MT-10 | Contractors & AMC | Main screen | engineering-and-maintenance/mt-10-contractors-and-amc/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 8 AMCs with visits done / due, last / next visit, status / value; Record visit → MT-P07; contractor jobs (WO with contractor) → MT-03. |
| MT-P07 | Contractor Visit | Pop-up | engineering-and-maintenance/mt-10-contractors-and-amc/#p07-amc-2026-01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): per AMC: contract / vendor, visit date, technician name, work done, service report (required), next visit; Save → #visit-… (bill linked for Accounts). |
| MT-11 | Statutory Compliance Register | Main screen | engineering-and-maintenance/mt-11-statutory-compliance-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 11 items with authority, valid until / next due (30 / 60 days flagged, legal metrology expired), document, owner; Renew (date + certificate) → #renewed-…; Upload → #up-…; System note MT-X06. |
| MT-12 | Engineering Shift Log | Main screen | engineering-and-maintenance/mt-12-engineering-shift-log/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 entries with category (breakdown, power cut / DG run, guest complaint, readings, safety), new entry → #added, handover night → morning acknowledged, morning → evening Acknowledge → #ack. |
| MT-13 | Engineering Reports | Main screen | engineering-and-maintenance/mt-13-engineering-reports/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): report library MT-R01 … R09 with Run, PDF / Excel, Schedule. |
| MT-X01 | SLA timer & escalation | Background process | SLA chips on MT-02 / 03 / 04 / 14, overdue on MT-01 + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – countdowns and late times from the MTS-03 targets; escalation levels in the note. |
| MT-X02 | PM job generator | Background process | MT-05 Generate jobs after-state + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 87 jobs generated for 26 Oct – 22 Nov. |
| MT-X03 | Requester notifier | Background process | toasts of assign / complete / verify + MT-01 note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – requester and FD-11 request told. |
| MT-X04 | OOO coordinator | Background process | MT-P01 toast (HK-P10, FD-09), MT-03 verify after-state (HK-P11), MT-06 plan | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent. |
| MT-X05 | Utility anomaly check | Background process | MT-09 abnormal row + callout + note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – water +31 % over 20 % threshold. |
| MT-X06 | Compliance and warranty reminders | Background process | MT-11 flags + note, MT-01 tile, MT-07 flags | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 60 / 30 / 7 days. |
| MT-X07 | BMS / IoT connector (optional) | Background process | MT-01 System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – not connected; alarms entered by the shift engineer. |
| MT-O01 | Job card | Output / report | engineering-and-maintenance/mt-o01-job-card/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one job card per work order (#jNNNN) with location, asset, problem, technician, SLA times, action taken, parts, signatures. |
| MT-O02 | Asset QR label | Output / report | engineering-and-maintenance/mt-o02-asset-qr-label/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 25 labels; the asset’s label outlined when opened from MT-08 (#q-…). |
| MT-O03 | PM checklist sheet | Output / report | engineering-and-maintenance/mt-o03-pm-checklist-sheet/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): paper checklist per schedule (#sNN) with checks, type, normal range, result box, signatures. |
| MT-R01 | Work orders summary | Output / report | engineering-and-maintenance/mt-r01-work-orders-summary/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): October by trade and priority with SLA met %. |
| MT-R02 | Open and overdue work orders | Output / report | engineering-and-maintenance/mt-r02-open-and-overdue-work-orders/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 11 open with age. |
| MT-R03 | Guest room complaints | Output / report | engineering-and-maintenance/mt-r03-guest-room-complaints/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): guest complaints by room and problem. |
| MT-R04 | PM compliance | Output / report | engineering-and-maintenance/mt-r04-pm-compliance/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): planned vs done on time %. |
| MT-R05 | Asset history and cost | Output / report | engineering-and-maintenance/mt-r05-asset-history-and-cost/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): work orders and cost per asset. |
| MT-R06 | Utilities consumption | Output / report | engineering-and-maintenance/mt-r06-utilities-consumption/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): consumption, per occupied room and cost (same readings as MT-09). |
| MT-R07 | Technician productivity | Output / report | engineering-and-maintenance/mt-r07-technician-productivity/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): jobs, hours, done, first-time fix per technician. |
| MT-R08 | Contractor and AMC | Output / report | engineering-and-maintenance/mt-r08-contractor-and-amc/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): AMC visits and value, one-off contractor cost. |
| MT-R09 | Compliance status | Output / report | engineering-and-maintenance/mt-r09-compliance-status/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): items valid, due, expired (same register as MT-11). |

## Open links

- **Stores ST-04** (store issue) – coming-next placeholder `#ST-04`; **Purchase** service orders – `#PR-02`; **Accounts payable** vendor bills – `#FN-AP`.
- **Dashboards & Approvals DA-03** – the existing approvals inbox RS-20 is used until DA is built.
- **Housekeeping Mobile App HM-P02** – skipped by the user; housekeeping raises work orders with HK-P08.
- **Analytics & Reports** schedule (AN-P02) – placeholder, as for the other modules.

## Workflow runs (Part F)

- 2026-11-01 F1–F4: `python tools/flow-check.py docs/checks/mt-flows.txt` → PASS. Browser pane: room PM flag, Confirm after-states checked.

## Pending workflows

- F3 Stores issue (ST-04), Purchase order (PR) and Accounts bill (FN) steps end at placeholders until those modules are built.

## Decisions

- 2026-11-01 **Work order numbers stay the running numbers WO-nnnn** already used by 16 Housekeeping and Laundry pages (WO-2118 … WO-2231; LA-10’s after-state uses WO-2236); the specification’s WO-YYYYMMDD-nnn would contradict them. The next new work order is WO-2237.
- 2026-11-01 Existing work orders kept with their rooms, problems and statuses: WO-2210 (214 AC compressor, OOO, in progress), WO-2214 (409 tap, assigned), WO-2216 (513 carpet, completed), WO-2219 (411 repaint, assigned Suresh K), WO-2196 (floor 4 re-keying), WO-2231 (WE-02, assigned Suresh K), WO-2190 / 2198 / 2205 / 2207 / 2188 closed; FD-11 RQ-0422-03 (304 AC, done 08:45) is WO-2232.
- 2026-11-01 MT-03 and MT-08 are one page per record (23 work orders, 26 assets); tabs of MT-08 are `:target` panels.
- 2026-11-01 Drag and drop on MT-02 is shown as a drag handle; status changes and assignment are done with Assign (MT-P02) and the buttons of MT-03 (static equivalent).
- 2026-11-01 Cost of a job = parts at Stores cost + labour hours × average rate of its technicians (MTS-04) + contractor; AMC work has no charge.
- 2026-11-01 Occupied rooms for per-room utilities = 63 (HK status: OC 59 + OD 4). Electricity: KSEB HT 56 kVAh × MF 200 = 11,200 kVAh.
- 2026-11-01 Outputs and reports are folders `engineering-and-maintenance/mt-oNN-…/`, `mt-rNN-…/` (project layout) instead of `print/`.
- 2026-11-01 Sidebar group **Engineering** (MT-01, 02, 14, 04, 05, 06, 07, 09, 10, 11, 12, 13) after Lost & Found; + New → Work Order on every page; the 17 coming-next #MT-03 links of HK-09, HK-11 and LA-10 now open the real work orders.

## Design issues

None open.
