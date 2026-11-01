# Engineering Setup (MTS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `MTS-01_Engineering_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `MTS-02_Engineering_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `MTS-03_Engineering_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Engineering & Maintenance Module (MT)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Engineering Setup** – 12 main screens, 0 sub-screens (tabs / steps / panels), 3 pop-up windows, and static result states for 2 background processes and 2 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Engineering Setup module: trades and categories, problem codes with default priority, SLA by priority, technicians and shifts, locations (public and back-of-house areas), asset categories and the asset master, PM schedules and checklists, guest room PM checklist and rotation, utility meters and thresholds, contractors and AMC contracts, compliance items, cost rates and alerts used by Engineering & Maintenance (MT).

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
4. Create **`docs/MTS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/MTS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Engineering Setup build – HTML + CSS only, follow docs/MTS_BUILD_INSTRUCTIONS.md and docs/MTS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/MTS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Category / Problem / SLA / Technician / Location / Asset / PMSchedule / RoomPMSetting / Meter / Contract / ComplianceItem – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/MTS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `engineering-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="MTS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="mts-p01" data-code="MTS-P01">`, opened by `href="#mts-p01"` (or from another page `page.html#mts-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Setup Home | MTS-01 | Checklist |
| Categories & Problems | MTS-02 | Trades, problem codes |
| SLA & Escalation | MTS-03 | Targets and escalation |
| Technicians | MTS-04 | Technicians and rates |
| Locations | MTS-05 | Areas and plant rooms |
| Assets | MTS-06 | Asset categories and master |
| PM Schedules | MTS-07 | Schedules and checklists; MTS-08 room PM |
| Meters | MTS-09 | Meters and thresholds |
| Contractors & AMC | MTS-10 | Contracts |
| Compliance | MTS-11 | Compliance items |
| Limits & Alerts | MTS-12 | Cost rates, limits, alerts |

For a setup module, the sidebar shows only **MTS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other MTS screen opens from its card on MTS-01. If the setup home in this module is not MTS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Engineering & Maintenance (MT) | Uses all settings. |
| Housekeeping Setup (HKS) | Public areas list shared (HKS-07); problem categories shown on HK-P08. |
| Purchase / Accounts | Vendors, fixed asset link. |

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

##### MTS-01 – Engineering Setup Home
- **File:** `engineering-setup/mts-01-engineering-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Engineering Setup › Setup Home
- **Purpose:** Checklist.
- **Used by:** Chief Engineer, Administrator
- **Opened from:** Menu: Setup Home
- **Leads to:** MTS-02, MTS-12, MTS-X01, MTS-P03
- **Specification:** Functional Specification section 5 › MTS-01 – build every line.

| Item | What it shows / does |
|---|---|
| Cards | Categories, problem codes, SLA, technicians with logins, locations, assets imported, PM schedules for critical assets, room PM, meters, contracts, compliance items |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens MTS-02 to MTS-12 | MTS-02, MTS-12 |
| Validate | Runs MTS-X01 | MTS-X01 |
| Import assets | Opens MTS-P03 Import | MTS-P03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MTS-P03 | Import | Pop-up | Import assets, PM schedules, meters from Excel |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Cards |
| Writes | Nothing (view only) |
| Sends to | MTS-02, MTS-12, MTS-X01, MTS-P03 |

**Pop-up MTS-P03 – Import** (build as a `:target` modal inside `engineering-setup/mts-01-engineering-setup-home.html`). Import from Excel templates.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Template | Dropdown | M | Assets, PM schedules, Meters, Problem codes | — |
| File | File | M | .xlsx | — |

| Button | What happens | Goes to |
|---|---|---|
| Validate / Import | Validates rows then imports | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MTS-01. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-02 – Categories & Problem Codes
- **File:** `engineering-setup/mts-02-categories-and-problem-codes.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Categories & Problems
- **Purpose:** Trades and problem codes with default priority.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Categories & Problems; MTS-01
- **Leads to:** MTS-P01
- **Specification:** Functional Specification section 5 › MTS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Category / trade | Text | M | Electrical, Plumbing, HVAC, Carpentry, Civil / painting, IT / TV / Wi-Fi, Kitchen equipment, Laundry equipment, Lifts, Fire & safety, Pest control | — |
| Problem code | Text | M | e.g. AC not cooling, AC noisy, Tap leaking, WC flush not working, No hot water, Light fused, TV no signal, Wi-Fi not working, Door lock battery, Safe not opening, Curtain track broken, Seepage | — |
| Default priority | Dropdown | M | Emergency, High, Normal, Low | Normal |
| Guest-facing | Toggle | O | Shown to front desk / housekeeping pickers | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add problem | Opens MTS-P01 Problem Code Form | MTS-P01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MTS-P01 | Problem Code Form | Pop-up | Create or edit a problem code |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Category / trade; Problem code; Default priority; Guest-facing |
| Sends to | MTS-P01 |

