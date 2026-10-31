# Engineering & Maintenance Module (MT) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `MT-01_Engineering_and_Maintenance_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `MT-02_Engineering_and_Maintenance_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `MT-03_Engineering_and_Maintenance_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Engineering Setup (MTS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Engineering & Maintenance Module** – 14 main screens, 4 sub-screens (tabs / steps / panels), 7 pop-up windows, and static result states for 7 background processes and 12 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Engineering & Maintenance module: work orders from guests, housekeeping and every department; the engineering work queue and technician mobile screens; out-of-order room coordination; preventive (planned) maintenance of assets and guest rooms; the asset register with history; utility meter readings and energy; spare parts used; contractor jobs and annual maintenance contracts (AMC); statutory compliance (fire, lift, DG, pollution, electrical licences); shift log; and engineering reports.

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
4. Create **`docs/MT_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/MT_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Engineering & Maintenance Module build – HTML + CSS only, follow docs/MT_BUILD_INSTRUCTIONS.md and docs/MT_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/MT_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: WorkOrder, PMJob / RoomPM / MeterReading / ContractVisit / ComplianceItem / ShiftLog – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/MT_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `engineering-and-maintenance/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="MT-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="mt-p01" data-code="MT-P01">`, opened by `href="#mt-p01"` (or from another page `page.html#mt-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `engineering-and-maintenance/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | MT-01 | Open jobs, SLA, PM due, alerts |
| Work Queue | MT-02 | Board by trade / technician |
| Work Orders | MT-04 | All work orders; MT-03 detail |
| Preventive | MT-05 | PM calendar; MT-06 room PM |
| Assets | MT-07 | Asset register; MT-08 asset detail |
| Meters | MT-09 | Utility readings |
| Contracts | MT-10 | Contractor jobs and AMC |
| Compliance | MT-11 | Statutory register |
| Shift Log | MT-12 | Log and handover |
| Reports | MT-13 | Report library |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| HK-11 | MT-01 |
| HK-P10 | MT-06 |
| HK-P11 | MT-03 |
| MTS-P02 | MT-07 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Housekeeping (HK) / Mobile App (HM) | Work orders from inspection, rooms and areas (HK-P08, HM-P02); OOO return to service after completion. |
| Front Desk (FD) | Guest complaints routed to engineering (FD-11, FD-X09); room move when a room becomes unusable. |
| Restaurant POS / Kitchen / Banquets | Equipment breakdowns; banquet set-up technical needs. |
| Stores (ST) / Purchase (PR) | Spare part issues; purchase requests for parts and contractor services. |
| Engineering Setup (MTS) | Categories, problem codes, assets, PM schedules, technicians, SLAs, meters, compliance items. |
| Dashboards & Approvals (DA) | Approvals for contractor jobs, long OOO, high-cost jobs. |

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

