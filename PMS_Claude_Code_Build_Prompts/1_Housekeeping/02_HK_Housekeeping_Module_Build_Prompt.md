# Housekeeping Module (HK) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `HK-01_Housekeeping_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `HK-02_Housekeeping_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `HK-03_Housekeeping_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Housekeeping Setup (HKS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Housekeeping Module** – 23 main screens, 9 sub-screens (tabs / steps / panels), 18 pop-up windows, and static result states for 10 background processes and 20 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Housekeeping module of the Hotel PMS / HMS web application. It is used by the executive housekeeper and floor supervisors on a computer or tablet to run room status, the daily allocation of rooms to attendants, inspection and release of rooms, discrepancies with the front desk, out-of-order and out-of-service rooms, guest service status (do not disturb, make-up room, turndown), public areas, deep cleaning, housekeeping requests, the log book and productivity. Room attendants do their part on the Housekeeping Mobile App (HM), which is specified separately and shares the same data.

## Part A – How you must work

**Hard rules**
- **HTML and CSS only.** No `<script>` tags, no `on…=` attributes, no `javascript:` links, no frameworks, libraries, CDN links, build step or backend. Everything works by links, form submits and pure-CSS interactions (Part B).
- **Use the existing design system only.** No new colours, fonts, type scale, spacing, radii, shadows or component styles. Reuse the project's CSS tokens and classes. If a component is missing, compose it from existing tokens and document it in `docs/DESIGN_SYSTEM_REFERENCE.md`.
- **One screen at a time.** Build a screen with its tabs, pop-ups and outputs, verify it completely with the Screen Gate (A5), record evidence, then start the next one.
- **Never skip a field, displayed item, option or rule** of the specification. If something needs a backend or JavaScript, build the static equivalent (B6) and record it under *Decisions* – never drop it silently.
- **Never mark anything Done without verifying it in Chrome** and recording the evidence.
- **User-friendly first:** every screen must follow the usability standards in Part D – a new hotel employee must understand each screen without training.

### A1. Start-up (once, before any code)
1. Read the project memory and history: `CLAUDE.md` files (project and `~/.claude/`), the `.claude/` folder, Claude Code project memory (`MEMORY.md` if present), `docs/BUILD_LOG.md`, every `docs/*TRACKER*`, `docs/*DECISION*`, `docs/*FEEDBACK*`, `docs/*AUDIT*`, README and `git log`.
2. Open `docs/DESIGN_RULES_FROM_FEEDBACK.md` (create it if missing): every correction the user has given so far as a short rule with its source. These rules override this file. Re-read it before every screen.
3. Open `docs/DESIGN_SYSTEM_REFERENCE.md` (create it if missing by studying the CSS tokens, the app shell and 3–4 finished screens): tokens, class names and exact markup patterns for page header, form section, field, table, toolbar, card, KPI tile, status chip, modal, tabs, wizard steps, empty state, toast, timeline, board.
4. Create **`docs/HK_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/HK_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Housekeeping Module build – HTML + CSS only, follow docs/HK_BUILD_INSTRUCTIONS.md and docs/HK_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/HK_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: RoomHKStatus, RoomStatusLog, TaskSheet, Task, Inspection, Discrepancy, OOORecord, PATask, DeepCleanJob, HKRequestAssignment, LogEntry, KeyMovement, VIPPreparation – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
- The records other modules show for this module (and the records this module reads from other modules), with the same names, numbers, dates and amounts.
- Every figure must add up (totals, counts on dashboards = rows in lists, amounts on documents = sum of lines, tax as per rates in the documents).
- For every action, the **“after” state** shown on the destination page (e.g. the list with the new / changed row highlighted and a success toast).

### A3. Build loop for each screen
1. **Read** its card in Part E **and its full section in the Functional Specification** (fields, displayed items, buttons, sub-screens, pop-ups, data). List every item in the tracker under the screen.
2. **Plan** in the tracker: files, pop-ups, every link in and out, demo records used, the after-state of each action.
3. **Build** the page(s), sub-screens, pop-ups and outputs with HTML + CSS only, using the existing design system and the usability standards (Part D).
4. **Verify** with the Screen Gate (A5). Fix and re-verify until every check passes.
5. **Regression:** re-run the static checks (A4) for every screen already Done.
6. **Record evidence** (what you clicked, what opened, screenshots checked, checks run) and mark the screen, its tabs, pop-ups and outputs `Done`.
7. Give the user a 3–5 line progress note, then start the next screen.

Status values: `Not started` → `Building` → `Verifying` → `Done`. `Blocked` only with a reason.

### A4. How to verify
- **In Chrome:** open `http://localhost:5500/...`; click every link, button, row, tab, step, menu and pop-up trigger; submit every form empty (native validation must stop it with a clear message) and filled (must reach the right next page with the right after-state); console must be clean.
- **Screenshots** at 1440×900, 1280×800 and 1024×768 and **390×844 (phone)** (Chrome window or headless: `chrome --headless=new --window-size=1440,900 --screenshot=shots/x.png URL`). Read them and fix every issue in the design checklist (Part H). Keep `shots/` out of the app.
- **Static checks** (reuse or extend the scripts in `tools/`; Python, Node or PowerShell; never linked from the app):
  1. every `href` / form `action` / `formaction` points to an existing file and every `#fragment` exists;
  2. no `<script`, `on…=` or `javascript:` in any page;
  3. every code in Part J appears as `data-code="CODE"` on its element (page `<body>`, tab, step, modal, print page);
  4. the sidebar and top bar markup is identical on every page except the active item;
  5. demo values match `docs/HK_DEMO_DATA.md`;
  6. every page has `<title>`, one `<h1>`, a label for every input, `alt` on images.
  Save results in `docs/checks/` and fix every failure.

### A5. Screen Gate – all must pass before `Done`
**1. Completeness** – every field (control type, label, required mark, default / sample value, help text, native validation), every displayed item and column with demo data, every button, every rule (help text, warning, disabled state with reason, or approval pop-up), every sub-screen, pop-up and output with its `data-code`. Re-read the specification section line by line and tick each line in the tracker.
**2. Screen flow** – every “Opened from” link exists; every “Leads to” target opens (if not built yet, link to it anyway and list it under *Open links*; a temporary “Coming next” page with the code and name is allowed); Back / Cancel / breadcrumb / close return to the right place; the screen is in the sidebar only if its card says so.
**3. Action flow** – each action in the screen's action table goes to the stated destination; primary actions are form submits blocked by validation when empty; results are shown (destination + toast + after-state); actions above a limit open the approval request and then appear in the approvals inbox (DA-03, or the existing approvals screen until DA is built); destructive actions ask for confirmation first.
**4. Data flow** – the screen's *Reads* data is shown with the same values as the screens that own it; its *Writes* data appears on every screen listed in *Sends to* in the after-state.
**5. Workflows** – every workflow in Part F that involves this screen and whose screens are built works end to end by clicking only; others go under *Pending workflows*.
**6. Design and usability** – Part D standards and Part H checklist pass; screenshots reviewed; console clean; static checks pass.

### A6. Honesty
- Never say a screen or the module is complete until its gate is passed and recorded.
- If the specification and an existing screen disagree, follow the specification for new screens, keep existing behaviour for old ones, and note it under *Decisions*.

## Part B – HTML + CSS techniques (no JavaScript)

