# MIS & Budgeting Module (MS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `MS-01_MIS_and_Budgeting_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `MS-02_MIS_and_Budgeting_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `MS-03_MIS_and_Budgeting_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **MIS & Budgeting Setup (MSS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **MIS & Budgeting Module** – 8 main screens, 5 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 4 background processes and 7 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The MIS & Budgeting module: the annual budget (statistics, revenue, payroll, expenses by department and month), budget versions and approval, monthly reforecast, financial statements from the General Ledger (USALI summary operating statement with departmental schedules, operational P&L, balance sheet, cash flow), budget vs actual vs last year with variance comments, KPI ratios (GOP, GOPPAR, payroll %, cost %), and the monthly MIS pack for management and owners.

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
4. Create **`docs/MS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/MS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “MIS & Budgeting Module build – HTML + CSS only, follow docs/MS_BUILD_INSTRUCTIONS.md and docs/MS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/MS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: BudgetVersion / BudgetLine / Reforecast / VarianceComment / MISPack – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/MS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `mis-and-budgeting/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="MS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="ms-p01" data-code="MS-P01">`, opened by `href="#ms-p01"` (or from another page `page.html#ms-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | MS-01 | Month and YTD |
| Budget | MS-02 | Budget versions; MS-03 department budget |
| Reforecast | MS-04 | Latest estimate |
| Statements | MS-05 | Operating statement, P&L, balance sheet, cash flow |
| Variance | MS-06 | Budget vs actual with comments |
| Ratios | MS-07 | KPI ratios |
| MIS Pack | MS-08 | Monthly pack |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AC-06 | MS-05 |
| DA-03 | MS-02 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| General Ledger (AC) | Actuals by account and department; month lock makes MIS final. |
| Revenue Management (RV) | Statistics forecast; budget used for pace. |
| HR & Payroll (HR) | Headcount and payroll cost. |
| Dashboards & Approvals (DA) | Budgets as KPI targets; budget approval. |
| Owner App (OW) | MIS pack and figures to the owner. |
| MIS & Budgeting Setup (MSS) | Line mapping, templates, allocations, pack. |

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

