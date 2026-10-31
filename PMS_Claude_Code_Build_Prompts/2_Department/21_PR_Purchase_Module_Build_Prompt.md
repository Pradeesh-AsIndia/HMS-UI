# Purchase Module (PR) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `PR-01_Purchase_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `PR-02_Purchase_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `PR-03_Purchase_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Purchase Setup (PRS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Purchase Module** – 11 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 5 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Purchase module: purchase requisitions from departments, multi-level approval, vendor quotations and comparison, purchase orders (goods and services), rate contracts, PO amendments and cancellation, delivery follow-up, service billing (work done by contractors), PR / MR / PO status tracking and purchase analysis. Goods receipt and stock are in Stores (ST); vendor bills are passed in Receivables, Payables & Banking (FN).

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
4. Create **`docs/PR_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/PR_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Purchase Module build – HTML + CSS only, follow docs/PR_BUILD_INSTRUCTIONS.md and docs/PR_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/PR_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: PurchaseRequisition / PRLine, PurchaseOrder / POLine / RFQ / Quote / RateContract / ServiceCertificate / Approval – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/PR_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `purchase/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="PR-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="pr-p01" data-code="PR-P01">`, opened by `href="#pr-p01"` (or from another page `page.html#pr-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `purchase/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | PR-01 | Pending approvals, POs due, spend |
| Requisitions | PR-02 | Purchase requisitions; PR-03 form |
| Approvals | PR-04 | My approvals |
| Quotations | PR-05 | RFQ and comparison |
| Purchase Orders | PR-06 | PO list; PR-07 PO form |
| Rate Contracts | PR-08 | Contracts |
| Service Billing | PR-09 | Service POs completion |
| Status | PR-10 | PR / MR / PO status |
| Analysis | PR-11 | Purchase analysis |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| ST-03 | PR-10 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Stores (ST) | Reorder-level PRs, material requisitions converted to PRs; GRN against PO. |
| Receivables, Payables & Banking (FN) | Bill passing against PO and GRN (3-way match); advances to vendors. |
| Departments (HK, LN, MT, RT, BQ…) | Raise PRs; engineering service jobs become service POs. |
| Purchase Setup (PRS) | Vendors, approval matrix, terms, templates, budgets link. |
| MIS & Budgeting (MS) | Budget available by department and account. |
| Dashboards & Approvals (DA) | Approval inbox for PR / PO. |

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

##### PR-01 – Purchase Dashboard
- **File:** `purchase/pr-01-purchase-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Purchase › Dashboard
- **Purpose:** Purchase work today.
- **Used by:** Purchase Manager, Financial Controller, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** PR-02, PR-04, PR-06, PR-03
- **Specification:** Functional Specification section 5 › PR-01 – build every line.

| Item | What it shows / does |
|---|---|
| Approvals pending | PRs and POs waiting, by approver and age |
| PRs to process | Approved PRs without PO |
| POs due today / overdue | Deliveries expected and late |
| Spend this month | By category vs budget |
| Price alerts | Items bought above contract or last price by more than tolerance |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens PR-02, PR-04 or PR-06 filtered | PR-02, PR-04, PR-06 |
| New PR | Opens PR-03 Purchase Requisition | PR-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Approvals pending; PRs to process; POs due today / overdue; Spend this month; Price alerts |
| Writes | Nothing (view only) |
| Sends to | PR-02, PR-04, PR-06, PR-03 |

➡ **Run the Screen Gate (A5) for PR-01. Record evidence. Mark Done. Only then start the next screen.**

##### PR-02 – Purchase Requisitions
- **File:** `purchase/pr-02-purchase-requisitions.html`
- **Type:** List  ·  **In sidebar:** Yes – Purchase › Requisitions
- **Purpose:** All PRs with status.
- **Used by:** Requester (own), HOD, Purchase
- **Opened from:** Menu: Requisitions; PR-01
- **Leads to:** PR-03, PR-07, PR-05
- **Specification:** Functional Specification section 5 › PR-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PR no. / date / department / requester / items / estimated value / required by / status / PO no. | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New | Opens PR-03 Purchase Requisition | PR-03 |
| Open | Opens PR-03 for the PR | PR-03 |
| Create PO | Opens PR-07 Purchase Order from selected approved PRs | PR-07 |
| Send RFQ | Opens PR-05 Quotations for selected PR lines | PR-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: PR no. / date / department / requester / items / estimated value / required by / status / PO no. |
| Writes | Nothing (view only) |
| Sends to | PR-03, PR-07, PR-05 |

➡ **Run the Screen Gate (A5) for PR-02. Record evidence. Mark Done. Only then start the next screen.**

##### PR-03 – Purchase Requisition
- **File:** `purchase/pr-03-purchase-requisition.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Request goods or services for a department.
- **Used by:** Requester, HOD, Stores Keeper
- **Opened from:** PR-01, PR-02, PR-10
- **Leads to:** —
- **Specification:** Functional Specification section 5 › PR-03 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PR no. | Auto | A | PR-YYYY-nnnnn | Generated |
| Department / cost centre | Dropdown | M | User's departments | User's department |
| Type | Radio | M | Stock items, Non-stock / direct, Service, Capital (asset) | Stock items |
| Required by | Date | M | Not in the past | +3 days |
| Priority | Radio | M | Normal, Urgent (reason) | Normal |
| Justification | Text | C | Required for capital, urgent and non-budgeted | — |

*Lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / service | Lookup / Text | M | Item master (STS) or service description | — |
| Specification | Text | O | Brand, size, grade | — |
| Quantity / unit | Number / Display | M | — | — |
| Stock on hand / reorder level | Display | A | For stock items | — |
| Last purchase rate / vendor | Display | A | — | — |
| Estimated rate / value | Currency | M | Defaults to contract or last rate | Last rate |
| Account / budget head | Lookup | A | From item category / department | — |
| Budget available | Display | A | From MS budget for the month / year; warning when exceeded | — |
| Attachment | File | O | Quote, photo, specification | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save draft | Saves | stays on screen (show after-state) |
| Submit | Sends for approval by the PRS matrix; status Submitted | stays on screen (show after-state) |
| Cancel | Cancels the PR (before PO) | stays on screen (show after-state) |
| Copy | Copies a previous PR | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Items, stock (ST), rates, budgets (MS) |
| Writes | PR, lines |
| Sends to | PR-04 approvals, Purchase |

➡ **Run the Screen Gate (A5) for PR-03. Record evidence. Mark Done. Only then start the next screen.**

##### PR-04 – My Approvals
- **File:** `purchase/pr-04-my-approvals.html`
- **Type:** List (Mobile)  ·  **In sidebar:** Yes – Purchase › Approvals  ·  **Mobile-first**
- **Purpose:** PRs and POs waiting for my approval, also on the phone.
- **Used by:** HOD, Financial Controller, GM
- **Opened from:** Menu: Approvals; PR-01
- **Leads to:** PR-P01
- **Specification:** Functional Specification section 5 › PR-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Document / department / value / budget status / requester / age | Display | A | — | — |
| Detail | Display | A | Lines, last rates, quotes, attachments, approval history | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Approve | Moves to the next level or Approved | stays on screen (show after-state) |
| Reject | Opens PR-P01 Reject / Send Back | PR-P01 |
| Approve with change | Reduce quantity (only reduce) with note | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| PR-P01 | Reject / Send Back | Pop-up | Reject or return with comment |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Document / department / value / budget status / requester / age; Detail |
| Writes | Nothing (view only) |
| Sends to | PR-P01 |

**Pop-up PR-P01 – Reject / Send Back** (build as a `:target` modal inside `purchase/pr-04-my-approvals.html`). Reject a document or send it back for changes.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Action | Radio | M | Reject, Send back for changes | — |
| Comment | Text | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Confirm | Updates status; requester notified | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for PR-04. Record evidence. Mark Done. Only then start the next screen.**

##### PR-05 – Quotations & Comparison
- **File:** `purchase/pr-05-quotations-and-comparison.html`
- **Type:** Form  ·  **In sidebar:** Yes – Purchase › Quotations
- **Purpose:** Request quotes from vendors and compare them.
- **Used by:** Purchase Manager
- **Opened from:** Menu: Quotations; PR-02
- **Leads to:** PR-O01, PR-07
- **Specification:** Functional Specification section 5 › PR-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| RFQ no. / PR lines | Display | A | — | — |
| Vendors | Multi-select | M | At least the PRS minimum (e.g. 3 quotes above ₹50,000) | — |
| Due date | Date | M | — | — |
| Quotes | Grid | M | Vendor × item: rate, tax, delivery days, payment terms, validity, brand | — |
| Comparison | Display | A | Lowest total landed cost highlighted; last rate shown | — |
| Selected vendor / reason | Lookup / Text | M | Reason required if not the lowest | Lowest |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Send RFQ | Emails the RFQ to vendors (PR-O01) | PR-O01 |
| Enter quotes | Records vendor quotes | stays on screen (show after-state) |
| Select and create PO | Opens PR-07 Purchase Order with the selected vendor | PR-07 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: RFQ no. / PR lines; Comparison |
| Writes | Saves: Vendors; Due date; Quotes; Selected vendor / reason |
| Sends to | PR-O01, PR-07 |

