# Analytics & Reports Module (AN) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `AN-01_Analytics_and_Reports_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `AN-02_Analytics_and_Reports_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `AN-03_Analytics_and_Reports_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Analytics & Reports Setup (ANS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Analytics & Reports Module** – 10 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 3 background processes and 9 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Analytics & Reports module: the hotel-wide report library (every module's reports in one place), the flash report, manager's report, occupancy and revenue statistics, guest statistics (nationality, repeat, source), collections and outstanding, audit trail and security reports, a report viewer with filters and exports, scheduled distribution, saved views, and an ad-hoc analysis builder for managers.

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
4. Create **`docs/AN_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/AN_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Analytics & Reports Module build – HTML + CSS only, follow docs/AN_BUILD_INSTRUCTIONS.md and docs/AN_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/AN_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: ReportDefinition / SavedView / Schedule / Delivery / ExportLog – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/AN_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `analytics-and-reports/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="AN-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="an-p01" data-code="AN-P01">`, opened by `href="#an-p01"` (or from another page `page.html#an-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Library | AN-01 | All reports |
| Viewer | AN-02 | Open report |
| Flash Report | AN-03 | Daily flash |
| Manager's Report | AN-04 | Day / MTD / YTD |
| Statistics | AN-05 | Occupancy and revenue statistics |
| Guests | AN-06 | Guest statistics |
| Collections | AN-07 | Collections and outstanding |
| Audit Trail | AN-08 | Audit reports |
| Schedules | AN-09 | My scheduled reports |
| Analysis | AN-10 | Ad-hoc analysis |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| FD-08 | AN-07 |
| FN-03 | AN-07 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All modules | Report data; each module lists its own reports (e.g. HK-R01, FD-R12, RT-R01) – all available here. |
| Dashboards & Approvals (DA) | Widgets drill into these reports. |
| MIS & Budgeting (MS) | Budget figures for manager's report. |
| Super Admin – System & Audit | Audit log data. |
| Analytics & Reports Setup (ANS) | Definitions, distribution, schedules, access. |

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

##### AN-01 – Report Library
- **File:** `analytics-and-reports/an-01-report-library.html`
- **Type:** List  ·  **In sidebar:** Yes – Analytics & Reports › Library
- **Purpose:** All reports the user may run, by category.
- **Used by:** All managers
- **Opened from:** Menu: Library
- **Leads to:** AN-02, AN-P02
- **Specification:** Functional Specification section 5 › AN-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Search | Text | O | Name, code, keyword | — |
| Category | Tabs | O | Front office, Reservations, Revenue, Housekeeping, Engineering, F&B, Banquets, Purchase & stores, Finance, Tax, HR, Management, Audit | — |
| Report card | Display | A | Code, name, description, last run, favourite star | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens AN-02 Report Viewer | AN-02 |
| Favourite | Adds to favourites | stays on screen (show after-state) |
| Schedule | Opens AN-P02 Report Schedule | AN-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Report card |
| Writes | Nothing (view only) |
| Sends to | AN-02, AN-P02 |

➡ **Run the Screen Gate (A5) for AN-01. Record evidence. Mark Done. Only then start the next screen.**

