# Cost Control Module (CC) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `CC-01_Cost_Control_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `CC-02_Cost_Control_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `CC-03_Cost_Control_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Cost Control Setup (CCS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Cost Control Module** – 9 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 4 background processes and 8 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Cost Control module: recipe costing, daily and monthly food and beverage cost, potential (theoretical) versus actual consumption variance, beverage control by bottle / peg, wastage and staff meal records, inter-kitchen and bar transfers, menu engineering, and expense analysis by department.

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
4. Create **`docs/CC_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/CC_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Cost Control Module build – HTML + CSS only, follow docs/CC_BUILD_INSTRUCTIONS.md and docs/CC_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/CC_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Recipe / DailyCost / Credit / Variance / BarCount – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/CC_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `cost-control/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="CC-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="cc-p01" data-code="CC-P01">`, opened by `href="#cc-p01"` (or from another page `page.html#cc-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | CC-01 | Today's cost %, alerts |
| Recipes | CC-02 | Recipe cards; CC-P01 |
| Daily Cost | CC-03 | Daily F&B cost |
| Monthly Cost | CC-04 | Monthly cost with stock |
| Variance | CC-05 | Potential vs actual |
| Beverage | CC-06 | Bottle and peg control |
| Wastage & Meals | CC-07 | Wastage, staff meals, transfers |
| Menu Engineering | CC-08 | Popularity × contribution |
| Expenses | CC-09 | Expense analysis |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Restaurant POS (RT) / Banquets (BQ) | Item sales and covers. |
| Stores (ST) | Issues, transfers, closing stock, purchase rates. |
| Kitchen Display (KT) | Wastage from cancelled prepared items. |
| Cost Control Setup (CCS) | Recipes, yields, targets, cost periods. |
| MIS & Budgeting (MS) | Cost % to P&L and budget. |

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