##### MT-01 – Engineering Dashboard
- **File:** `engineering-and-maintenance/mt-01-engineering-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Engineering & Maintenance › Dashboard
- **Purpose:** Engineering position now.
- **Used by:** Chief Engineer, Shift Engineer, GM (view)
- **Opened from:** Menu: Dashboard
- **Leads to:** MT-02, MT-04, MT-05, MT-09, MT-11, MT-P01, HK-11
- **Specification:** Functional Specification section 5 › MT-01 – build every line.

*Tiles*

| Item | What it shows / does |
|---|---|
| Open work orders | By priority and trade; overdue against SLA in red |
| Guest complaints open | Work orders from guests with minutes open |
| Rooms out of order | Count, ending today, lost room-nights this month |
| PM due / overdue | This week; completion % this month |
| Technicians on duty | By trade, current job |
| Utilities today | Electricity, water, diesel vs yesterday and per occupied room |
| Compliance due | Items due in 30 days |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens MT-02, MT-04, MT-05, MT-09 or MT-11 filtered | MT-02, MT-04, MT-05, MT-09, MT-11 |
| New work order | Opens MT-P01 New Work Order | MT-P01 |
| Rooms out of order | Opens HK-11 Out of Order / Out of Service | HK-11 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Open work orders; Guest complaints open; Rooms out of order; PM due / overdue; Technicians on duty; Utilities today; Compliance due |
| Writes | Nothing (view only) |
| Sends to | MT-02, MT-04, MT-05, MT-09, MT-11, MT-P01, HK-11 |

➡ **Run the Screen Gate (A5) for MT-01. Record evidence. Mark Done. Only then start the next screen.**

##### MT-02 – Work Queue
- **File:** `engineering-and-maintenance/mt-02-work-queue.html`
- **Type:** Board  ·  **In sidebar:** Yes – Engineering & Maintenance › Work Queue
- **Purpose:** Open jobs as cards by status and trade; assign by drag and drop.
- **Used by:** Shift Engineer, Chief Engineer
- **Opened from:** Menu: Work Queue; MT-01
- **Leads to:** MT-03, MT-P02, MT-P01
- **Layout:** Columns: New, Assigned, In progress, On hold (parts / guest / contractor), Completed – to verify. Swimlanes by trade (toggle). Cards show priority, location, SLA countdown.
- **Specification:** Functional Specification section 5 › MT-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Trade | Multi-select | O | Electrical, Plumbing, HVAC, Carpentry, Civil / painting, IT / TV, Kitchen equipment, Laundry equipment, Lifts, Fire & safety, Pest | All |
| Location type | Multi-select | O | Guest room, Public area, Back of house, Kitchen, Plant room | All |
| Priority | Multi-select | O | — | All |

*Card*

| Item | What it shows / does |
|---|---|
| WO no. / title |  |
| Location | Room / area; room status and guest in room icon |
| Priority / SLA | Countdown to response and to completion |
| Technician | Assigned person |
| Source | Guest complaint, Housekeeping, Department, PM, Inspection |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drag card | Changes status or assigns to a technician (drop on a name) | stays on screen (show after-state) |
| Open | Opens MT-03 Work Order Detail | MT-03 |
| Assign | Opens MT-P02 Assign Technician | MT-P02 |
| New work order | Opens MT-P01 New Work Order | MT-P01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-P01 | New Work Order | Pop-up | Create a work order |
| MT-P02 | Assign Technician | Pop-up | Assign or reassign |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: WO no. / title; Location; Priority / SLA; Technician; Source |
| Writes | Nothing (view only) |
| Sends to | MT-03, MT-P02, MT-P01 |

**Pop-up MT-P01 – New Work Order** (build as a `:target` modal inside `engineering-and-maintenance/mt-02-work-queue.html`; also opened from MT-01, MT-04, MT-14, MT-08). Create a work order (same fields as HK-P08 and HM-P02 from housekeeping).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| WO no. | Auto | A | WO-YYYYMMDD-nnn | Generated |
| Location type | Radio | M | Guest room, Public area, Back of house, Asset | Guest room |
| Room / area / asset | Lookup | M | Rooms (RSS-04), areas (MTS), assets (MT-07) | — |
| Category / trade | Dropdown | M | MTS categories | — |
| Problem code | Dropdown | M | Problem codes of the category (e.g. AC not cooling, Tap leaking, TV no signal, Door lock battery) | — |
| Description | Text area | M | — | — |
| Priority | Radio | M | Emergency, High, Normal, Low; guest-occupied room complaints default High | From problem code |
| Source | Dropdown | M | Guest complaint, Housekeeping, Front desk, F&B, Security, PM, Inspection, Self | — |
| Guest request link | Lookup | O | FD-11 request (when from a guest) | — |
| Photos | Photo | O | Up to 5 | — |
| Room usable | Radio | C | For rooms: Yes, No (needs OOO / room move) | Yes |
| Preferred time | Date-time | O | Guest-occupied rooms: time the guest allows entry | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the work order (New); SLA starts; alerts the shift engineer; if room not usable, Housekeeping is asked to set OOO (HK-P10) and Front Desk to move the guest (FD-09) | HK-P10, FD-09 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up MT-P02 – Assign Technician** (build as a `:target` modal inside `engineering-and-maintenance/mt-02-work-queue.html`; also opened from MT-03). Assign or reassign a work order.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Technician | Lookup | M | On-duty technicians of the trade; current load shown | — |
| Due by | Date-time | A | From SLA; editable with reason | SLA |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Assign | Status Assigned; push to the technician's phone | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MT-02. Record evidence. Mark Done. Only then start the next screen.**

##### MT-03 – Work Order Detail
- **File:** `engineering-and-maintenance/mt-03-work-order-detail.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One work order from creation to closure: details, assignment, work done, parts, labour, cost, photos, verification.
- **Used by:** Shift Engineer, Chief Engineer, Technician (own), Requester (view)
- **Opened from:** MT-02, MT-04, MT-10
- **Leads to:** MT-P02, MT-P03, MT-P04, HK-P11, MT-O01
- **Layout:** Header with status chip, priority, SLA; sections Details, Work, Parts & labour, Verification; timeline on the right.
- **Specification:** Functional Specification section 5 › MT-03 – build every line.

*Details*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| WO no. / created by / at | Display | A | — | — |
| Location / asset / category / problem | Display / Edit | M | Editable by engineering | — |
| Priority / SLA due | Dropdown / Display | M | Change of priority logged | — |
| Description / photos | Text / Photo | M | — | — |

