# Stores & Inventory Module (ST) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `ST-01_Stores_and_Inventory_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `ST-02_Stores_and_Inventory_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `ST-03_Stores_and_Inventory_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Stores Setup (STS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Stores & Inventory Module** – 10 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 4 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Stores & Inventory module: material requisitions (MR) from departments, goods received notes (GRN) against purchase orders with quality check, issues to departments and outlets, inter-store transfers, returns to vendor and from departments, stock on hand by store and batch with expiry, physical verification, stock adjustments, the stores cash book (petty purchases), document detail view, and the month closing of inventory.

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
4. Create **`docs/ST_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/ST_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Stores & Inventory Module build – HTML + CSS only, follow docs/ST_BUILD_INSTRUCTIONS.md and docs/ST_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/ST_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: GRN / Issue / Transfer / Return / StockBalance / Batch / Count / CashPurchase – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/ST_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `stores-and-inventory/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="ST-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="st-p01" data-code="ST-P01">`, opened by `href="#st-p01"` (or from another page `page.html#st-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | ST-01 | Receipts due, MRs pending, low stock, expiry |
| Requisitions | ST-02 | Material requisitions; ST-P01 |
| Goods Received | ST-03 | GRN |
| Issues | ST-04 | Issues to departments |
| Transfers & Returns | ST-05 | Transfers, returns |
| Stock | ST-06 | Stock on hand |
| Verification | ST-07 | Physical count and adjustments |
| Cash Book | ST-08 | Stores cash book |
| Documents | ST-09 | Document detail view |
| Month Close | ST-10 | Inventory closing |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| PR-03 | ST-02 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Purchase (PR) | GRN against PO; reorder PRs. |
| Receivables, Payables & Banking (FN) | GRN for 3-way match; debit notes for returns. |
| Cost Control (CC) | Issues and closing stock for food and beverage cost. |
| Departments (LN, MB, MT, RT, KT) | Requisitions and receipts into their stores. |
| General Ledger (AC) | Inventory and consumption postings at month close. |
| Stores Setup (STS) | Items, units, stores, reorder, valuation, closing. |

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

