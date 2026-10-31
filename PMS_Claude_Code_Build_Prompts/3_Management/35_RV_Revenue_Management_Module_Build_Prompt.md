# Revenue Management Module (RV) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `RV-01_Revenue_Management_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `RV-02_Revenue_Management_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `RV-03_Revenue_Management_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Revenue Management Setup (RVS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Revenue Management Module** – 12 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 6 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Revenue Management module: the revenue manager's workspace for pricing and inventory decisions. It covers business on the books (OTB), pickup and pace against last year and budget, the occupancy and revenue forecast, demand calendar with events, the rate grid with BAR by date and derived rate plans, restrictions (minimum stay, closed to arrival / departure, stop-sell), overbooking levels, competitor rates from a rate shopper, rate parity across channels, group displacement analysis, pricing recommendations (rule-based) with approval, and revenue reports (KPIs: occupancy, ADR, RevPAR, TRevPAR, GOPPAR inputs, channel mix, segment mix).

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
4. Create **`docs/RV_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/RV_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Revenue Management Module build – HTML + CSS only, follow docs/RV_BUILD_INSTRUCTIONS.md and docs/RV_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/RV_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: OTBSnapshot / Forecast / RateChange / CompRate / Recommendation / GroupEvaluation – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/RV_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `revenue-management/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="RV-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="rv-p01" data-code="RV-P01">`, opened by `href="#rv-p01"` (or from another page `page.html#rv-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | RV-01 | Today, month, next 90 days |
| On the Books | RV-02 | OTB by date and dimension |
| Pickup & Pace | RV-03 | Pickup and pace |
| Forecast | RV-04 | Forecast |
| Demand Calendar | RV-05 | Events and demand |
| Rate Grid | RV-06 | BAR and derived plans |
| Restrictions | RV-07 | Restrictions, stop-sell, overbooking |
| Competitors | RV-08 | Rate shopper |
| Parity | RV-09 | Channel parity |
| Group Evaluation | RV-10 | Displacement |
| Recommendations | RV-11 | Pricing recommendations |
| Reports | RV-12 | Revenue reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AN-P02 | RV-12 |
| HK-18 | RV-04 |
| RS-06 | RV-02 |
| RSS-08 | RV-06 |
| RSS-10 | RV-07 |
| RSS-11 | RV-07 |
| RVS-03 | RV-05 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Reservation (RS) / Reservation Setup (RSS) | Bookings, rate plans, rate calendar (RS-04, RSS-07, RSS-08), restrictions (RSS-10), inventory and overbooking (RSS-11). |
| Channel Manager (CM) | Pushes rates, availability and restrictions; returns channel bookings; parity data. |
| Front Desk (FD) | Actuals after night audit (occupancy, ADR, RevPAR – FD-R12). |
| Banquets & Events (BQ) | Group rooms linked to events for displacement. |
| MIS & Budgeting (MS) | Budget by month / segment for pace vs budget. |
| Revenue Management Setup (RVS) | Comp set, pricing rules, thresholds, events, alerts. |
| Dashboards & Approvals (DA) | Approval of rate changes beyond limits. |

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