##### MS-01 – MIS Dashboard
- **File:** `mis-and-budgeting/ms-01-mis-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – MIS & Budgeting › Dashboard
- **Purpose:** Month and year to date against budget.
- **Used by:** FC, GM, Owner
- **Opened from:** Menu: Dashboard
- **Leads to:** MS-05, MS-06
- **Specification:** Functional Specification section 5 › MS-01 – build every line.

| Item | What it shows / does |
|---|---|
| Revenue / GOP / GOP % / GOPPAR | MTD and YTD vs budget, reforecast, LY |
| Departmental profit | Rooms, F&B, other operated |
| Undistributed | A&G, S&M, POM, utilities |
| Variances needing comment | Lines above threshold without HOD comment |
| Status | Month lock status, MIS pack status |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open statement | Opens MS-05 Financial Statements | MS-05 |
| Variance | Opens MS-06 Budget vs Actual | MS-06 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Revenue / GOP / GOP % / GOPPAR; Departmental profit; Undistributed; Variances needing comment; Status |
| Writes | Nothing (view only) |
| Sends to | MS-05, MS-06 |

➡ **Run the Screen Gate (A5) for MS-01. Record evidence. Mark Done. Only then start the next screen.**

##### MS-02 – Budget Versions
- **File:** `mis-and-budgeting/ms-02-budget-versions.html`
- **Type:** List  ·  **In sidebar:** Yes – MIS & Budgeting › Budget
- **Purpose:** Annual budget versions and their status.
- **Used by:** FC, GM, Owner
- **Opened from:** Menu: Budget
- **Leads to:** MS-03, DA-03
- **Specification:** Functional Specification section 5 › MS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Financial year / version / type (original, revised) / status / total revenue / GOP | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New budget | Creates a version from template or copy of last year / last version | stays on screen (show after-state) |
| Open department | Opens MS-03 Department Budget | MS-03 |
| Consolidate | Builds the hotel budget from department budgets | stays on screen (show after-state) |
| Submit for approval | GM then Owner (DA-03) | DA-03 |
| Lock | Locks approved version; becomes the target for DA scorecards and RV pace | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Financial year / version / type (original, revised) / status / total revenue / GOP |
| Writes | Nothing (view only) |
| Sends to | MS-03, DA-03 |

➡ **Run the Screen Gate (A5) for MS-02. Record evidence. Mark Done. Only then start the next screen.**

##### MS-03 – Department Budget
- **File:** `mis-and-budgeting/ms-03-department-budget.html` (+ one page per linked tab / step)
- **Type:** Grid  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Monthly budget of one department: statistics, revenue, payroll, expenses.
- **Used by:** HOD, FC
- **Opened from:** MS-02
- **Leads to:** MS-03-1, MS-03-2, MS-03-3, MS-03-4, MS-03-5
- **Layout:** Tabs: Statistics, Revenue, Payroll, Expenses, Capex; grid of lines × 12 months with totals; drivers on the right.
- **Specification:** Functional Specification section 5 › MS-03 – build every line.

*Statistics (MS-03-1)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Drivers | Grid | M | Rooms available, occupancy %, ADR, double occupancy; covers by outlet and meal; average check; banquet covers | Last year + growth |

*Revenue (MS-03-2)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Revenue lines | Grid | A / M | Calculated from drivers (rooms × ADR) or entered | Calculated |

*Payroll (MS-03-3)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Headcount and cost | Grid | M | Positions × months × cost (from HR structures), overtime, benefits | — |

*Expenses (MS-03-4)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Expense lines | Grid | M | Account × month; driver options (per occupied room, % of revenue, fixed) | — |

*Capex (MS-03-5)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Projects | Grid | O | Project, amount, month | — |
| Comments | Text | O | Assumptions | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Calculate | Applies drivers | stays on screen (show after-state) |
| Submit | Sends to FC for review | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MS-03-1 | Statistics tab | Tab | Drivers |
| MS-03-2 | Revenue tab | Tab | Revenue lines |
| MS-03-3 | Payroll tab | Tab | Headcount and cost |
| MS-03-4 | Expenses tab | Tab | Expenses |
| MS-03-5 | Capex tab | Tab | Capital projects |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Drivers; Headcount and cost; Expense lines; Projects; Comments |
| Sends to | MS-03-1, MS-03-2, MS-03-3, MS-03-4, MS-03-5 |

➡ **Run the Screen Gate (A5) for MS-03. Record evidence. Mark Done. Only then start the next screen.**

##### MS-04 – Reforecast
- **File:** `mis-and-budgeting/ms-04-reforecast.html`
- **Type:** Grid  ·  **In sidebar:** Yes – MIS & Budgeting › Reforecast
- **Purpose:** Latest estimate for remaining months, starting from actuals.
- **Used by:** FC, HODs, GM
- **Opened from:** Menu: Reforecast
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Months | Grid | M | Closed months = actual; open months = forecast (default from RV forecast for rooms and budget run-rate for others) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save version | Saves the reforecast (monthly) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Months |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MS-04. Record evidence. Mark Done. Only then start the next screen.**

##### MS-05 – Financial Statements
- **File:** `mis-and-budgeting/ms-05-financial-statements.html`
- **Type:** Report  ·  **In sidebar:** Yes – MIS & Budgeting › Statements
- **Purpose:** USALI summary operating statement, departmental schedules, operational P&L, balance sheet, cash flow.
- **Used by:** FC, GM, Owner
- **Opened from:** Menu: Statements; MS-01
- **Leads to:** AC-06
- **Specification:** Functional Specification section 5 › MS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Statement | Dropdown | M | Summary operating statement (USALI), Rooms schedule, F&B schedule, Other operated, A&G, S&M, POM, Utilities, Operational P&L, Balance sheet, Cash flow | Summary operating statement |
| Period / compare | Dropdown | M | Month, MTD, YTD; vs budget, reforecast, LY | Month vs budget |
| Lines | Display | A | From MSS line mapping of GL accounts; per available room and per occupied room columns | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Opens AC-06 ledger behind a line | AC-06 |
| Export | PDF / Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Saves: Statement |
| Sends to | AC-06 |

➡ **Run the Screen Gate (A5) for MS-05. Record evidence. Mark Done. Only then start the next screen.**

##### MS-06 – Budget vs Actual
- **File:** `mis-and-budgeting/ms-06-budget-vs-actual.html`
- **Type:** Report / Form  ·  **In sidebar:** Yes – MIS & Budgeting › Variance
- **Purpose:** Variances with explanations from HODs.
- **Used by:** HODs, FC, GM
- **Opened from:** Menu: Variance; MS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department / month | Filters | M | — | Last closed month |
| Lines | Display | A | Actual, budget, variance, %, LY | — |
| Comment | Text | C | Required for variances above MSS threshold | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Request comments | Notifies HODs | stays on screen (show after-state) |
| Save comments | Stored for the MIS pack | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Saves: Comment |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MS-06. Record evidence. Mark Done. Only then start the next screen.**

##### MS-07 – KPI Ratios
- **File:** `mis-and-budgeting/ms-07-kpi-ratios.html`
- **Type:** Report  ·  **In sidebar:** Yes – MIS & Budgeting › Ratios
- **Purpose:** Profitability and productivity ratios.
- **Used by:** FC, GM, Owner
- **Opened from:** Menu: Ratios
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Ratios | Display | A | GOP %, GOPPAR, flow-through, departmental margins, payroll % of revenue, F&B cost %, cost per occupied room (HK supplies, laundry, energy), revenue per employee, debtor days | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Trend | Shows 13-month trend | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Ratios |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MS-07. Record evidence. Mark Done. Only then start the next screen.**

##### MS-08 – Monthly MIS Pack
- **File:** `mis-and-budgeting/ms-08-monthly-mis-pack.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – MIS & Budgeting › MIS Pack
- **Purpose:** Assemble and publish the monthly pack.
- **Used by:** FC, GM
- **Opened from:** Menu: MIS Pack
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MS-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Month | Dropdown | M | Only locked months | Last month |
| Sections | Checklist | M | Summary, KPIs, statements, department schedules, variance comments, receivables ageing, capex, cash flow, outlook (reforecast) | MSS default |
| GM commentary | Text | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Preview | Builds the PDF | stays on screen (show after-state) |
| Approve and publish | Sends to the owner list and Owner App (OW) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Month; Sections; GM commentary |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MS-08. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Annual budget** – screen path: MS-02 → MS-03 → DA-03 → MS-02 lock → DAS-03 / RV / PR-X02
1. The FC opens a new budget version from last year's actuals and the template (MS-02).
2. HODs prepare their department budgets with drivers (MS-03) and submit.
3. The FC consolidates and reviews; the GM approves; the owner approves (DA-03).
4. The version is locked and becomes the target for scorecards, revenue pace and purchase budget checks.