*Work*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Technician(s) | Lookup | M | One or more | — |
| Status | Dropdown | M | New, Assigned, In progress, On hold, Completed, Verified, Closed, Cancelled | — |
| Hold reason | Dropdown | C | Waiting parts, Guest in room / DND, Contractor, Approval, Access | — |
| Started / completed at | Date-time | A | From the phone | — |
| Root cause | Dropdown | C | Wear and tear, Misuse, Design, Installation, Unknown | — |
| Action taken | Text area | C | Required to complete | — |
| After photos | Photo | O | — | — |

*Parts & labour*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Parts used | Grid | O | Store items with quantity (issued from Stores ST-04) | — |
| Labour hours | Number | A | From start / stop times; editable | Calculated |
| Contractor | Lookup | O | When sent to a contractor (MT-10) | — |
| Cost | Display | A | Parts at cost + labour rate + contractor | Calculated |

*Verification*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Verified by | Lookup | C | Requester / supervisor / guest (room) | — |
| Guest satisfied | Radio | O | Yes / No | — |
| Signature | Signature | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Assign | Opens MT-P02 Assign Technician | MT-P02 |
| Issue parts | Opens MT-P03 Parts Issue | MT-P03 |
| Put on hold | Sets On hold with reason; SLA paused for allowed reasons | stays on screen (show after-state) |
| Send to contractor | Opens MT-P04 Contractor Job | MT-P04 |
| Complete | Requires action taken; status Completed; requester notified to verify | stays on screen (show after-state) |
| Verify / close | Status Verified then Closed; OOO room can now be returned (HK-P11) | HK-P11 |
| Reopen | Reopens a closed order within 7 days (reason) | stays on screen (show after-state) |
| Print job card | Prints MT-O01 Job card | MT-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-P03 | Parts Issue | Pop-up | Request and record parts used |
| MT-P04 | Contractor Job | Pop-up | Send the job to a contractor |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Locations, assets, SLAs (MTS), requests (FD), store items |
| Writes | Work order, timeline, parts, labour, cost |
| Sends to | Requester, HK-11, FD-11, ST, MT-08 history |

**Pop-up MT-P03 – Parts Issue** (build as a `:target` modal inside `engineering-and-maintenance/mt-03-work-order-detail.html`; also opened from MT-14). Request and record spare parts used on a job.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | Store items (engineering stores) with stock | — |
| Quantity | Number | M | Up to stock | 1 |
| Returned unused | Number | O | — | 0 |

| Button | What happens | Goes to |
|---|---|---|
| Request issue | Creates a store issue request (ST-04) against the work order; cost charged to the job and department | ST-04 |

**Pop-up MT-P04 – Contractor Job** (build as a `:target` modal inside `engineering-and-maintenance/mt-03-work-order-detail.html`). Send a job to an outside contractor.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Contractor | Lookup | M | Contractors / AMC vendors (MTS) | — |
| Under AMC | Display | A | Yes when the asset's AMC covers it | — |
| Estimate | Currency | C | Required when not under AMC; above limit needs approval | — |
| Expected visit | Date-time | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Send | Records the contractor job; approval (DA-03) above limit; purchase / service order raised in Purchase when chargeable | DA-03 |

➡ **Run the Screen Gate (A5) for MT-03. Record evidence. Mark Done. Only then start the next screen.**

##### MT-04 – Work Orders
- **File:** `engineering-and-maintenance/mt-04-work-orders.html`
- **Type:** List  ·  **In sidebar:** Yes – Engineering & Maintenance › Work Orders
- **Purpose:** All work orders with filters and SLA results.
- **Used by:** Shift Engineer, Chief Engineer, Executive Housekeeper (rooms), GM
- **Opened from:** Menu: Work Orders; MT-01
- **Leads to:** MT-03, MT-P01
- **Specification:** Functional Specification section 5 › MT-04 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / status / trade / priority / location / source / technician | Mixed | O | — | Open |

*Columns*

| Item | What it shows / does |
|---|---|
| WO no. / created |  |
| Location / problem |  |
| Priority / SLA result | Met / missed |
| Status / technician |  |
| Cost |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens MT-03 Work Order Detail | MT-03 |
| New | Opens MT-P01 New Work Order | MT-P01 |
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: WO no. / created; Location / problem; Priority / SLA result; Status / technician; Cost |
| Writes | Nothing (view only) |
| Sends to | MT-03, MT-P01 |

➡ **Run the Screen Gate (A5) for MT-04. Record evidence. Mark Done. Only then start the next screen.**