##### RV-01 – Revenue Dashboard
- **File:** `revenue-management/rv-01-revenue-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Revenue Management › Dashboard
- **Purpose:** Key figures and alerts for today, this month and the next 90 days.
- **Used by:** Revenue Manager, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** RV-02, RV-11, RV-09, RV-06
- **Specification:** Functional Specification section 5 › RV-01 – build every line.

*KPIs*

| Item | What it shows / does |
|---|---|
| Yesterday actual | Occupancy %, ADR, RevPAR, room revenue, TRevPAR vs budget and last year |
| Month to date / forecast month end | Same KPIs, pace vs budget |
| Next 90 days | OTB occupancy by date heat strip; pickup last 7 days |

*Alerts*

| Item | What it shows / does |
|---|---|
| Low pickup dates | Dates below pace threshold |
| High demand dates | Dates above occupancy threshold without restrictions / rate increase |
| Parity breaches | Channels cheaper than the brand site / booking engine |
| Competitor moves | Comp-set rate change > threshold |
| Overbooked dates | OTB above physical |
| Recommendations waiting | Count |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Click a date | Opens RV-02 On the Books for that date | RV-02 |
| Recommendations | Opens RV-11 Pricing Recommendations | RV-11 |
| Parity | Opens RV-09 Rate Parity | RV-09 |
| Rate grid | Opens RV-06 Rate Grid | RV-06 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Yesterday actual; Month to date / forecast month end; Next 90 days; Low pickup dates; High demand dates; Parity breaches; Competitor moves; Overbooked dates… |
| Writes | Nothing (view only) |
| Sends to | RV-02, RV-11, RV-09, RV-06 |

➡ **Run the Screen Gate (A5) for RV-01. Record evidence. Mark Done. Only then start the next screen.**

##### RV-02 – Business on the Books
- **File:** `revenue-management/rv-02-business-on-the-books.html`
- **Type:** Grid / Report  ·  **In sidebar:** Yes – Revenue Management › On the Books
- **Purpose:** Rooms and revenue on the books for future dates by any dimension.
- **Used by:** Revenue Manager, Reservations Manager, Sales
- **Opened from:** Menu: On the Books; RV-01
- **Leads to:** RS-06, RV-06, RV-07
- **Specification:** Functional Specification section 5 › RV-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date range | Date range | M | — | Next 30 days |
| Dimension | Dropdown | M | Room type, Segment, Channel, Rate plan, Source, Company / agent, Group vs transient | Segment |
| Include | Multi-select | O | Tentative, Group blocks (unpicked), Waitlist | Tentative, Group blocks |

*Columns per date*

| Item | What it shows / does |
|---|---|
| Capacity / OOO | Sellable rooms |
| Rooms OTB / occupancy % | Definite + tentative (+ blocks) |
| Revenue OTB / ADR | Room revenue net of tax |
| Same time last year (STLY) | Rooms, ADR, revenue at the same lead time last year |
| Budget | Rooms and revenue for the date (from MS) |
| Pickup 1 / 7 days | Change since yesterday / last week |
| Group blocks / picked up |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Opens the reservation list behind a cell (RS-06) | RS-06 |
| Change rate | Opens RV-06 Rate Grid for the date | RV-06 |
| Change restriction | Opens RV-07 Restrictions for the date | RV-07 |
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Capacity / OOO; Rooms OTB / occupancy %; Revenue OTB / ADR; Same time last year (STLY); Budget; Pickup 1 / 7 days; Group blocks / picked up |
| Writes | Nothing (view only) |
| Sends to | RS-06, RV-06, RV-07 |

➡ **Run the Screen Gate (A5) for RV-02. Record evidence. Mark Done. Only then start the next screen.**

##### RV-03 – Pickup & Pace
- **File:** `revenue-management/rv-03-pickup-and-pace.html`
- **Type:** Report  ·  **In sidebar:** Yes – Revenue Management › Pickup & Pace
- **Purpose:** How fast bookings come in compared with last year and budget.
- **Used by:** Revenue Manager
- **Opened from:** Menu: Pickup & Pace
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RV-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Stay month / date range | Date range | M | — | Next 3 months |
| Pickup view | Display | A | Rooms and revenue picked up per day (booking date) for each stay date | — |
| Pace curve | Display | A | OTB by days before arrival vs STLY and budget pace; variance | — |
| By dimension | Display | A | Segment / channel pace | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Pickup view; Pace curve; By dimension |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RV-03. Record evidence. Mark Done. Only then start the next screen.**

##### RV-04 – Forecast
- **File:** `revenue-management/rv-04-forecast.html`
- **Type:** Grid  ·  **In sidebar:** Yes – Revenue Management › Forecast
- **Purpose:** Forecast of rooms, ADR and revenue by date and segment for the next 90 / 365 days.
- **Used by:** Revenue Manager, GM
- **Opened from:** Menu: Forecast
- **Leads to:** RV-X02, HK-18
- **Specification:** Functional Specification section 5 › RV-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Method | Display | A | Pickup method: OTB + expected pickup (historical average by lead time and day of week) adjusted by events; group wash | — |
| Date lines | Grid | A | OTB, expected pickup, forecast rooms, forecast occupancy, forecast ADR, forecast revenue; budget; last year | — |
| Manual override | Number | O | Revenue Manager can override forecast rooms / ADR for a date with note | — |
| Unconstrained demand | Display | A | Including denials / regrets (from RS enquiries and booking engine) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Recalculate | Runs RV-X02 Forecast engine | RV-X02 |
| Save forecast | Stores a forecast version (used for staffing in HK-18 and F&B) | HK-18 |
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Method; Unconstrained demand |
| Writes | Saves: Manual override |
| Sends to | RV-X02, HK-18 |

➡ **Run the Screen Gate (A5) for RV-04. Record evidence. Mark Done. Only then start the next screen.**

##### RV-05 – Demand Calendar
- **File:** `revenue-management/rv-05-demand-calendar.html`
- **Type:** Calendar  ·  **In sidebar:** Yes – Revenue Management › Demand Calendar
- **Purpose:** Events, holidays and demand notes that affect pricing.
- **Used by:** Revenue Manager, Sales
- **Opened from:** Menu: Demand Calendar
- **Leads to:** RVS-03
- **Specification:** Functional Specification section 5 › RV-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / event | Display / Form | M | Festivals (Onam, Vishu, Christmas, New Year), conferences in Kochi, cruise ship arrivals, wedding season (muhurtham dates), school holidays, cricket / concerts | — |
| Impact | Dropdown | M | Low, Medium, High, Very high | — |
| Note | Text | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add event | Opens RVS-03 Events in setup (or quick add here) | RVS-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date / event |
| Writes | Saves: Impact; Note |
| Sends to | RVS-03 |

➡ **Run the Screen Gate (A5) for RV-05. Record evidence. Mark Done. Only then start the next screen.**

##### RV-06 – Rate Grid
- **File:** `revenue-management/rv-06-rate-grid.html`
- **Type:** Grid  ·  **In sidebar:** Yes – Revenue Management › Rate Grid
- **Purpose:** BAR by date and room type with derived rate plans; change rates for one date or many.
- **Used by:** Revenue Manager
- **Opened from:** Menu: Rate Grid; RV-01, RV-02
- **Leads to:** RV-P01, RSS-08, RV-P02
- **Layout:** Rows = room types (and derived plans collapsible); columns = dates; each cell shows rate, OTB occupancy colour, competitor median, restriction icons.
- **Specification:** Functional Specification section 5 › RV-06 – build every line.

*Cell*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| BAR | Currency | M | Within the RVS floor and ceiling for the room type; change beyond limit needs approval | From rate calendar |
| Derived plans | Display | A | Plans derived from BAR (e.g. CP = BAR + breakfast; member = BAR − 10%; corporate contracts fixed) from RSS-07 | — |
| Occupancy / competitor median | Display | A | — | — |

*Bulk change*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Dates / days of week / room types | Multi-select | M | — | — |
| Change | Radio + Number | M | Set to amount, + / − amount, + / − % | — |
| Reason | Dropdown | M | Demand, Event, Competitor, Pickup, Promotion | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit cell | Changes BAR; derived plans update; change waits for Publish | stays on screen (show after-state) |
| Bulk change | Opens RV-P01 Bulk Rate Change | RV-P01 |
| Publish | Writes rates to the rate calendar (RSS-08) and sends to the channel manager; change log written; approvals for changes beyond limit | RSS-08 |
| Change log | Opens RV-P02 Rate Change Log | RV-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RV-P01 | Bulk Rate Change | Pop-up | Change rates for many dates and room types |
| RV-P02 | Rate Change Log | Pop-up | Who changed what and when |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Rate calendar (RSS-08), rate plans (RSS-07), OTB, comp set |
| Writes | Rate calendar changes, change log |
| Sends to | Channel Manager, booking engine, RS rate grid |

**Pop-up RV-P01 – Bulk Rate Change** (build as a `:target` modal inside `revenue-management/rv-06-rate-grid.html`). Change rates for many dates and room types.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date range / days of week | Date range / Multi-select | M | — | — |
| Room types / rate plans | Multi-select | M | BAR only; derived plans follow | — |
| Change | Radio + Number | M | Set, + / − amount, + / − % | — |
| Reason | Dropdown | M | — | — |
| Preview | Display | A | Old and new rates; cells beyond floor / ceiling highlighted | — |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Applies to the grid (unpublished) | closes / returns to the page with after-state |

**Pop-up RV-P02 – Rate Change Log** (build as a `:target` modal inside `revenue-management/rv-06-rate-grid.html`). History of rate changes.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Filters | Date range / room type / user | O | — | Last 30 days |
| Lines | Display | A | Stay date, room type, plan, old, new, reason, user, time, channel sync status | — |

| Button | What happens | Goes to |
|---|---|---|
| Export | Excel | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RV-06. Record evidence. Mark Done. Only then start the next screen.**

##### RV-07 – Restrictions & Overbooking
- **File:** `revenue-management/rv-07-restrictions-and-overbooking.html`
- **Type:** Grid  ·  **In sidebar:** Yes – Revenue Management › Restrictions
- **Purpose:** Minimum / maximum stay, closed to arrival / departure, stop-sell by channel, and overbooking levels.
- **Used by:** Revenue Manager, Reservations Manager
- **Opened from:** Menu: Restrictions; RV-02
- **Leads to:** RSS-10, RSS-11
- **Specification:** Functional Specification section 5 › RV-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / room type / rate plan / channel | Grid | M | — | — |
| Min stay / max stay | Number | O | 1–14 | — |
| Closed to arrival / departure | Toggle | O | — | — |
| Stop-sell | Toggle | O | By channel or all | — |
| Overbooking level | Number | O | Rooms over physical per room type and date; above RVS limit needs GM approval | 0 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Publish | Writes to RSS-10 / RSS-11 and the channel manager | RSS-10, RSS-11 |
| Copy pattern | Applies a restriction pattern (e.g. MLOS 2 on Saturdays in season) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Date / room type / rate plan / channel; Min stay / max stay; Closed to arrival / departure; Stop-sell; Overbooking level |
| Sends to | RSS-10, RSS-11 |

➡ **Run the Screen Gate (A5) for RV-07. Record evidence. Mark Done. Only then start the next screen.**

##### RV-08 – Competitor Rates
- **File:** `revenue-management/rv-08-competitor-rates.html`
- **Type:** Grid  ·  **In sidebar:** Yes – Revenue Management › Competitors
- **Purpose:** Comp-set rates from the rate shopper by date, with our rate position.
- **Used by:** Revenue Manager
- **Opened from:** Menu: Competitors
- **Leads to:** RV-X04
- **Specification:** Functional Specification section 5 › RV-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Comp set | Display | A | Hotels from RVS-02 | — |
| Rates by date | Display | A | Lowest available rate (room only / with breakfast, LOS 1) per hotel and date; sold out flag | — |
| Our rate / position | Display | A | Rank, difference to median | — |
| Last shopped | Display | A | Time of last import | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Import / refresh | Imports the rate shopper file or API (RV-X04) | RV-X04 |
| Export | Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Comp set; Rates by date; Our rate / position; Last shopped |
| Writes | Nothing (view only) |
| Sends to | RV-X04 |

➡ **Run the Screen Gate (A5) for RV-08. Record evidence. Mark Done. Only then start the next screen.**

##### RV-09 – Rate Parity
- **File:** `revenue-management/rv-09-rate-parity.html`
- **Type:** Grid  ·  **In sidebar:** Yes – Revenue Management › Parity
- **Purpose:** Our rate on each channel against the brand site / booking engine.
- **Used by:** Revenue Manager, Reservations Manager
- **Opened from:** Menu: Parity; RV-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RV-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / channel / room type | Display | A | Rate shown on channel vs our public rate; difference; breach flag (lower than public) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Investigate | Opens the channel mapping / rate in the channel manager (connection point) | stays on screen (show after-state) |
| Mark resolved | Records action taken | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date / channel / room type |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RV-09. Record evidence. Mark Done. Only then start the next screen.**

##### RV-10 – Group Evaluation
- **File:** `revenue-management/rv-10-group-evaluation.html`
- **Type:** Form  ·  **In sidebar:** Yes – Revenue Management › Group Evaluation
- **Purpose:** Decide whether a group or event room block is worth accepting (displacement).
- **Used by:** Revenue Manager, Director of Sales
- **Opened from:** Menu: Group Evaluation
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RV-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Group / event | Lookup | O | From RS-14 enquiry or BQ event | — |
| Dates / rooms per night / offered rate / F&B and banquet spend | Mixed | M | — | — |
| Forecast transient displaced | Display | A | Forecast rooms × forecast ADR that cannot be sold if the group is accepted | — |
| Group value | Display | A | Rooms revenue + ancillary (F&B profit %) − commissions | — |
| Displacement result | Display | A | Net gain / loss; minimum acceptable rate per night | — |
| Decision | Radio | M | Accept, Counter at rate, Decline | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save evaluation | Saves; result shown on the group / event | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Forecast transient displaced; Group value; Displacement result |
| Writes | Saves: Group / event; Dates / rooms per night / offered rate / F&B and banquet spend; Decision |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RV-10. Record evidence. Mark Done. Only then start the next screen.**

##### RV-11 – Pricing Recommendations
- **File:** `revenue-management/rv-11-pricing-recommendations.html`
- **Type:** List  ·  **In sidebar:** Yes – Revenue Management › Recommendations
- **Purpose:** Rate and restriction suggestions from pricing rules for the Revenue Manager to accept or reject.
- **Used by:** Revenue Manager, GM
- **Opened from:** Menu: Recommendations; RV-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RV-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / room type | Display | A | — | — |
| Current BAR / recommended BAR / reason | Display | A | Rule fired (e.g. occupancy > 85% at 14 days out → +10%; competitor median +15% → +5%; pickup below pace → −5%) | — |
| Restriction suggestion | Display | A | e.g. MLOS 2 | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Accept | Applies to the rate grid (needs Publish) | stays on screen (show after-state) |
| Reject | With reason (learning for rule tuning) | stays on screen (show after-state) |
| Accept all within limit | Bulk accept | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date / room type; Current BAR / recommended BAR / reason; Restriction suggestion |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RV-11. Record evidence. Mark Done. Only then start the next screen.**

##### RV-12 – Revenue Reports
- **File:** `revenue-management/rv-12-revenue-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Revenue Management › Reports
- **Purpose:** Revenue reports.
- **Used by:** Revenue Manager, GM, Owner
- **Opened from:** Menu: Reports
- **Leads to:** AN-P02
- **Specification:** Functional Specification section 5 › RV-12 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | RV-R01 to RV-R09 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Shows the report | stays on screen (show after-state) |
| Schedule | Opens AN-P02 Report Schedule | AN-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Reports |
| Writes | Nothing (view only) |
| Sends to | AN-P02 |