**B1. Files.** One page per main screen in `housekeeping/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="HK-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="hk-p01" data-code="HK-P01">`, opened by `href="#hk-p01"` (or from another page `page.html#hk-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `housekeeping/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | HK-01 | Today at a glance, alerts |
| Room Status | HK-02 | Tile / list / floor views; HK-03 room detail |
| Allocation | HK-04 | Generate and publish task sheets; HK-05 task sheets; HK-07 duty roster |
| Inspection | HK-08 | Inspection queue; HK-09 inspection |
| Discrepancies | HK-10 | Sleep / skip / person count |
| Out of Order | HK-11 | OOO and OOS rooms |
| Guest Service | HK-12 | DND, make-up room, refused service; HK-13 turndown; HK-14 queue rooms; HK-23 VIP preparations |
| Public Areas | HK-15 | PA schedule and checklists |
| Deep Cleaning | HK-16 | Rotation and projects |
| Requests | HK-17 | Housekeeping requests |
| Planning | HK-18 | Occupancy and staffing forecast |
| Log Book | HK-19 | Log and handover; HK-22 key control |
| Reports | HK-21 | Report library; HK-20 productivity |
| Settings | HKS-01 | Opens Housekeeping Setup (admin and executive housekeeper) |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AN-P02 | HK-21 |
| FD-09 | HK-P10 |
| FD-P20 | HK-17 |
| FD-X02 | HK-17 |
| FD-X06 | HK-17 |
| HKS-09 | HK-13 |
| LA-P01 | HK-03 |
| LF-P01 | HK-03 |
| LN-P02 | HK-23 |
| MB-P01 | HK-03 |
| MT-03 | HK-11 |
| RS-09 | HK-P10 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Reservation (RS) | Expected arrivals, departures, VIP flags, preferences and room assignments shown on the board and task sheets. |
| Front Desk (FD) | Check-in, check-out and room moves change occupancy; FD-06 Room Board and FD-32 House Status read housekeeping status; FD-02 queue; FD-11 requests routed to housekeeping. |
| Housekeeping Setup (HKS) | Sections, credits, task types, checklists, cleaning times, linen-change cycle, PA areas, deep cleaning rotation, inspection rules. |
| Front Desk Setup (FDS) | Room status codes and colours (FDS-02), floors and blocks (FDS-03), request types and SLA (FDS-17), reason codes (FDS-19). |
| Housekeeping Mobile App (HM) | Attendant and supervisor phone screens using the same tasks, inspections and statuses. |
| Minibar (MB), Laundry (LA), Linen & Amenities (LN), Lost & Found (LF) | Started from the room or the task (minibar count, laundry pickup, linen and amenity issue, found item). |
| Engineering & Maintenance (MT) | Work orders raised from inspection, rooms and OOO; OOO return to service after the work order is closed. |
| HR & Payroll (HR) | Staff list, shifts and attendance used for the duty roster and productivity. |

## Part D – Usability standards (everyone should like using it)

Apply these on every screen. They are part of the Screen Gate.

- **Clear purpose at a glance:** page title, one-line description of what the screen is for, code chip, and **one** primary action at top right. The user should know in 3 seconds what to do here.
- **Plain language:** labels and messages in simple English used by hotel staff (no technical words, no codes as the only label). Codes are shown small, next to the name.
- **Most important first:** the information used most (today's work, items needing action, overdue items) sits at the top; secondary details in collapsible sections or tabs.
- **Smart defaults:** pre-fill every field that the specification gives a default for (business date, current user, standard times, values from the selected record) so most forms need only a few inputs.
- **Forms that guide:** group fields in short titled sections; two columns on wide screens where the system does; mark required fields; show the rule as help text; show validation messages next to the field in plain words; never lose entered data on an error (re-show the form with values in the error state page).
- **Show status clearly:** every status uses colour + icon + text; counts on tabs and tiles; overdue / late in the danger style with the time overdue.
- **Confirm every action:** after every save / post / approve the user lands on a page with a success toast saying exactly what happened (e.g. “Room 305 released to Front Desk”) and sees the changed row highlighted.
- **Prevent mistakes:** destructive or irreversible actions ask for confirmation with the consequence spelled out; actions above a limit explain why approval is needed and who will approve.
- **Empty, loading-free and error states:** every list has a designed empty state with the next step (“No rooms waiting for inspection – all caught up”); every error page explains what to do.
- **Find anything fast:** search box on every list (by name, number, room, code), filters as chips, saved filters, sort on columns, row counts; breadcrumb on every page.
- **Consistency:** the same action has the same label, icon and position on every screen; the same record looks the same everywhere.
- **Keyboard and accessibility:** logical tab order, visible focus, labels on every input, contrast AA, no information by colour alone, touch targets 44 px on tablet / phone screens.
- **Speed of work:** most frequent tasks reachable in ≤ 2 clicks from the module home; row actions available directly on lists; bulk actions where the specification lists them.
- **Help where needed:** an (i) help link on complex screens opening a short “How this works” panel (`<details>`) with 3–5 steps and the rules from the specification.

## Part E – Build the screens one at a time (in this order)

##### HK-01 – Housekeeping Dashboard
- **File:** `housekeeping/hk-01-housekeeping-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Housekeeping › Dashboard
- **Purpose:** Today's housekeeping position at a glance: rooms by status, rooms to clean and inspect, arrivals waiting, staff on duty and alerts.
- **Used by:** Executive Housekeeper, Floor Supervisor, Assistant Housekeeper, GM (view)
- **Opened from:** Menu: Dashboard
- **Leads to:** HK-02, HK-06, HK-09, HK-14, HK-10, HK-11, HK-12, HK-17, HK-23, HK-04, HK-19, HK-21
- **Layout:** Top row of status tiles (click filters the board), middle row of progress bars by section and attendant, right column of alerts and the work queue; auto-refresh every 30 seconds.
- **Specification:** Functional Specification section 5 › HK-01 – build every line.

*Status tiles (click opens HK-02 filtered)*

| Item | What it shows / does |
|---|---|
| Vacant Dirty | Count of vacant rooms not yet cleaned; red when above the setting threshold after 12:00 |
| Vacant Clean / Inspected | Rooms ready to sell; split Clean (not inspected) and Inspected |
| Occupied Dirty / Clean | Stayover rooms to service and already serviced |
| Departures | Expected departures, departed (checked out) and still in room |
| Arrivals | Expected arrivals today; arrivals with a ready room; arrivals without a ready room |
| Queue rooms | Guests waiting for a room (from FD-02 queue) with waiting time |
| Out of Order / Out of Service | Counts with rooms returning today |
| DND / Refused service | Rooms not serviced because of DND or refusal; follow-up due |

*Progress and staff*

| Item | What it shows / does |
|---|---|
| Section progress | Bar per section: rooms done / total, inspected / done, estimated finish time |
| Attendant progress | Each attendant: rooms done / assigned, credits, current room, minutes on current room, late flag |
| Staff on duty | Attendants, supervisors, PA attendants by shift from the duty roster (HK-07); absentees |
| Inspection waiting | Rooms cleaned and waiting for inspection, oldest first |

*Alerts and work queue*

| Item | What it shows / does |
|---|---|
| Alerts | VIP arrival room not inspected 2 hours before ETA; room cleaned longer than the standard time; DND after the follow-up time; discrepancy found; OOO ending today; request overdue; queue guest waiting longer than 15 minutes |
| Requests | Open housekeeping requests by due time (HK-17) |
| Today's notes | Pinned log book entries and handover notes (HK-19) |

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Business date | Date | A | Today (business date); past dates read-only | Business date |
| Section | Multi-select | O | Sections from HKS-03 | User's sections |
| Shift | Dropdown | O | Morning, Evening, Night | Current shift |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Click any status tile | Opens HK-02 Room Status Board filtered by that status | HK-02 |
| Click an attendant | Opens HK-06 Task Sheet Detail for that attendant | HK-06 |
| Inspection waiting › Inspect | Opens HK-09 Room Inspection for the room | HK-09 |
| Queue room › Prioritise | Opens HK-14 Queue Rooms & Priority with the room selected | HK-14 |
| Alert › Open | Opens the screen behind the alert (HK-09, HK-10, HK-11, HK-12, HK-17, HK-23) | HK-09, HK-10, HK-11, HK-12, HK-17, HK-23 |
| Generate task sheets | Opens HK-04 Room Allocation (shown until today's sheets are published) | HK-04 |
| View requests | Opens HK-17 Housekeeping Requests | HK-17 |
| Open log book | Opens HK-19 Log Book & Handover | HK-19 |
| Reports | Opens HK-21 Housekeeping Reports | HK-21 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Room status, occupancy from FD, arrivals and departures from RS / FD, task sheets, inspections, requests, roster, OOO |
| Writes | Nothing (view only); user filters |
| Sends to | HK-02, HK-04, HK-06, HK-09, HK-14, HK-17, HK-19 |

➡ **Run the Screen Gate (A5) for HK-01. Record evidence. Mark Done. Only then start the next screen.**

##### HK-02 – Room Status Board
- **File:** `housekeeping/hk-02-room-status-board.html` (+ one page per linked tab / step)
- **Type:** Board  ·  **In sidebar:** Yes – Housekeeping › Room Status
- **Purpose:** Live status of every room with occupancy, cleaning status, guest service flags and who is cleaning it; change status for one or many rooms.
- **Used by:** Executive Housekeeper, Floor Supervisor, Front Desk Agent (view; change with permission), Engineering (view)
- **Opened from:** Menu: Room Status; HK-01, HK-03
- **Leads to:** HK-02-1, HK-02-2, HK-02-3, HK-03, HK-P01, HK-P02, HK-P18, HK-X05, HK-P03, HK-P10, HK-P08, HK-O03
- **Layout:** Filter bar on top; three views switchable by tabs (tiles grouped by floor, list, floor plan); selection checkboxes with a bulk action bar; room tile shows number, type, status colour and icons.
- **Specification:** Functional Specification section 5 › HK-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Floor / block | Multi-select | O | Floors and blocks from FDS-03 | All |
| Section | Multi-select | O | Sections from HKS-03 | User's sections |
| Room type | Multi-select | O | Room types from RSS-03 | All |
| Housekeeping status | Multi-select | O | VC, VD, VI, OC, OD, OI, PU, OOO, OOS | All |
| Occupancy | Multi-select | O | Vacant, Occupied, Arrival, Due out, Departed, Day use | All |
| Service flags | Multi-select | O | DND, Make-up room, Refused service, Turndown required, Green choice, Rush, Queue, VIP | — |
| Attendant | Lookup | O | Attendants on duty today | — |
| Room number | Text | O | Jump to a room | — |

*Room tile / list columns*

| Item | What it shows / does |
|---|---|
| Room no. and type | Room number, room type code, features icons (connecting, accessible, smoking) |
| Housekeeping status | Colour and code; time of last change and who changed it |
| Front office status | Vacant / Occupied / Due out / Arrival / Departed (from FD) |
| Guest | Guest name (role permission), pax, VIP level, nights, departure date |
| Service flags | DND, make-up room, turndown, refused, green choice, rush, queue |
| Task | Attendant, task type (Departure clean, Stayover, Touch-up, Deep clean), started / finished times, credits |
| Linen change | Due today / not due (from the linen-change cycle) |
| Notes | Room condition (e.g. twin beds made as king), room instructions, open work order icon |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile / List / Floor tabs | Switches between HK-02-1, HK-02-2 and HK-02-3 | HK-02-1, HK-02-2, HK-02-3 |
| Click room | Opens HK-03 Room Detail | HK-03 |
| Change status (right-click or button) | Opens HK-P01 Change Room Status | HK-P01 |
| Select rooms › Bulk status | Opens HK-P02 Bulk Status Change | HK-P02 |
| Select rooms › Assign attendant | Opens HK-P18 Reassign Attendant | HK-P18 |
| Mark rush | Sets the Rush flag; room moves to the top of the attendant's list and the mobile app alerts (HK-X05) | HK-X05 |
| Room condition / hold | Opens HK-P03 Room Condition / Hold | HK-P03 |
| Set out of order / service | Opens HK-P10 OOO / OOS Entry | HK-P10 |
| Raise work order | Opens HK-P08 Raise Work Order | HK-P08 |
| Print status sheet | Prints HK-O03 Room status sheet for the filter | HK-O03 |
| Export | Excel / PDF of the list view | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-02-1 | Tile view | Tab | Rooms as coloured tiles grouped by floor |
| HK-02-2 | List view | Tab | Sortable table with all columns, bulk select |
| HK-02-3 | Floor plan view | Tab | Room tiles placed on the floor layout image (optional, when a plan is uploaded in HKS) |
| HK-P01 | Change Room Status | Pop-up | Change status of one room with reason |
| HK-P02 | Bulk Status Change | Pop-up | Change status of several rooms at once |
| HK-P03 | Room Condition / Hold | Pop-up | Record a temporary room condition or hold a ready room |
| HK-P18 | Reassign Attendant | Pop-up | Move rooms to another attendant |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Rooms (RSS-04), status, occupancy and guests (FD), tasks, flags, work orders (MT) |
| Writes | Status changes with log, rush flag, room conditions, holds |
| Sends to | Front Desk FD-06 / FD-32 (live status), HM app, channel availability for OOO |

**Pop-up HK-P01 – Change Room Status** (build as a `:target` modal inside `housekeeping/hk-02-room-status-board.html`; also opened from HK-03). Change the housekeeping status of one room.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Display | A | Room number, type, current status, occupancy | Selected room |
| New status | Radio | M | Allowed next statuses only (rule BR-03); Inspected only for users with inspection right | — |
| Reason | Dropdown | C | Required when moving backwards (e.g. Clean to Dirty) or when the user is not housekeeping; reason codes from FDS-19 | — |
| Note | Text area | O | Up to 250 characters | — |
| Notify front desk | Checkbox | O | Sends a room-ready alert when the new status is Inspected / Clean and an arrival is waiting | On |

| Button | What happens | Goes to |
|---|---|---|
| Save | Updates the status, writes the status log, refreshes HK-02 and FD boards (HK-X01); if an arrival is queued sends HK-X05 | HK-02, HK-X01, HK-X05 |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up HK-P02 – Bulk Status Change** (build as a `:target` modal inside `housekeeping/hk-02-room-status-board.html`). Change many rooms to one status (for example all vacant rooms on a floor to Dirty after a power cut).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rooms selected | Display | A | Count and room numbers; rooms that cannot take the new status are listed separately | From selection |
| New status | Radio | M | Clean, Dirty, Inspected, Pickup | — |
| Reason | Dropdown | M | Reason codes | — |
| Note | Text area | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Applies to eligible rooms; skipped rooms are shown with the reason; writes one log line per room | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up HK-P03 – Room Condition / Hold** (build as a `:target` modal inside `housekeeping/hk-02-room-status-board.html`). Tell the front desk about a temporary condition of a room or hold a ready room so it is not assigned (show room, VIP pre-block, smell after painting).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Display | A | — | Selected room |
| Type | Radio | M | Condition (room still assignable, message shown), Hold (room hidden from assignment) | Condition |
| Condition code | Dropdown | M | Twin made as king, Extra bed in room, Baby cot in room, Show room, Smell / paint, Under inspection, Other | — |
| From / to | Date-time | M | To after from; hold maximum from setting (default 24 h) | Now / end of day |
| Note for front desk | Text area | O | Shown on FD-06 Room Board and at room assignment | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the condition; shows an icon on HK-02 and FD-06; holds are released automatically at the end time | HK-02, FD-06 |
| Remove | Ends the condition now | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up HK-P18 – Reassign Attendant** (build as a `:target` modal inside `housekeeping/hk-02-room-status-board.html`; also opened from HK-06, HK-13). Move one or more rooms to another attendant during the day.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rooms | Display | A | Rooms selected with current attendant and status | — |
| New attendant | Lookup | M | Attendants on duty; shows current credits and rooms left | — |
| Reason | Dropdown | O | Attendant absent, Workload balance, Priority, Language, Other | — |

| Button | What happens | Goes to |
|---|---|---|
| Move | Updates both task sheets, recalculates credits, notifies both attendants on the mobile app | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-02. Record evidence. Mark Done. Only then start the next screen.**

##### HK-03 – Room Detail
- **File:** `housekeeping/hk-03-room-detail.html` (+ one page per linked tab / step)
- **Type:** View  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Everything about one room: current status, guest, today's task, notes, and its full history.
- **Used by:** Executive Housekeeper, Floor Supervisor, Front Desk Agent (view), Engineering (view)
- **Opened from:** HK-02, HK-10, HK-12, HK-17
- **Leads to:** HK-P01, HK-09, HK-P10, HK-P08, MB-P01, LA-P01, LF-P01, HK-P16, HK-02, HK-03-1, HK-03-2, HK-03-3, HK-03-4, HK-03-5, HK-03-6
- **Layout:** Header with room number, type, floor, features and status chip; tabs below.
- **Specification:** Functional Specification section 5 › HK-03 – build every line.

*Header*

| Item | What it shows / does |
|---|---|
| Room | Room number, room type, floor, block, section, bed type, features, connecting room |
| Current status | Housekeeping status, front office status, last changed by and time |
| Guest | Current guest (permission), arrival / departure, pax, VIP, preferences, room instructions from reservation |
| Today's task | Task type, attendant, credits, start / finish times, inspection result |
| Flags | DND, make-up room, turndown, rush, green choice, queue, room condition / hold |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Change status | Opens HK-P01 Change Room Status | HK-P01 |
| Inspect | Opens HK-09 Room Inspection (when the room is cleaned) | HK-09 |
| Set out of order / service | Opens HK-P10 OOO / OOS Entry | HK-P10 |
| Raise work order | Opens HK-P08 Raise Work Order | HK-P08 |
| Minibar count | Opens MB-P01 Minibar Count Entry in the Minibar module | MB-P01 |
| Laundry pickup | Opens LA-P01 Laundry Pickup in the Laundry module | LA-P01 |
| Record found item | Opens LF-P01 Found Item Entry in the Lost & Found module | LF-P01 |
| Add note | Opens HK-P16 Log Entry linked to the room | HK-P16 |
| Back | Returns to HK-02 | HK-02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-03-1 | Overview tab | Tab | Header details and today's task |
| HK-03-2 | Status history tab | Tab | Every status change: from, to, who, when, device, reason |
| HK-03-3 | Cleaning history tab | Tab | Tasks by date with attendant, times, credits, inspection score |
| HK-03-4 | Maintenance tab | Tab | Work orders and OOO / OOS periods for the room (from MT) |
| HK-03-5 | Notes & instructions tab | Tab | Room conditions, standing instructions, log entries |
| HK-03-6 | Linked records tab | Tab | Minibar postings, laundry orders, found items, requests for this room |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Room master, status log, tasks, inspections, work orders (MT), minibar (MB), laundry (LA), found items (LF), requests |
| Writes | Nothing directly; through pop-ups |
| Sends to | HK-P01, HK-09, HK-P10, HK-P08, MB-P01, LA-P01, LF-P01, HK-P16, HK-02, HK-03-1, HK-03-2, HK-03-3, HK-03-4, HK-03-5, HK-03-6 |

➡ **Run the Screen Gate (A5) for HK-03. Record evidence. Mark Done. Only then start the next screen.**

##### HK-04 – Room Allocation
- **File:** `housekeeping/hk-04-room-allocation.html`
- **Type:** Planner  ·  **In sidebar:** Yes – Housekeeping › Allocation
- **Purpose:** Plan the day: generate task sheets automatically by credits and sections, adjust by drag and drop, then publish to the attendants' phones and print.
- **Used by:** Executive Housekeeper, Assistant Housekeeper, Floor Supervisor (own sections)
- **Opened from:** Menu: Allocation; HK-01, HK-05, HK-07, HK-16
- **Leads to:** HK-X03, HK-P04, HK-P05, HK-P06, HK-05, HK-O01, HK-07
- **Layout:** Left: unassigned rooms grouped by section with task type and credits. Centre: one column per attendant on duty with rooms and total credits (bar turns amber above 90% and red above 100% of the maximum). Right: summary and settings used.
- **Specification:** Functional Specification section 5 › HK-04 – build every line.

*Planning settings*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Business date | Date | A | Today; tomorrow allowed for advance planning | Business date |
| Shift | Dropdown | M | Morning, Evening, Night | Morning |
| Attendants on duty | Multi-select | M | From HK-07 duty roster; absent staff excluded | Roster |
| Allocation method | Radio | M | By section (keep attendants on their floors), By credits (balance workload), Mixed | From HKS-10 |
| Include rooms | Checkbox list | M | Departures, Stayovers, Vacant dirty, Arrivals pre-check, Pickup / touch-up, Deep clean due, Turndown (evening) | Departures, Stayovers, Vacant dirty |
| Maximum credits per attendant | Number | A | From HKS-10; editable for today with permission | Setting |
| Floor travel credit | Number | A | Extra credits per extra floor in one sheet (HKS-10) | Setting |

*Room cards (unassigned and assigned)*

| Item | What it shows / does |
|---|---|
| Room / type | Room number and type |
| Task type | Departure clean, Stayover, Touch-up, Arrival check, Deep clean, Turndown; decided by HK-X03 from occupancy and schedules |
| Credits / minutes | Credits from HKS-05 by room type and task type; standard minutes |
| Flags | VIP, arrival today (with ETA), early check-in, rush, DND, linen change due, green choice (no service), extra bed, baby cot |

*Summary*

| Item | What it shows / does |
|---|---|
| Totals | Rooms, credits, attendants, average credits per attendant, rooms not assigned |
| Exceptions | Rooms with DND now, rooms out of order, rooms already cleaned |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Auto-allocate | Runs HK-X03 Credit calculator & allocation engine with the chosen method; result shown on the board for review | HK-X03 |
| Allocation rules | Opens HK-P04 Auto-allocate Rules | HK-P04 |
| Drag a room card | Moves the room to another attendant or back to unassigned; credits recalculate live | stays on screen (show after-state) |
| Move several rooms | Opens HK-P05 Move Rooms Between Attendants | HK-P05 |
| Publish | Opens HK-P06 Publish Task Sheets; after confirming, sheets go to the mobile app and HK-05 | HK-P06, HK-05 |
| Print all | Prints HK-O01 task sheets for all attendants | HK-O01 |
| Duty roster | Opens HK-07 Duty Roster to add or remove staff for today | HK-07 |
| Save draft | Saves the plan without publishing | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P04 | Auto-allocate Rules | Pop-up | Rules used today by the allocation engine |
| HK-P05 | Move Rooms Between Attendants | Pop-up | Move a selection of rooms in one step |
| HK-P06 | Publish Task Sheets | Pop-up | Confirm and publish sheets |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Rooms, status, occupancy, arrivals / departures, credits and rules (HKS), roster (HK-07), deep-clean schedule (HK-16), linen cycle |
| Writes | Task sheet (draft / published), task lines with credits |
| Sends to | HK-05, HM app (attendant task lists), HK-01 |

**Pop-up HK-P04 – Auto-allocate Rules** (build as a `:target` modal inside `housekeeping/hk-04-room-allocation.html`). Adjust the rules used by the automatic allocation for today only.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Keep sections | Toggle | O | Attendants stay in their home sections | On |
| Balance credits | Toggle | O | Even out credits across attendants | On |
| Departures first | Toggle | O | Departure rooms with arrivals today are put first in each list | On |
| VIP rooms to senior attendants | Toggle | O | Uses the skill level from HKS-04 | On |
| Language match | Toggle | O | Match guest language to attendant language (when recorded) | Off |
| Maximum floors per attendant | Number | O | 1 to 5 | 2 |
| Apply as default | Checkbox | O | Saves these rules to HKS-10 (needs settings permission) | Off |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Re-runs HK-X03 with these rules | HK-X03 |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up HK-P05 – Move Rooms Between Attendants** (build as a `:target` modal inside `housekeeping/hk-04-room-allocation.html`). Move several rooms from one attendant to another in one step.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| From attendant | Lookup | M | Attendants with rooms | — |
| Rooms | Multi-select | M | Rooms of the from-attendant not yet started | — |
| To attendant | Lookup | M | Shows credits after the move | — |

| Button | What happens | Goes to |
|---|---|---|
| Move | Updates both columns and credits | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up HK-P06 – Publish Task Sheets** (build as a `:target` modal inside `housekeeping/hk-04-room-allocation.html`). Confirm the plan before it goes to the attendants.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Summary | Display | A | Attendants, rooms, credits, unassigned rooms (warning if any), attendants above maximum (warning) | — |
| Send to mobile | Checkbox | O | Publishes to each attendant's HM app | On |
| Print | Checkbox | O | Prints HK-O01 for each attendant | Off |
| Message to all | Text area | O | Shown at the top of every task sheet (e.g. “Fire drill 11:00”) | — |

| Button | What happens | Goes to |
|---|---|---|
| Publish | Publishes sheets, status Published, notifies attendants, opens HK-05 | HK-05 |
| Back | Returns to HK-04 | HK-04 |

➡ **Run the Screen Gate (A5) for HK-04. Record evidence. Mark Done. Only then start the next screen.**

##### HK-05 – Task Sheets
- **File:** `housekeeping/hk-05-task-sheets.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Allocation
- **Purpose:** All task sheets of the day with progress, so supervisors can follow every attendant.
- **Used by:** Executive Housekeeper, Floor Supervisor
- **Opened from:** Menu: Allocation; HK-04, HK-06, HK-20
- **Leads to:** HK-06, HK-04, HK-O01
- **Specification:** Functional Specification section 5 › HK-05 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | Business date or past dates | Business date |
| Shift | Dropdown | O | — | Current |
| Section | Multi-select | O | — | User's sections |
| Status | Multi-select | O | Draft, Published, In progress, Completed, Closed | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Sheet no. | Auto number TS-YYYYMMDD-nn |
| Attendant | Name, section, shift, phone |
| Rooms | Assigned / started / done / inspected / failed |
| Credits | Planned and done |
| Started / last action | First start time; last action with room and time |
| Status | Draft, Published, In progress, Completed, Closed |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open sheet | Opens HK-06 Task Sheet Detail | HK-06 |
| New allocation | Opens HK-04 Room Allocation | HK-04 |
| Print | Prints HK-O01 for selected sheets | HK-O01 |
| Close all sheets | Closes completed sheets at the end of shift (only when no room is still in progress) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Sheet no.; Attendant; Rooms; Credits; Started / last action; Status |
| Writes | Nothing (view only) |
| Sends to | HK-06, HK-04, HK-O01 |

➡ **Run the Screen Gate (A5) for HK-05. Record evidence. Mark Done. Only then start the next screen.**

##### HK-06 – Task Sheet Detail
- **File:** `housekeeping/hk-06-task-sheet-detail.html`
- **Type:** View / Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One attendant's rooms for the shift in order, with live progress; supervisors can add, remove, re-order or reassign rooms.
- **Used by:** Floor Supervisor, Executive Housekeeper; Room Attendant (own sheet, view)
- **Opened from:** HK-01, HK-05
- **Leads to:** HK-P18, HK-09, HK-O01, HK-05
- **Layout:** Header with attendant and totals; ordered list of rooms (drag to re-order); right panel with the selected room.
- **Specification:** Functional Specification section 5 › HK-06 – build every line.

*Header*

| Item | What it shows / does |
|---|---|
| Attendant | Name, photo, section, shift, phone, language |
| Totals | Rooms, credits planned / done, time on duty, average minutes per room |
| Message | Message from HK-P06 / supervisor |

*Room lines*

| Item | What it shows / does |
|---|---|
| Order | Sequence number (drag to change) |
| Room / type / task | Room, room type, task type, credits, standard minutes |
| Guest info | Arrival ETA for departures with arrivals; departure for stayovers; VIP; preferences; linen change due; extra bed / cot |
| Status | Not started, In progress, Paused (DND / guest in room), Done, Inspected – passed, Failed – rework, Refused service, Skipped |
| Times | Started, finished, minutes taken (red when above standard) |
| Supplies used | Linen and amenity counts entered on the mobile app |
| Remarks | Attendant remarks, issues reported (work orders), found items, minibar and laundry entries |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add room | Adds a room from the unassigned list | stays on screen (show after-state) |
| Remove room | Returns the room to unassigned with reason | stays on screen (show after-state) |
| Reassign | Opens HK-P18 Reassign Attendant | HK-P18 |
| Re-order | Drag lines; mobile list updates | stays on screen (show after-state) |
| Inspect | Opens HK-09 Room Inspection for a Done room | HK-09 |
| Print | Prints HK-O01 Attendant task sheet | HK-O01 |
| Back | Returns to HK-05 | HK-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Task lines, statuses and times from HM app, inspections |
| Writes | Task line order, additions, removals |
| Sends to | HM app |

➡ **Run the Screen Gate (A5) for HK-06. Record evidence. Mark Done. Only then start the next screen.**

##### HK-07 – Duty Roster
- **File:** `housekeeping/hk-07-duty-roster.html`
- **Type:** Planner  ·  **In sidebar:** Yes – Housekeeping › Allocation
- **Purpose:** Who works in housekeeping today and tomorrow, by shift and section; marks absentees so allocation uses only staff on duty.
- **Used by:** Executive Housekeeper, Assistant Housekeeper
- **Opened from:** Menu: Allocation; HK-04, HK-18
- **Leads to:** HK-04
- **Layout:** Grid: staff rows × days (7 days); cells show shift code and section; today's column highlighted.
- **Specification:** Functional Specification section 5 › HK-07 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Week starting | Date | M | Monday of the week | Current week |
| Role | Multi-select | O | Room attendant, PA attendant, Supervisor, Linen room, Houseman, Turndown | All |

*Cell (per staff per day)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Shift | Dropdown | M | Shift codes from HKS-04 (Morning 07:00–15:30, Evening 15:00–23:30, Night 23:00–07:30, General, Off, Leave) | From pattern |
| Section | Dropdown | C | Required for room attendants and supervisors on duty | Home section |
| Attendance | Display | A | Present / Absent / Late from HR attendance (when connected) | — |
| Note | Text | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Copy last week | Copies the previous week's pattern | stays on screen (show after-state) |
| Mark absent | Sets the staff as absent for the day; their rooms go back to unassigned in HK-04 | HK-04 |
| Add temporary staff | Adds an outsourced or cross-trained person for a date (name, agency, phone) | stays on screen (show after-state) |
| Save | Saves the roster | stays on screen (show after-state) |
| Open allocation | Opens HK-04 Room Allocation for today | HK-04 |
| Print | Prints the roster | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Staff (HR / HKS-04), shift codes, leave (HR) |
| Writes | Daily roster |
| Sends to | HK-04, HK-01 |

➡ **Run the Screen Gate (A5) for HK-07. Record evidence. Mark Done. Only then start the next screen.**

##### HK-08 – Inspection Queue
- **File:** `housekeeping/hk-08-inspection-queue.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Inspection
- **Purpose:** Rooms cleaned and waiting for a supervisor's inspection, with arrivals first.
- **Used by:** Floor Supervisor, Executive Housekeeper
- **Opened from:** Menu: Inspection
- **Leads to:** HK-09
- **Specification:** Functional Specification section 5 › HK-08 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Section | Multi-select | O | — | User's sections |
| Priority | Dropdown | O | All, Arrival today, VIP, Queue guest waiting | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Room / type | Room and type |
| Cleaned by / at | Attendant and finish time; minutes waiting for inspection |
| Arrival | Arrival guest, ETA, VIP level, queue flag |
| Inspection rule | Full checklist, Spot check, Not required (from HKS-08 rule by room type / VIP / attendant) |
| Previous result | Last inspection score of this attendant (trend) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Inspect | Opens HK-09 Room Inspection | HK-09 |
| Release without inspection | Sets the room to Inspected without a checklist (permission; reason required; logged) | stays on screen (show after-state) |
| Assign to supervisor | Assigns the inspection to another supervisor | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room / type; Cleaned by / at; Arrival; Inspection rule; Previous result |
| Writes | Nothing (view only) |
| Sends to | HK-09 |

➡ **Run the Screen Gate (A5) for HK-08. Record evidence. Mark Done. Only then start the next screen.**

##### HK-09 – Room Inspection
- **File:** `housekeeping/hk-09-room-inspection.html`
- **Type:** Form (Mobile)  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Check a cleaned room against the checklist, score it, take photos, and either release it to the front desk or send it back for rework.
- **Used by:** Floor Supervisor, Executive Housekeeper
- **Opened from:** HK-01, HK-03, HK-06, HK-08, HK-14, HK-23
- **Leads to:** HK-X05, HK-P07, HK-P08, HK-P10, HK-O06
- **Layout:** Header with room and attendant; checklist grouped by area (Entrance, Bedroom, Bathroom, Minibar / amenities, Balcony); each item Pass / Fail / N.A. with optional photo; score and result at the bottom. Works on tablet and phone.
- **Specification:** Functional Specification section 5 › HK-09 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Display | A | Room, type, task type, attendant, finished at | From queue |
| Checklist | Display | A | Checklist from HKS-08 for the room type and task type | HKS-08 |
| Inspection type | Radio | M | Full, Spot check, Re-inspection, VIP check, Guest complaint check | From rule |

*Checklist lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Display | A | Checklist item text, area, weight (1–5), critical flag | HKS-08 |
| Result | Radio | M | Pass, Fail, N.A. | — |
| Photo | Photo | C | Required on Fail for critical items | — |
| Comment | Text | O | — | — |

*Result*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Score | Display | A | Sum of passed weights ÷ applicable weights × 100 | Calculated |
| Result | Display | A | Passed when score ≥ pass mark (HKS-08, default 85%) and no critical item failed; else Failed | Calculated |
| Amenities and minibar checked | Checkbox | O | Confirms amenities placed per room type / VIP standard | — |
| Maintenance issue found | Checkbox | O | When ticked, Raise work order button becomes mandatory | — |
| Overall comment | Text area | O | — | — |
| Inspected by / at | Auto | A | User and time | Now |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Release room | Saves as Passed; room becomes Vacant Inspected (or Occupied Inspected); front desk alerted if an arrival is queued (HK-X05) | HK-X05 |
| Send back for rework | Opens HK-P07 Fail Inspection – Rework | HK-P07 |
| Raise work order | Opens HK-P08 Raise Work Order | HK-P08 |
| Set out of order | Opens HK-P10 OOO / OOS Entry | HK-P10 |
| Save draft | Saves progress without a result | stays on screen (show after-state) |
| Print report | Produces HK-O06 Inspection report | HK-O06 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P07 | Fail Inspection – Rework | Pop-up | Send the room back to the attendant with the failed items |
| HK-P08 | Raise Work Order | Pop-up | Create an engineering work order from housekeeping |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Checklist (HKS-08), task, room |
| Writes | Inspection, inspection lines, photos, room status, task result |
| Sends to | FD boards, HM app (rework), MT (work order), HK-R03 |

**Pop-up HK-P07 – Fail Inspection – Rework** (build as a `:target` modal inside `housekeeping/hk-09-room-inspection.html`). Send a room back to the same (or another) attendant with the items to fix.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Failed items | Display | A | Items marked Fail with photos | From HK-09 |
| Rework by | Lookup | M | Same attendant by default; another attendant on duty | Original attendant |
| Priority | Radio | M | Normal, Rush | Rush when an arrival is waiting |
| Note | Text area | O | Shown on the attendant's phone | — |

| Button | What happens | Goes to |
|---|---|---|
| Send | Task status Failed – rework; room stays Dirty; attendant notified with photos; room returns to HK-08 after rework | HK-08 |
| Cancel | Back to HK-09 | HK-09 |

**Pop-up HK-P08 – Raise Work Order** (build as a `:target` modal inside `housekeeping/hk-09-room-inspection.html`; also opened from HK-02, HK-03, HK-15). Report a repair need to Engineering from housekeeping (inspection, room detail, board).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room / location | Display / Lookup | M | Room pre-filled; or a public area from HKS-07 | Current room |
| Category | Dropdown | M | Categories from MTS (electrical, plumbing, AC, carpentry, TV / IT, furniture, painting, civil, pest) | — |
| Problem | Dropdown + Text | M | Problem codes of the category; free text | — |
| Priority | Radio | M | Low, Normal, High, Emergency | Normal |
| Photo | Photo | O | Up to 3 photos | — |
| Room usable? | Radio | M | Yes (guest can stay / room can be sold), No – needs out of order | Yes |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Creates the work order in Engineering (MT-03) with status Open; when Room usable = No opens HK-P10 OOO / OOS Entry | MT-03, HK-P10 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-09. Record evidence. Mark Done. Only then start the next screen.**

##### HK-10 – Room Discrepancies
- **File:** `housekeeping/hk-10-room-discrepancies.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Discrepancies
- **Purpose:** Compare the housekeeping check with the front desk status and resolve differences: sleeper, skipper, and person count differences.
- **Used by:** Floor Supervisor, Executive Housekeeper, Front Desk Agent, Front Office Manager
- **Opened from:** Menu: Discrepancies; HK-01
- **Leads to:** HK-X04, HK-P09, HK-O04, HK-03
- **Specification:** Functional Specification section 5 › HK-10 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | Business date or past dates | Business date |
| Type | Multi-select | O | Sleep (FO occupied, HK vacant), Skip (FO vacant/departed, HK occupied), Person count, Status mismatch | All |
| State | Dropdown | O | Open, Resolved | Open |

*Columns*

| Item | What it shows / does |
|---|---|
| Room | Room number and type |
| Front office says | Occupancy, guest, pax, departure |
| Housekeeping says | Occupancy found (vacant / occupied / luggage only), persons seen, checked by and time |
| Type | Sleep, Skip, Person count, Status mismatch |
| Resolution | Text and who resolved |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run discrepancy check | Runs HK-X04 against the latest housekeeping occupancy check; new rows appear | HK-X04 |
| Resolve | Opens HK-P09 Resolve Discrepancy | HK-P09 |
| Email to front office | Sends HK-O04 Discrepancy report to the front desk distribution list | HK-O04 |
| Open room | Opens HK-03 Room Detail | HK-03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P09 | Resolve Discrepancy | Pop-up | Record how the difference was settled |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | FD occupancy, HK occupancy checks (HM), pax |
| Writes | Discrepancy records |
| Sends to | FD-06 Room Board (discrepancy icon), FD-32, FO Manager alert |

**Pop-up HK-P09 – Resolve Discrepancy** (build as a `:target` modal inside `housekeeping/hk-10-room-discrepancies.html`). Record how a discrepancy was settled.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Discrepancy | Display | A | Room, type, FO and HK data | — |
| Re-check result | Radio | M | Housekeeping error, Front office error, Guest left without check-out (skip), Guest stayed without record (sleeper), Extra person, Other | — |
| Action taken | Dropdown | M | FO status corrected, HK status corrected, Guest contacted, Charge posted for extra person, Security informed, Reported to manager | — |
| Note | Text area | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Resolve | Closes the discrepancy; corrected status flows to both boards; skips alert the FO manager for follow-up of the unpaid balance | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-10. Record evidence. Mark Done. Only then start the next screen.**

##### HK-11 – Out of Order / Out of Service
- **File:** `housekeeping/hk-11-out-of-order-out-of-service.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Out of Order
- **Purpose:** Rooms taken out of use for repair (out of order, removed from inventory) or briefly unavailable (out of service, still in inventory).
- **Used by:** Executive Housekeeper, Floor Supervisor, Chief Engineer, Front Office Manager (view), Revenue Manager (view)
- **Opened from:** Menu: Out of Order; HK-01
- **Leads to:** HK-P10, HK-P11, MT-03, HK-O05
- **Specification:** Functional Specification section 5 › HK-11 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Multi-select | O | Out of order, Out of service | All |
| State | Multi-select | O | Scheduled, Active, Returned, Cancelled | Scheduled, Active |
| Dates | Date range | O | Overlapping the range | Today onward |

*Columns*

| Item | What it shows / does |
|---|---|
| Room / type | Room and type |
| Type | OOO / OOS |
| From – to | Start and end date-time; nights |
| Reason | Reason code and note; linked work order and its status |
| Reservations affected | Assigned reservations in the period (must be moved before saving OOO) |
| Raised / approved by | Users and times |
| Lost room-nights | Calculated for OOO |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New OOO / OOS | Opens HK-P10 OOO / OOS Entry | HK-P10 |
| Edit | Opens HK-P10 for the record | HK-P10 |
| Return to service | Opens HK-P11 Return to Service | HK-P11 |
| Cancel record | Cancels a scheduled record (reason) | stays on screen (show after-state) |
| Open work order | Opens MT-03 Work Order Detail in Engineering | MT-03 |
| Print notice | Prints HK-O05 Out of order notice | HK-O05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P10 | OOO / OOS Entry | Pop-up | Take a room out of order or out of service |
| HK-P11 | Return to Service | Pop-up | Bring a room back after repair |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Rooms, reservations assigned (RS / FD), work orders (MT) |
| Writes | OOO / OOS records, room status |
| Sends to | Inventory and channels (RS / channel manager) for OOO, FD-06, MT, Revenue (lost room-nights) |

**Pop-up HK-P10 – OOO / OOS Entry** (build as a `:target` modal inside `housekeeping/hk-11-out-of-order-out-of-service.html`; also opened from HK-02, HK-03, HK-09, HK-16). Take a room out of order or out of service for a period.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room(s) | Lookup / Multi-select | M | Rooms; several rooms allowed for one project | From caller |
| Type | Radio | M | Out of order (removed from inventory and channels), Out of service (stays in inventory, not assigned) | Out of service |
| From date-time | Date-time | M | Not before now (business date) | Now |
| To date-time | Date-time | M | After from; OOO longer than the HKS setting (default 3 nights) needs approval | Next day 12:00 |
| Reason | Dropdown | M | Reason codes: Repair, Renovation, Deep cleaning, Pest control, Painting, Water leakage, Electrical, Show room, Management hold, Other | — |
| Work order | Lookup | O | Open work orders of the room; or create one | — |
| Return status | Dropdown | M | Status when returned: Dirty, Clean, Inspected | Dirty |
| Note | Text area | O | — | — |
| Reservations affected | Display | A | Reservations assigned to the room in the period; OOO cannot be saved until they are moved (opens FD-09 or RS-09) | Calculated |
| Availability check | Display | A | Warns when OOO makes a date oversold for the room type | Calculated |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the record (Scheduled / Active); for OOO reduces inventory and sends availability to channels (HK-X06); approval request when above limit (DA-03 approvals inbox) | HK-X06, DA-03 |
| Move reservations | Opens FD-09 Room Move or RS-09 Room Assignment for the affected reservation | FD-09, RS-09 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HK-P11 – Return to Service** (build as a `:target` modal inside `housekeeping/hk-11-out-of-order-out-of-service.html`). Bring a room back into use after the work is finished.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room / record | Display | A | Room, type, period, reason, work order status | — |
| Work order closed | Display | A | Must be Completed or Closed unless the user has override permission | From MT |
| Return status | Dropdown | M | Dirty, Clean, Inspected | From record |
| Actual end | Date-time | A | Now | Now |
| Note | Text area | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Return | Ends the record, sets the room status, adds inventory back and updates channels (HK-X06) | HK-X06 |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-11. Record evidence. Mark Done. Only then start the next screen.**

##### HK-12 – Guest Service Status
- **File:** `housekeeping/hk-12-guest-service-status.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Guest Service
- **Purpose:** Rooms with do not disturb, make-up room requests, refused service, green choice (no service), and the follow-up of rooms not serviced.
- **Used by:** Floor Supervisor, Executive Housekeeper, Front Desk Agent (view)
- **Opened from:** Menu: Guest Service; HK-01
- **Leads to:** HK-P12, HK-03
- **Specification:** Functional Specification section 5 › HK-12 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Flag | Multi-select | O | DND, Make-up room, Refused service, Service later (time), Green choice, Sleeping, Double lock | All |
| Section | Multi-select | O | — | User's sections |

*Columns*

| Item | What it shows / does |
|---|---|
| Room / guest | Room, guest name (permission), VIP |
| Flag | Flag and since when; set by (attendant, guest by phone, front desk, door sensor) |
| Service later at | Time requested by the guest |
| Attempts | Number of attempts and times |
| Follow-up | Due time of the welfare check (DND longer than the HKS limit, default 14:00 or 24 h) and outcome |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Set flag | Opens HK-P12 Service Status Entry | HK-P12 |
| Clear flag | Clears the flag (reason) | stays on screen (show after-state) |
| Welfare check done | Records that the duty manager / security checked the room (required for DND over the limit) | stays on screen (show after-state) |
| Open room | Opens HK-03 Room Detail | HK-03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P12 | Service Status Entry | Pop-up | Set DND, make-up room, refused service, service later, green choice |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Flags from HM app, FD, door sensor (optional) |
| Writes | Service status flags, attempts, welfare checks |
| Sends to | HK-02, HM app, Duty Manager alert (HK-X10) |

**Pop-up HK-P12 – Service Status Entry** (build as a `:target` modal inside `housekeeping/hk-12-guest-service-status.html`). Set or change a guest service status on a room.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Lookup | M | Occupied rooms | — |
| Status | Radio | M | DND, Make-up room, Refused service, Service later, Green choice (no service today, reward from HKS), No status | — |
| Service later time | Time | C | Required for Service later | — |
| Source | Dropdown | M | Guest call, Door sign, Attendant, Front desk, Sensor | Attendant |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Updates the room flag; task line becomes Paused / Skipped / Due at time; green choice posts the reward (points or F&B voucher) when set in HKS | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-12. Record evidence. Mark Done. Only then start the next screen.**

##### HK-13 – Turndown Service
- **File:** `housekeeping/hk-13-turndown-service.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Guest Service
- **Purpose:** Evening turndown list: rooms eligible (VIP, suites, guest request, rate plan) with status and who did them.
- **Used by:** Assistant Housekeeper (evening), Turndown Attendant (mobile)
- **Opened from:** Menu: Guest Service
- **Leads to:** HKS-09, HK-P18, HK-O02
- **Specification:** Functional Specification section 5 › HK-13 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Room / guest | Room, guest, VIP, pax |
| Eligible because | VIP level, room type, rate plan, guest request |
| Amenity | Turndown amenity (chocolate, water, slippers, breakfast card) from HKS-09 |
| Status | Required, Not required, Done, Refused, DND |
| Attendant / time | Who and when |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Generate list | Builds today's turndown list from eligibility rules (HKS-09) | HKS-09 |
| Assign | Opens HK-P18 Reassign Attendant for the selected rooms | HK-P18 |
| Mark done / refused | Updates the line | stays on screen (show after-state) |
| Print sheet | Prints HK-O02 Turndown sheet | HK-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | In-house guests, VIP, rate plans, eligibility (HKS-09) |
| Writes | Turndown lines |
| Sends to | HKS-09, HK-P18, HK-O02 |

➡ **Run the Screen Gate (A5) for HK-13. Record evidence. Mark Done. Only then start the next screen.**

##### HK-14 – Queue Rooms & Priority
- **File:** `housekeeping/hk-14-queue-rooms-and-priority.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Guest Service
- **Purpose:** Arrivals waiting for a room and rooms marked for priority cleaning; the shared view with the front desk queue.
- **Used by:** Floor Supervisor, Executive Housekeeper, Front Desk Agent
- **Opened from:** Menu: Guest Service; HK-01
- **Leads to:** HK-09, HK-X05
- **Specification:** Functional Specification section 5 › HK-14 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Guest / reservation | Guest, reservation no., room type, VIP, in lobby since (from FD-02 queue) |
| Room | Assigned room or rooms of the type that will be ready first |
| Room status / attendant | Current status, attendant, expected ready time |
| Waiting time | Minutes since the guest was queued; amber at 15, red at 30 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Rush clean | Sets Rush on the room; attendant gets a mobile alert; room moves to top of the task list | stays on screen (show after-state) |
| Suggest room | Shows the room of the requested type with the earliest ready time | stays on screen (show after-state) |
| Inspect now | Opens HK-09 Room Inspection | HK-09 |
| Notify front desk | Sends room-ready to the front desk (HK-X05) and the guest by SMS / WhatsApp when set | HK-X05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | FD queue (FD-02), room status, tasks |
| Writes | Rush flags |
| Sends to | FD-02, HM app, guest message |

➡ **Run the Screen Gate (A5) for HK-14. Record evidence. Mark Done. Only then start the next screen.**

##### HK-15 – Public Area Cleaning
- **File:** `housekeeping/hk-15-public-area-cleaning.html`
- **Type:** Board  ·  **In sidebar:** Yes – Housekeeping › Public Areas
- **Purpose:** Schedule and check cleaning of lobby, restaurants, corridors, washrooms, lifts, gym, pool deck and back-of-house areas.
- **Used by:** Executive Housekeeper, Floor Supervisor, PA Attendant (mobile)
- **Opened from:** Menu: Public Areas
- **Leads to:** HK-P13, HK-O07, HK-P08
- **Layout:** Timeline board: areas as rows, hours as columns; scheduled tasks as blocks coloured by status.
- **Specification:** Functional Specification section 5 › HK-15 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | — | Business date |
| Area group | Multi-select | O | Front of house, Back of house, F&B, Washrooms, Outdoor | All |

*Task block*

| Item | What it shows / does |
|---|---|
| Area | Area from HKS-07 with location and frequency |
| Task | Task from HKS-07 (e.g. lobby floor mopping, washroom check) |
| Due time | Scheduled time; frequency (hourly, every 2 h, daily, weekly) |
| Assigned to | PA attendant |
| Status | Due, Done, Late, Missed, Skipped (event in area) |
| Checklist result | Items done, photo, signature on the washroom check sheet (digital) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add task | Opens HK-P13 PA Task Entry | HK-P13 |
| Mark done | Records completion (time, who, photo) | stays on screen (show after-state) |
| Reassign | Changes the attendant | stays on screen (show after-state) |
| Print checklists | Prints HK-O07 Public area checklist | HK-O07 |
| Raise work order | Opens HK-P08 Raise Work Order for the area | HK-P08 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P13 | PA Task Entry | Pop-up | Add a one-off or extra public area task |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | PA areas and schedules (HKS-07), roster |
| Writes | PA task records |
| Sends to | HM app (PA attendant), HK-R08 |

**Pop-up HK-P13 – PA Task Entry** (build as a `:target` modal inside `housekeeping/hk-15-public-area-cleaning.html`). Add a one-off public area task (spillage, event clean-up, VIP walk-through).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Area | Lookup | M | PA areas | — |
| Task | Dropdown + Text | M | Task list or free text | — |
| Due by | Date-time | M | — | Now + 30 min |
| Assigned to | Lookup | M | PA attendants on duty | — |
| Priority | Radio | M | Normal, Urgent | Normal |

| Button | What happens | Goes to |
|---|---|---|
| Save | Adds the task to HK-15 and the attendant's phone | HK-15 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-15. Record evidence. Mark Done. Only then start the next screen.**

##### HK-16 – Deep Cleaning & Projects
- **File:** `housekeeping/hk-16-deep-cleaning-and-projects.html`
- **Type:** Planner  ·  **In sidebar:** Yes – Housekeeping › Deep Cleaning
- **Purpose:** Plan periodic deep cleaning of rooms (mattress turning, carpet shampoo, curtain wash, chandelier, grout) and room projects, and track completion.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Deep Cleaning
- **Leads to:** HK-P14, HK-04, HK-P10
- **Specification:** Functional Specification section 5 › HK-16 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Room / area | Room or area |
| Job | Job from the rotation list (HKS-06) with frequency (e.g. every 90 days) |
| Last done / next due | Dates; overdue in red |
| Planned date | Date chosen; only on low-occupancy dates when the room is vacant |
| Needs OOS | Whether the room must be out of service while the job is done (and hours) |
| Status | Due, Planned, In progress, Done, Skipped |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Plan | Opens HK-P14 Deep Clean Plan for the selected rooms | HK-P14 |
| Add to today's allocation | Adds planned jobs to HK-04 as Deep clean tasks | HK-04 |
| Mark done | Records the date, who and minutes; next due date recalculates | stays on screen (show after-state) |
| Set out of service | Opens HK-P10 OOO / OOS Entry for the job period | HK-P10 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P14 | Deep Clean Plan | Pop-up | Plan deep-clean jobs on dates |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Rotation list (HKS-06), forecast occupancy |
| Writes | Deep-clean plan and history |
| Sends to | HK-04, HK-R09 |

**Pop-up HK-P14 – Deep Clean Plan** (build as a `:target` modal inside `housekeeping/hk-16-deep-cleaning-and-projects.html`). Choose dates and staff for deep-clean jobs.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rooms / jobs | Display | A | Selected rooms and jobs | — |
| Date | Date | M | Forecast occupancy shown per date | Next low-occupancy date |
| Team | Multi-select | O | Attendants or contractor | — |
| Out of service hours | Number | O | Hours the room is OOS | From job |

| Button | What happens | Goes to |
|---|---|---|
| Save plan | Plans the jobs; HK-04 adds them on that date | HK-04 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-16. Record evidence. Mark Done. Only then start the next screen.**

##### HK-17 – Housekeeping Requests
- **File:** `housekeeping/hk-17-housekeeping-requests.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Requests
- **Purpose:** Guest requests delivered by housekeeping (extra towels, pillows, baby cot, iron, toiletries, room freshening) with the time limit and who delivered.
- **Used by:** Floor Supervisor, Executive Housekeeper, Front Desk Agent (create), Room Attendant (mobile)
- **Opened from:** Menu: Requests; HK-01
- **Leads to:** FD-P20, HK-P15, FD-X02, FD-X06, HK-03
- **Specification:** Functional Specification section 5 › HK-17 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Status | Multi-select | O | Open, Assigned, In progress, Delivered, Cancelled, Escalated | Open, Assigned, In progress, Escalated |
| Type | Multi-select | O | Request types of department Housekeeping (FDS-17) | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Request no. | RQ-… from FD-11 or created here |
| Room / guest | Room, guest, VIP |
| Item / service | Type, quantity, chargeable (with price) |
| Due by | Time limit from FDS-17 (e.g. 15 minutes); minutes left |
| Assigned to | Attendant / houseman |
| Status | Open, Assigned, In progress, Delivered, Cancelled, Escalated |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New request | Opens FD-P20 Request / Complaint Entry with department Housekeeping | FD-P20 |
| Assign | Opens HK-P15 Request Assignment | HK-P15 |
| Mark delivered | Closes the request; chargeable items post to the folio through FD-X02 Charge posting | FD-X02 |
| Escalate | Escalates to the next level (also automatic by FD-X06 Request escalation timer) | FD-X06 |
| Open room | Opens HK-03 Room Detail | HK-03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P15 | Request Assignment | Pop-up | Assign a request to a person |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Requests (FD-11), types and SLA (FDS-17) |
| Writes | Assignment, delivery, charge |
| Sends to | FD-11, HM app, folio (FD-08) |

**Pop-up HK-P15 – Request Assignment** (build as a `:target` modal inside `housekeeping/hk-17-housekeeping-requests.html`). Assign a housekeeping request to a person.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Request | Display | A | Room, item, due by | — |
| Assign to | Lookup | M | Staff on duty in the room's section first | Section attendant |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Assign | Status Assigned; mobile notification to the person | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-17. Record evidence. Mark Done. Only then start the next screen.**

##### HK-18 – Occupancy & Staffing Forecast
- **File:** `housekeeping/hk-18-occupancy-and-staffing-forecast.html`
- **Type:** Report / Planner  ·  **In sidebar:** Yes – Housekeeping › Planning
- **Purpose:** Forecast of departures, stayovers and arrivals for the next 14 days and the attendants needed per day, for roster planning.
- **Used by:** Executive Housekeeper, GM (view)
- **Opened from:** Menu: Planning
- **Leads to:** HK-07, HK-R10
- **Specification:** Functional Specification section 5 › HK-18 – build every line.

*Columns (per day)*

| Item | What it shows / does |
|---|---|
| Date | Next 14 days |
| Departures / stayovers / arrivals | From reservations on the books |
| Credits needed | Departures × departure credits + stayovers × stayover credits (+ deep clean planned) |
| Attendants needed | Credits needed ÷ maximum credits per attendant, rounded up |
| Attendants rostered | From HK-07; gap shown in red |
| Events | Groups, VIPs, banquets that need extra PA staff |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open roster | Opens HK-07 Duty Roster for that week | HK-07 |
| Export | Excel / PDF (HK-R10) | HK-R10 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date; Departures / stayovers / arrivals; Credits needed; Attendants needed; Attendants rostered; Events |
| Writes | Nothing (view only) |
| Sends to | HK-07, HK-R10 |

➡ **Run the Screen Gate (A5) for HK-18. Record evidence. Mark Done. Only then start the next screen.**

##### HK-19 – Log Book & Handover
- **File:** `housekeeping/hk-19-log-book-and-handover.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Log Book
- **Purpose:** Shift log of events and instructions, handed over between shifts and read by the next supervisor.
- **Used by:** Floor Supervisor, Executive Housekeeper, Assistant Housekeeper
- **Opened from:** Menu: Log Book; HK-01
- **Leads to:** HK-P16
- **Specification:** Functional Specification section 5 › HK-19 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Date / time / shift | When written |
| Category | Instruction, Incident, Guest feedback, Maintenance, Staff, Lost key, Other (HKS-11) |
| Room / area | Optional link |
| Entry | Text and attachments |
| Follow-up | Owner and due time; done / open |
| Read by | Users who acknowledged the entry |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New entry | Opens HK-P16 Log Entry | HK-P16 |
| Acknowledge | Marks as read by the user (required at shift start for pinned entries) | stays on screen (show after-state) |
| Close follow-up | Marks the follow-up done with note | stays on screen (show after-state) |
| Print handover | Prints the shift handover | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P16 | Log Entry | Pop-up | Write a log or handover entry |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date / time / shift; Category; Room / area; Entry; Follow-up; Read by |
| Writes | Nothing (view only) |
| Sends to | HK-P16 |

**Pop-up HK-P16 – Log Entry** (build as a `:target` modal inside `housekeeping/hk-19-log-book-and-handover.html`; also opened from HK-03). Write a log or handover entry.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Category | Dropdown | M | Log categories (HKS-11) | Instruction |
| Room / area | Lookup | O | — | — |
| Entry | Text area | M | Up to 2,000 characters | — |
| Attachment | File / photo | O | Up to 5 files | — |
| Pin to dashboard | Checkbox | O | Shows on HK-01 until unpinned | Off |
| Follow-up owner / due | Lookup / Date-time | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the entry; pinned entries show on HK-01 | HK-01 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-19. Record evidence. Mark Done. Only then start the next screen.**

##### HK-20 – Attendant Productivity
- **File:** `housekeeping/hk-20-attendant-productivity.html`
- **Type:** Analysis  ·  **In sidebar:** Yes – Housekeeping › Reports
- **Purpose:** Productivity and quality of each attendant: rooms and credits per shift, minutes per room, inspection scores and rework.
- **Used by:** Executive Housekeeper, GM (view)
- **Opened from:** Menu: Reports; HK-21
- **Leads to:** HK-05, HK-R02
- **Specification:** Functional Specification section 5 › HK-20 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Date range | M | — | This month |
| Attendant / section | Multi-select | O | — | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Attendant | Name, section |
| Shifts worked | Count |
| Rooms / credits | Total and per shift, by task type |
| Average minutes | Per task type vs standard |
| Inspection | Average score, failed inspections, rework % |
| Requests | Delivered within time % |
| Supplies | Linen and amenities used per room vs standard |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open attendant | Opens HK-05 Task Sheets filtered by the attendant and period | HK-05 |
| Export | Excel / PDF (HK-R02) | HK-R02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Attendant; Shifts worked; Rooms / credits; Average minutes; Inspection; Requests; Supplies |
| Writes | Nothing (view only) |
| Sends to | HK-05, HK-R02 |

➡ **Run the Screen Gate (A5) for HK-20. Record evidence. Mark Done. Only then start the next screen.**

##### HK-21 – Housekeeping Reports
- **File:** `housekeeping/hk-21-housekeeping-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Housekeeping › Reports
- **Purpose:** All housekeeping reports with filters, print, export and scheduled email.
- **Used by:** Executive Housekeeper, Floor Supervisor (operational), GM
- **Opened from:** Menu: Reports; HK-01
- **Leads to:** AN-P02, HK-20
- **Specification:** Functional Specification section 5 › HK-21 – build every line.

*Report list*

| Item | What it shows / does |
|---|---|
| Report | Each report HK-R01 to HK-R13 with description and last run |
| Filters | Date range, section, floor, room type, attendant, status (per report) |
| Output | Screen, PDF, Excel, email; schedule (daily / weekly / monthly) to a distribution list |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Shows the report on screen | stays on screen (show after-state) |
| Export | PDF / Excel | stays on screen (show after-state) |
| Schedule | Opens AN-P02 Report Schedule in Analytics & Reports | AN-P02 |
| Productivity | Opens HK-20 Attendant Productivity | HK-20 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Report; Filters; Output |
| Writes | Nothing (view only) |
| Sends to | AN-P02, HK-20 |

➡ **Run the Screen Gate (A5) for HK-21. Record evidence. Mark Done. Only then start the next screen.**

##### HK-22 – Key Control
- **File:** `housekeeping/hk-22-key-control.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Log Book
- **Purpose:** Issue and return of floor master keys and section keys to attendants and supervisors, with lost-key handling.
- **Used by:** Floor Supervisor, Executive Housekeeper, Security (view)
- **Opened from:** Menu: Log Book
- **Leads to:** HK-P17, HK-R12
- **Specification:** Functional Specification section 5 › HK-22 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Key | Key / key-card number, type (floor master, section master, store key), floors it opens |
| Issued to | Staff, time out, shift |
| Returned | Time back; not returned at shift end in red |
| Signature | Digital signature at issue and return |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Issue / return | Opens HK-P17 Key Issue / Return | HK-P17 |
| Report lost key | Records a lost key; alerts Security and the Executive Housekeeper; door lock re-keying request to Engineering (MT) | stays on screen (show after-state) |
| Print log | Prints the key control log (HK-R12) | HK-R12 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HK-P17 | Key Issue / Return | Pop-up | Record a key issued or returned |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Key; Issued to; Returned; Signature |
| Writes | Nothing (view only) |
| Sends to | HK-P17, HK-R12 |

**Pop-up HK-P17 – Key Issue / Return** (build as a `:target` modal inside `housekeeping/hk-22-key-control.html`). Record a key issued to or returned by a person.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Key | Lookup / Scan | M | Key list (HKS-12) | — |
| Action | Radio | M | Issue, Return | Issue |
| Staff | Lookup | M | Staff on duty | — |
| Signature | Signature | M | Staff signs on tablet | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Records the movement with time | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HK-22. Record evidence. Mark Done. Only then start the next screen.**

##### HK-23 – VIP & Special Preparations
- **File:** `housekeeping/hk-23-vip-and-special-preparations.html`
- **Type:** List  ·  **In sidebar:** Yes – Housekeeping › Guest Service
- **Purpose:** Arrivals and in-house guests that need special room preparation: VIP amenities, preferences, celebrations, extra bed, baby cot, accessibility items.
- **Used by:** Executive Housekeeper, Floor Supervisor
- **Opened from:** Menu: Guest Service; HK-01
- **Leads to:** HK-09, LN-P02
- **Specification:** Functional Specification section 5 › HK-23 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | Arrival date | Business date |
| Type | Multi-select | O | VIP amenity, Preference, Celebration, Extra bed / cot, Accessibility, Allergy-free room | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Guest / room / ETA | Guest, room, arrival time |
| VIP level | VIP level from the reservation |
| Preparation | Items from the VIP amenity standard (HKS-09) and preferences (feather-free pillow, extra blanket, firm pillow) |
| Requested by | Reservation, front desk, sales, GM |
| Status | To prepare, Prepared, Checked by supervisor |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Mark prepared | Records who prepared and when; amenity items are issued from LN (Linen & Amenities) | stays on screen (show after-state) |
| Supervisor check | Opens HK-09 Room Inspection with inspection type VIP check | HK-09 |
| Issue amenities | Opens LN-P02 Amenity Issue in Linen & Amenities | LN-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Reservations (VIP, preferences, requests), VIP amenity standards (HKS-09) |
| Writes | Preparation status |
| Sends to | FD-02 Arrivals (room prepared icon), LN |

➡ **Run the Screen Gate (A5) for HK-23. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Start of day: plan and publish task sheets** – screen path: HK-01 → HK-07 → HK-04 → HK-P04 / HK-P05 → HK-P06 → HK-05 → HK-06
1. At the start of the morning shift the Executive Housekeeper opens HK-01; the night audit has already set occupied rooms to Occupied Dirty (HK-X02) and marked linen changes due (HK-X07).
2. Staff on duty are checked in HK-07 Duty Roster; absentees are marked.
3. In HK-04 Room Allocation the Executive Housekeeper runs Auto-allocate; HK-X03 decides each room's task type and credits and balances attendants by section.
4. The plan is reviewed: departures with arrivals today and VIP rooms come first; credits above the maximum are moved by drag and drop or HK-P05.
5. Publish (HK-P06) sends each attendant's list to the mobile app (HM) and, if chosen, prints HK-O01.
6. Supervisors follow progress on HK-05 and HK-01 during the shift.

**F2. Departure room: from check-out to ready room** – screen path: FD-15 → HK-02 → HM → HK-08 → HK-09 → HK-P07 / HK-P08 → HK-14
1. The guest checks out at the front desk (FD-15); the room becomes Vacant Dirty and moves to the top of the attendant's list when an arrival is waiting.
2. The attendant opens the room on the phone, taps Start (Under cleaning), counts the minibar and records laundry or found items if any.
3. The attendant cleans using the task checklist, records linen and amenities used, and taps Finish (Vacant Clean).
4. The room appears in HK-08 Inspection Queue; arrivals and VIPs first.
5. The supervisor inspects in HK-09: if passed, Release room makes it Vacant Inspected and the front desk is alerted when a guest is queued (HK-X05).
6. If failed, HK-P07 sends it back to the attendant with photos; after rework it returns to the queue.
7. If a repair is needed, HK-P08 raises a work order; if the room cannot be sold, HK-P10 sets it out of order.

**F3. Stayover room service** – screen path: HK-06 → HM → HK-12 → HK-P12 → HK-X10
1. Occupied rooms appear on task sheets as Stayover; linen change is shown when due (every N nights from HKS-05) or on guest request.
2. The attendant knocks; if DND is shown or the guest is in the room, the task is Paused and the time is recorded; the attendant tries again later.
3. If the guest refuses service, the attendant records Refused service and the reason; the supervisor is informed.
4. When the guest chose green choice (no service), the task is skipped and the reward posts automatically (setting).
5. After service the room becomes Occupied Clean; spot inspections follow HKS-08 rules.

**F4. Room inspection and release** – screen path: HK-08 → HK-09 → HK-P07 → HK-P08 → HK-R03
1. A room cleaned by an attendant appears in HK-08 with its inspection rule (full, spot check or not required).
2. The supervisor opens HK-09; the checklist for the room type and task type loads from HKS-08.
3. Each item is marked Pass, Fail or N.A.; critical failures need a photo.
4. The score is calculated; the room passes when the score reaches the pass mark and no critical item failed.
5. Passed rooms are released (Vacant Inspected); the front desk sees them as ready.
6. Failed rooms go back for rework; repeated failures show on the attendant's productivity (HK-20).

**F5. Room discrepancy with the front desk** – screen path: HM → HK-X04 → HK-10 → HK-P09 → HK-O04
1. Twice a day (setting) attendants record what they find in each room on the phone: occupied, vacant, luggage only, persons seen.
2. HK-X04 compares this with the front desk status and creates discrepancies: Sleep (FO occupied, HK vacant), Skip (FO vacant or departed, HK occupied), Person count.
3. The front desk and housekeeping check the room again and record the outcome in HK-P09.
4. A skip (guest left without paying) alerts the Front Office Manager to follow the unpaid balance; a sleeper is checked against the reservation.
5. The discrepancy report (HK-O04) is emailed to the front office at the end of each check.

**F6. Out of order and out of service** – screen path: HK-02 / HK-09 → HK-P10 → DA-03 → HK-X06 → MT-03 → HK-P11
1. A supervisor or engineer opens HK-P10 from the board, room detail, inspection or work order.
2. For out of order, rooms with assigned reservations in the period must be moved first (FD-09 / RS-09); the system warns if the room type becomes oversold.
3. OOO longer than the limit goes to the approvals inbox (DA-03).
4. At the start time HK-X06 removes the room from inventory and channels (OOO) or blocks assignment (OOS).
5. Engineering works the linked work order; when it is completed the room is returned through HK-P11 with the return status (normally Dirty for cleaning before sale).

**F7. Queue rooms and rush cleaning** – screen path: FD-P39 → HK-14 → HM → HK-09 → HK-X05 → FD-03
1. A guest arrives before the room is ready; the front desk adds the guest to the queue (FD-P39).
2. The queue shows on HK-14 and HK-01 with the waiting time; the supervisor sets Rush on the assigned room or the room of the type that will be ready first.
3. The attendant gets a phone alert and moves the room to the top.
4. After cleaning, the supervisor inspects immediately; on release HK-X05 alerts the front desk and, if set, sends the guest a room-ready message.

**F8. Housekeeping request delivery** – screen path: FD-P20 → HK-17 → HK-P15 → HM → FD-X06
1. A guest asks for an item or service; the front desk records it in FD-P20 with department Housekeeping, or a supervisor creates it on HK-17.
2. The request appears on HK-17 with the time limit from FDS-17; the supervisor assigns it (HK-P15) or the section attendant picks it on the phone.
3. The person delivers and marks it delivered; chargeable items post to the folio automatically.
4. If not delivered in time, FD-X06 escalates to the supervisor, then the Executive Housekeeper, then the duty manager.

**F9. Turndown service (evening)** – screen path: HK-13 → HK-P18 → HM → HK-O02
1. At 17:00 (setting) the evening supervisor generates the turndown list from eligibility rules (VIP levels, suites, rate plans, requests).
2. Rooms are assigned to turndown attendants; the sheet goes to the phones or is printed (HK-O02).
3. Each room is marked Done, Refused or DND; the amenity placed is recorded.

**F10. Public area cleaning** – screen path: HKS-07 → HK-15 → HK-P13 → HM → HK-R08
1. The PA schedule in HKS-07 creates the day's tasks for each area and time slot.
2. PA attendants see their tasks on the phone and mark them done with a photo for washrooms and lobby (setting).
3. Late or missed tasks turn amber / red on HK-15 and alert the supervisor; extra tasks (spills, events) are added with HK-P13.

**F11. Deep cleaning rotation** – screen path: HKS-06 → HK-16 → HK-P14 → HK-04 → HK-P10
1. Every room has deep-clean jobs with a frequency in HKS-06; HK-16 shows jobs due and overdue.
2. The Executive Housekeeper plans jobs on low-occupancy dates (HK-P14); rooms needing it are set out of service for the job hours.
3. On the planned date the jobs appear in HK-04 allocation; when done the next due date recalculates.

**F12. Shift handover and end of day** – screen path: HK-19 → HK-P16 → HK-22 → HK-P17 → HK-05
1. During the shift supervisors write log entries (HK-P16); pinned entries show on the dashboard.
2. Keys issued at the start of the shift are returned and recorded (HK-P17); a key not returned blocks closing the shift.
3. At the end of the shift task sheets are closed (HK-05); rooms not done are handed to the next shift.
4. The incoming supervisor acknowledges the handover entries.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Room housekeeping status lifecycle*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Vacant Dirty (VD) | Room is empty and needs cleaning (after check-out, night audit, or no-show) | Check-out, night audit, supervisor | Under cleaning, OOO, OOS |
| Under cleaning | Attendant started the task on the mobile app | Attendant (HM) | Vacant Clean, Vacant Dirty (paused) |
| Vacant Clean (VC) | Cleaned by the attendant, not yet inspected | Attendant | Vacant Inspected, Vacant Dirty (failed) |
| Vacant Inspected (VI) | Inspected and released; ready to sell and assign | Supervisor (HK-09) | Occupied, Vacant Dirty |
| Occupied Dirty (OD) | Guest in room; service due | Check-in, night audit | Occupied Clean |
| Occupied Clean (OC) | Guest in room; serviced today | Attendant | Occupied Dirty (next day), Vacant Dirty (check-out) |
| Out of Order (OOO) | Removed from inventory for repair | Executive Housekeeper / Engineering | Vacant Dirty / Clean / Inspected (return) |
| Out of Service (OOS) | Still in inventory but not assigned | Supervisor | Vacant Dirty / Clean / Inspected (return) |

*Task status lifecycle*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Not started | Room is on the attendant's list | Publish (HK-04) | In progress, Paused, Refused service, Skipped |
| In progress | Attendant tapped Start | Attendant | Done, Paused |
| Paused | DND, guest in room or service later | Attendant | In progress, Refused service |
| Done | Attendant tapped Finish | Attendant | Inspected – passed, Failed – rework |
| Failed – rework | Inspection failed; back to the attendant | Supervisor | In progress |
| Inspected – passed | Released | Supervisor | — |
| Refused service | Guest declined service today | Attendant / supervisor | — |
| Skipped | Removed by supervisor (green choice, OOO, moved) | Supervisor | — |

*Out of order / out of service record*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Scheduled | Saved with a future start | Supervisor / Engineering | Active, Cancelled |
| Active | Period started; room unavailable | HK-X06 | Returned |
| Returned | Room back in use | Return to service | — |
| Cancelled | Cancelled before start | Executive Housekeeper | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| HK-X01 | Room status sync | Every status change (HK, HM, FD) | Keeps one room status for all modules; pushes it to HK-02, FD-06, FD-32 and the mobile app within 5 seconds |
| HK-X02 | Night audit status update | Night audit (FD-21) | Sets occupied rooms to Occupied Dirty and keeps vacant clean rooms as set in HKS-02; marks no-show assigned rooms; starts the new day's list |
| HK-X03 | Credit calculator & allocation engine | Auto-allocate in HK-04 | Decides each room's task type (departure, stayover, touch-up, deep clean, linen change), credits and order; balances attendants by the rules |
| HK-X04 | Discrepancy detector | After the housekeeping occupancy check and on demand | Compares HK occupancy and persons with FD; creates Sleep, Skip and Person count records |
| HK-X05 | Room-ready notifier | Room becomes Inspected / Clean with a waiting arrival; rush set | Alerts the front desk (FD-X18 queue notifier), optional guest SMS / WhatsApp, and the attendant for rush |
| HK-X06 | OOO / OOS scheduler | Start and end time of each record | Starts and ends OOO / OOS automatically; changes inventory and sends availability to channels for OOO |
| HK-X07 | Linen-change cycle | Night audit | Marks rooms whose linen change is due today (every N nights, from HKS-05) and green-choice skips |
| HK-X08 | Housekeeping escalation timer | Every minute | Escalates requests, inspection waiting, rooms over standard time and VIP rooms not ready before ETA |
| HK-X09 | Audit logger | Every change | Writes who, what, when, device, old and new values |
| HK-X10 | DND welfare check timer | DND longer than the limit | Alerts the duty manager and security to do a welfare check; logs the result |

Build each output / report as a print-ready page in `housekeeping/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| HK-O01 | Attendant task sheet | Rooms in order with task, credits, guest info, linen change, supply counts, signature lines | Print (A4), mobile |
| HK-O02 | Turndown sheet | Evening rooms with amenity and status | Print, mobile |
| HK-O03 | Room status sheet | All rooms with status for outages and the morning check | Print, PDF |
| HK-O04 | Discrepancy report | Sleep, skip and person-count differences of the day | Email to FO, PDF |
| HK-O05 | Out of order notice | Room, period, reason, work order | Print / PDF |
| HK-O06 | Inspection report | Checklist result with photos and score | PDF, email |
| HK-O07 | Public area checklist | Area tasks with time slots and sign-off | Print, mobile |
| HK-R01 | Room status report | Every room with HK and FO status, attendant, times, flags | Date, floor, section, status · PDF / Excel |
| HK-R02 | Attendant productivity | Rooms, credits, minutes per room, inspection score, rework | Period, attendant, section |
| HK-R03 | Inspection scores & failures | Scores by attendant, room type and item; most failed items | Period, section |
| HK-R04 | Discrepancy history | Sleep / skip / person count with resolution | Period, type |
| HK-R05 | OOO / OOS history | Periods, reasons, lost room-nights, cost link to work orders | Period, reason, room |
| HK-R06 | Cleaning time analysis | Minutes by task type and room type vs standard | Period |
| HK-R07 | Housekeeping requests SLA | Requests by type, delivered in time %, escalations | Period, type |
| HK-R08 | Public area compliance | Tasks due vs done vs late by area | Period, area |
| HK-R09 | Deep cleaning due / overdue | Jobs due, overdue, done | Period |
| HK-R10 | Staffing forecast | HK-18 data: credits and attendants needed vs rostered | Next 14 / 30 days |
| HK-R11 | DND and refused service | Rooms not serviced, durations, welfare checks | Period |
| HK-R12 | Key control log | Key issues and returns, lost keys | Period, key |
| HK-R13 | Room history | Status changes, cleanings, inspections, maintenance per room | Room, period |

## Part H – Design audit and polish (client-ready)

Screenshot every page of the module (and the phone screens if any). Review lists together, forms together, modals together, dashboards together. Log issues in `docs/DESIGN_AUDIT.md`, fix them, re-screenshot.

- Same page header pattern on every screen; breadcrumbs correct; one primary action per area.
- Everything aligned to the existing spacing scale and grid; equal gaps; no element touching another; no oversized or empty-looking sections; KPI tiles equal height; tables use the width well.
- Numbers right-aligned with tabular figures; ₹ with Indian grouping (₹1,23,456.00); dates DD-MM-YYYY; times 24 h.
- Status always colour + icon + label from the existing styles.
- Tables: consistent row height, header, hover, sticky header for long lists, designed empty state.
- Modals: consistent widths, title, close link, footer buttons aligned; internal scroll if tall.
- Typography only from the existing scale; no text overflow; truncated text has a `title`.
- Focus visible; contrast AA; labels on every input; logical keyboard order.
- No horizontal scroll at 1280 px; usable at 1024 px; phone screens perfect at 390 px; print pages look like real documents.
- Consistent wording; no “Lorem”, “TODO” or placeholder text.

## Part I – Final deliverables and final gate

1. **`docs/HK_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/HK_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/HK_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/HK_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Housekeeping Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/HK_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| HK-01 | Housekeeping Dashboard | Main screen | housekeeping/hk-01-housekeeping-dashboard.html | Not started |  |
| HK-02 | Room Status Board | Main screen | housekeeping/hk-02-room-status-board.html | Not started |  |
| HK-02-1 | Tile view | Sub-screen | housekeeping/hk-02-room-status-board.html#hk-02-1 | Not started |  |
| HK-02-2 | List view | Sub-screen | housekeeping/hk-02-room-status-board.html#hk-02-2 | Not started |  |
| HK-02-3 | Floor plan view | Sub-screen | housekeeping/hk-02-room-status-board.html#hk-02-3 | Not started |  |
| HK-P01 | Change Room Status | Pop-up | housekeeping/hk-02-room-status-board.html#hk-p01 | Not started |  |
| HK-P02 | Bulk Status Change | Pop-up | housekeeping/hk-02-room-status-board.html#hk-p02 | Not started |  |
| HK-P03 | Room Condition / Hold | Pop-up | housekeeping/hk-02-room-status-board.html#hk-p03 | Not started |  |
| HK-P18 | Reassign Attendant | Pop-up | housekeeping/hk-02-room-status-board.html#hk-p18 | Not started |  |
| HK-03 | Room Detail | Main screen | housekeeping/hk-03-room-detail.html | Not started |  |
| HK-03-1 | Overview tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-1 | Not started |  |
| HK-03-2 | Status history tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-2 | Not started |  |
| HK-03-3 | Cleaning history tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-3 | Not started |  |
| HK-03-4 | Maintenance tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-4 | Not started |  |
| HK-03-5 | Notes & instructions tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-5 | Not started |  |
| HK-03-6 | Linked records tab | Sub-screen | housekeeping/hk-03-room-detail.html#hk-03-6 | Not started |  |
| HK-04 | Room Allocation | Main screen | housekeeping/hk-04-room-allocation.html | Not started |  |
| HK-P04 | Auto-allocate Rules | Pop-up | housekeeping/hk-04-room-allocation.html#hk-p04 | Not started |  |
| HK-P05 | Move Rooms Between Attendants | Pop-up | housekeeping/hk-04-room-allocation.html#hk-p05 | Not started |  |
| HK-P06 | Publish Task Sheets | Pop-up | housekeeping/hk-04-room-allocation.html#hk-p06 | Not started |  |
| HK-05 | Task Sheets | Main screen | housekeeping/hk-05-task-sheets.html | Not started |  |
| HK-06 | Task Sheet Detail | Main screen | housekeeping/hk-06-task-sheet-detail.html | Not started |  |
| HK-07 | Duty Roster | Main screen | housekeeping/hk-07-duty-roster.html | Not started |  |
| HK-08 | Inspection Queue | Main screen | housekeeping/hk-08-inspection-queue.html | Not started |  |
| HK-09 | Room Inspection | Main screen | housekeeping/hk-09-room-inspection.html | Not started |  |
| HK-P07 | Fail Inspection – Rework | Pop-up | housekeeping/hk-09-room-inspection.html#hk-p07 | Not started |  |
| HK-P08 | Raise Work Order | Pop-up | housekeeping/hk-09-room-inspection.html#hk-p08 | Not started |  |
| HK-10 | Room Discrepancies | Main screen | housekeeping/hk-10-room-discrepancies.html | Not started |  |
| HK-P09 | Resolve Discrepancy | Pop-up | housekeeping/hk-10-room-discrepancies.html#hk-p09 | Not started |  |
| HK-11 | Out of Order / Out of Service | Main screen | housekeeping/hk-11-out-of-order-out-of-service.html | Not started |  |
| HK-P10 | OOO / OOS Entry | Pop-up | housekeeping/hk-11-out-of-order-out-of-service.html#hk-p10 | Not started |  |
| HK-P11 | Return to Service | Pop-up | housekeeping/hk-11-out-of-order-out-of-service.html#hk-p11 | Not started |  |
| HK-12 | Guest Service Status | Main screen | housekeeping/hk-12-guest-service-status.html | Not started |  |
| HK-P12 | Service Status Entry | Pop-up | housekeeping/hk-12-guest-service-status.html#hk-p12 | Not started |  |
| HK-13 | Turndown Service | Main screen | housekeeping/hk-13-turndown-service.html | Not started |  |
| HK-14 | Queue Rooms & Priority | Main screen | housekeeping/hk-14-queue-rooms-and-priority.html | Not started |  |
| HK-15 | Public Area Cleaning | Main screen | housekeeping/hk-15-public-area-cleaning.html | Not started |  |
| HK-P13 | PA Task Entry | Pop-up | housekeeping/hk-15-public-area-cleaning.html#hk-p13 | Not started |  |
| HK-16 | Deep Cleaning & Projects | Main screen | housekeeping/hk-16-deep-cleaning-and-projects.html | Not started |  |
| HK-P14 | Deep Clean Plan | Pop-up | housekeeping/hk-16-deep-cleaning-and-projects.html#hk-p14 | Not started |  |
| HK-17 | Housekeeping Requests | Main screen | housekeeping/hk-17-housekeeping-requests.html | Not started |  |
| HK-P15 | Request Assignment | Pop-up | housekeeping/hk-17-housekeeping-requests.html#hk-p15 | Not started |  |
| HK-18 | Occupancy & Staffing Forecast | Main screen | housekeeping/hk-18-occupancy-and-staffing-forecast.html | Not started |  |
| HK-19 | Log Book & Handover | Main screen | housekeeping/hk-19-log-book-and-handover.html | Not started |  |
| HK-P16 | Log Entry | Pop-up | housekeeping/hk-19-log-book-and-handover.html#hk-p16 | Not started |  |
| HK-20 | Attendant Productivity | Main screen | housekeeping/hk-20-attendant-productivity.html | Not started |  |
| HK-21 | Housekeeping Reports | Main screen | housekeeping/hk-21-housekeeping-reports.html | Not started |  |
| HK-22 | Key Control | Main screen | housekeeping/hk-22-key-control.html | Not started |  |
| HK-P17 | Key Issue / Return | Pop-up | housekeeping/hk-22-key-control.html#hk-p17 | Not started |  |
| HK-23 | VIP & Special Preparations | Main screen | housekeeping/hk-23-vip-and-special-preparations.html | Not started |  |
| HK-X01 | Room status sync | Background process |  | Not started |  |
| HK-X02 | Night audit status update | Background process |  | Not started |  |
| HK-X03 | Credit calculator & allocation engine | Background process |  | Not started |  |
| HK-X04 | Discrepancy detector | Background process |  | Not started |  |
| HK-X05 | Room-ready notifier | Background process |  | Not started |  |
| HK-X06 | OOO / OOS scheduler | Background process |  | Not started |  |
| HK-X07 | Linen-change cycle | Background process |  | Not started |  |
| HK-X08 | Housekeeping escalation timer | Background process |  | Not started |  |
| HK-X09 | Audit logger | Background process |  | Not started |  |
| HK-X10 | DND welfare check timer | Background process |  | Not started |  |
| HK-O01 | Attendant task sheet | Output / report | housekeeping/print/hk-o01-attendant-task-sheet.html | Not started |  |
| HK-O02 | Turndown sheet | Output / report | housekeeping/print/hk-o02-turndown-sheet.html | Not started |  |
| HK-O03 | Room status sheet | Output / report | housekeeping/print/hk-o03-room-status-sheet.html | Not started |  |
| HK-O04 | Discrepancy report | Output / report | housekeeping/print/hk-o04-discrepancy-report.html | Not started |  |
| HK-O05 | Out of order notice | Output / report | housekeeping/print/hk-o05-out-of-order-notice.html | Not started |  |
| HK-O06 | Inspection report | Output / report | housekeeping/print/hk-o06-inspection-report.html | Not started |  |
| HK-O07 | Public area checklist | Output / report | housekeeping/print/hk-o07-public-area-checklist.html | Not started |  |
| HK-R01 | Room status report | Output / report | housekeeping/print/hk-r01-room-status-report.html | Not started |  |
| HK-R02 | Attendant productivity | Output / report | housekeeping/print/hk-r02-attendant-productivity.html | Not started |  |
| HK-R03 | Inspection scores & failures | Output / report | housekeeping/print/hk-r03-inspection-scores-and-failures.html | Not started |  |
| HK-R04 | Discrepancy history | Output / report | housekeeping/print/hk-r04-discrepancy-history.html | Not started |  |
| HK-R05 | OOO / OOS history | Output / report | housekeeping/print/hk-r05-ooo-oos-history.html | Not started |  |
| HK-R06 | Cleaning time analysis | Output / report | housekeeping/print/hk-r06-cleaning-time-analysis.html | Not started |  |
| HK-R07 | Housekeeping requests SLA | Output / report | housekeeping/print/hk-r07-housekeeping-requests-sla.html | Not started |  |
| HK-R08 | Public area compliance | Output / report | housekeeping/print/hk-r08-public-area-compliance.html | Not started |  |
| HK-R09 | Deep cleaning due / overdue | Output / report | housekeeping/print/hk-r09-deep-cleaning-due-overdue.html | Not started |  |
| HK-R10 | Staffing forecast | Output / report | housekeeping/print/hk-r10-staffing-forecast.html | Not started |  |
| HK-R11 | DND and refused service | Output / report | housekeeping/print/hk-r11-dnd-and-refused-service.html | Not started |  |
| HK-R12 | Key control log | Output / report | housekeeping/print/hk-r12-key-control-log.html | Not started |  |
| HK-R13 | Room history | Output / report | housekeeping/print/hk-r13-room-history.html | Not started |  |
