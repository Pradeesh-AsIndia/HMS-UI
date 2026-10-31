# Housekeeping Setup (HKS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `HKS-01_Housekeeping_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `HKS-02_Housekeeping_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `HKS-03_Housekeeping_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Housekeeping Module (HK)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Housekeeping Setup** – 17 main screens, 9 sub-screens (tabs / steps / panels), 16 pop-up windows, and static result states for 3 background processes and 3 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Housekeeping Setup module: every setting and master list the Housekeeping module (HK) and the Housekeeping Mobile App (HM) need before the first task sheet is published. It covers status rules, sections, housekeeping staff profiles and shifts, task types and credits, deep-cleaning rotation, public areas, inspection checklists, room and VIP amenity standards, turndown rules, allocation rules, reason codes, keys, attendant cleaning steps, mobile app settings, guest service settings, floor plans and alerts.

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
4. Create **`docs/HKS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/HKS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Housekeeping Setup build – HTML + CSS only, follow docs/HKS_BUILD_INSTRUCTIONS.md and docs/HKS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/HKS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: HKSettings, Section, HKStaffProfile / ShiftCode, TaskType / CreditCell, Checklist / ChecklistItem / InspectionRule, PAArea / PASchedule / DeepCleanJob / AmenityStandard / TurndownRule / HKCode / Key / CleaningStep / AlertRule / FloorPlan – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
- **Screenshots** at 1440×900, 1280×800 and 1024×768 (Chrome window or headless: `chrome --headless=new --window-size=1440,900 --screenshot=shots/x.png URL`). Read them and fix every issue in the design checklist (Part H). Keep `shots/` out of the app.
- **Static checks** (reuse or extend the scripts in `tools/`; Python, Node or PowerShell; never linked from the app):
  1. every `href` / form `action` / `formaction` points to an existing file and every `#fragment` exists;
  2. no `<script`, `on…=` or `javascript:` in any page;
  3. every code in Part J appears as `data-code="CODE"` on its element (page `<body>`, tab, step, modal, print page);
  4. the sidebar and top bar markup is identical on every page except the active item;
  5. demo values match `docs/HKS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `housekeeping-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="HKS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="hks-p01" data-code="HKS-P01">`, opened by `href="#hks-p01"` (or from another page `page.html#hks-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Setup Home | HKS-01 | Checklist of all housekeeping settings |
| Status & Guest Service | HKS-02 | Status rules; HKS-15 guest service settings |
| Sections & Staff | HKS-03 | Sections; HKS-04 staff and shifts |
| Tasks & Credits | HKS-05 | Task types and credits; HKS-13 cleaning steps; HKS-10 allocation rules |
| Deep Cleaning | HKS-06 | Jobs and rotation |
| Public Areas | HKS-07 | Areas and schedules |
| Inspection | HKS-08 | Checklists and rules |
| Room Standards | HKS-09 | Amenities, VIP standards, turndown |
| Codes & Keys | HKS-11 | Reason codes, log categories; HKS-12 keys |
| Mobile & Plans | HKS-14 | Mobile settings; HKS-16 floor plans |
| Alerts | HKS-17 | Thresholds and escalation |

For a setup module, the sidebar shows only **HKS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other HKS screen opens from its card on HKS-01. If the setup home in this module is not HKS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| DA-03 | HKS-02 |
| FDS-02 | HKS-02 |
| HK-16 | HKS-06 |
| HR-02 | HKS-04 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Housekeeping (HK) | Uses every setting here for boards, allocation, inspection, PA, deep cleaning, turndown and alerts. |
| Housekeeping Mobile App (HM) | Uses cleaning steps, checklists, photo rules, offline and language settings. |
| Reservation Setup (RSS) | Room types and rooms are read from RSS-03 / RSS-04. |
| Front Desk Setup (FDS) | Status codes (FDS-02), floors and blocks (FDS-03), request types (FDS-17), reason codes (FDS-19). |
| HR & Payroll (HR / HRS) | Staff list, departments, designations; shift codes can be shared. |
| Linen & Amenities (LN / LNS) | Amenity and linen items used in room standards come from the LNS item master. |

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

##### HKS-01 – Housekeeping Setup Home
- **File:** `housekeeping-setup/hks-01-housekeeping-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Housekeeping Setup › Setup Home
- **Purpose:** Checklist of every housekeeping setting with status (Complete, Warning, Missing) and a card that opens each setup screen.
- **Used by:** Executive Housekeeper, System Administrator
- **Opened from:** Menu: Setup Home
- **Leads to:** HKS-02, HKS-17, HKS-X01, HKS-O01, HKS-P16
- **Layout:** Progress bar on top; cards in setup order, each with status, count of records and warnings; Go-live readiness panel on the right.
- **Specification:** Functional Specification section 5 › HKS-01 – build every line.

*Cards (one per setup screen)*

| Item | What it shows / does |
|---|---|
| Status rules | HKS-02 status; inspection on / off; night audit rules set |
| Sections | Number of sections; rooms not in any section (warning) |
| Staff & shifts | Attendants with profile and home section; staff without mobile login (warning) |
| Task types & credits | Room types without credits (warning) |
| Deep cleaning | Jobs defined; rooms covered |
| Public areas | Areas and schedules |
| Inspection checklists | Checklists per room type / task type; missing combinations (warning) |
| Room standards | Amenity standards per room type and VIP level |
| Allocation rules | Method and limits |
| Codes & keys | Reason codes, keys registered |
| Mobile settings | Offline, photo and language settings |
| Alerts | Thresholds set |

*Go-live readiness*

| Item | What it shows / does |
|---|---|
| Checks | Every room in a section; every room type has credits and a checklist; at least one supervisor with inspection right; shift codes defined; mobile app tested on one phone |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens the matching screen (HKS-02 to HKS-17) | HKS-02, HKS-17 |
| Run validation | Runs HKS-X01 Setup validation and lists problems with links | HKS-X01 |
| Settings audit | Produces HKS-O01 Settings audit report | HKS-O01 |
| Import all from Excel | Opens HKS-P16 Import Setup Data | HKS-P16 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P16 | Import Setup Data | Pop-up | Upload Excel templates for sections, staff profiles, credits, checklists, PA areas |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | All HKS settings, RSS rooms, FDS floors |
| Writes | — |
| Sends to | HKS-02 … HKS-17 |

**Pop-up HKS-P16 – Import Setup Data** (build as a `:target` modal inside `housekeeping-setup/hks-01-housekeeping-setup-home.html`). Load setup data from Excel templates.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Template | Dropdown | M | Sections and rooms, Staff profiles, Credits matrix, Checklists, PA areas and schedules, Deep-clean jobs, Amenity standards | — |
| Download template | Button | — | Downloads the Excel template with current data | — |
| File | File upload | M | .xlsx up to 5 MB | — |
| Mode | Radio | M | Add new only, Add and update | Add new only |

| Button | What happens | Goes to |
|---|---|---|
| Validate | Checks every row; shows errors by row and column | closes / returns to the page with after-state |
| Import | Imports valid rows; writes the audit log; shows a summary | closes / returns to the page with after-state |
| Cancel | Closes without importing | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-01. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-02 – Housekeeping Status Rules
- **File:** `housekeeping-setup/hks-02-housekeeping-status-rules.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Housekeeping Setup › Status & Guest Service
- **Purpose:** How housekeeping statuses behave: inspection, pickup, night audit updates, no-show rooms, who may set each status.
- **Used by:** Executive Housekeeper (edit), Rooms Division Manager (approve)
- **Opened from:** Menu: Status & Guest Service; HKS-01
- **Leads to:** DA-03, HKS-X02, FDS-02
- **Specification:** Functional Specification section 5 › HKS-02 – build every line.