➡ **Run the Screen Gate (A5) for PR-05. Record evidence. Mark Done. Only then start the next screen.**

##### PR-06 – Purchase Orders
- **File:** `purchase/pr-06-purchase-orders.html`
- **Type:** List  ·  **In sidebar:** Yes – Purchase › Purchase Orders
- **Purpose:** All POs with delivery and bill status.
- **Used by:** Purchase, Stores, Accounts
- **Opened from:** Menu: Purchase Orders; PR-01
- **Leads to:** PR-07
- **Specification:** Functional Specification section 5 › PR-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PO no. / date / vendor / value / delivery date / received % / billed % / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New PO | Opens PR-07 Purchase Order | PR-07 |
| Open | Opens PR-07 | PR-07 |
| Reminder to vendor | Sends delivery reminder | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: PO no. / date / vendor / value / delivery date / received % / billed % / status |
| Writes | Nothing (view only) |
| Sends to | PR-07 |

➡ **Run the Screen Gate (A5) for PR-06. Record evidence. Mark Done. Only then start the next screen.**

##### PR-07 – Purchase Order
- **File:** `purchase/pr-07-purchase-order.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Order to a vendor for goods or services.
- **Used by:** Purchase Manager / Officer
- **Opened from:** PR-02, PR-05, PR-06, PR-10
- **Leads to:** PR-O02, PR-P02
- **Specification:** Functional Specification section 5 › PR-07 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PO no. | Auto | A | PO-YYYY-nnnnn | Generated |
| Vendor | Lookup | M | Active, approved vendor; GSTIN and state shown | — |
| Type | Radio | M | Goods, Service, Capital | Goods |
| Source | Display | A | PR / RFQ / rate contract / direct | — |
| Delivery address / location | Dropdown | M | Main store, kitchen, department | Main store |
| Delivery date(s) | Date / Grid | M | Schedule for split deliveries | — |
| Payment terms | Dropdown | M | From vendor (advance, 7 / 15 / 30 / 45 days) | Vendor default |

*Lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / description / HSN-SAC | Lookup / Text | M | — | — |
| Quantity / unit / rate | Number / Currency | M | Rate checked against contract / last rate (tolerance) | — |
| Discount / tax (CGST, SGST / IGST) | Number / Display | A | Tax by HSN and vendor state (place of supply) | — |
| Line total | Display | A | — | — |

*Totals and terms*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Freight / other charges / round-off / total | Currency | A | — | — |
| Terms | Text | M | PRS standard terms; editable | Standard |
| Approval | Display | A | By PRS matrix (value) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Submit for approval | Sends to approvers | stays on screen (show after-state) |
| Send to vendor | After approval: emails PDF (PR-O02); status Ordered | PR-O02 |
| Amend | Opens PR-P02 PO Amendment | PR-P02 |
| Short-close / cancel | Closes remaining quantity or cancels (reason; approval if partly received) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| PR-P02 | PO Amendment | Pop-up | Change quantity, rate or date after approval |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Vendors, items, contracts, tax |
| Writes | PO, lines, approvals |
| Sends to | Vendor, ST-03 GRN, FN bill passing |

**Pop-up PR-P02 – PO Amendment** (build as a `:target` modal inside `purchase/pr-07-purchase-order.html`). Change an approved PO.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Change | Grid | M | Quantity, rate, delivery date, terms (old → new) | — |
| Reason | Text | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Amendment no. created; re-approval when value increases above the approver's limit | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for PR-07. Record evidence. Mark Done. Only then start the next screen.**

##### PR-08 – Rate Contracts
- **File:** `purchase/pr-08-rate-contracts.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Purchase › Rate Contracts
- **Purpose:** Agreed rates with vendors for a period (fresh produce weekly, dry goods monthly, chemicals yearly).
- **Used by:** Purchase Manager, Financial Controller
- **Opened from:** Menu: Rate Contracts
- **Leads to:** —
- **Specification:** Functional Specification section 5 › PR-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Contract no. / vendor / period | Text / Lookup / Date range | M | — | — |
| Items / rates / unit | Grid | M | — | — |
| Approval | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New / renew | Creates a contract; approval required | stays on screen (show after-state) |
| Compare market | Shows quotes from other vendors for the same items | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Approval |
| Writes | Saves: Contract no. / vendor / period; Items / rates / unit |
| Sends to | — |