##### ST-01 – Stores Dashboard
- **File:** `stores-and-inventory/st-01-stores-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Stores & Inventory › Dashboard
- **Purpose:** Stores work today.
- **Used by:** Stores Keeper, Cost Controller
- **Opened from:** Menu: Dashboard
- **Leads to:** ST-03, ST-02, ST-06
- **Specification:** Functional Specification section 5 › ST-01 – build every line.

| Item | What it shows / does |
|---|---|
| Deliveries due today | POs expected |
| MRs pending issue | By department and age |
| Below reorder level | Items |
| Expiring in 30 days | Items and value |
| Slow / non-moving | No issue in 90 days |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens ST-03, ST-02, ST-06 filtered | ST-03, ST-02, ST-06 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Deliveries due today; MRs pending issue; Below reorder level; Expiring in 30 days; Slow / non-moving |
| Writes | Nothing (view only) |
| Sends to | ST-03, ST-02, ST-06 |

➡ **Run the Screen Gate (A5) for ST-01. Record evidence. Mark Done. Only then start the next screen.**

##### ST-02 – Material Requisitions
- **File:** `stores-and-inventory/st-02-material-requisitions.html`
- **Type:** List  ·  **In sidebar:** Yes – Stores & Inventory › Requisitions
- **Purpose:** Department requests for items from stores.
- **Used by:** Requester, HOD, Stores Keeper
- **Opened from:** Menu: Requisitions; ST-01
- **Leads to:** ST-P01, ST-04, PR-03
- **Specification:** Functional Specification section 5 › ST-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| MR no. / date / department / store / items / status | Display | A | Draft, Submitted, Approved, Part issued, Issued, Rejected | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New MR | Opens ST-P01 Material Requisition | ST-P01 |
| Issue | Opens ST-04 Issue for the MR | ST-04 |
| Convert to PR | Creates a PR (PR-03) for items not in stock | PR-03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| ST-P01 | Material Requisition | Pop-up | Request items from stores |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: MR no. / date / department / store / items / status |
| Writes | Nothing (view only) |
| Sends to | ST-P01, ST-04, PR-03 |

**Pop-up ST-P01 – Material Requisition** (build as a `:target` modal inside `stores-and-inventory/st-02-material-requisitions.html`). Request items from stores.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| MR no. | Auto | A | MR-YYYY-nnnnn | Generated |
| Department / cost centre / store | Dropdown | M | — | User's |
| Required by | Date | M | — | Tomorrow |
| Lines | Grid | M | Item, quantity, unit, stock available shown, purpose (e.g. banquet EVT no.) | — |
| Par-based | Toggle | O | Fills quantities to the department's par (outlet bar par, kitchen par) | Off |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Sends to HOD for approval (setting); then to stores | closes / returns to the page with after-state |
| Save draft | Saves | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for ST-02. Record evidence. Mark Done. Only then start the next screen.**

##### ST-03 – Goods Received Note
- **File:** `stores-and-inventory/st-03-goods-received-note.html`
- **Type:** Form  ·  **In sidebar:** Yes – Stores & Inventory › Goods Received
- **Purpose:** Receive goods against a PO with quality check and batch / expiry.
- **Used by:** Stores Keeper, Receiving Clerk, Chef (quality)
- **Opened from:** Menu: Goods Received; ST-01
- **Leads to:** ST-O01, ST-05
- **Specification:** Functional Specification section 5 › ST-03 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| GRN no. | Auto | A | GRN-YYYY-nnnnn | Generated |
| PO | Lookup | C | Open POs of the vendor; direct GRN only with permission | — |
| Vendor / invoice no. / invoice date / DC no. | Lookup / Text / Date | M | Invoice no. unique per vendor | — |
| Store | Dropdown | M | — | PO location |

*Lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Display / Lookup | M | From PO | — |
| Ordered / received / accepted / rejected | Number | M | Received ≤ ordered + tolerance | — |
| Rejection reason | Dropdown | C | Quality, Short shelf life, Damaged, Wrong item, Temperature | — |
| Rate / tax | Display | A | From PO (invoice rate differences flagged for bill passing) | — |
| Batch / manufacturing / expiry date | Text / Date | C | For items with batch / expiry tracking | — |
| Quality check | Radio | C | Pass / Fail for perishables (temperature for chilled / frozen) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save GRN | Adds accepted stock at cost; PO received quantities updated; GRN available for bill passing (FN) | stays on screen (show after-state) |
| Print GRN | Prints ST-O01 | ST-O01 |
| Return rejected | Creates a return to vendor (ST-05) for rejected quantities | ST-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | PO (PR), items (STS) |
| Writes | GRN, stock, batches |
| Sends to | PR-06 status, FN bill passing, CC |

➡ **Run the Screen Gate (A5) for ST-03. Record evidence. Mark Done. Only then start the next screen.**

##### ST-04 – Issue
- **File:** `stores-and-inventory/st-04-issue.html`
- **Type:** Form  ·  **In sidebar:** Yes – Stores & Inventory › Issues
- **Purpose:** Issue items to a department against an MR.
- **Used by:** Stores Keeper
- **Opened from:** Menu: Issues; ST-02
- **Leads to:** ST-O02
- **Specification:** Functional Specification section 5 › ST-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Issue no. | Auto | A | ISS-YYYY-nnnnn | Generated |
| MR | Lookup | C | Approved MRs; direct issue with permission | — |
| Department / cost centre | Display | A | — | — |
| Lines | Grid | M | Item, requested, issued (≤ stock), batch (FEFO suggested), unit cost | — |
| Received by | Signature | M | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Issue | Reduces store stock; increases department sub-store stock (if tracked) or charges consumption to the department; MR status updated | stays on screen (show after-state) |
| Print | Prints ST-O02 Issue slip | ST-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Department / cost centre |
| Writes | Saves: MR; Lines; Received by |
| Sends to | ST-O02 |

➡ **Run the Screen Gate (A5) for ST-04. Record evidence. Mark Done. Only then start the next screen.**

##### ST-05 – Transfers & Returns
- **File:** `stores-and-inventory/st-05-transfers-and-returns.html`
- **Type:** Form  ·  **In sidebar:** Yes – Stores & Inventory › Transfers & Returns
- **Purpose:** Transfers between stores, returns from departments and returns to vendors.
- **Used by:** Stores Keeper
- **Opened from:** Menu: Transfers & Returns; ST-03
- **Leads to:** ST-O03
- **Specification:** Functional Specification section 5 › ST-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Radio | M | Store transfer, Return from department, Return to vendor | — |
| From / to | Dropdown | M | Stores / department / vendor | — |
| Lines | Grid | M | Item, quantity, batch, reason | — |
| Debit note request | Toggle | C | For return to vendor; sent to FN | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Moves stock; vendor return prints ST-O03 and requests a debit note | ST-O03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Type; From / to; Lines; Debit note request |
| Sends to | ST-O03 |

➡ **Run the Screen Gate (A5) for ST-05. Record evidence. Mark Done. Only then start the next screen.**

##### ST-06 – Stock on Hand
- **File:** `stores-and-inventory/st-06-stock-on-hand.html`
- **Type:** List  ·  **In sidebar:** Yes – Stores & Inventory › Stock
- **Purpose:** Stock by store, item and batch with value.
- **Used by:** Stores Keeper, Cost Controller, Purchase
- **Opened from:** Menu: Stock; ST-01
- **Leads to:** ST-P02
- **Specification:** Functional Specification section 5 › ST-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Store / item / category / quantity / unit / batch / expiry / average cost / value / reorder level / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Item ledger | Opens ST-P02 Item Ledger | ST-P02 |
| Create PR | Creates a PR for items below reorder | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| ST-P02 | Item Ledger | Pop-up | All movements of an item |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Store / item / category / quantity / unit / batch / expiry / average cost / value / reorder level / status |
| Writes | Nothing (view only) |
| Sends to | ST-P02 |

**Pop-up ST-P02 – Item Ledger** (build as a `:target` modal inside `stores-and-inventory/st-06-stock-on-hand.html`). Every movement of an item with running balance and value.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / store | Filters | M | — | This month |
| Movements | Display | A | Date, document, type, in, out, balance, rate, value | — |

| Button | What happens | Goes to |
|---|---|---|
| Open document | Opens ST-09 Document Detail | ST-09 |

➡ **Run the Screen Gate (A5) for ST-06. Record evidence. Mark Done. Only then start the next screen.**

##### ST-07 – Physical Verification
- **File:** `stores-and-inventory/st-07-physical-verification.html`
- **Type:** Form  ·  **In sidebar:** Yes – Stores & Inventory › Verification
- **Purpose:** Count stock and post approved adjustments.
- **Used by:** Stores Keeper, Cost Controller
- **Opened from:** Menu: Verification
- **Leads to:** —
- **Specification:** Functional Specification section 5 › ST-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Count no. / date / store / scope | Mixed | M | Full, category, cycle count | — |
| Freeze | Display | A | System quantity snapshot at start | — |
| Lines | Grid | M | Item, batch, system, counted, variance, value | — |
| Reason | Dropdown | C | Breakage, Expiry, Spoilage, Theft suspected, Count error, Unit error | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Submit | Sends variances above tolerance to Cost Controller / Financial Controller approval | stays on screen (show after-state) |
| Post adjustment | After approval adjusts stock and posts to the GL | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Freeze |
| Writes | Saves: Count no. / date / store / scope; Lines; Reason |
| Sends to | — |

➡ **Run the Screen Gate (A5) for ST-07. Record evidence. Mark Done. Only then start the next screen.**

##### ST-08 – Stores Cash Book
- **File:** `stores-and-inventory/st-08-stores-cash-book.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Stores & Inventory › Cash Book
- **Purpose:** Petty and market purchases paid in cash from the stores imprest.
- **Used by:** Stores Keeper, Accounts
- **Opened from:** Menu: Cash Book
- **Leads to:** —
- **Specification:** Functional Specification section 5 › ST-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Imprest balance | Display | A | — | — |
| Entry | Grid | M | Date, vendor / shop, item, quantity, amount, bill photo, GST (if any) | — |
| Received into stock | Toggle | O | Creates a cash GRN | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add entry | Adds a cash purchase | stays on screen (show after-state) |
| Replenishment request | Sends the imprest replenishment to Accounts (FN) with bills | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Imprest balance |
| Writes | Saves: Entry; Received into stock |
| Sends to | — |