*Statuses used*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Use Inspected status | Toggle | M | When off, Vacant Clean rooms are sellable and HK-08 / HK-09 are optional | On |
| Inspection required for | Multi-select | C | All rooms, Departures, Arrivals today, VIP rooms, Suites, Spot check of stayovers | Departures, Arrivals today, VIP rooms |
| Spot-check rate for stayovers | Number (%) | C | 0–100 | 20 |
| Use Pickup / touch-up status | Toggle | O | Adds PU for rooms needing a quick touch | Off |
| Use Occupied Inspected | Toggle | O | — | Off |
| Status codes and colours | Display | A | Read from FDS-02 Room Status Settings (link) | FDS-02 |

*Night audit updates*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Occupied rooms at night audit become | Dropdown | M | Occupied Dirty, No change | Occupied Dirty |
| Vacant clean rooms not sold for N days become | Number + Dropdown | O | After N days (1–7) set to Pickup or Dirty (dust check) | 3 days → Pickup |
| Rooms of no-show reservations become | Dropdown | M | No change, Dirty, Pickup | No change |
| Day-use rooms at check-out become | Dropdown | M | Dirty, Pickup | Dirty |

*Who may change status*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Front desk may set | Multi-select | M | Statuses front desk users may set (e.g. Dirty only) | Dirty |
| Reason required when | Multi-select | M | Moving backwards, Non-housekeeping user, Past date | All |
| Release without inspection allowed for | Multi-select | O | Roles | Executive Housekeeper |

*Room conditions and holds*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Maximum hold time | Number (hours) | M | 1–72 | 24 |
| Show room condition at check-in | Toggle | O | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; changes to inspection rules go to approval (DA-03) when the setting is on; audit logged (HKS-X02) | DA-03, HKS-X02 |
| Room status codes | Opens FDS-02 Room Status Settings | FDS-02 |
| Cancel | Discards changes | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Status codes and colours |
| Writes | Saves: Use Inspected status; Inspection required for; Spot-check rate for stayovers; Use Pickup / touch-up status; Use Occupied Inspected; Occupied rooms at night audit become; Vacant clean rooms not sold for N days become; Rooms of no-show reservations become… |
| Sends to | DA-03, HKS-X02, FDS-02 |

➡ **Run the Screen Gate (A5) for HKS-02. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-03 – Sections
- **File:** `housekeeping-setup/hks-03-sections.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Sections & Staff
- **Purpose:** Housekeeping sections (groups of rooms one attendant normally cleans) and the rooms in each section.
- **Used by:** Executive Housekeeper, Assistant Housekeeper
- **Opened from:** Menu: Sections & Staff
- **Leads to:** HKS-P01, HKS-16
- **Specification:** Functional Specification section 5 › HKS-03 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Section code / name | e.g. S2A – 2nd floor east |
| Floor / block | From FDS-03 |
| Rooms | Count and room numbers |
| Credits (full house) | Sum of departure credits of the rooms |
| Home attendants | Attendants whose home section it is |
| Supervisor | Floor supervisor responsible |
| Status | Active / Inactive (closed for season) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add section | Opens HKS-P01 Section Form | HKS-P01 |
| Edit | Opens HKS-P01 for the section | HKS-P01 |
| Rooms not in a section | Filter showing unassigned rooms (must be empty for go-live) | stays on screen (show after-state) |
| Close section for season | Sets Inactive between dates; rooms hidden from allocation (rooms must be OOO / OOS) | stays on screen (show after-state) |
| Floor plan | Opens HKS-16 Floor Plans | HKS-16 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P01 | Section Form | Pop-up | Create or edit a section and its rooms |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Section code / name; Floor / block; Rooms; Credits (full house); Home attendants; Supervisor; Status |
| Writes | Sections, section-room links |
| Sends to | HK-02 filters, HK-04 allocation |

**Pop-up HKS-P01 – Section Form** (build as a `:target` modal inside `housekeeping-setup/hks-03-sections.html`). Create or edit a section.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Section code | Text | M | Unique, 2–6 characters | — |
| Section name | Text | M | — | — |
| Floor / block | Dropdown | M | FDS-03 | — |
| Rooms | Multi-select | M | Rooms of the floor; a room can be in only one section | — |
| Supervisor | Lookup | O | Staff with supervisor role | — |
| Sort order | Number | O | Order on boards and sheets | Next |
| Active | Toggle | M | — | On |
| Inactive from / to | Date | C | For seasonal closure | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves; credits of the section recalculate | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-03. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-04 – Housekeeping Staff & Shifts
- **File:** `housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html` (+ one page per linked tab / step)
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Sections & Staff
- **Purpose:** Housekeeping profile of each staff member (role, skill, languages, home section, mobile login) and the shift codes used in the duty roster.
- **Used by:** Executive Housekeeper, Assistant Housekeeper
- **Opened from:** Menu: Sections & Staff
- **Leads to:** HKS-P02, HKS-P03, HR-02, HKS-04-1, HKS-04-2
- **Specification:** Functional Specification section 5 › HKS-04 – build every line.

*Staff profiles (tab HKS-04-1)*

| Item | What it shows / does |
|---|---|
| Staff | Name, employee no., photo (from HR) |
| HK role | Room attendant, Senior attendant, PA attendant, Houseman, Turndown attendant, Linen room attendant, Floor supervisor, Assistant housekeeper, Executive housekeeper |
| Skill level | 1–3 (VIP and suite rooms need level 3 when that rule is on) |
| Languages | Languages spoken (for guest-language matching) |
| Home section | Section from HKS-03 |
| Default shift | Shift code |
| Mobile login | Active / not set; device registered |
| Inspection right | Yes / No |
| Max credits override | Personal maximum (e.g. trainee 10 credits) |

*Shift codes (tab HKS-04-2)*

| Item | What it shows / does |
|---|---|
| Code / name | M, E, N, G, OFF, LV |
| Start / end | Times; crosses midnight allowed |
| Break | Minutes |
| Counts as working | Yes / No |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit profile | Opens HKS-P02 Staff Housekeeping Profile | HKS-P02 |
| Add shift code | Opens HKS-P03 Shift Code Form | HKS-P03 |
| Sync from HR | Pulls new and left staff from HR & Payroll (HR-02 Employee Master) | HR-02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-04-1 | Staff profiles tab | Tab | Housekeeping profile per staff member |
| HKS-04-2 | Shift codes tab | Tab | Shift codes and times |
| HKS-P02 | Staff Housekeeping Profile | Pop-up | Edit one staff member's housekeeping profile |
| HKS-P03 | Shift Code Form | Pop-up | Create or edit a shift code |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Employees (HR) |
| Writes | HK profiles, shift codes |
| Sends to | HK-07, HK-04, HM login |

**Pop-up HKS-P02 – Staff Housekeeping Profile** (build as a `:target` modal inside `housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html`). Edit one staff member's housekeeping profile.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Staff | Display | A | From HR | — |
| HK role | Dropdown | M | Roles listed in HKS-04 | Room attendant |
| Skill level | Dropdown | M | 1, 2, 3 | 1 |
| Languages | Multi-select | O | English, Malayalam, Hindi, Tamil, Arabic, other | — |
| Home section | Dropdown | C | Required for attendants and supervisors | — |
| Default shift | Dropdown | M | Shift codes | M |
| Inspection right | Toggle | O | Only for supervisor roles | Off |
| Max credits override | Number | O | 1–30 | — |
| Mobile login | Display / Button | A | Shows status; “Create login” opens the user in Super Admin user management | — |
| Agency staff | Toggle | O | Outsourced; agency name and contract end date | Off |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the profile | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HKS-P03 – Shift Code Form** (build as a `:target` modal inside `housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html`). Create or edit a shift code.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Code | Text | M | Unique, 1–4 characters | — |
| Name | Text | M | — | — |
| Start / end time | Time | C | Required for working shifts | — |
| Break minutes | Number | O | 0–90 | 30 |
| Counts as working | Toggle | M | — | On |
| Colour | Colour | O | Used on the roster | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the shift code | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-04. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-05 – Task Types & Credits
- **File:** `housekeeping-setup/hks-05-task-types-and-credits.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Tasks & Credits
- **Purpose:** Cleaning task types and the credits and standard minutes of each task for each room type; linen-change cycle.
- **Used by:** Executive Housekeeper (edit), Rooms Division Manager (approve credit changes)
- **Opened from:** Menu: Tasks & Credits
- **Leads to:** HKS-P04
- **Layout:** Top: task type list. Below: matrix with room types as rows and task types as columns; each cell holds credits and minutes.
- **Specification:** Functional Specification section 5 › HKS-05 – build every line.