➡ **Run the Screen Gate (A5) for PR-08. Record evidence. Mark Done. Only then start the next screen.**

##### PR-09 – Service Billing
- **File:** `purchase/pr-09-service-billing.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Purchase › Service Billing
- **Purpose:** Completion of service POs (contractors, AMC visits, repairs) before the vendor bill is passed.
- **Used by:** Requesting HOD, Chief Engineer, Purchase
- **Opened from:** Menu: Service Billing
- **Leads to:** —
- **Specification:** Functional Specification section 5 › PR-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Service PO / vendor / service | Display | A | — | — |
| Work done / period | Text | M | — | — |
| Completion certificate | Toggle + File | M | Signed by the requesting HOD | — |
| Amount certified | Currency | M | Up to PO value | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Certify | Service receipt recorded (like a GRN for services); bill can be passed in FN | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Service PO / vendor / service |
| Writes | Saves: Work done / period; Completion certificate; Amount certified |
| Sends to | — |

➡ **Run the Screen Gate (A5) for PR-09. Record evidence. Mark Done. Only then start the next screen.**

##### PR-10 – PR / MR / PO Status
- **File:** `purchase/pr-10-pr-mr-po-status.html`
- **Type:** List  ·  **In sidebar:** Yes – Purchase › Status
- **Purpose:** Where any request stands: requisition, approval, order, receipt, bill.
- **Used by:** All requesters, Purchase, Stores
- **Opened from:** Menu: Status
- **Leads to:** PR-03, PR-07, ST-03
- **Specification:** Functional Specification section 5 › PR-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Document chain | Display | A | MR → PR → RFQ → PO → GRN → Bill → Payment with dates and status | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open document | Opens the document screen (PR-03, PR-07, ST-03) | PR-03, PR-07, ST-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Document chain |
| Writes | Nothing (view only) |
| Sends to | PR-03, PR-07, ST-03 |

➡ **Run the Screen Gate (A5) for PR-10. Record evidence. Mark Done. Only then start the next screen.**

##### PR-11 – Purchase Analysis
- **File:** `purchase/pr-11-purchase-analysis.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Purchase › Analysis
- **Purpose:** Purchase reports.
- **Used by:** Purchase Manager, Financial Controller, GM
- **Opened from:** Menu: Analysis
- **Leads to:** —
- **Specification:** Functional Specification section 5 › PR-11 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | PR-R01 to PR-R07 |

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

➡ **Run the Screen Gate (A5) for PR-11. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Requisition to purchase order** – screen path: PR-03 → PR-04 → PR-05 → PR-07 → ST-03 → FN
1. The department raises a PR (PR-03), or Stores' reorder levels create one (PR-X05); budget is checked (PR-X02).
2. The PR goes through approvals by the PRS matrix (HOD → Financial Controller → GM by value) on the web or phone (PR-04).
3. Purchase checks for a rate contract; if none, an RFQ is sent and quotes compared (PR-05); minimum quotes as per policy.
4. The PO is created (PR-07), approved by value, and sent to the vendor.
5. Stores receive goods against the PO (ST-03); the vendor bill is passed with 3-way match in FN.

**F2. Service purchase** – screen path: MT-P04 → PR-07 → PR-09 → FN
1. Engineering or another department needs a contractor service; a service PR / PO is raised (often from MT-P04).
2. After the work, the HOD certifies completion (PR-09); the vendor bill is passed against the certified amount.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Purchase requisition*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared | Requester | Submitted |
| Submitted | In approval | Requester | Approved, Rejected, Sent back |
| Sent back | Returned for changes | Approver | Submitted |
| Approved | Ready for PO | Last approver | Ordered (PO), Cancelled |
| Ordered | Converted to PO | Purchase | Closed |
| Closed / Rejected / Cancelled | End | — | — |