➡ **Run the Screen Gate (A5) for ST-08. Record evidence. Mark Done. Only then start the next screen.**

##### ST-09 – Document Detail View
- **File:** `stores-and-inventory/st-09-document-detail-view.html`
- **Type:** View  ·  **In sidebar:** Yes – Stores & Inventory › Documents
- **Purpose:** Any stores document with lines, approvals, links and print.
- **Used by:** Stores, Accounts, Cost Control
- **Opened from:** Menu: Documents; ST-P02
- **Leads to:** —
- **Specification:** Functional Specification section 5 › ST-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Document | Display | A | MR, GRN, issue, transfer, return, adjustment, cash purchase with linked PO, bill, MR | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Print / export | Prints or exports | stays on screen (show after-state) |
| Open linked | Opens the linked document | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Document |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for ST-09. Record evidence. Mark Done. Only then start the next screen.**

##### ST-10 – Inventory Month Close
- **File:** `stores-and-inventory/st-10-inventory-month-close.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – Stores & Inventory › Month Close
- **Purpose:** Close the month's inventory: checks, valuation, postings, lock.
- **Used by:** Cost Controller, Financial Controller
- **Opened from:** Menu: Month Close
- **Leads to:** —
- **Specification:** Functional Specification section 5 › ST-10 – build every line.

*Step 1 – Checks*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Pending GRNs without bills / unposted documents / negative stock / pending counts | Display | A | Must be resolved or acknowledged | — |

*Step 2 – Valuation*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Closing stock by store and category | Display | A | Valuation method (weighted average / FIFO) | — |
| Consumption by department | Display | A | Issues at cost | — |

*Step 3 – Post and lock*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Journal | Display | A | Inventory, consumption by department and cost centre | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Post | Posts the inventory journal to GL (AC) | stays on screen (show after-state) |
| Lock month | Locks stores documents for the month | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Pending GRNs without bills / unposted documents / negative stock / pending counts; Closing stock by store and category; Consumption by department; Journal |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for ST-10. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Receiving goods** – screen path: PR-07 → ST-03 → ST-05 → FN
1. The vendor delivers with invoice / DC; the receiving clerk opens the PO in ST-03.
2. Quantities are counted; perishables are checked for quality and temperature (chef present for food).
3. Rejected items go back with the vendor (return note); accepted items enter stock with batch and expiry.
4. The GRN is available to Accounts for bill passing (3-way match: PO – GRN – invoice).

**F2. Requisition and issue** – screen path: ST-P01 → ST-04 → CC
1. Departments raise MRs (ST-P01), approved by the HOD.
2. Stores issue items (ST-04) with FEFO batches; consumption is charged to the department.
3. Items not in stock are converted to PRs.

**F3. Month close** – screen path: ST-07 → ST-10 → AC
1. Physical verification is done (ST-07) and adjustments approved.
2. The close wizard (ST-10) checks pending documents, values closing stock and posts the journal; the month is locked.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Material requisition*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Prepared | Requester | Submitted |
| Submitted | Waiting HOD | Requester | Approved, Rejected |
| Approved | Ready to issue | HOD | Part issued, Issued |
| Part issued | Some items issued | Stores | Issued, Closed |
| Issued / Closed / Rejected | End | — | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| ST-X01 | Valuation engine | Every receipt / issue | Weighted average (or FIFO) cost per store |
| ST-X02 | Reorder monitor | Daily | Items below reorder → PR-X05 draft PRs |
| ST-X03 | Expiry monitor | Daily | Items expiring; FEFO suggestion at issue |
| ST-X04 | Month-end poster | Month close | Posts closing stock and consumption to GL |

Build each output / report as a print-ready page in `stores-and-inventory/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| ST-O01 | GRN | Goods received | Print / PDF |
| ST-O02 | Issue slip | Items issued | Print |
| ST-O03 | Return to vendor note | Items returned | Print / PDF |
| ST-R01 | Stock summary | Opening, receipts, issues, closing by store and category | Month |
| ST-R02 | Consumption by department | Issues at cost | Period |
| ST-R03 | GRN register | Receipts by vendor | Period |
| ST-R04 | Expiry and slow-moving | Value | Date |
| ST-R05 | Variance (verification) | By store | Count |
| ST-R06 | Reorder report | Items to order | Date |
| ST-R07 | Stores cash book | Cash purchases | Period |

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