*Task types*

| Item | What it shows / does |
|---|---|
| Code / name | DEP Departure clean, STY Stayover, TCH Touch-up, ARR Arrival check, DCL Deep clean, TDN Turndown, LCH Linen change (added to stayover) |
| Applies when | Rule: departure today, in-house, vacant pickup, arrival today, deep-clean due, evening eligible |
| Priority order | Order in the attendant list |

*Credits matrix (per room type × task type)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Credits | Number | M | 0.1–10, one decimal; 1 credit ≈ 30 minutes (setting) | 1.0 for a standard departure |
| Standard minutes | Number | M | 5–240 | 30 |
| Extra for VIP | Number | O | Added credits for VIP rooms | 0.5 |
| Extra for extra bed / cot | Number | O | — | 0.2 |

*Linen change*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Stayover linen change every | Number (nights) | M | 1–7 | 3 |
| Towels change | Dropdown | M | Daily, On guest request (towel on floor), Every N nights | On guest request |
| Change on request | Toggle | O | Guest can ask any day | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add task type | Opens HKS-P04 Task Type Form | HKS-P04 |
| Edit cell | Edits credits / minutes in place | stays on screen (show after-state) |
| Copy room type | Copies one room type's row to another | stays on screen (show after-state) |
| Save matrix | Saves; changes go to approval when set | stays on screen (show after-state) |
| Preview workload | Shows credits for tomorrow's forecast with these values | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P04 | Task Type Form | Pop-up | Create or edit a task type |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Code / name; Applies when; Priority order |
| Writes | Task types, credits matrix, linen rules |
| Sends to | HK-X03 allocation engine, HK-X07, HK-18 |