##### CC-01 – Cost Control Dashboard
- **File:** `cost-control/cc-01-cost-control-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Cost Control › Dashboard
- **Purpose:** Food and beverage cost today and month to date.
- **Used by:** Cost Controller, F&B Manager, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** CC-03, CC-05, CC-02, CC-07
- **Specification:** Functional Specification section 5 › CC-01 – build every line.

| Item | What it shows / does |
|---|---|
| Food cost % today / MTD vs target |  |
| Beverage cost % today / MTD vs target |  |
| Top variances | Items with largest potential vs actual difference |
| Recipes out of date | Recipes whose cost changed more than 5% since last review |
| Wastage MTD | Value |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens CC-03, CC-05, CC-02 or CC-07 | CC-03, CC-05, CC-02, CC-07 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Food cost % today / MTD vs target; Beverage cost % today / MTD vs target; Top variances; Recipes out of date; Wastage MTD |
| Writes | Nothing (view only) |
| Sends to | CC-03, CC-05, CC-02, CC-07 |

➡ **Run the Screen Gate (A5) for CC-01. Record evidence. Mark Done. Only then start the next screen.**

##### CC-02 – Recipe Cards
- **File:** `cost-control/cc-02-recipe-cards.html`
- **Type:** List  ·  **In sidebar:** Yes – Cost Control › Recipes
- **Purpose:** Standard recipes with cost and selling price.
- **Used by:** Cost Controller, Executive Chef
- **Opened from:** Menu: Recipes; CC-01
- **Leads to:** CC-P01, CC-O01
- **Specification:** Functional Specification section 5 › CC-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Recipe / menu item / outlet / yield / portion cost / selling price (excl. tax) / cost % / last reviewed | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New / edit | Opens CC-P01 Recipe Card | CC-P01 |
| Recost all | Recalculates portion cost with latest purchase rates | stays on screen (show after-state) |
| Print | Prints CC-O01 recipe card with photo | CC-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| CC-P01 | Recipe Card | Pop-up | Create or edit a recipe |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Recipe / menu item / outlet / yield / portion cost / selling price (excl. tax) / cost % / last reviewed |
| Writes | Nothing (view only) |
| Sends to | CC-P01, CC-O01 |

**Pop-up CC-P01 – Recipe Card** (build as a `:target` modal inside `cost-control/cc-02-recipe-cards.html`). Create or edit a standard recipe.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Recipe name / type | Text / Dropdown | M | Menu item, Sub-recipe (gravy, dough, stock), Cocktail, Banquet dish | — |
| Linked menu item(s) | Lookup | C | RTS items / BQS dishes | — |
| Yield | Number + unit | M | Number of portions or kg | — |
| Ingredients | Grid | M | Item or sub-recipe, quantity, unit, yield % (trim loss), cost at latest / average rate | — |
| Method / photo / allergens | Text / Image / Multi-select | O | — | — |
| Portion cost | Display | A | Sum ÷ yield | Calculated |
| Selling price / target cost % | Display / Number | A | From RTS; target from CCS | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves version; used for potential consumption from the next day | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for CC-02. Record evidence. Mark Done. Only then start the next screen.**

##### CC-03 – Daily F&B Cost
- **File:** `cost-control/cc-03-daily-fandb-cost.html`
- **Type:** Report / Form  ·  **In sidebar:** Yes – Cost Control › Daily Cost
- **Purpose:** Daily food and beverage cost.
- **Used by:** Cost Controller
- **Opened from:** Menu: Daily Cost; CC-01, CC-07
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date | M | — | Yesterday |
| Issues from stores | Display | A | Food and beverage issues at cost (ST) | — |
| Direct purchases | Display | A | Items received directly to kitchen / bar | — |
| Transfers in / out | Display | A | Food to bar, bar to kitchen | — |
| Credits | Display | A | Staff meals, officers' meals, entertainment, complimentary at cost (CC-07) | — |
| Net cost | Display | A | Issues + direct − transfers out + transfers in − credits | — |
| Sales | Display | A | Food and beverage sales (POS + banquets + IRD + minibar) | — |
| Cost % today / MTD | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Finalise day | Locks the day's figures | stays on screen (show after-state) |
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Issues from stores; Direct purchases; Transfers in / out; Credits; Net cost; Sales; Cost % today / MTD |
| Writes | Saves: Date |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-03. Record evidence. Mark Done. Only then start the next screen.**

##### CC-04 – Monthly F&B Cost
- **File:** `cost-control/cc-04-monthly-fandb-cost.html`
- **Type:** Report  ·  **In sidebar:** Yes – Cost Control › Monthly Cost
- **Purpose:** Month cost with opening and closing stock.
- **Used by:** Cost Controller, Financial Controller
- **Opened from:** Menu: Monthly Cost; CC-07
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Opening stock + purchases ± transfers − closing stock − credits = cost of sales | Display | A | By kitchen / bar store and category | — |
| Sales / cost % / target / variance | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Post to GL | Sends the cost of sales journal (with Stores close) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Opening stock + purchases ± transfers − closing stock − credits = cost of sales; Sales / cost % / target / variance |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-04. Record evidence. Mark Done. Only then start the next screen.**

##### CC-05 – Consumption Variance
- **File:** `cost-control/cc-05-consumption-variance.html`
- **Type:** Report  ·  **In sidebar:** Yes – Cost Control › Variance
- **Purpose:** Potential consumption from sales × recipes compared with actual consumption.
- **Used by:** Cost Controller, Executive Chef
- **Opened from:** Menu: Variance; CC-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / store | Filters | M | — | Month to date |
| Ingredient lines | Display | A | Potential quantity, actual (opening + issues − closing), variance quantity and value, variance % | — |
| Explanation | Text | C | Required for variances above tolerance | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Shows recipes and sales behind an ingredient's potential | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Ingredient lines |
| Writes | Saves: Explanation |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-05. Record evidence. Mark Done. Only then start the next screen.**

##### CC-06 – Beverage Control
- **File:** `cost-control/cc-06-beverage-control.html`
- **Type:** Report / Form  ·  **In sidebar:** Yes – Cost Control › Beverage
- **Purpose:** Bottle and peg control for liquor.
- **Used by:** Cost Controller, Bar Manager
- **Opened from:** Menu: Beverage
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Brand | Display | A | Spirits by brand and bottle size (750 ml / 1 l) | — |
| Opening (full + open bottle in ml) / issues / sales in pegs (30 / 60 ml) / closing (counted, open bottle measured) | Display / Number | M | — | — |
| Variance ml / pegs / value | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Enter count | Opens the bar count for the day | stays on screen (show after-state) |
| Export | Excel (also supports excise register needs) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Brand; Opening (full + open bottle in ml) / issues / sales in pegs (30 / 60 ml) / closing (counted, open bottle measured); Variance ml / pegs / value |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-06. Record evidence. Mark Done. Only then start the next screen.**

##### CC-07 – Wastage, Staff Meals & Transfers
- **File:** `cost-control/cc-07-wastage-staff-meals-and-transfers.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Cost Control › Wastage & Meals
- **Purpose:** Record wastage, staff and officers' meals, entertainment and inter-department transfers.
- **Used by:** Executive Chef, Bar Manager, Cost Controller
- **Opened from:** Menu: Wastage & Meals; CC-01
- **Leads to:** CC-03, CC-04
- **Specification:** Functional Specification section 5 › CC-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Radio | M | Wastage, Spoilage, Staff meal, Officers' meal, Entertainment / complimentary, Transfer | — |
| Items / quantity / cost | Grid | M | — | — |
| Reason / approved by | Dropdown / Lookup | M | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Credits / transfers used in CC-03 and CC-04 | CC-03, CC-04 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Type; Items / quantity / cost; Reason / approved by |
| Sends to | CC-03, CC-04 |

➡ **Run the Screen Gate (A5) for CC-07. Record evidence. Mark Done. Only then start the next screen.**

##### CC-08 – Menu Engineering
- **File:** `cost-control/cc-08-menu-engineering.html`
- **Type:** Analysis  ·  **In sidebar:** Yes – Cost Control › Menu Engineering
- **Purpose:** Popularity and contribution margin of each menu item (stars, plough horses, puzzles, dogs).
- **Used by:** F&B Manager, Executive Chef, Cost Controller
- **Opened from:** Menu: Menu Engineering
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Outlet / period / category | Filters | M | — | Last month |
| Item | Display | A | Quantity sold, menu mix %, portion cost, price, contribution margin, classification | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-08. Record evidence. Mark Done. Only then start the next screen.**