1. **`docs/ST_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/ST_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/ST_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/ST_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Stores & Inventory Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/ST_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| ST-01 | Stores Dashboard | Main screen | stores-and-inventory/st-01-stores-dashboard.html | Not started |  |
| ST-02 | Material Requisitions | Main screen | stores-and-inventory/st-02-material-requisitions.html | Not started |  |
| ST-P01 | Material Requisition | Pop-up | stores-and-inventory/st-02-material-requisitions.html#st-p01 | Not started |  |
| ST-03 | Goods Received Note | Main screen | stores-and-inventory/st-03-goods-received-note.html | Not started |  |
| ST-04 | Issue | Main screen | stores-and-inventory/st-04-issue.html | Not started |  |
| ST-05 | Transfers & Returns | Main screen | stores-and-inventory/st-05-transfers-and-returns.html | Not started |  |
| ST-06 | Stock on Hand | Main screen | stores-and-inventory/st-06-stock-on-hand.html | Not started |  |
| ST-P02 | Item Ledger | Pop-up | stores-and-inventory/st-06-stock-on-hand.html#st-p02 | Not started |  |
| ST-07 | Physical Verification | Main screen | stores-and-inventory/st-07-physical-verification.html | Not started |  |
| ST-08 | Stores Cash Book | Main screen | stores-and-inventory/st-08-stores-cash-book.html | Not started |  |
| ST-09 | Document Detail View | Main screen | stores-and-inventory/st-09-document-detail-view.html | Not started |  |
| ST-10 | Inventory Month Close | Main screen | stores-and-inventory/st-10-inventory-month-close.html | Not started |  |
| ST-X01 | Valuation engine | Background process |  | Not started |  |
| ST-X02 | Reorder monitor | Background process |  | Not started |  |
| ST-X03 | Expiry monitor | Background process |  | Not started |  |
| ST-X04 | Month-end poster | Background process |  | Not started |  |
| ST-O01 | GRN | Output / report | stores-and-inventory/print/st-o01-grn.html | Not started |  |
| ST-O02 | Issue slip | Output / report | stores-and-inventory/print/st-o02-issue-slip.html | Not started |  |
| ST-O03 | Return to vendor note | Output / report | stores-and-inventory/print/st-o03-return-to-vendor-note.html | Not started |  |
| ST-R01 | Stock summary | Output / report | stores-and-inventory/print/st-r01-stock-summary.html | Not started |  |
| ST-R02 | Consumption by department | Output / report | stores-and-inventory/print/st-r02-consumption-by-department.html | Not started |  |
| ST-R03 | GRN register | Output / report | stores-and-inventory/print/st-r03-grn-register.html | Not started |  |
| ST-R04 | Expiry and slow-moving | Output / report | stores-and-inventory/print/st-r04-expiry-and-slow-moving.html | Not started |  |
| ST-R05 | Variance (verification) | Output / report | stores-and-inventory/print/st-r05-variance-verification.html | Not started |  |
| ST-R06 | Reorder report | Output / report | stores-and-inventory/print/st-r06-reorder-report.html | Not started |  |
| ST-R07 | Stores cash book | Output / report | stores-and-inventory/print/st-r07-stores-cash-book.html | Not started |  |