**Pop-up MTS-P01 – Problem Code Form** (build as a `:target` modal inside `engineering-setup/mts-02-categories-and-problem-codes.html`). Create or edit a problem code.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Category / code / description / default priority / guest-facing | Mixed | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MTS-02. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-03 – SLA & Escalation
- **File:** `engineering-setup/mts-03-sla-and-escalation.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Engineering Setup › SLA & Escalation
- **Purpose:** Response and completion targets by priority and escalation levels.
- **Used by:** Chief Engineer (edit), GM (approve)
- **Opened from:** Menu: SLA & Escalation
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Priority rows | Grid | M | Response minutes and completion hours per priority | Emergency 15 / 2; High 30 / 4; Normal 120 / 24; Low 1440 / 168 |
| SLA pause reasons | Multi-select | M | Guest asked to wait, DND, Waiting parts (optional) | Guest asked to wait, DND |
| Escalation levels | Grid | M | Level 1 Shift Engineer at 80% of time; Level 2 Chief Engineer at 100%; Level 3 Duty Manager at 150% | — |
| Auto-verify after | Number (hours) | M | Non-guest jobs | 24 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; approval required when set | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Priority rows; SLA pause reasons; Escalation levels; Auto-verify after |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-03. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-04 – Technicians
- **File:** `engineering-setup/mts-04-technicians.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Technicians
- **Purpose:** Engineering staff profile.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Technicians
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Staff | Lookup | M | From HR | — |
| Trades / skills | Multi-select | M | — | — |
| Default shift | Dropdown | M | Shift codes | — |
| Labour rate per hour | Currency | O | For job cost | — |
| Mobile login | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Mobile login |
| Writes | Saves: Staff; Trades / skills; Default shift; Labour rate per hour |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-04. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-05 – Locations
- **File:** `engineering-setup/mts-05-locations.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Locations
- **Purpose:** Public, back-of-house and plant locations (rooms from RSS).
- **Used by:** Chief Engineer
- **Opened from:** Menu: Locations
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Location | Text | M | Lobby, restaurant, kitchen, laundry, plant room, DG room, pump room, STP, terrace, lift machine room, car park, staff areas | — |
| Type | Dropdown | M | Public, Back of house, Plant | — |
| Floor | Dropdown | O | — | — |
| QR | Auto | A | Label for scanning | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Location; Type; Floor |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-05. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-06 – Assets
- **File:** `engineering-setup/mts-06-assets.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Assets
- **Purpose:** Asset categories and the asset master.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Assets
- **Leads to:** MTS-P02
- **Specification:** Functional Specification section 5 › MTS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Asset no. | Text | M | Unique | — |
| Name / category | Text / Dropdown | M | Categories: DG set, Transformer, Panel, UPS, Chiller / VRV outdoor, AHU / FCU, Split AC, Pump, Boiler / heat pump, Lift, Fire pump / sprinkler, Fire alarm panel, STP, WTP, Kitchen equipment, Laundry machine, Cold room, TV, Door lock, Safe | — |
| Location | Lookup | M | Location or room | — |
| Make / model / serial / capacity | Text | O | — | — |
| Install date / warranty until | Date | O | — | — |
| AMC contract | Lookup | O | MTS-10 | — |
| Fixed asset link | Lookup | O | Accounts fixed asset no. | — |
| Critical | Toggle | O | Critical assets must have PM | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add asset | Opens MTS-P02 Asset Form | MTS-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MTS-P02 | Asset Form | Pop-up | Create or edit an asset |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Asset no.; Name / category; Location; Make / model / serial / capacity; Install date / warranty until; AMC contract; Fixed asset link; Critical |
| Sends to | MTS-P02 |