##### MT-14 – Technician – My Jobs
- **File:** `engineering-and-maintenance/mt-14-technician-my-jobs.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – Engineering & Maintenance › Work Queue  ·  **Mobile-first**
- **Purpose:** The technician's job list on the phone.
- **Used by:** Technician
- **Opened from:** Menu: Work Queue
- **Leads to:** MT-P03, MT-P01
- **Specification:** Functional Specification section 5 › MT-14 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Job card | Display | A | WO no., location, problem, priority, SLA countdown, guest in room flag, photos | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Accept | Status In progress at first Start | stays on screen (show after-state) |
| Start / pause | Records time; pause asks reason | stays on screen (show after-state) |
| Add photo / parts | Adds after photos, opens MT-P03 Parts Issue | MT-P03 |
| Complete | Action taken, root cause, photos; status Completed | stays on screen (show after-state) |
| Raise new job | Opens MT-P01 New Work Order (found another fault) | MT-P01 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Job card |
| Writes | Nothing (view only) |
| Sends to | MT-P03, MT-P01 |

➡ **Run the Screen Gate (A5) for MT-14. Record evidence. Mark Done. Only then start the next screen.**

##### MT-05 – Preventive Maintenance Calendar
- **File:** `engineering-and-maintenance/mt-05-preventive-maintenance-calendar.html`
- **Type:** Calendar  ·  **In sidebar:** Yes – Engineering & Maintenance › Preventive
- **Purpose:** Planned maintenance jobs for assets by week and month, generated from PM schedules.
- **Used by:** Chief Engineer, Shift Engineer
- **Opened from:** Menu: Preventive; MT-01
- **Leads to:** MT-X02, MT-P05
- **Specification:** Functional Specification section 5 › MT-05 – build every line.

*Calendar entries*

| Item | What it shows / does |
|---|---|
| PM job | Asset, task list, frequency (daily, weekly, monthly, quarterly, half-yearly, yearly, run-hours) |
| Due date / window | Date and allowed window (e.g. ± 3 days) |
| Assigned to | Technician or contractor (AMC) |
| Status | Due, In progress, Done, Overdue, Skipped (reason) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Generate jobs | Runs MT-X02 for the next period | MT-X02 |
| Open PM job | Opens MT-P05 PM Job | MT-P05 |
| Reschedule | Moves within the window (outside needs reason) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-P05 | PM Job | Pop-up | Do and record a planned maintenance job |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: PM job; Due date / window; Assigned to; Status |
| Writes | Nothing (view only) |
| Sends to | MT-X02, MT-P05 |

**Pop-up MT-P05 – PM Job** (build as a `:target` modal inside `engineering-and-maintenance/mt-05-preventive-maintenance-calendar.html`). Do and record a PM job with its checklist and readings.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Asset / task | Display | A | — | — |
| Checklist | Pass / Fail / Reading | M | Items from MTS PM checklist (e.g. DG: oil level, coolant, battery voltage, run 15 min; AHU: filter clean, belt tension) | — |
| Readings | Number | C | With normal range; out of range flagged | — |
| Fault found | Toggle | O | Creates a corrective work order | Off |
| Parts / hours | Grid / Number | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Complete | Records completion; next due date set; fault creates a work order (MT-P01) | MT-P01 |

➡ **Run the Screen Gate (A5) for MT-05. Record evidence. Mark Done. Only then start the next screen.**

##### MT-06 – Guest Room PM
- **File:** `engineering-and-maintenance/mt-06-guest-room-pm.html`
- **Type:** Board  ·  **In sidebar:** Yes – Engineering & Maintenance › Preventive
- **Purpose:** Room-by-room preventive maintenance rotation (e.g. every room every 90 days) coordinated with housekeeping.
- **Used by:** Chief Engineer, Executive Housekeeper
- **Opened from:** Menu: Preventive
- **Leads to:** HK-P10, MT-P06
- **Specification:** Functional Specification section 5 › MT-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Display | A | Room, last PM date, next due, overdue | — |
| Checklist | Display | A | Room PM checklist (lights, AC, plumbing, TV, door lock, safe, furniture, sealant, smoke detector) | — |
| Planned date | Date | O | Only vacant days; room set OOS for the PM hours | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Plan | Plans rooms on low-occupancy dates and sets OOS (HK-P10) | HK-P10 |
| Do room PM | Opens MT-P06 Room PM Checklist | MT-P06 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-P06 | Room PM Checklist | Pop-up | Room PM checklist and findings |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room; Checklist |
| Writes | Saves: Planned date |
| Sends to | HK-P10, MT-P06 |

**Pop-up MT-P06 – Room PM Checklist** (build as a `:target` modal inside `engineering-and-maintenance/mt-06-guest-room-pm.html`). Room PM checklist.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Items | Pass / Fix / Fail | M | Room PM checklist (MTS) | — |
| Fixes done | Text | O | Small fixes done during PM | — |
| Faults needing work order | Toggle | O | Creates work orders | — |

| Button | What happens | Goes to |
|---|---|---|
| Complete | Records room PM; next due = +frequency; OOS ended (HK-P11) | HK-P11 |

➡ **Run the Screen Gate (A5) for MT-06. Record evidence. Mark Done. Only then start the next screen.**

##### MT-07 – Asset Register
- **File:** `engineering-and-maintenance/mt-07-asset-register.html`
- **Type:** List  ·  **In sidebar:** Yes – Engineering & Maintenance › Assets
- **Purpose:** All equipment and building assets with location, condition, warranty, AMC and cost.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Assets
- **Leads to:** MT-08, MTS-P02, MT-O02
- **Specification:** Functional Specification section 5 › MT-07 – build every line.

| Item | What it shows / does |
|---|---|
| Asset no. / name / category |  |
| Location | Plant room, floor, room, kitchen, laundry |
| Make / model / serial |  |
| Install date / warranty until / AMC until | Expiring in 60 days flagged |
| Condition | Good, Fair, Poor, Out of service |
| Cost / book value | From Accounts fixed assets (link) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open asset | Opens MT-08 Asset Detail | MT-08 |
| Add asset | Opens MTS-P02 Asset Form in Engineering Setup | MTS-P02 |
| Print QR labels | Prints MT-O02 asset QR labels | MT-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Asset no. / name / category; Location; Make / model / serial; Install date / warranty until / AMC until; Condition; Cost / book value |
| Writes | Nothing (view only) |
| Sends to | MT-08, MTS-P02, MT-O02 |

➡ **Run the Screen Gate (A5) for MT-07. Record evidence. Mark Done. Only then start the next screen.**

##### MT-08 – Asset Detail
- **File:** `engineering-and-maintenance/mt-08-asset-detail.html` (+ one page per linked tab / step)
- **Type:** View  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One asset with documents, PM plan, work order history, downtime and cost.
- **Used by:** Chief Engineer, Shift Engineer
- **Opened from:** MT-07
- **Leads to:** MT-P01, MT-08-1, MT-08-2, MT-08-3, MT-08-4
- **Specification:** Functional Specification section 5 › MT-08 – build every line.

| Item | What it shows / does |
|---|---|
| Header | Asset details, QR, condition, warranty, AMC |
| PM plan (MT-08-1) | Schedules and next due |
| History (MT-08-2) | Work orders and PM jobs with cost |
| Readings (MT-08-3) | Run hours, readings |
| Documents (MT-08-4) | Manuals, warranty, AMC contract, test certificates |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New work order | Opens MT-P01 New Work Order for the asset | MT-P01 |
| Change condition | Updates condition with note | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-08-1 | PM plan tab | Tab | Schedules |
| MT-08-2 | History tab | Tab | Work and cost history |
| MT-08-3 | Readings tab | Tab | Readings |
| MT-08-4 | Documents tab | Tab | Files |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Header; PM plan (MT-08-1); History (MT-08-2); Readings (MT-08-3); Documents (MT-08-4) |
| Writes | Nothing (view only) |
| Sends to | MT-P01, MT-08-1, MT-08-2, MT-08-3, MT-08-4 |

➡ **Run the Screen Gate (A5) for MT-08. Record evidence. Mark Done. Only then start the next screen.**

##### MT-09 – Utility Meter Readings
- **File:** `engineering-and-maintenance/mt-09-utility-meter-readings.html`
- **Type:** Form  ·  **In sidebar:** Yes – Engineering & Maintenance › Meters
- **Purpose:** Daily (or shift) readings of utility meters and consumption per occupied room.
- **Used by:** Shift Engineer
- **Opened from:** Menu: Meters; MT-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MT-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / shift | Date / Dropdown | M | — | Today |
| Meter lines | Grid | M | Meter (KSEB main, sub-meters, DG kWh and run hours, water inlet, borewell, LPG, diesel tank level, STP) with previous reading, current reading, consumption, unit | — |
| Diesel received / consumed | Number | O | — | — |
| Abnormal consumption | Display | A | Over the MTS threshold vs 7-day average | — |
| Occupied rooms | Display | A | From Front Desk | — |
| Per occupied room | Display | A | Consumption ÷ occupied rooms | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves readings; abnormal values alert the Chief Engineer | stays on screen (show after-state) |
| Upload bill | Attaches the monthly utility bill for cost per unit | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Abnormal consumption; Occupied rooms; Per occupied room |
| Writes | Saves: Date / shift; Meter lines; Diesel received / consumed |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MT-09. Record evidence. Mark Done. Only then start the next screen.**

##### MT-10 – Contractors & AMC
- **File:** `engineering-and-maintenance/mt-10-contractors-and-amc.html`
- **Type:** List  ·  **In sidebar:** Yes – Engineering & Maintenance › Contracts
- **Purpose:** Contractor jobs and AMC visits with status and cost.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Contracts
- **Leads to:** MT-P07, MT-03
- **Specification:** Functional Specification section 5 › MT-10 – build every line.

| Item | What it shows / does |
|---|---|
| Contract / job | AMC (lift, DG, AC, fire system, pest control, water treatment, kitchen equipment) or one-off job |
| Vendor |  |
| Visits due / done | Per AMC schedule |
| Job status / cost |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Record visit | Opens MT-P07 Contractor Visit | MT-P07 |
| Open job | Opens MT-03 Work Order Detail | MT-03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MT-P07 | Contractor Visit | Pop-up | Record a contractor or AMC visit |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Contract / job; Vendor; Visits due / done; Job status / cost |
| Writes | Nothing (view only) |
| Sends to | MT-P07, MT-03 |

**Pop-up MT-P07 – Contractor Visit** (build as a `:target` modal inside `engineering-and-maintenance/mt-10-contractors-and-amc.html`). Record a contractor or AMC visit.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Contract / vendor | Lookup | M | — | — |
| Visit date / technician name | Date / Text | M | — | — |
| Work done / service report | Text / File | M | — | — |
| Next visit | Date | O | — | Per schedule |

| Button | What happens | Goes to |
|---|---|---|
| Save | Records the visit; links the vendor bill for Accounts | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MT-10. Record evidence. Mark Done. Only then start the next screen.**

##### MT-11 – Statutory Compliance Register
- **File:** `engineering-and-maintenance/mt-11-statutory-compliance-register.html`
- **Type:** List  ·  **In sidebar:** Yes – Engineering & Maintenance › Compliance
- **Purpose:** Licences, inspections and certificates with due dates.
- **Used by:** Chief Engineer, GM
- **Opened from:** Menu: Compliance; MT-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MT-11 – build every line.

| Item | What it shows / does |
|---|---|
| Item | Fire NOC, Lift licence and annual inspection, DG / electrical installation inspection (Electrical Inspectorate), Pollution Control Board consent (air / water), STP report, Boiler / pressure vessel (if any), Fire extinguisher refill, Fire drill, Water quality test, Pest control certificate, Legal metrology (weighing scales), FSSAI kitchen hygiene (with F&B) |
| Authority |  |
| Valid until / next due | Due in 60 / 30 days flagged |
| Document | Certificate file |
| Owner | Person responsible |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Renew | Records renewal with new certificate and date | stays on screen (show after-state) |
| Upload document | Attaches file | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item; Authority; Valid until / next due; Document; Owner |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MT-11. Record evidence. Mark Done. Only then start the next screen.**

##### MT-12 – Engineering Shift Log
- **File:** `engineering-and-maintenance/mt-12-engineering-shift-log.html`
- **Type:** List  ·  **In sidebar:** Yes – Engineering & Maintenance › Shift Log
- **Purpose:** Shift events, readings summary and handover.
- **Used by:** Shift Engineer
- **Opened from:** Menu: Shift Log
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MT-12 – build every line.

| Item | What it shows / does |
|---|---|
| Entry | Date-time, shift, category (Breakdown, Power cut / DG run, Guest complaint, Contractor, Safety), text, attachments |
| Handover | Open jobs, pending items, acknowledged by next shift |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New entry | Adds an entry | stays on screen (show after-state) |
| Acknowledge handover | Incoming engineer acknowledges | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Entry; Handover |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MT-12. Record evidence. Mark Done. Only then start the next screen.**

##### MT-13 – Engineering Reports
- **File:** `engineering-and-maintenance/mt-13-engineering-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Engineering & Maintenance › Reports
- **Purpose:** All engineering reports.
- **Used by:** Chief Engineer, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MT-13 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | MT-R01 to MT-R09 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Shows the report | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Reports |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MT-13. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Guest room complaint to fix** – screen path: FD-P20 / HK-P08 / HM-P02 → MT-P01 → MT-02 → MT-P02 → MT-14 → MT-03 → HK-P11
1. A guest reports a fault; the front desk records it (FD-P20) with department Engineering, or housekeeping raises it (HK-P08 / HM-P02).
2. The work order (New) appears on MT-02 with SLA countdown; the shift engineer assigns a technician (MT-P02).
3. The technician gets the job on the phone (MT-14), goes to the room (respecting DND and the guest's preferred time), starts, uses parts if needed, completes with action taken and photos.
4. The requester or guest verifies; the work order closes and the guest's request in FD-11 closes too.
5. If the room cannot be used, housekeeping sets OOO and the front desk moves the guest; on completion the room is returned to service.

**F2. Preventive maintenance** – screen path: MTS → MT-X02 → MT-05 → MT-P05 → MT-06 → MT-R04
1. PM schedules in MTS generate jobs (MT-X02) on the calendar (MT-05).
2. Technicians or AMC contractors do the job with its checklist and readings (MT-P05); faults found become work orders.
3. Guest room PM is planned with housekeeping on vacant days with the room out of service (MT-06, MT-P06).
4. PM compliance is reported monthly (MT-R04).

**F3. Parts and contractor jobs** – screen path: MT-P03 → ST-04; MT-P04 → DA-03 → PR; MT-P07 → FN
1. Parts needed are requested from engineering stores against the work order (MT-P03); cost goes to the job.
2. When the job needs a contractor, MT-P04 sends it; estimates above the limit need approval; AMC jobs need none.
3. Contractor visits are recorded (MT-P07); vendor bills go to Accounts with the service report.

**F4. Utilities and compliance** – screen path: MT-09 → MT-X05; MT-X06 → MT-11
1. The shift engineer enters meter readings each day (MT-09); abnormal consumption alerts the Chief Engineer.
2. Compliance items and warranties are reminded before due dates (MT-X06); renewals are recorded with certificates (MT-11).

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Work order lifecycle*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| New | Raised, not assigned | Requester | Assigned, Cancelled |
| Assigned | Technician assigned | Shift Engineer | In progress, On hold |
| In progress | Work started | Technician | Completed, On hold |
| On hold | Waiting parts / guest / contractor / approval | Technician / supervisor | In progress |
| Completed | Work done | Technician | Verified, In progress (rework) |
| Verified | Requester / supervisor confirmed | Requester | Closed |
| Closed | Closed; cost final | System / Chief Engineer | Reopened (7 days) |
| Cancelled | Not needed / duplicate | Supervisor | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| MT-X01 | SLA timer & escalation | Every minute | Tracks response and completion against MTS SLA by priority; escalates to supervisor, Chief Engineer, Duty Manager |
| MT-X02 | PM job generator | Weekly / on demand | Creates PM jobs from schedules (calendar or run-hours) and room PM rotation |
| MT-X03 | Requester notifier | Status change | Tells the requester (and the guest's request in FD-11) when assigned, completed, delayed |
| MT-X04 | OOO coordinator | Work order with room not usable / completed | Asks housekeeping to set OOO; when completed, prompts return to service (HK-P11) |
| MT-X05 | Utility anomaly check | On readings | Compares with 7-day average and threshold |
| MT-X06 | Compliance and warranty reminders | Daily | Reminds before due dates (60 / 30 / 7 days) |
| MT-X07 | BMS / IoT connector (optional) | Alarm event | Creates work orders from building system alarms |

Build each output / report as a print-ready page in `engineering-and-maintenance/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| MT-O01 | Job card | Work order details for technicians / contractors | Print / PDF |
| MT-O02 | Asset QR label | Asset no. and QR | Label |
| MT-O03 | PM checklist sheet | PM tasks for paper fallback | Print |
| MT-R01 | Work orders summary | Count by trade, source, priority; SLA met % | Period · PDF / Excel |
| MT-R02 | Open and overdue work orders | Ageing | Date |
| MT-R03 | Guest room complaints | By problem and room; repeat faults | Period |
| MT-R04 | PM compliance | Planned vs done on time % | Period |
| MT-R05 | Asset history and cost | Work orders, downtime, cost per asset | Period, asset |
| MT-R06 | Utilities consumption | Per day, per occupied room, cost | Period |
| MT-R07 | Technician productivity | Jobs, hours, first-time fix | Period |
| MT-R08 | Contractor and AMC | Visits, jobs, cost | Period |
| MT-R09 | Compliance status | Items valid, due, expired | Date |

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

1. **`docs/MT_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/MT_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/MT_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/MT_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Engineering & Maintenance Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/MT_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MT-01 | Engineering Dashboard | Main screen | engineering-and-maintenance/mt-01-engineering-dashboard.html | Not started |  |
| MT-02 | Work Queue | Main screen | engineering-and-maintenance/mt-02-work-queue.html | Not started |  |
| MT-P01 | New Work Order | Pop-up | engineering-and-maintenance/mt-02-work-queue.html#mt-p01 | Not started |  |
| MT-P02 | Assign Technician | Pop-up | engineering-and-maintenance/mt-02-work-queue.html#mt-p02 | Not started |  |
| MT-03 | Work Order Detail | Main screen | engineering-and-maintenance/mt-03-work-order-detail.html | Not started |  |
| MT-P03 | Parts Issue | Pop-up | engineering-and-maintenance/mt-03-work-order-detail.html#mt-p03 | Not started |  |
| MT-P04 | Contractor Job | Pop-up | engineering-and-maintenance/mt-03-work-order-detail.html#mt-p04 | Not started |  |
| MT-04 | Work Orders | Main screen | engineering-and-maintenance/mt-04-work-orders.html | Not started |  |
| MT-14 | Technician – My Jobs | Main screen | engineering-and-maintenance/mt-14-technician-my-jobs.html | Not started |  |
| MT-05 | Preventive Maintenance Calendar | Main screen | engineering-and-maintenance/mt-05-preventive-maintenance-calendar.html | Not started |  |
| MT-P05 | PM Job | Pop-up | engineering-and-maintenance/mt-05-preventive-maintenance-calendar.html#mt-p05 | Not started |  |
| MT-06 | Guest Room PM | Main screen | engineering-and-maintenance/mt-06-guest-room-pm.html | Not started |  |
| MT-P06 | Room PM Checklist | Pop-up | engineering-and-maintenance/mt-06-guest-room-pm.html#mt-p06 | Not started |  |
| MT-07 | Asset Register | Main screen | engineering-and-maintenance/mt-07-asset-register.html | Not started |  |
| MT-08 | Asset Detail | Main screen | engineering-and-maintenance/mt-08-asset-detail.html | Not started |  |
| MT-08-1 | PM plan tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail.html#mt-08-1 | Not started |  |
| MT-08-2 | History tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail.html#mt-08-2 | Not started |  |
| MT-08-3 | Readings tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail.html#mt-08-3 | Not started |  |
| MT-08-4 | Documents tab | Sub-screen | engineering-and-maintenance/mt-08-asset-detail.html#mt-08-4 | Not started |  |
| MT-09 | Utility Meter Readings | Main screen | engineering-and-maintenance/mt-09-utility-meter-readings.html | Not started |  |
| MT-10 | Contractors & AMC | Main screen | engineering-and-maintenance/mt-10-contractors-and-amc.html | Not started |  |
| MT-P07 | Contractor Visit | Pop-up | engineering-and-maintenance/mt-10-contractors-and-amc.html#mt-p07 | Not started |  |
| MT-11 | Statutory Compliance Register | Main screen | engineering-and-maintenance/mt-11-statutory-compliance-register.html | Not started |  |
| MT-12 | Engineering Shift Log | Main screen | engineering-and-maintenance/mt-12-engineering-shift-log.html | Not started |  |
| MT-13 | Engineering Reports | Main screen | engineering-and-maintenance/mt-13-engineering-reports.html | Not started |  |
| MT-X01 | SLA timer & escalation | Background process |  | Not started |  |
| MT-X02 | PM job generator | Background process |  | Not started |  |
| MT-X03 | Requester notifier | Background process |  | Not started |  |
| MT-X04 | OOO coordinator | Background process |  | Not started |  |
| MT-X05 | Utility anomaly check | Background process |  | Not started |  |
| MT-X06 | Compliance and warranty reminders | Background process |  | Not started |  |
| MT-X07 | BMS / IoT connector (optional) | Background process |  | Not started |  |
| MT-O01 | Job card | Output / report | engineering-and-maintenance/print/mt-o01-job-card.html | Not started |  |
| MT-O02 | Asset QR label | Output / report | engineering-and-maintenance/print/mt-o02-asset-qr-label.html | Not started |  |
| MT-O03 | PM checklist sheet | Output / report | engineering-and-maintenance/print/mt-o03-pm-checklist-sheet.html | Not started |  |
| MT-R01 | Work orders summary | Output / report | engineering-and-maintenance/print/mt-r01-work-orders-summary.html | Not started |  |
| MT-R02 | Open and overdue work orders | Output / report | engineering-and-maintenance/print/mt-r02-open-and-overdue-work-orders.html | Not started |  |
| MT-R03 | Guest room complaints | Output / report | engineering-and-maintenance/print/mt-r03-guest-room-complaints.html | Not started |  |
| MT-R04 | PM compliance | Output / report | engineering-and-maintenance/print/mt-r04-pm-compliance.html | Not started |  |
| MT-R05 | Asset history and cost | Output / report | engineering-and-maintenance/print/mt-r05-asset-history-and-cost.html | Not started |  |
| MT-R06 | Utilities consumption | Output / report | engineering-and-maintenance/print/mt-r06-utilities-consumption.html | Not started |  |
| MT-R07 | Technician productivity | Output / report | engineering-and-maintenance/print/mt-r07-technician-productivity.html | Not started |  |
| MT-R08 | Contractor and AMC | Output / report | engineering-and-maintenance/print/mt-r08-contractor-and-amc.html | Not started |  |
| MT-R09 | Compliance status | Output / report | engineering-and-maintenance/print/mt-r09-compliance-status.html | Not started |  |