**Pop-up HKS-P04 – Task Type Form** (build as a `:target` modal inside `housekeeping-setup/hks-05-task-types-and-credits.html`). Create or edit a task type.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Code | Text | M | Unique, 2–4 characters | — |
| Name | Text | M | — | — |
| Trigger | Dropdown | M | Departure, In-house, Vacant pickup, Arrival today, Deep-clean due, Evening eligible, Manual only | — |
| Checklist (cleaning steps) | Lookup | O | From HKS-13 | — |
| Inspection checklist | Lookup | O | From HKS-08 | — |
| Priority | Number | M | 1 = first | — |
| Active | Toggle | M | — | On |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the task type | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-05. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-06 – Deep Cleaning Rotation
- **File:** `housekeeping-setup/hks-06-deep-cleaning-rotation.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Deep Cleaning
- **Purpose:** Periodic deep-cleaning jobs, how often they are done and which rooms they cover.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Deep Cleaning
- **Leads to:** HKS-P05, HK-16
- **Specification:** Functional Specification section 5 › HKS-06 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Job | e.g. Mattress turning, Carpet shampoo, Curtain wash, Upholstery shampoo, Grout and tile scrub, AC grill and vent clean, Chandelier / light fittings, Window glass outside, Balcony wash, Bed base and headboard clean |
| Frequency | Days (e.g. 90) |
| Room types / areas | Where it applies |
| Minutes per room | Standard time |
| Needs room out of service | Yes / No and hours |
| Done by | In-house or contractor |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add job | Opens HKS-P05 Deep Clean Job Form | HKS-P05 |
| Generate schedule | Spreads first due dates over the cycle so jobs do not fall on the same day (writes HK-16 due dates) | HK-16 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P05 | Deep Clean Job Form | Pop-up | Create or edit a job |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Job; Frequency; Room types / areas; Minutes per room; Needs room out of service; Done by |
| Writes | Deep-clean jobs |
| Sends to | HK-16 |

**Pop-up HKS-P05 – Deep Clean Job Form** (build as a `:target` modal inside `housekeeping-setup/hks-06-deep-cleaning-rotation.html`). Create or edit a deep-clean job.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Job name | Text | M | — | — |
| Frequency (days) | Number | M | 7–730 | 90 |
| Applies to | Multi-select | M | Room types or public areas | — |
| Minutes | Number | M | — | 60 |
| Needs out of service | Toggle + Number | O | Hours OOS | Off |
| Done by | Radio | M | In-house, Contractor (vendor from Purchase) | In-house |
| Chemicals / equipment | Text | O | — | — |
| Active | Toggle | M | — | On |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the job | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-06. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-07 – Public Areas & Schedules
- **File:** `housekeeping-setup/hks-07-public-areas-and-schedules.html` (+ one page per linked tab / step)
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Public Areas
- **Purpose:** Public and back-of-house areas, the cleaning tasks in each and how often they are done.
- **Used by:** Executive Housekeeper, Assistant Housekeeper
- **Opened from:** Menu: Public Areas
- **Leads to:** HKS-P06, HKS-P07, HKS-07-1, HKS-07-2
- **Specification:** Functional Specification section 5 › HKS-07 – build every line.

*Areas (tab HKS-07-1)*

| Item | What it shows / does |
|---|---|
| Area | Lobby, Front desk, Lifts, Corridors per floor, Restaurant, Bar, Banquet halls, Pre-function, Public washrooms, Gym, Pool deck, Spa, Business centre, Staff cafeteria, Locker rooms, Back-of-house corridors, Staircases, Car park, Entrance and porch |
| Group | Front of house, Back of house, F&B, Washrooms, Outdoor |
| Location / floor |  |
| Photo required | Yes / No |

*Schedules (tab HKS-07-2)*

| Item | What it shows / does |
|---|---|
| Area task | e.g. Lobby floor mopping, Glass doors, Washroom check, Lift car clean |
| Frequency | Every N hours between times, Daily at time, Weekly on day |
| Shift | Morning / Evening / Night |
| Standard minutes |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add area | Opens HKS-P06 Public Area Form | HKS-P06 |
| Add schedule | Opens HKS-P07 PA Task Schedule Form | HKS-P07 |
| Preview day | Shows the tasks this schedule will create for a date | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-07-1 | Areas tab | Tab | Area list |
| HKS-07-2 | Schedules tab | Tab | Area tasks and frequencies |
| HKS-P06 | Public Area Form | Pop-up | Create or edit an area |
| HKS-P07 | PA Task Schedule Form | Pop-up | Create or edit an area task schedule |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Area; Group; Location / floor; Photo required; Area task; Frequency; Shift; Standard minutes |
| Writes | PA areas, PA schedules |
| Sends to | HK-15, HM |

**Pop-up HKS-P06 – Public Area Form** (build as a `:target` modal inside `housekeeping-setup/hks-07-public-areas-and-schedules.html`). Create or edit a public area.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Area name | Text | M | Unique | — |
| Group | Dropdown | M | Front of house, Back of house, F&B, Washrooms, Outdoor | — |
| Floor / location | Dropdown | O | FDS-03 floors | — |
| QR code | Auto | A | Printed and fixed in the area; scanning on the phone opens its tasks | Generated |
| Photo required on completion | Toggle | O | — | Off |
| Active | Toggle | M | — | On |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the area | closes / returns to the page with after-state |
| Print QR | Prints the area QR label | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HKS-P07 – PA Task Schedule Form** (build as a `:target` modal inside `housekeeping-setup/hks-07-public-areas-and-schedules.html`). Create or edit an area task schedule.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Area | Lookup | M | — | — |
| Task | Text | M | — | — |
| Frequency type | Radio | M | Every N hours, Daily at times, Weekly on days, Monthly on date | Daily at times |
| Times / interval | Time list / Number | M | — | — |
| Between | Time range | C | For every-N-hours | 07:00–23:00 |
| Shift | Dropdown | M | — | Morning |
| Minutes | Number | M | — | 15 |
| Checklist | Lookup | O | HKS-08 checklist for PA | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the schedule | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-07. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-08 – Inspection Checklists & Rules
- **File:** `housekeeping-setup/hks-08-inspection-checklists-and-rules.html` (+ one page per linked tab / step)
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Inspection
- **Purpose:** Inspection checklists by room type and task type, their items and weights, the pass mark, and rules saying which rooms are inspected.
- **Used by:** Executive Housekeeper (edit), Rooms Division Manager (approve pass mark)
- **Opened from:** Menu: Inspection
- **Leads to:** HKS-P08, HKS-P09, HKS-P10, HKS-O02, HKS-08-1, HKS-08-2
- **Specification:** Functional Specification section 5 › HKS-08 – build every line.

*Checklists (tab HKS-08-1)*

| Item | What it shows / does |
|---|---|
| Checklist | Name, applies to room types and task types (or PA areas), version, status (Draft, Active, Retired) |
| Items | Count; critical items count |
| Pass mark | % (default 85) |

*Items (inside a checklist)*

| Item | What it shows / does |
|---|---|
| Area | Entrance, Bedroom, Bathroom, Wardrobe, Minibar & amenities, Windows & balcony, Technical |
| Item | e.g. “Bed linen tight, no stains or hair”, “Toilet bowl clean incl. under rim”, “All lights working” |
| Weight | 1–5 |
| Critical | Yes / No (failing a critical item fails the room) |
| Photo on fail | Required / optional |

*Inspection rules (tab HKS-08-2)*

| Item | What it shows / does |
|---|---|
| Rule | Which rooms are inspected and how: by task type, VIP level, room type, attendant (new staff 100%), random % |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add checklist | Opens HKS-P08 Checklist Form | HKS-P08 |
| Add item | Opens HKS-P09 Checklist Item Form | HKS-P09 |
| Add rule | Opens HKS-P10 Inspection Rule Form | HKS-P10 |
| New version | Copies an active checklist into a new draft; activating it retires the old one (history keeps old results) | stays on screen (show after-state) |
| Print checklist | Prints HKS-O02 Checklist print | HKS-O02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-08-1 | Checklists tab | Tab | Checklists and items |
| HKS-08-2 | Inspection rules tab | Tab | Which rooms are inspected |
| HKS-P08 | Checklist Form | Pop-up | Create or edit a checklist |
| HKS-P09 | Checklist Item Form | Pop-up | Create or edit an item |
| HKS-P10 | Inspection Rule Form | Pop-up | Create or edit an inspection rule |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Checklist; Items; Pass mark; Area; Item; Weight; Critical; Photo on fail… |
| Writes | Checklists, items, rules, versions |
| Sends to | HK-08, HK-09, HM |

**Pop-up HKS-P08 – Checklist Form** (build as a `:target` modal inside `housekeeping-setup/hks-08-inspection-checklists-and-rules.html`). Create or edit a checklist.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Name | Text | M | — | — |
| Type | Radio | M | Room inspection, PA inspection, VIP check | Room inspection |
| Room types | Multi-select | C | Required for room checklists | — |
| Task types | Multi-select | C | — | DEP |
| Pass mark (%) | Number | M | 50–100; change needs approval | 85 |
| Status | Dropdown | M | Draft, Active, Retired | Draft |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the checklist | closes / returns to the page with after-state |
| Activate | Makes it active (retires the previous version for the same room / task types) | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HKS-P09 – Checklist Item Form** (build as a `:target` modal inside `housekeeping-setup/hks-08-inspection-checklists-and-rules.html`). Create or edit a checklist item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Area | Dropdown | M | Areas listed in HKS-08 | — |
| Item text | Text | M | Up to 150 characters; Malayalam / Hindi translation optional | — |
| Weight | Number | M | 1–5 | 1 |
| Critical | Toggle | O | — | Off |
| Photo on fail | Dropdown | M | Required, Optional | Optional |
| Sort order | Number | O | — | Next |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the item | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HKS-P10 – Inspection Rule Form** (build as a `:target` modal inside `housekeeping-setup/hks-08-inspection-checklists-and-rules.html`). Create or edit an inspection rule.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rule name | Text | M | — | — |
| When | Multi-select | M | Task type, VIP level, room type, arrival today, attendant skill level / new joiner (first 30 days) | — |
| Inspection | Radio | M | Full checklist, Spot check, Not required | Full checklist |
| Random % | Number | C | For spot check | 20 |
| Priority | Number | M | First matching rule applies | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the rule | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-08. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-09 – Room Standards, VIP Amenities & Turndown
- **File:** `housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html` (+ one page per linked tab / step)
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Room Standards
- **Purpose:** What is placed in each room type (standard set-up), what each VIP level receives, and which rooms get turndown and what amenity.
- **Used by:** Executive Housekeeper (edit), GM (approve VIP standards)
- **Opened from:** Menu: Room Standards
- **Leads to:** HKS-P11, HKS-P12, HKS-09-1, HKS-09-2, HKS-09-3
- **Specification:** Functional Specification section 5 › HKS-09 – build every line.

*Room set-up standard (tab HKS-09-1)*

| Item | What it shows / does |
|---|---|
| Room type | From RSS-03 |
| Item | Linen and amenity items from LNS (e.g. bath towel, hand towel, bath mat, bathrobe, slippers, shampoo, soap, dental kit, water bottles, tea / coffee sachets) |
| Quantity per guest / per room | Number |
| Replenish | Daily, On use, Departure only |

*VIP amenities (tab HKS-09-2)*

| Item | What it shows / does |
|---|---|
| VIP level | VIP1, VIP2, VIP3 (from RSS / FDS) |
| Amenity | e.g. Welcome fruit basket, Cookies, Flowers, Welcome card from GM, Wine / juice, Chocolates, Bathrobe upgrade |
| Prepared by | Housekeeping, F&B (amenity order raised to F&B) |

*Turndown (tab HKS-09-3)*

| Item | What it shows / does |
|---|---|
| Eligible when | VIP levels, room types, rate plans, guest request |
| Turndown time window | e.g. 18:00–21:00 |
| Turndown amenity | e.g. Chocolate, Breakfast door-knob card, Water, Slippers on bath mat |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit standard | Opens HKS-P11 Amenity Standard Form | HKS-P11 |
| Edit turndown rule | Opens HKS-P12 Turndown Rule Form | HKS-P12 |
| Copy room type | Copies a standard to another room type | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-09-1 | Room set-up tab | Tab | Standard items per room type |
| HKS-09-2 | VIP amenities tab | Tab | Amenities by VIP level |
| HKS-09-3 | Turndown tab | Tab | Eligibility and amenity |
| HKS-P11 | Amenity Standard Form | Pop-up | Edit a room or VIP standard |
| HKS-P12 | Turndown Rule Form | Pop-up | Edit turndown eligibility |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Room types (RSS), items (LNS), VIP levels |
| Writes | Standards, VIP amenities, turndown rules |
| Sends to | HK-23, HK-13, LN (expected consumption), HM |

**Pop-up HKS-P11 – Amenity Standard Form** (build as a `:target` modal inside `housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html`). Edit a room or VIP amenity standard.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Applies to | Radio + Dropdown | M | Room type or VIP level | — |
| Item | Lookup | M | Item master (LNS) | — |
| Quantity | Number | M | — | 1 |
| Per | Radio | M | Room, Guest, Night | Guest |
| Replenish | Dropdown | M | Daily, On use, Departure only, Arrival only | On use |
| Prepared by | Dropdown | M | Housekeeping, F&B | Housekeeping |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the line | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up HKS-P12 – Turndown Rule Form** (build as a `:target` modal inside `housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html`). Edit turndown eligibility and amenity.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Eligible VIP levels | Multi-select | O | — | VIP1–VIP3 |
| Eligible room types | Multi-select | O | — | Suites |
| Eligible rate plans | Multi-select | O | From RSS rate plans | — |
| On guest request | Toggle | O | — | On |
| Window | Time range | M | — | 18:00–21:00 |
| Amenity | Multi-select | O | Items | Chocolate, breakfast card |
| List generated at | Time | M | — | 17:00 |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the rule | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-09. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-10 – Allocation Rules
- **File:** `housekeeping-setup/hks-10-allocation-rules.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Housekeeping Setup › Tasks & Credits
- **Purpose:** Default rules for automatic room allocation and the workload limits.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Tasks & Credits
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HKS-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Default method | Radio | M | By section, By credits, Mixed | Mixed |
| Maximum credits per attendant | Number | M | 5–30 | 16 |
| Block publishing above | Number (%) | M | 100–150 of maximum | 120 |
| Floor travel credit | Number | O | Per extra floor in a sheet | 0.5 |
| Maximum floors per attendant | Number | O | 1–5 | 2 |
| Departures with arrivals first | Toggle | O | — | On |
| VIP rooms to skill level | Dropdown | O | Off, Level 2+, Level 3 | Level 3 |
| Language matching | Toggle | O | — | Off |
| Keep attendant on same rooms during a guest's stay | Toggle | O | Continuity for stayovers | On |
| Credit value | Number (minutes) | M | Minutes represented by 1 credit | 30 |
| Auto-generate time | Time | O | Draft plan made automatically at this time for review | 07:00 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves the rules; audit logged | stays on screen (show after-state) |
| Cancel | Discards changes | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Default method; Maximum credits per attendant; Block publishing above; Floor travel credit; Maximum floors per attendant; Departures with arrivals first; VIP rooms to skill level; Language matching… |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HKS-10. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-11 – Housekeeping Codes
- **File:** `housekeeping-setup/hks-11-housekeeping-codes.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Codes & Keys
- **Purpose:** Reason codes, room condition codes, refused-service reasons, OOO / OOS reasons and log categories used in housekeeping.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Codes & Keys
- **Leads to:** HKS-P13
- **Specification:** Functional Specification section 5 › HKS-11 – build every line.

*Code lists (tabs)*

| Item | What it shows / does |
|---|---|
| Status change reasons | e.g. Guest complaint, Re-clean, Wrong status, Power cut, Pest seen |
| OOO / OOS reasons | Repair, Renovation, Deep cleaning, Pest control, Painting, Water leakage, Electrical, Show room, Management hold |
| Room conditions | Twin made as king, Extra bed in room, Baby cot in room, Show room, Smell / paint, Under inspection |
| Refused-service reasons | Guest sleeping, Guest working, Guest unwell, Privacy, No reason given |
| Log categories | Instruction, Incident, Guest feedback, Maintenance, Staff, Lost key |
| Discrepancy outcomes | Housekeeping error, Front office error, Skip, Sleeper, Extra person |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add code | Opens HKS-P13 Code Form for the selected list | HKS-P13 |
| Deactivate | Hides the code from new entries | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P13 | Code Form | Pop-up | Create or edit a code in any list |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Status change reasons; OOO / OOS reasons; Room conditions; Refused-service reasons; Log categories; Discrepancy outcomes |
| Writes | Nothing (view only) |
| Sends to | HKS-P13 |

**Pop-up HKS-P13 – Code Form** (build as a `:target` modal inside `housekeeping-setup/hks-11-housekeeping-codes.html`). Create or edit a housekeeping code.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| List | Display | A | — | Selected list |
| Code | Text | M | Unique in the list, 2–8 characters | — |
| Description | Text | M | — | — |
| Needs note | Toggle | O | Entry requires a note | Off |
| Default for OOO | Toggle | C | Only in OOO / OOS list | Off |
| Active | Toggle | M | — | On |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the code | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-11. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-12 – Key Register
- **File:** `housekeeping-setup/hks-12-key-register.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Codes & Keys
- **Purpose:** Floor master, section and store keys (physical or key cards) used by housekeeping staff.
- **Used by:** Executive Housekeeper, System Administrator
- **Opened from:** Menu: Codes & Keys
- **Leads to:** HKS-P14
- **Specification:** Functional Specification section 5 › HKS-12 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Key no. | Number / tag |
| Type | Floor master, Section master, Grand master, Store key, Linen room key |
| Opens | Floors / sections / rooms |
| Physical / card | Physical key or key card (encoded through the door-lock system FDS-15) |
| Holder role | Roles allowed to take it |
| Status | Available, Issued, Lost, Retired |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add key | Opens HKS-P14 Key Form | HKS-P14 |
| Retire | Retires a key (after loss and re-keying) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P14 | Key Form | Pop-up | Create or edit a key |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Key no.; Type; Opens; Physical / card; Holder role; Status |
| Writes | Nothing (view only) |
| Sends to | HK-22 |