**Pop-up MTS-P02 – Asset Form** (build as a `:target` modal inside `engineering-setup/mts-06-assets.html`). Create or edit an asset.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Fields | Form | M | As in MTS-06 plus documents | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves; prints QR | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MTS-06. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-07 – PM Schedules
- **File:** `engineering-setup/mts-07-pm-schedules.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › PM Schedules
- **Purpose:** Planned maintenance schedules and checklists.
- **Used by:** Chief Engineer
- **Opened from:** Menu: PM Schedules
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Schedule | Text | M | e.g. DG weekly run, DG monthly service, AHU filter clean, Chiller quarterly, Lift monthly (AMC), Fire extinguisher check, Water tank cleaning, Pump check | — |
| Assets / category | Multi-select | M | — | — |
| Frequency | Dropdown | M | Daily, Weekly, Monthly, Quarterly, Half-yearly, Yearly, Every N run-hours | — |
| Window (± days) | Number | M | — | 3 |
| Checklist | Grid | M | Item, type (pass / fail / reading), normal range | — |
| Done by | Radio | M | In-house, AMC contractor | In-house |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Schedule; Assets / category; Frequency; Window (± days); Checklist; Done by |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-07. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-08 – Guest Room PM
- **File:** `engineering-setup/mts-08-guest-room-pm.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Engineering Setup › PM Schedules
- **Purpose:** Room PM checklist and rotation.
- **Used by:** Chief Engineer, Executive Housekeeper
- **Opened from:** Menu: PM Schedules
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rotation (days) | Number | M | Every room once in N days | 90 |
| Hours per room | Number | M | OOS hours | 2 |
| Checklist | Grid | M | Lights and switches, AC and thermostat, TV and channels, Wi-Fi, Phone, Door lock and closer, Peephole, Safe, Minibar fridge, Taps and shower, WC flush, Drain, Sealant and grout, Exhaust fan, Water heater, Curtains, Furniture, Smoke detector, Sprinkler head clear | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Rotation (days); Hours per room; Checklist |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-08. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-09 – Utility Meters
- **File:** `engineering-setup/mts-09-utility-meters.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Meters
- **Purpose:** Meters, units, thresholds and tariffs.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Meters
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Meter | Text | M | KSEB main HT / LT, sub-meters (kitchen, laundry, rooms block), DG kWh, DG run hours, Water inlet, Borewell, LPG, Diesel tank | — |
| Unit | Dropdown | M | kWh, kVAh, hours, kL, kg, litres | — |
| Multiplying factor | Number | O | CT ratio | 1 |
| Abnormal threshold (%) | Number | M | Over 7-day average | 20 |
| Tariff / cost per unit | Currency | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Meter; Unit; Multiplying factor; Abnormal threshold (%); Tariff / cost per unit |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-09. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-10 – Contractors & AMC
- **File:** `engineering-setup/mts-10-contractors-and-amc.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Contractors & AMC
- **Purpose:** Contractors and annual maintenance contracts.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Contractors & AMC
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Contract | Text | M | Lift AMC, DG AMC, AC / VRV AMC, Fire system AMC, Pest control, Water treatment, Kitchen equipment AMC, CCTV | — |
| Vendor | Lookup | M | Vendor master (Purchase) | — |
| Period | Date range | M | — | — |
| Covered assets | Multi-select | M | — | — |
| Visit frequency | Dropdown | M | Monthly, Quarterly, On call | — |
| Response time | Text | O | As per contract | — |
| Contract value / document | Currency / File | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Contract; Vendor; Covered assets; Visit frequency; Response time; Contract value / document |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-10. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-11 – Compliance Items
- **File:** `engineering-setup/mts-11-compliance-items.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Engineering Setup › Compliance
- **Purpose:** Statutory items and reminders.
- **Used by:** Chief Engineer
- **Opened from:** Menu: Compliance
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Text | M | Fire NOC, Lift licence, Electrical inspection, PCB consent to operate (air / water), STP analysis, Water potability test, Fire drill, Extinguisher refill, Legal metrology, Pest control certificate | — |
| Authority | Text | M | — | — |
| Frequency / validity | Text | M | — | — |
| Reminder days | Number list | M | — | 60, 30, 7 |
| Owner | Lookup | M | — | Chief Engineer |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item; Authority; Frequency / validity; Reminder days; Owner |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-11. Record evidence. Mark Done. Only then start the next screen.**

##### MTS-12 – Limits & Alerts
- **File:** `engineering-setup/mts-12-limits-and-alerts.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Engineering Setup › Limits & Alerts
- **Purpose:** Approval limits and alerts.
- **Used by:** Chief Engineer, GM
- **Opened from:** Menu: Limits & Alerts; MTS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MTS-12 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Contractor job limit without approval | Currency | M | — | 25,000 |
| Parts value per job without approval | Currency | M | — | 10,000 |
| Alert recipients | Grid | M | Per alert type | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Contractor job limit without approval; Parts value per job without approval; Alert recipients |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MTS-12. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up engineering** – screen path: MTS-02 → MTS-03 → MTS-04 → MTS-05 → MTS-06 → MTS-07 → MTS-08 → MTS-09 → MTS-10 → MTS-11 → MTS-12 → MTS-01
1. Categories and problem codes are entered (MTS-02); SLA targets and escalation approved (MTS-03).
2. Technicians get profiles and logins (MTS-04); locations are created (MTS-05).
3. Assets are imported (MTS-06) with QR labels; PM schedules created for critical assets (MTS-07); room PM rotation set (MTS-08).
4. Meters, contracts and compliance items are entered (MTS-09 to MTS-11); limits and alerts set (MTS-12).
5. Validation passes; PM jobs are generated for the first month.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Asset / contract record*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Active | In use / valid | Chief Engineer | Inactive, Expired |
| Expired | Contract or warranty ended | System | Active (renewed) |
| Inactive | Disposed / not used | Chief Engineer | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| MTS-X01 | Setup validation | On MTS-01 | Critical assets have PM; categories have problem codes; technicians have logins |
| MTS-X02 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `engineering-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| MTS-O01 | Asset and location QR labels | Labels | PDF |
| MTS-O02 | PM plan for the year | Schedules by month | PDF / Excel |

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

1. **`docs/MTS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/MTS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/MTS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/MTS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Engineering Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/MTS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MTS-01 | Engineering Setup Home | Main screen | engineering-setup/mts-01-engineering-setup-home.html | Not started |  |
| MTS-P03 | Import | Pop-up | engineering-setup/mts-01-engineering-setup-home.html#mts-p03 | Not started |  |
| MTS-02 | Categories & Problem Codes | Main screen | engineering-setup/mts-02-categories-and-problem-codes.html | Not started |  |
| MTS-P01 | Problem Code Form | Pop-up | engineering-setup/mts-02-categories-and-problem-codes.html#mts-p01 | Not started |  |
| MTS-03 | SLA & Escalation | Main screen | engineering-setup/mts-03-sla-and-escalation.html | Not started |  |
| MTS-04 | Technicians | Main screen | engineering-setup/mts-04-technicians.html | Not started |  |
| MTS-05 | Locations | Main screen | engineering-setup/mts-05-locations.html | Not started |  |
| MTS-06 | Assets | Main screen | engineering-setup/mts-06-assets.html | Not started |  |
| MTS-P02 | Asset Form | Pop-up | engineering-setup/mts-06-assets.html#mts-p02 | Not started |  |
| MTS-07 | PM Schedules | Main screen | engineering-setup/mts-07-pm-schedules.html | Not started |  |
| MTS-08 | Guest Room PM | Main screen | engineering-setup/mts-08-guest-room-pm.html | Not started |  |
| MTS-09 | Utility Meters | Main screen | engineering-setup/mts-09-utility-meters.html | Not started |  |
| MTS-10 | Contractors & AMC | Main screen | engineering-setup/mts-10-contractors-and-amc.html | Not started |  |
| MTS-11 | Compliance Items | Main screen | engineering-setup/mts-11-compliance-items.html | Not started |  |
| MTS-12 | Limits & Alerts | Main screen | engineering-setup/mts-12-limits-and-alerts.html | Not started |  |
| MTS-X01 | Setup validation | Background process |  | Not started |  |
| MTS-X02 | Setup audit logger | Background process |  | Not started |  |
| MTS-O01 | Asset and location QR labels | Output / report | engineering-setup/print/mts-o01-asset-and-location-qr-labels.html | Not started |  |
| MTS-O02 | PM plan for the year | Output / report | engineering-setup/print/mts-o02-pm-plan-for-the-year.html | Not started |  |