##### AN-02 – Report Viewer
- **File:** `analytics-and-reports/an-02-report-viewer.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Viewer
- **Purpose:** Run a report with filters, view, drill-down and export.
- **Used by:** All managers
- **Opened from:** Menu: Viewer; AN-01
- **Leads to:** AN-P01, AN-P02
- **Specification:** Functional Specification section 5 › AN-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Filters | Mixed | C | Per report definition (date range, property, department, room type, segment, user…) | Saved defaults |
| Layout | Dropdown | O | Table, grouped, chart | Table |
| Columns | Multi-select | O | Show / hide; order | Default |
| Saved view | Lookup | O | Personal or shared views | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Shows the report | stays on screen (show after-state) |
| Drill down | Opens the source record or a sub-report | stays on screen (show after-state) |
| Export | PDF / Excel / CSV (logged) | stays on screen (show after-state) |
| Save view | Opens AN-P01 Save View | AN-P01 |
| Schedule | Opens AN-P02 Report Schedule | AN-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| AN-P01 | Save View | Pop-up | Save filters and layout |
| AN-P02 | Report Schedule | Pop-up | Schedule a report to recipients |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Layout; Columns; Saved view |
| Sends to | AN-P01, AN-P02 |

**Pop-up AN-P01 – Save View** (build as a `:target` modal inside `analytics-and-reports/an-02-report-viewer.html`). Save filters and layout as a view.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Name | Text | M | — | — |
| Share with | Multi-select | O | Roles / users | Only me |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the record | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up AN-P02 – Report Schedule** (build as a `:target` modal inside `analytics-and-reports/an-02-report-viewer.html`; also opened from AN-01, AN-09). Send a report automatically.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Report / view | Display | A | — | — |
| Frequency | Dropdown | M | Daily, Weekly (day), Monthly (date), After night audit | Daily |
| Time | Time | C | — | 07:30 |
| Format | Dropdown | M | PDF, Excel, Link | PDF |
| Recipients | Multi-select | M | Users, distribution lists (ANS), external emails (permission) | — |
| Channel | Multi-select | M | Email, WhatsApp | Email |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the schedule (AN-X01) | AN-X01 |

➡ **Run the Screen Gate (A5) for AN-02. Record evidence. Mark Done. Only then start the next screen.**

##### AN-03 – Flash Report
- **File:** `analytics-and-reports/an-03-flash-report.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Flash Report
- **Purpose:** One-page daily summary after the night audit.
- **Used by:** GM, Owner, HODs
- **Opened from:** Menu: Flash Report
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rooms | Display | A | Rooms available, occupied, OOO, comp, house use; occupancy %, double occupancy, ADR, RevPAR, room revenue | — |
| Revenue by department | Display | A | Rooms, F&B (by outlet), banquets, minibar, laundry, other – day / MTD / budget / LY | — |
| F&B | Display | A | Covers, average check by outlet | — |
| Movement | Display | A | Arrivals, departures, walk-ins, no-shows, cancellations, in-house guests, foreign nationals | — |
| Money | Display | A | Collections by mode, deposits received, city ledger transfers, guest ledger balance | — |
| Tomorrow | Display | A | Expected arrivals, departures, occupancy, VIPs, groups, events | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export / send | PDF; send now to the flash distribution list | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Rooms; Revenue by department; F&B; Movement; Money; Tomorrow |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-03. Record evidence. Mark Done. Only then start the next screen.**

##### AN-04 – Manager's Report
- **File:** `analytics-and-reports/an-04-manager-s-report.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Manager's Report
- **Purpose:** Day, month-to-date and year-to-date against budget and last year by department.
- **Used by:** GM, FC, Owner
- **Opened from:** Menu: Manager's Report
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | — | Yesterday |
| Lines | Display | A | Revenue lines, statistics (occupancy, ADR, RevPAR, covers, average checks), key costs (payroll %, food cost %) – Today / MTD / YTD × Actual / Budget / LY / variance | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | PDF / Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Saves: Date |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-04. Record evidence. Mark Done. Only then start the next screen.**

##### AN-05 – Occupancy & Revenue Statistics
- **File:** `analytics-and-reports/an-05-occupancy-and-revenue-statistics.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Statistics
- **Purpose:** Statistics by any dimension and period.
- **Used by:** GM, Revenue Manager, Sales
- **Opened from:** Menu: Statistics
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / dimension | Filters | M | Room type, segment, source, channel, company / agent, nationality, rate plan, day of week | — |
| Measures | Display | A | Room nights, occupancy, ADR, revenue, share %, LOS, lead time | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Chart | Toggle chart | stays on screen (show after-state) |
| Export | Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Measures |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-05. Record evidence. Mark Done. Only then start the next screen.**