**Pop-up HKS-P14 – Key Form** (build as a `:target` modal inside `housekeeping-setup/hks-12-key-register.html`). Create or edit a key.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Key no. | Text | M | Unique | — |
| Type | Dropdown | M | Types listed in HKS-12 | Section master |
| Opens | Multi-select | M | Floors / sections | — |
| Physical / card | Radio | M | — | Card |
| Allowed roles | Multi-select | M | — | Room attendant, Floor supervisor |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the key | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-12. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-13 – Attendant Cleaning Steps
- **File:** `housekeeping-setup/hks-13-attendant-cleaning-steps.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Tasks & Credits
- **Purpose:** The step-by-step cleaning checklist an attendant sees on the phone for each task type (separate from the supervisor's inspection checklist).
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Tasks & Credits
- **Leads to:** HKS-P15
- **Specification:** Functional Specification section 5 › HKS-13 – build every line.

*Columns*

| Item | What it shows / does |
|---|---|
| Task type | DEP, STY, TCH, ARR, TDN |
| Step | e.g. Knock and announce, Open curtains and windows, Strip bed, Remove trash, Clean bathroom, Make bed, Dust, Replenish amenities, Vacuum, Final check, Report issues |
| Mandatory tick | Yes / No (the attendant cannot finish without ticking) |
| Count entry | Linen / amenity count asked at this step |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add step | Opens HKS-P15 Cleaning Step Form | HKS-P15 |
| Re-order | Drag steps | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HKS-P15 | Cleaning Step Form | Pop-up | Create or edit a cleaning step |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Task type; Step; Mandatory tick; Count entry |
| Writes | Nothing (view only) |
| Sends to | HM-04 Room Task |

**Pop-up HKS-P15 – Cleaning Step Form** (build as a `:target` modal inside `housekeeping-setup/hks-13-attendant-cleaning-steps.html`). Create or edit a cleaning step.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Task type | Dropdown | M | — | — |
| Step text | Text | M | English; Malayalam / Hindi optional | — |
| Mandatory tick | Toggle | O | — | Off |
| Asks for count of | Multi-select | O | Linen / amenity items | — |
| Photo | Dropdown | O | None, Optional, Required | None |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the step | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HKS-13. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-14 – Mobile App Settings
- **File:** `housekeeping-setup/hks-14-mobile-app-settings.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Housekeeping Setup › Mobile & Plans
- **Purpose:** How the Housekeeping Mobile App behaves for this hotel.
- **Used by:** System Administrator, Executive Housekeeper
- **Opened from:** Menu: Mobile & Plans
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HKS-14 – build every line.