*Purchase order*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared | Purchase | Pending approval |
| Pending approval | In approval | System | Approved, Rejected |
| Approved | Ready to send | Approver | Ordered |
| Ordered | Sent to vendor | Purchase | Part received, Received, Cancelled |
| Part received | Some GRNs | Stores | Received, Short-closed |
| Received | Fully received | Stores | Closed |
| Closed / Short-closed | Billed and closed | Accounts / Purchase | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| PR-X01 | Approval router | Submit | Routes PR / PO through levels by value, department and category (PRS); escalates after the time limit |
| PR-X02 | Budget check | PR save / approval | Checks budget available (MS); warns or blocks per setting |
| PR-X03 | Price variance check | PO line | Compares with contract / last rate; flags above tolerance |
| PR-X04 | Delivery follow-up | Daily | Reminds vendors and purchase for due / overdue deliveries |
| PR-X05 | Reorder PR generator | Daily (from Stores) | Creates draft PRs for items below reorder level |

Build each output / report as a print-ready page in `purchase/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| PR-O01 | Request for quotation | Items, quantities, terms | Email / PDF |
| PR-O02 | Purchase order | PO with GST, terms, signature | Email / PDF |
| PR-O03 | Comparative statement | Quotes compared | PDF |
| PR-R01 | Purchase register | POs by vendor, category, department | Period |
| PR-R02 | Pending PRs and POs | Ageing | Date |
| PR-R03 | Price trend | Item rates over time | Period |
| PR-R04 | Vendor performance | On-time delivery, rejections, price | Period |
| PR-R05 | Spend vs budget | By department / category | Month |
| PR-R06 | Approval turnaround | Time per level | Period |
| PR-R07 | Rate contract compliance | Purchases off contract | Period |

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

1. **`docs/PR_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/PR_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/PR_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/PR_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Purchase Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/PR_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| PR-01 | Purchase Dashboard | Main screen | purchase/pr-01-purchase-dashboard.html | Not started |  |
| PR-02 | Purchase Requisitions | Main screen | purchase/pr-02-purchase-requisitions.html | Not started |  |
| PR-03 | Purchase Requisition | Main screen | purchase/pr-03-purchase-requisition.html | Not started |  |
| PR-04 | My Approvals | Main screen | purchase/pr-04-my-approvals.html | Not started |  |
| PR-P01 | Reject / Send Back | Pop-up | purchase/pr-04-my-approvals.html#pr-p01 | Not started |  |
| PR-05 | Quotations & Comparison | Main screen | purchase/pr-05-quotations-and-comparison.html | Not started |  |
| PR-06 | Purchase Orders | Main screen | purchase/pr-06-purchase-orders.html | Not started |  |
| PR-07 | Purchase Order | Main screen | purchase/pr-07-purchase-order.html | Not started |  |
| PR-P02 | PO Amendment | Pop-up | purchase/pr-07-purchase-order.html#pr-p02 | Not started |  |
| PR-08 | Rate Contracts | Main screen | purchase/pr-08-rate-contracts.html | Not started |  |
| PR-09 | Service Billing | Main screen | purchase/pr-09-service-billing.html | Not started |  |
| PR-10 | PR / MR / PO Status | Main screen | purchase/pr-10-pr-mr-po-status.html | Not started |  |
| PR-11 | Purchase Analysis | Main screen | purchase/pr-11-purchase-analysis.html | Not started |  |
| PR-X01 | Approval router | Background process |  | Not started |  |
| PR-X02 | Budget check | Background process |  | Not started |  |
| PR-X03 | Price variance check | Background process |  | Not started |  |
| PR-X04 | Delivery follow-up | Background process |  | Not started |  |
| PR-X05 | Reorder PR generator | Background process |  | Not started |  |
| PR-O01 | Request for quotation | Output / report | purchase/print/pr-o01-request-for-quotation.html | Not started |  |
| PR-O02 | Purchase order | Output / report | purchase/print/pr-o02-purchase-order.html | Not started |  |
| PR-O03 | Comparative statement | Output / report | purchase/print/pr-o03-comparative-statement.html | Not started |  |
| PR-R01 | Purchase register | Output / report | purchase/print/pr-r01-purchase-register.html | Not started |  |
| PR-R02 | Pending PRs and POs | Output / report | purchase/print/pr-r02-pending-prs-and-pos.html | Not started |  |
| PR-R03 | Price trend | Output / report | purchase/print/pr-r03-price-trend.html | Not started |  |
| PR-R04 | Vendor performance | Output / report | purchase/print/pr-r04-vendor-performance.html | Not started |  |
| PR-R05 | Spend vs budget | Output / report | purchase/print/pr-r05-spend-vs-budget.html | Not started |  |
| PR-R06 | Approval turnaround | Output / report | purchase/print/pr-r06-approval-turnaround.html | Not started |  |
| PR-R07 | Rate contract compliance | Output / report | purchase/print/pr-r07-rate-contract-compliance.html | Not started |  |