##### CC-09 – Expense Analysis
- **File:** `cost-control/cc-09-expense-analysis.html`
- **Type:** Report  ·  **In sidebar:** Yes – Cost Control › Expenses
- **Purpose:** Expenses by department, cost centre and account against budget.
- **Used by:** Cost Controller, Financial Controller, GM
- **Opened from:** Menu: Expenses
- **Leads to:** —
- **Specification:** Functional Specification section 5 › CC-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department / account / month | Display | A | Actual (from issues and bills), budget (MS), variance | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Opens the source documents | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Department / account / month |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for CC-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Daily and monthly cost** – screen path: RT-10 / ST-04 → CC-03 → CC-07 → CC-05 → CC-04 → AC
1. After POS and stores day close, CC-X03 builds the daily cost; the cost controller adds credits (staff meals, entertainment) and transfers (CC-07) and finalises (CC-03).
2. Potential consumption is calculated from sales × recipes (CC-X02) and compared with actual (CC-05); variances above tolerance are explained by the chef.
3. At month end, closing stock from Stores verification gives the monthly cost (CC-04); the journal goes to GL.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Daily cost record*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Compiled automatically | CC-X03 | Finalised |
| Finalised | Checked by cost controller | Cost Controller | Locked (month close) |
| Locked | Month closed | Stores month close | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| CC-X01 | Recipe recost | Daily / on demand | Recalculates recipe cost with latest purchase rates |
| CC-X02 | Potential consumption | Daily | Sales × recipes (incl. sub-recipes) by ingredient |
| CC-X03 | Daily cost compiler | After POS / stores day close | Builds the daily cost report |
| CC-X04 | Variance alert | Daily | Flags ingredients and cost % above tolerance |

Build each output / report as a print-ready page in `cost-control/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| CC-O01 | Recipe card | Ingredients, method, photo, cost | PDF |
| CC-R01 | Daily F&B cost | — | Date |
| CC-R02 | Monthly F&B cost | — | Month |
| CC-R03 | Consumption variance | — | Period |
| CC-R04 | Beverage variance | — | Period |
| CC-R05 | Wastage and staff meals | — | Period |
| CC-R06 | Menu engineering | — | Period |
| CC-R07 | Expense vs budget | — | Month |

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

1. **`docs/CC_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/CC_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/CC_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/CC_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Cost Control Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/CC_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| CC-01 | Cost Control Dashboard | Main screen | cost-control/cc-01-cost-control-dashboard.html | Not started |  |
| CC-02 | Recipe Cards | Main screen | cost-control/cc-02-recipe-cards.html | Not started |  |
| CC-P01 | Recipe Card | Pop-up | cost-control/cc-02-recipe-cards.html#cc-p01 | Not started |  |
| CC-03 | Daily F&B Cost | Main screen | cost-control/cc-03-daily-fandb-cost.html | Not started |  |
| CC-04 | Monthly F&B Cost | Main screen | cost-control/cc-04-monthly-fandb-cost.html | Not started |  |
| CC-05 | Consumption Variance | Main screen | cost-control/cc-05-consumption-variance.html | Not started |  |
| CC-06 | Beverage Control | Main screen | cost-control/cc-06-beverage-control.html | Not started |  |
| CC-07 | Wastage, Staff Meals & Transfers | Main screen | cost-control/cc-07-wastage-staff-meals-and-transfers.html | Not started |  |
| CC-08 | Menu Engineering | Main screen | cost-control/cc-08-menu-engineering.html | Not started |  |
| CC-09 | Expense Analysis | Main screen | cost-control/cc-09-expense-analysis.html | Not started |  |
| CC-X01 | Recipe recost | Background process |  | Not started |  |
| CC-X02 | Potential consumption | Background process |  | Not started |  |
| CC-X03 | Daily cost compiler | Background process |  | Not started |  |
| CC-X04 | Variance alert | Background process |  | Not started |  |
| CC-O01 | Recipe card | Output / report | cost-control/print/cc-o01-recipe-card.html | Not started |  |
| CC-R01 | Daily F&B cost | Output / report | cost-control/print/cc-r01-daily-fandb-cost.html | Not started |  |
| CC-R02 | Monthly F&B cost | Output / report | cost-control/print/cc-r02-monthly-fandb-cost.html | Not started |  |
| CC-R03 | Consumption variance | Output / report | cost-control/print/cc-r03-consumption-variance.html | Not started |  |
| CC-R04 | Beverage variance | Output / report | cost-control/print/cc-r04-beverage-variance.html | Not started |  |
| CC-R05 | Wastage and staff meals | Output / report | cost-control/print/cc-r05-wastage-and-staff-meals.html | Not started |  |
| CC-R06 | Menu engineering | Output / report | cost-control/print/cc-r06-menu-engineering.html | Not started |  |
| CC-R07 | Expense vs budget | Output / report | cost-control/print/cc-r07-expense-vs-budget.html | Not started |  |