*Features on the app*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Minibar count from app | Toggle | O | Requires Minibar (MB) | On |
| Laundry pickup from app | Toggle | O | Requires Laundry (LA) | On |
| Found item from app | Toggle | O | Requires Lost & Found (LF) | On |
| Raise work order from app | Toggle | O | Requires Engineering (MT) | On |
| Linen / amenity counts | Dropdown | O | Off, Per room, End of shift | Per room |

*Occupancy checks*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Occupancy check times | Time list | O | For discrepancies | 11:00, 17:00 |

*Controls*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Start requires scanning room QR / NFC tag | Toggle | O | Proves presence in room | Off |
| Show guest name to attendants | Toggle | O | — | Off |
| Photos stored for | Number (days) | M | 30–365 | 90 |
| Offline queue limit | Number (hours) | M | Actions older than this need supervisor check | 8 |
| Languages | Multi-select | M | English, Malayalam, Hindi | English, Malayalam |
| Device policy | Radio | M | Hotel devices only, Personal phones allowed | Hotel devices only |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves settings; app picks them up at next sync | stays on screen (show after-state) |
| Test on a device | Sends a test task to a chosen device | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Minibar count from app; Laundry pickup from app; Found item from app; Raise work order from app; Linen / amenity counts; Occupancy check times; Start requires scanning room QR / NFC tag; Show guest name to attendants… |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HKS-14. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-15 – Guest Service Settings
- **File:** `housekeeping-setup/hks-15-guest-service-settings.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Housekeeping Setup › Status & Guest Service
- **Purpose:** Do not disturb, refused service, service later and green choice settings.
- **Used by:** Executive Housekeeper (edit), GM (approve)
- **Opened from:** Menu: Status & Guest Service
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HKS-15 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| DND check time | Time | M | Rooms on DND at this time get a call from the front desk | 14:00 |
| DND welfare check after | Number (hours) | M | Continuous DND hours before duty manager + security check | 24 |
| Welfare check by | Multi-select | M | Duty Manager, Security, Executive Housekeeper | Duty Manager, Security |
| Service later window | Time range | O | Latest time service can be given | until 18:00 |
| Green choice offered | Toggle | O | Guest can skip service | On |
| Green choice reward | Dropdown | C | None, Loyalty points, F&B voucher (value), Donation | None (to confirm) |
| Reward value | Number / Currency | C | — | — |
| Maximum nights without service | Number | O | Room serviced at least every N nights anyway | 3 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves settings; audit logged | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: DND check time; DND welfare check after; Welfare check by; Service later window; Green choice offered; Green choice reward; Reward value; Maximum nights without service |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HKS-15. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-16 – Floor Plans
- **File:** `housekeeping-setup/hks-16-floor-plans.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Housekeeping Setup › Mobile & Plans
- **Purpose:** Floor layout images with room positions for the floor view of the room status board.
- **Used by:** System Administrator
- **Opened from:** Menu: Mobile & Plans; HKS-03
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HKS-16 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Floor | Dropdown | M | FDS-03 floors | — |
| Plan image | File upload | M | PNG / JPG / PDF up to 10 MB | — |
| Room positions | Drag | O | Drag room tiles onto the image | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Upload | Uploads the plan | stays on screen (show after-state) |
| Place rooms | Enters placement mode; Save writes positions | stays on screen (show after-state) |
| Remove plan | Removes the plan (floor view falls back to tiles) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Floor; Plan image; Room positions |
| Sends to | HK-02-3 Floor plan view |