➡ **Run the Screen Gate (A5) for RV-12. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Daily revenue routine** – screen path: RV-01 → RV-03 → RV-08 → RV-11 → RV-06 / RV-07 → DA-03 → CM
1. After the night audit, RV-X01 snapshots OTB, RV-X02 refreshes the forecast and RV-X03 creates recommendations; the daily briefing is emailed (RV-O01).
2. The Revenue Manager reviews the dashboard (RV-01), pickup and pace (RV-03), competitor rates (RV-08) and parity (RV-09).
3. Recommendations are accepted or rejected (RV-11); rates and restrictions are adjusted (RV-06, RV-07).
4. Changes beyond limits go for GM approval; published changes are distributed to channels and logged.

**F2. Group evaluation** – screen path: RS-14 / BQ-05 → RV-10
1. Sales receives a group enquiry (RS-14) or an event with rooms (BQ-05).
2. The Revenue Manager evaluates displacement (RV-10) using the forecast; result: accept, counter-offer rate, or decline.
3. The decision is recorded on the group / event.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Rate change*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Edited on the grid, not published | Revenue Manager | Published, Pending approval |
| Pending approval | Beyond limits | System | Published, Rejected |
| Published | Written and sent | Revenue Manager / approver | Synced, Sync failed |
| Synced | Channel confirmed | Channel Manager | — |
| Sync failed | Channel error | Channel Manager | Published (retry) |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| RV-X01 | OTB snapshot | Night audit | Stores OTB by stay date and dimension each night (for pickup and pace history) |
| RV-X02 | Forecast engine | Night audit / on demand | Pickup-method forecast with day-of-week and event adjustments |
| RV-X03 | Pricing rules engine | Night audit and every 4 hours | Evaluates RVS rules and creates recommendations |
| RV-X04 | Rate shopper import | Schedule (e.g. twice daily) | Imports comp-set rates by API or file |
| RV-X05 | Parity checker | After rate shop / channel update | Compares channel rates with public rate |
| RV-X06 | Rate publisher | Publish | Writes rate calendar and restrictions; sends to the channel manager; logs sync status |