##### AN-06 – Guest Statistics
- **File:** `analytics-and-reports/an-06-guest-statistics.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Guests
- **Purpose:** Who our guests are.
- **Used by:** GM, Sales, Front Office Manager
- **Opened from:** Menu: Guests
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Measures | Display | A | Repeat guest %, top repeat guests, nationality and state mix, foreign arrivals (Form C), purpose of visit, age groups (if captured), loyalty members, review scores | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel (guest-level export needs permission and is logged) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Measures |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-06. Record evidence. Mark Done. Only then start the next screen.**

##### AN-07 – Collections & Outstanding
- **File:** `analytics-and-reports/an-07-collections-and-outstanding.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Collections
- **Purpose:** Money received and owed.
- **Used by:** FC, GM
- **Opened from:** Menu: Collections
- **Leads to:** FN-03, FD-08
- **Specification:** Functional Specification section 5 › AN-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Collections | Display | A | By mode and day / MTD | — |
| Outstanding | Display | A | Guest ledger (in-house balances), city ledger ageing, advance deposits held, banquet advances | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Opens FN-03 / FD-08 | FN-03, FD-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Collections; Outstanding |
| Writes | Nothing (view only) |
| Sends to | FN-03, FD-08 |

➡ **Run the Screen Gate (A5) for AN-07. Record evidence. Mark Done. Only then start the next screen.**

##### AN-08 – Audit Trail Reports
- **File:** `analytics-and-reports/an-08-audit-trail-reports.html`
- **Type:** Report  ·  **In sidebar:** Yes – Analytics & Reports › Audit Trail
- **Purpose:** Who did what: changes, overrides, logins and exports.
- **Used by:** FC, GM, Internal auditor
- **Opened from:** Menu: Audit Trail
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Report | Dropdown | M | User activity, Login history, Rate changes, Posting voids and corrections, Discounts and comps, Setting changes, Data exports, Re-opened bills, Room status overrides | — |
| Period / user / module | Filters | O | — | — |
| Lines | Display | A | Time, user, device / IP, module, record, action, old value, new value, approver | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | PDF / Excel (logged) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Saves: Report |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-08. Record evidence. Mark Done. Only then start the next screen.**

##### AN-09 – My Scheduled Reports
- **File:** `analytics-and-reports/an-09-my-scheduled-reports.html`
- **Type:** List  ·  **In sidebar:** Yes – Analytics & Reports › Schedules
- **Purpose:** Schedules created by or sent to the user.
- **Used by:** All managers
- **Opened from:** Menu: Schedules
- **Leads to:** AN-P02
- **Specification:** Functional Specification section 5 › AN-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Schedule / report / frequency / recipients / last sent / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit | Opens AN-P02 Report Schedule | AN-P02 |
| Pause / delete | — | stays on screen (show after-state) |
| Send now | Sends immediately | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Schedule / report / frequency / recipients / last sent / status |
| Writes | Nothing (view only) |
| Sends to | AN-P02 |

➡ **Run the Screen Gate (A5) for AN-09. Record evidence. Mark Done. Only then start the next screen.**

##### AN-10 – Ad-hoc Analysis
- **File:** `analytics-and-reports/an-10-ad-hoc-analysis.html`
- **Type:** Builder  ·  **In sidebar:** Yes – Analytics & Reports › Analysis
- **Purpose:** Pivot-style analysis on approved data sets.
- **Used by:** GM, FC, Revenue Manager, Analysts
- **Opened from:** Menu: Analysis
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AN-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Data set | Dropdown | M | Reservations, stays, folio postings, POS checks, purchases, work orders, attendance (ANS-approved data sets) | — |
| Rows / columns / values / filters | Drag and drop | M | — | — |
| Chart | Dropdown | O | Bar, line, pie, table | Table |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Builds the analysis | stays on screen (show after-state) |
| Save as report | Saves to the library (permission) | stays on screen (show after-state) |
| Export | Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Data set; Rows / columns / values / filters; Chart |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AN-10. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Daily reports after night audit** – screen path: FD-21 → AN-X02 → AN-X01 → AN-03 / AN-02
1. The night audit finishes; AN-X02 refreshes the reporting data.
2. AN-X01 sends the flash report and other night-audit reports to distribution lists.
3. Managers open the library, run reports with saved views, drill into details and export when needed; exports are logged.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Scheduled report delivery*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Scheduled | Waiting for time | AN-X01 | Running |
| Running | Generating | AN-X01 | Sent, Failed |
| Sent | Delivered | AN-X01 | — |
| Failed | Error (retry 3 times) | AN-X01 | Running |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| AN-X01 | Report scheduler | Schedule time / after night audit | Runs and sends scheduled reports; retries; logs delivery |
| AN-X02 | Report data mart refresh | Night audit and hourly | Refreshes reporting tables for fast reports |
| AN-X03 | Export logger | Every export | Logs user, report, filters, rows, time |