➡ **Run the Screen Gate (A5) for HKS-16. Record evidence. Mark Done. Only then start the next screen.**

##### HKS-17 – Housekeeping Alerts & Escalation
- **File:** `housekeeping-setup/hks-17-housekeeping-alerts-and-escalation.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Housekeeping Setup › Alerts
- **Purpose:** Thresholds and recipients for housekeeping alerts.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Alerts; HKS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HKS-17 – build every line.

*Alert lines (one per alert)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alert | Display | A | Room over standard time; VIP room not inspected before ETA; inspection waiting too long; queue guest waiting; DND over limit; OOO ending; key not returned; request overdue | — |
| Threshold | Number | M | Minutes / hours / % per alert | Room over time +50%; VIP 120 min; inspection 30 min; queue 15 min |
| Level 1 / 2 / 3 recipients | Multi-select | M | Roles or users | Supervisor / Executive Housekeeper / Duty Manager |
| Escalate after | Number (minutes) | O | — | 15 |
| Channel | Multi-select | M | In-app, Mobile push, SMS, Email | In-app, Mobile push |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves alert settings | stays on screen (show after-state) |
| Send test | Sends a test alert to level 1 | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Alert |
| Writes | Saves: Threshold; Level 1 / 2 / 3 recipients; Escalate after; Channel; Active |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HKS-17. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up housekeeping before go-live** – screen path: RSS-03/04 → FDS-02/03 → HKS-02 → HKS-03 → HKS-04 → HKS-05 → HKS-10 → HKS-08 → HKS-13 → HKS-09 → HKS-06 → HKS-07 → HKS-11 → HKS-12 → HKS-14 → HKS-17 → HKS-01
1. Room types and rooms are confirmed in Reservation Setup (RSS-03, RSS-04); floors, blocks and status codes in Front Desk Setup (FDS-02, FDS-03).
2. The Executive Housekeeper sets status rules (HKS-02) and guest service settings (HKS-15).
3. Sections are created and every room is placed in one section (HKS-03).
4. Staff are synced from HR and given housekeeping profiles, home sections and mobile logins; shift codes are created (HKS-04).
5. Task types, credits by room type and the linen-change cycle are entered (HKS-05); allocation rules are set (HKS-10).
6. Inspection checklists, items and rules are created and activated (HKS-08); cleaning steps for the phone are entered (HKS-13).
7. Room standards, VIP amenities and turndown rules are entered (HKS-09); deep-clean jobs (HKS-06) and public areas with schedules (HKS-07).
8. Codes, keys, mobile settings, floor plans and alerts are completed (HKS-11, HKS-12, HKS-14, HKS-16, HKS-17).
9. Validation (HKS-X01) on HKS-01 must show no missing items; a test task is sent to one phone; the GM signs off the approval document.

**F2. Changing a setting that needs approval** – screen path: HKS-05 / HKS-08 / HKS-15 → DA-03 → HKS-X02
1. The user edits credits, pass mark, inspection rules, DND rules or VIP standards and saves.
2. The change is stored as Pending approval and sent to the approver (Rooms Division Manager / GM) in the approvals inbox (DA-03).
3. Until approved, the old value stays in use; the screen shows a Pending approval banner.
4. On approval the new value becomes active from the next business date (or immediately if chosen); on rejection the request closes with the reason.
5. Every step is in the audit log (HKS-X02).

**F3. New checklist version** – screen path: HKS-08 → HKS-P08 → HKS-P09
1. The Executive Housekeeper opens an active checklist and chooses New version.
2. A draft copy is made; items are added, changed or removed; weights and critical flags set.
3. On Activate the old version is retired; past inspections keep their old version for reports.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Setup record status*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Created, not yet used | Executive Housekeeper | Active |
| Active | Used by housekeeping | Save / approval | Inactive, Retired (checklists) |
| Pending approval | Change waiting for approver | System | Active (approved), previous value kept (rejected) |
| Inactive | Hidden from new use; history kept | Executive Housekeeper | Active |
| Retired | Old checklist version | New version activated | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| HKS-X01 | Setup validation | Run validation on HKS-01; before go-live | Checks completeness: rooms in sections, credits and checklists for every room type, staff with sections, inspection right exists |
| HKS-X02 | Setup audit logger | Every setup change | Writes old and new value, user and time; changes needing approval wait in DA-03 |
| HKS-X03 | Settings publisher | On save | Pushes changed settings to HK, the allocation engine and the mobile app (next sync) |

Build each output / report as a print-ready page in `housekeeping-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| HKS-O01 | Settings audit report | Every setting with value, last change, who changed it | PDF / Excel |
| HKS-O02 | Checklist print | Inspection checklist and cleaning steps for training and paper fallback | PDF |
| HKS-O03 | Area QR labels | QR labels for public areas and rooms | PDF labels |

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