Build each output / report as a print-ready page in `revenue-management/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| RV-O01 | Daily revenue briefing | KPIs, pickup, alerts | Email at 08:00 |
| RV-R01 | Daily KPI report | Occupancy, ADR, RevPAR, TRevPAR vs budget and LY | Date |
| RV-R02 | Segment and channel mix | Rooms, ADR, revenue by segment / channel | Period |
| RV-R03 | Pickup report | Bookings made per day by stay month | Period |
| RV-R04 | Pace report | OTB vs STLY and budget | Future months |
| RV-R05 | Forecast vs actual accuracy | — | Period |
| RV-R06 | Rate change history | — | Period |
| RV-R07 | Competitor position | Rank and gap | Period |
| RV-R08 | Denials and regrets | Lost demand | Period |
| RV-R09 | Top accounts production | Companies and agents | Period |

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

1. **`docs/RV_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/RV_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/RV_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/RV_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Revenue Management Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/RV_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| RV-01 | Revenue Dashboard | Main screen | revenue-management/rv-01-revenue-dashboard.html | Not started |  |
| RV-02 | Business on the Books | Main screen | revenue-management/rv-02-business-on-the-books.html | Not started |  |
| RV-03 | Pickup & Pace | Main screen | revenue-management/rv-03-pickup-and-pace.html | Not started |  |
| RV-04 | Forecast | Main screen | revenue-management/rv-04-forecast.html | Not started |  |
| RV-05 | Demand Calendar | Main screen | revenue-management/rv-05-demand-calendar.html | Not started |  |
| RV-06 | Rate Grid | Main screen | revenue-management/rv-06-rate-grid.html | Not started |  |
| RV-P01 | Bulk Rate Change | Pop-up | revenue-management/rv-06-rate-grid.html#rv-p01 | Not started |  |
| RV-P02 | Rate Change Log | Pop-up | revenue-management/rv-06-rate-grid.html#rv-p02 | Not started |  |
| RV-07 | Restrictions & Overbooking | Main screen | revenue-management/rv-07-restrictions-and-overbooking.html | Not started |  |
| RV-08 | Competitor Rates | Main screen | revenue-management/rv-08-competitor-rates.html | Not started |  |
| RV-09 | Rate Parity | Main screen | revenue-management/rv-09-rate-parity.html | Not started |  |
| RV-10 | Group Evaluation | Main screen | revenue-management/rv-10-group-evaluation.html | Not started |  |
| RV-11 | Pricing Recommendations | Main screen | revenue-management/rv-11-pricing-recommendations.html | Not started |  |
| RV-12 | Revenue Reports | Main screen | revenue-management/rv-12-revenue-reports.html | Not started |  |
| RV-X01 | OTB snapshot | Background process |  | Not started |  |
| RV-X02 | Forecast engine | Background process |  | Not started |  |
| RV-X03 | Pricing rules engine | Background process |  | Not started |  |
| RV-X04 | Rate shopper import | Background process |  | Not started |  |
| RV-X05 | Parity checker | Background process |  | Not started |  |
| RV-X06 | Rate publisher | Background process |  | Not started |  |
| RV-O01 | Daily revenue briefing | Output / report | revenue-management/print/rv-o01-daily-revenue-briefing.html | Not started |  |
| RV-R01 | Daily KPI report | Output / report | revenue-management/print/rv-r01-daily-kpi-report.html | Not started |  |
| RV-R02 | Segment and channel mix | Output / report | revenue-management/print/rv-r02-segment-and-channel-mix.html | Not started |  |
| RV-R03 | Pickup report | Output / report | revenue-management/print/rv-r03-pickup-report.html | Not started |  |
| RV-R04 | Pace report | Output / report | revenue-management/print/rv-r04-pace-report.html | Not started |  |
| RV-R05 | Forecast vs actual accuracy | Output / report | revenue-management/print/rv-r05-forecast-vs-actual-accuracy.html | Not started |  |
| RV-R06 | Rate change history | Output / report | revenue-management/print/rv-r06-rate-change-history.html | Not started |  |
| RV-R07 | Competitor position | Output / report | revenue-management/print/rv-r07-competitor-position.html | Not started |  |
| RV-R08 | Denials and regrets | Output / report | revenue-management/print/rv-r08-denials-and-regrets.html | Not started |  |
| RV-R09 | Top accounts production | Output / report | revenue-management/print/rv-r09-top-accounts-production.html | Not started |  |