**F2. Monthly MIS** – screen path: AC-10 → MS-X01 → MS-06 → MS-08 → MS-04
1. After the GL month lock (AC-10), MS-X01 builds the statements.
2. HODs explain variances above the threshold (MS-06).
3. The FC and GM review ratios and statements; the GM writes commentary; the pack is published to the owner (MS-08).
4. The reforecast for the remaining months is updated (MS-04).

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Budget version*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared by HODs | FC | Submitted |
| Submitted | Consolidated, under review | FC | Approved (GM), Draft |
| Approved (GM) | GM approved | GM | Approved (Owner), Draft |
| Approved (Owner) | Owner approved | Owner | Locked |
| Locked | Official budget | FC | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| MS-X01 | Statement builder | GL month lock / on demand | Maps GL balances to USALI lines using MSS |
| MS-X02 | Driver calculator | Budget edit | Calculates revenue and expense lines from drivers |
| MS-X03 | Variance notifier | After month lock | Requests HOD comments for variances above threshold |
| MS-X04 | Pack publisher | Publish | Generates and distributes the MIS pack |

Build each output / report as a print-ready page in `mis-and-budgeting/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| MS-O01 | Monthly MIS pack | Summary, statements, KPIs, comments | PDF |
| MS-O02 | Annual budget book | Approved budget | PDF / Excel |
| MS-R01 | Summary operating statement | USALI | Month / YTD |
| MS-R02 | Departmental schedules | — | Month |
| MS-R03 | Budget vs actual | — | Month |
| MS-R04 | KPI ratio trends | — | 13 months |
| MS-R05 | Balance sheet and cash flow | — | Month |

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

1. **`docs/MS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/MS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/MS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/MS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The MIS & Budgeting Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/MS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MS-01 | MIS Dashboard | Main screen | mis-and-budgeting/ms-01-mis-dashboard.html | Not started |  |
| MS-02 | Budget Versions | Main screen | mis-and-budgeting/ms-02-budget-versions.html | Not started |  |
| MS-03 | Department Budget | Main screen | mis-and-budgeting/ms-03-department-budget.html | Not started |  |
| MS-03-1 | Statistics tab | Sub-screen | mis-and-budgeting/ms-03-department-budget.html#ms-03-1 | Not started |  |
| MS-03-2 | Revenue tab | Sub-screen | mis-and-budgeting/ms-03-department-budget.html#ms-03-2 | Not started |  |
| MS-03-3 | Payroll tab | Sub-screen | mis-and-budgeting/ms-03-department-budget.html#ms-03-3 | Not started |  |
| MS-03-4 | Expenses tab | Sub-screen | mis-and-budgeting/ms-03-department-budget.html#ms-03-4 | Not started |  |
| MS-03-5 | Capex tab | Sub-screen | mis-and-budgeting/ms-03-department-budget.html#ms-03-5 | Not started |  |
| MS-04 | Reforecast | Main screen | mis-and-budgeting/ms-04-reforecast.html | Not started |  |
| MS-05 | Financial Statements | Main screen | mis-and-budgeting/ms-05-financial-statements.html | Not started |  |
| MS-06 | Budget vs Actual | Main screen | mis-and-budgeting/ms-06-budget-vs-actual.html | Not started |  |
| MS-07 | KPI Ratios | Main screen | mis-and-budgeting/ms-07-kpi-ratios.html | Not started |  |
| MS-08 | Monthly MIS Pack | Main screen | mis-and-budgeting/ms-08-monthly-mis-pack.html | Not started |  |
| MS-X01 | Statement builder | Background process |  | Not started |  |
| MS-X02 | Driver calculator | Background process |  | Not started |  |
| MS-X03 | Variance notifier | Background process |  | Not started |  |
| MS-X04 | Pack publisher | Background process |  | Not started |  |
| MS-O01 | Monthly MIS pack | Output / report | mis-and-budgeting/print/ms-o01-monthly-mis-pack.html | Not started |  |
| MS-O02 | Annual budget book | Output / report | mis-and-budgeting/print/ms-o02-annual-budget-book.html | Not started |  |
| MS-R01 | Summary operating statement | Output / report | mis-and-budgeting/print/ms-r01-summary-operating-statement.html | Not started |  |
| MS-R02 | Departmental schedules | Output / report | mis-and-budgeting/print/ms-r02-departmental-schedules.html | Not started |  |
| MS-R03 | Budget vs actual | Output / report | mis-and-budgeting/print/ms-r03-budget-vs-actual.html | Not started |  |
| MS-R04 | KPI ratio trends | Output / report | mis-and-budgeting/print/ms-r04-kpi-ratio-trends.html | Not started |  |
| MS-R05 | Balance sheet and cash flow | Output / report | mis-and-budgeting/print/ms-r05-balance-sheet-and-cash-flow.html | Not started |  |