1. **`docs/HKS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/HKS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/HKS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/HKS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Housekeeping Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/HKS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| HKS-01 | Housekeeping Setup Home | Main screen | housekeeping-setup/hks-01-housekeeping-setup-home.html | Not started |  |
| HKS-P16 | Import Setup Data | Pop-up | housekeeping-setup/hks-01-housekeeping-setup-home.html#hks-p16 | Not started |  |
| HKS-02 | Housekeeping Status Rules | Main screen | housekeeping-setup/hks-02-housekeeping-status-rules.html | Not started |  |
| HKS-03 | Sections | Main screen | housekeeping-setup/hks-03-sections.html | Not started |  |
| HKS-P01 | Section Form | Pop-up | housekeeping-setup/hks-03-sections.html#hks-p01 | Not started |  |
| HKS-04 | Housekeeping Staff & Shifts | Main screen | housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html | Not started |  |
| HKS-04-1 | Staff profiles tab | Sub-screen | housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html#hks-04-1 | Not started |  |
| HKS-04-2 | Shift codes tab | Sub-screen | housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html#hks-04-2 | Not started |  |
| HKS-P02 | Staff Housekeeping Profile | Pop-up | housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html#hks-p02 | Not started |  |
| HKS-P03 | Shift Code Form | Pop-up | housekeeping-setup/hks-04-housekeeping-staff-and-shifts.html#hks-p03 | Not started |  |
| HKS-05 | Task Types & Credits | Main screen | housekeeping-setup/hks-05-task-types-and-credits.html | Not started |  |
| HKS-P04 | Task Type Form | Pop-up | housekeeping-setup/hks-05-task-types-and-credits.html#hks-p04 | Not started |  |
| HKS-06 | Deep Cleaning Rotation | Main screen | housekeeping-setup/hks-06-deep-cleaning-rotation.html | Not started |  |
| HKS-P05 | Deep Clean Job Form | Pop-up | housekeeping-setup/hks-06-deep-cleaning-rotation.html#hks-p05 | Not started |  |
| HKS-07 | Public Areas & Schedules | Main screen | housekeeping-setup/hks-07-public-areas-and-schedules.html | Not started |  |
| HKS-07-1 | Areas tab | Sub-screen | housekeeping-setup/hks-07-public-areas-and-schedules.html#hks-07-1 | Not started |  |
| HKS-07-2 | Schedules tab | Sub-screen | housekeeping-setup/hks-07-public-areas-and-schedules.html#hks-07-2 | Not started |  |
| HKS-P06 | Public Area Form | Pop-up | housekeeping-setup/hks-07-public-areas-and-schedules.html#hks-p06 | Not started |  |
| HKS-P07 | PA Task Schedule Form | Pop-up | housekeeping-setup/hks-07-public-areas-and-schedules.html#hks-p07 | Not started |  |
| HKS-08 | Inspection Checklists & Rules | Main screen | housekeeping-setup/hks-08-inspection-checklists-and-rules.html | Not started |  |
| HKS-08-1 | Checklists tab | Sub-screen | housekeeping-setup/hks-08-inspection-checklists-and-rules.html#hks-08-1 | Not started |  |
| HKS-08-2 | Inspection rules tab | Sub-screen | housekeeping-setup/hks-08-inspection-checklists-and-rules.html#hks-08-2 | Not started |  |
| HKS-P08 | Checklist Form | Pop-up | housekeeping-setup/hks-08-inspection-checklists-and-rules.html#hks-p08 | Not started |  |
| HKS-P09 | Checklist Item Form | Pop-up | housekeeping-setup/hks-08-inspection-checklists-and-rules.html#hks-p09 | Not started |  |
| HKS-P10 | Inspection Rule Form | Pop-up | housekeeping-setup/hks-08-inspection-checklists-and-rules.html#hks-p10 | Not started |  |
| HKS-09 | Room Standards, VIP Amenities & Turndown | Main screen | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html | Not started |  |
| HKS-09-1 | Room set-up tab | Sub-screen | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html#hks-09-1 | Not started |  |
| HKS-09-2 | VIP amenities tab | Sub-screen | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html#hks-09-2 | Not started |  |
| HKS-09-3 | Turndown tab | Sub-screen | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html#hks-09-3 | Not started |  |
| HKS-P11 | Amenity Standard Form | Pop-up | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html#hks-p11 | Not started |  |
| HKS-P12 | Turndown Rule Form | Pop-up | housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown.html#hks-p12 | Not started |  |
| HKS-10 | Allocation Rules | Main screen | housekeeping-setup/hks-10-allocation-rules.html | Not started |  |
| HKS-11 | Housekeeping Codes | Main screen | housekeeping-setup/hks-11-housekeeping-codes.html | Not started |  |
| HKS-P13 | Code Form | Pop-up | housekeeping-setup/hks-11-housekeeping-codes.html#hks-p13 | Not started |  |
| HKS-12 | Key Register | Main screen | housekeeping-setup/hks-12-key-register.html | Not started |  |
| HKS-P14 | Key Form | Pop-up | housekeeping-setup/hks-12-key-register.html#hks-p14 | Not started |  |
| HKS-13 | Attendant Cleaning Steps | Main screen | housekeeping-setup/hks-13-attendant-cleaning-steps.html | Not started |  |
| HKS-P15 | Cleaning Step Form | Pop-up | housekeeping-setup/hks-13-attendant-cleaning-steps.html#hks-p15 | Not started |  |
| HKS-14 | Mobile App Settings | Main screen | housekeeping-setup/hks-14-mobile-app-settings.html | Not started |  |
| HKS-15 | Guest Service Settings | Main screen | housekeeping-setup/hks-15-guest-service-settings.html | Not started |  |
| HKS-16 | Floor Plans | Main screen | housekeeping-setup/hks-16-floor-plans.html | Not started |  |
| HKS-17 | Housekeeping Alerts & Escalation | Main screen | housekeeping-setup/hks-17-housekeeping-alerts-and-escalation.html | Not started |  |
| HKS-X01 | Setup validation | Background process |  | Not started |  |
| HKS-X02 | Setup audit logger | Background process |  | Not started |  |
| HKS-X03 | Settings publisher | Background process |  | Not started |  |
| HKS-O01 | Settings audit report | Output / report | housekeeping-setup/print/hks-o01-settings-audit-report.html | Not started |  |
| HKS-O02 | Checklist print | Output / report | housekeeping-setup/print/hks-o02-checklist-print.html | Not started |  |
| HKS-O03 | Area QR labels | Output / report | housekeeping-setup/print/hks-o03-area-qr-labels.html | Not started |  |