Build each output / report as a print-ready page in `analytics-and-reports/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| AN-O01 | Flash report | Daily flash | PDF / email / WhatsApp |
| AN-O02 | Manager's report | Daily / monthly | PDF |
| AN-R01 | Flash report | — | Date |
| AN-R02 | Manager's report | — | Date |
| AN-R03 | Statistics | — | Period |
| AN-R04 | Guest statistics | — | Period |
| AN-R05 | Collections and outstanding | — | Date |
| AN-R06 | Audit trail set | — | Period |
| AN-R07 | Report usage | Who runs what | Period |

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

1. **`docs/AN_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/AN_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/AN_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/AN_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Analytics & Reports Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/AN_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| AN-01 | Report Library | Main screen | analytics-and-reports/an-01-report-library.html | Not started |  |
| AN-02 | Report Viewer | Main screen | analytics-and-reports/an-02-report-viewer.html | Not started |  |
| AN-P01 | Save View | Pop-up | analytics-and-reports/an-02-report-viewer.html#an-p01 | Not started |  |
| AN-P02 | Report Schedule | Pop-up | analytics-and-reports/an-02-report-viewer.html#an-p02 | Not started |  |
| AN-03 | Flash Report | Main screen | analytics-and-reports/an-03-flash-report.html | Not started |  |
| AN-04 | Manager's Report | Main screen | analytics-and-reports/an-04-manager-s-report.html | Not started |  |
| AN-05 | Occupancy & Revenue Statistics | Main screen | analytics-and-reports/an-05-occupancy-and-revenue-statistics.html | Not started |  |
| AN-06 | Guest Statistics | Main screen | analytics-and-reports/an-06-guest-statistics.html | Not started |  |
| AN-07 | Collections & Outstanding | Main screen | analytics-and-reports/an-07-collections-and-outstanding.html | Not started |  |
| AN-08 | Audit Trail Reports | Main screen | analytics-and-reports/an-08-audit-trail-reports.html | Not started |  |
| AN-09 | My Scheduled Reports | Main screen | analytics-and-reports/an-09-my-scheduled-reports.html | Not started |  |
| AN-10 | Ad-hoc Analysis | Main screen | analytics-and-reports/an-10-ad-hoc-analysis.html | Not started |  |
| AN-X01 | Report scheduler | Background process |  | Not started |  |
| AN-X02 | Report data mart refresh | Background process |  | Not started |  |
| AN-X03 | Export logger | Background process |  | Not started |  |
| AN-O01 | Flash report | Output / report | analytics-and-reports/print/an-o01-flash-report.html | Not started |  |
| AN-O02 | Manager's report | Output / report | analytics-and-reports/print/an-o02-manager-s-report.html | Not started |  |
| AN-R01 | Flash report | Output / report | analytics-and-reports/print/an-r01-flash-report.html | Not started |  |
| AN-R02 | Manager's report | Output / report | analytics-and-reports/print/an-r02-manager-s-report.html | Not started |  |
| AN-R03 | Statistics | Output / report | analytics-and-reports/print/an-r03-statistics.html | Not started |  |
| AN-R04 | Guest statistics | Output / report | analytics-and-reports/print/an-r04-guest-statistics.html | Not started |  |
| AN-R05 | Collections and outstanding | Output / report | analytics-and-reports/print/an-r05-collections-and-outstanding.html | Not started |  |
| AN-R06 | Audit trail set | Output / report | analytics-and-reports/print/an-r06-audit-trail-set.html | Not started |  |
| AN-R07 | Report usage | Output / report | analytics-and-reports/print/an-r07-report-usage.html | Not started |  |
