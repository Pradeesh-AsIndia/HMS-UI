# General Ledger Module (AC) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `AC-01_General_Ledger_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `AC-02_General_Ledger_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `AC-03_General_Ledger_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **General Ledger Setup (ACS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **General Ledger Module** – 12 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 5 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The General Ledger module: automatic postings from every department (rooms, F&B, banquets, minibar, laundry, stores, payables, receivables, payroll), manual vouchers (journal, contra, payment, receipt) with approval, ledger adjustments, account and ledger enquiry, trial balance, day book, cash book and bank book, cost centre (department) accounting in USALI format, fixed asset register and depreciation, period and transaction lock, month-end and financial year closing, and export to an external accounting package when used.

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
4. Create **`docs/AC_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/AC_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “General Ledger Module build – HTML + CSS only, follow docs/AC_BUILD_INSTRUCTIONS.md and docs/AC_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/AC_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Journal / JournalLine / Voucher / FixedAsset / Period – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/AC_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `general-ledger/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="AC-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="ac-p01" data-code="AC-P01">`, opened by `href="#ac-p01"` (or from another page `page.html#ac-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | AC-01 | Posting status, suspense, periods |
| Postings | AC-02 | Automatic postings by source |
| Vouchers | AC-03 | Vouchers; AC-04 voucher form |
| Adjustments | AC-05 | Ledger adjustment entries |
| Ledgers | AC-06 | Account summary / ledger |
| Trial Balance | AC-07 | Trial balance |
| Books | AC-08 | Day book, cash book, bank book |
| Fixed Assets | AC-09 | Asset register and depreciation |
| Period Lock | AC-10 | Transaction lock and month close |
| Year End | AC-11 | Financial year closing |
| Export | AC-12 | Export to external package |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| ACS-03 | AC-02 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Front Desk (FD) | Night audit revenue, tax, payments, advance deposits, city ledger (FD-37, FD-X21). |
| Restaurant POS / Banquets / Minibar / Laundry | Outlet revenue, tax, payments at day close. |
| Stores (ST) / Cost Control (CC) | Inventory and cost of sales. |
| Receivables, Payables & Banking (FN) | Receipts, bills, payments, bank entries. |
| HR & Payroll (HR) | Payroll journal. |
| Tax & Compliance (TX) | GST and TDS ledgers. |
| MIS & Budgeting (MS) | Financial statements from GL balances. |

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

##### AC-01 – GL Dashboard
- **File:** `general-ledger/ac-01-gl-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – General Ledger › Dashboard
- **Purpose:** Accounting status.
- **Used by:** Financial Controller, Accountant
- **Opened from:** Menu: Dashboard
- **Leads to:** AC-02, AC-03, AC-10
- **Specification:** Functional Specification section 5 › AC-01 – build every line.

| Item | What it shows / does |
|---|---|
| Posting status | Each source (FD night audit, outlets day close, stores, FN, payroll) for the last 7 days: posted, pending, errors |
| Suspense / unmapped | Balance in suspense and unmapped charge codes |
| Periods | Open, locked, closed |
| Approvals | Vouchers waiting |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens AC-02, AC-03 or AC-10 | AC-02, AC-03, AC-10 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Posting status; Suspense / unmapped; Periods; Approvals |
| Writes | Nothing (view only) |
| Sends to | AC-02, AC-03, AC-10 |

➡ **Run the Screen Gate (A5) for AC-01. Record evidence. Mark Done. Only then start the next screen.**

##### AC-02 – Automatic Postings
- **File:** `general-ledger/ac-02-automatic-postings.html`
- **Type:** List  ·  **In sidebar:** Yes – General Ledger › Postings
- **Purpose:** Journals created automatically by other modules, grouped by source and date.
- **Used by:** Accountant, Income Auditor
- **Opened from:** Menu: Postings; AC-01
- **Leads to:** ACS-03
- **Specification:** Functional Specification section 5 › AC-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / source / document range / debit / credit / status (posted, error, reversed) | Display | A | — | — |
| Error | Display | A | Unmapped charge code, closed period, missing department | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open journal | Shows lines with drill-down to source documents | stays on screen (show after-state) |
| Fix mapping | Opens ACS-03 Posting Rules for the unmapped code | ACS-03 |
| Re-post | Re-posts after the mapping is fixed | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date / source / document range / debit / credit / status (posted, error, reversed); Error |
| Writes | Nothing (view only) |
| Sends to | ACS-03 |

➡ **Run the Screen Gate (A5) for AC-02. Record evidence. Mark Done. Only then start the next screen.**

##### AC-03 – Vouchers
- **File:** `general-ledger/ac-03-vouchers.html`
- **Type:** List  ·  **In sidebar:** Yes – General Ledger › Vouchers
- **Purpose:** Manual vouchers.
- **Used by:** Accountant, Financial Controller
- **Opened from:** Menu: Vouchers; AC-01
- **Leads to:** AC-04
- **Specification:** Functional Specification section 5 › AC-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Voucher no. / type / date / narration / amount / status (draft, pending approval, posted, reversed) | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New voucher | Opens AC-04 Voucher | AC-04 |
| Reverse | Creates a reversing voucher (posted vouchers are never edited) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Voucher no. / type / date / narration / amount / status (draft, pending approval, posted, reversed) |
| Writes | Nothing (view only) |
| Sends to | AC-04 |

➡ **Run the Screen Gate (A5) for AC-03. Record evidence. Mark Done. Only then start the next screen.**

##### AC-04 – Voucher
- **File:** `general-ledger/ac-04-voucher.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Create a journal, payment, receipt or contra voucher.
- **Used by:** Accountant
- **Opened from:** AC-03
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Voucher no. | Auto | A | Series by type and year | Generated |
| Type | Radio | M | Journal, Payment, Receipt, Contra | Journal |
| Date | Date | M | Open period only | Today |
| Lines | Grid | M | Account, department / cost centre, debit, credit, narration; total debit = total credit | — |
| Party | Lookup | C | For payment / receipt (vendor, customer, employee) | — |
| Bank / cash account | Lookup | C | For payment / receipt / contra | — |
| Reference / cheque / UTR | Text | O | — | — |
| Narration | Text | M | — | — |
| Attachment | File | C | Required above the ACS limit | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save draft | Saves | stays on screen (show after-state) |
| Submit | Approval as per ACS (by type and value); posted on approval | stays on screen (show after-state) |
| Post | Posts directly when within the user's limit | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Type; Date; Lines; Party; Bank / cash account; Reference / cheque / UTR; Narration; Attachment |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-04. Record evidence. Mark Done. Only then start the next screen.**

##### AC-05 – Ledger Adjustments
- **File:** `general-ledger/ac-05-ledger-adjustments.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – General Ledger › Adjustments
- **Purpose:** Month-end accruals, prepayments, provisions and reclassifications, with auto-reversal option.
- **Used by:** Accountant, Financial Controller
- **Opened from:** Menu: Adjustments
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Adjustment type | Dropdown | M | Accrual, Prepayment amortisation, Provision, Reclassification, Inter-department charge | — |
| Lines | Grid | M | As AC-04 | — |
| Auto-reverse on | Date | O | First day of next period (accruals) | — |
| Recurring | Toggle + schedule | O | Monthly prepayment amortisation | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Submit | Approval by FC; posts | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Adjustment type; Lines; Auto-reverse on; Recurring |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-05. Record evidence. Mark Done. Only then start the next screen.**

##### AC-06 – Account Ledger / Summary
- **File:** `general-ledger/ac-06-account-ledger-summary.html`
- **Type:** View  ·  **In sidebar:** Yes – General Ledger › Ledgers
- **Purpose:** Balances and transactions of accounts with drill-down.
- **Used by:** Accountant, Financial Controller, Auditor
- **Opened from:** Menu: Ledgers
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Account / department / period | Filters | M | — | This month |
| Summary | Display | A | Opening, debits, credits, closing by account (tree by group) | — |
| Ledger | Display | A | Date, voucher, source, narration, debit, credit, running balance | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drill down | Opens the voucher or source document | stays on screen (show after-state) |
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Summary; Ledger |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-06. Record evidence. Mark Done. Only then start the next screen.**

##### AC-07 – Trial Balance
- **File:** `general-ledger/ac-07-trial-balance.html`
- **Type:** Report  ·  **In sidebar:** Yes – General Ledger › Trial Balance
- **Purpose:** Trial balance for any period and department.
- **Used by:** Financial Controller, Accountant, Auditor
- **Opened from:** Menu: Trial Balance
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / level / department | Filters | M | Group or ledger level | Month to date |
| Lines | Display | A | Account, opening, debit, credit, closing; totals must agree | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-07. Record evidence. Mark Done. Only then start the next screen.**

##### AC-08 – Day Book, Cash Book & Bank Book
- **File:** `general-ledger/ac-08-day-book-cash-book-and-bank-book.html`
- **Type:** Report  ·  **In sidebar:** Yes – General Ledger › Books
- **Purpose:** Books of account.
- **Used by:** Accountant, Financial Controller
- **Opened from:** Menu: Books
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Book | Radio | M | Day book, Cash book (per cash account), Bank book (per bank) | Day book |
| Period | Date range | M | — | Today |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Book |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-08. Record evidence. Mark Done. Only then start the next screen.**

##### AC-09 – Fixed Asset Register
- **File:** `general-ledger/ac-09-fixed-asset-register.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – General Ledger › Fixed Assets
- **Purpose:** Fixed assets, additions, transfers, disposals and depreciation.
- **Used by:** Accountant, Financial Controller
- **Opened from:** Menu: Fixed Assets
- **Leads to:** AC-P01
- **Specification:** Functional Specification section 5 › AC-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Asset no. / name / class / location / department / purchase date / put-to-use date / cost / vendor bill / useful life / residual value / method (SLM / WDV) / accumulated depreciation / book value | Display / Form | M | Classes: Building, Plant & machinery, Furniture & fixtures, Kitchen equipment, Computers, Vehicles, Linen & crockery (if capitalised) | — |
| Engineering asset link | Lookup | O | MT asset no. | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add asset | From a passed capital bill (FN) or manual | stays on screen (show after-state) |
| Run depreciation | Opens AC-P01 Depreciation Run | AC-P01 |
| Dispose / transfer | Records sale / scrap / transfer with gain or loss | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| AC-P01 | Depreciation Run | Pop-up | Calculate and post depreciation for a period |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Asset no. / name / class / location / department / purchase date / put-to-use date / cost / vendor bill / useful life / residual value / method (SLM / WDV) / accumulated depreciation / book value |
| Writes | Saves: Engineering asset link |
| Sends to | AC-P01 |

**Pop-up AC-P01 – Depreciation Run** (build as a `:target` modal inside `general-ledger/ac-09-fixed-asset-register.html`). Calculate and post depreciation.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Dropdown | M | Month / year | Current month |
| Book | Radio | M | Companies Act (SLM / WDV by useful life, Schedule II), Income Tax (block WDV rates) | Companies Act |
| Preview | Display | A | By asset and class | — |

| Button | What happens | Goes to |
|---|---|---|
| Post | Posts depreciation journal (Companies Act book); income-tax book kept for tax computation | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for AC-09. Record evidence. Mark Done. Only then start the next screen.**

##### AC-10 – Transaction Lock & Month Close
- **File:** `general-ledger/ac-10-transaction-lock-and-month-close.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – General Ledger › Period Lock
- **Purpose:** Close the month: check all sources posted, run adjustments, lock the period.
- **Used by:** Financial Controller
- **Opened from:** Menu: Period Lock; AC-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-10 – build every line.

*Checklist*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Front Desk night audits posted for all days | Display | A | — | — |
| Outlets day close posted | Display | A | — | — |
| Stores month close done | Display | A | ST-10 | — |
| FN documents posted; BRS done for all banks | Display | A | — | — |
| Payroll journal posted | Display | A | — | — |
| Depreciation run | Display | A | — | — |
| Suspense = 0 | Display | A | — | — |
| GST and TDS ledgers reconciled with TX | Display | A | — | — |

*Lock*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lock date | Date | M | Transactions on or before cannot be posted (except FC with reason) | Month end |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Lock period | Locks; MS financial statements for the month become final | stays on screen (show after-state) |
| Unlock | FC with reason (logged); GM notified | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Front Desk night audits posted for all days; Outlets day close posted; Stores month close done; FN documents posted; BRS done for all banks; Payroll journal posted; Depreciation run; Suspense = 0; GST and TDS ledgers reconciled with TX |
| Writes | Saves: Lock date |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-10. Record evidence. Mark Done. Only then start the next screen.**

##### AC-11 – Financial Year Closing
- **File:** `general-ledger/ac-11-financial-year-closing.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – General Ledger › Year End
- **Purpose:** Close the financial year (April–March) and carry balances forward.
- **Used by:** Financial Controller
- **Opened from:** Menu: Year End
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Year | Display | A | — | — |
| Checks | Display | A | All 12 months locked; audit adjustments posted | — |
| Profit transfer account | Lookup | M | Retained earnings / P&L appropriation | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Close year | Transfers P&L balances, creates opening balances for the new year, starts new number series | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Year; Checks |
| Writes | Saves: Profit transfer account |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-11. Record evidence. Mark Done. Only then start the next screen.**

##### AC-12 – Export to External Package
- **File:** `general-ledger/ac-12-export-to-external-package.html`
- **Type:** Form  ·  **In sidebar:** Yes – General Ledger › Export
- **Purpose:** Export vouchers and masters to an external accounting package when used.
- **Used by:** Accountant
- **Opened from:** Menu: Export
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AC-12 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Target | Dropdown | M | Tally (XML), Generic Excel / CSV | Tally |
| Period / sources | Date range / Multi-select | M | — | — |
| Mapping | Display | A | Ledger names mapped in ACS-05 | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Creates the file; marks vouchers as exported | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Mapping |
| Writes | Saves: Target |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AC-12. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Daily automatic posting** – screen path: FD-21 / RT-10 → AC-X01 → AC-02 → ACS-03
1. After the night audit (FD-21) and outlet day close (RT-10), AC-X01 creates journals: revenue by charge code and department, GST output, payments by mode to clearing accounts, advance deposits, city ledger transfers.
2. The income auditor reviews AC-02; unmapped items in suspense are fixed in ACS-03 and re-posted.
3. FN, ST and HR documents post as they are saved or closed.

**F2. Month close** – screen path: AC-10 → AC-05 → AC-P01 → AC-07 → MS
1. The FC checks that every source is posted (AC-10 checklist): night audits, outlets, stores close, FN, payroll, depreciation, BRS, GST / TDS reconciliation.
2. Accruals and provisions are posted (AC-05); depreciation is run (AC-P01).
3. Suspense is cleared; the trial balance is reviewed (AC-07).
4. The period is locked; MIS statements (MS) for the month become final.

**F3. Year end** – screen path: AC-10 → AC-11
1. After all months are locked and audit adjustments posted, AC-11 closes the year and opens the new one with carried-forward balances and new number series.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Voucher*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared | Accountant | Pending approval, Posted |
| Pending approval | Waiting | System | Posted, Rejected |
| Posted | In the books | Approver / user within limit | Reversed |
| Reversed | Cancelled by a reversing voucher | Accountant | — |
| Rejected | Not approved | Approver | Draft |

*Accounting period*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Open | Postings allowed | System | Locked |
| Locked | Only FC with reason | FC | Open (unlock), Closed |
| Closed | Year closed | FC | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| AC-X01 | Posting engine | Each source event / day close | Converts operational documents into balanced journals using ACS posting rules (charge code → revenue account and department; payment mode → clearing account; tax → GST output ledgers) |
| AC-X02 | Suspense handler | Unmapped item | Posts to suspense and alerts the accountant |
| AC-X03 | Auto-reversal | Period start | Reverses accruals marked auto-reverse |
| AC-X04 | Recurring journals | Schedule | Posts recurring entries |
| AC-X05 | Period lock guard | Every posting | Blocks posting into locked periods |

Build each output / report as a print-ready page in `general-ledger/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| AC-O01 | Voucher print | Voucher with approvals | PDF |
| AC-O02 | Ledger / trial balance prints | — | PDF / Excel |
| AC-O03 | Fixed asset schedule | Companies Act format | PDF / Excel |
| AC-R01 | Trial balance | — | Period |
| AC-R02 | General ledger | — | Period, account |
| AC-R03 | Day / cash / bank books | — | Period |
| AC-R04 | Department revenue and expense (USALI schedules data) | Rooms, F&B, other operated, undistributed | Month |
| AC-R05 | Suspense and unmapped | — | Date |
| AC-R06 | Fixed asset register and depreciation | — | Year |
| AC-R07 | Voucher register with approvals | — | Period |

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

1. **`docs/AC_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/AC_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/AC_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/AC_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The General Ledger Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/AC_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| AC-01 | GL Dashboard | Main screen | general-ledger/ac-01-gl-dashboard.html | Not started |  |
| AC-02 | Automatic Postings | Main screen | general-ledger/ac-02-automatic-postings.html | Not started |  |
| AC-03 | Vouchers | Main screen | general-ledger/ac-03-vouchers.html | Not started |  |
| AC-04 | Voucher | Main screen | general-ledger/ac-04-voucher.html | Not started |  |
| AC-05 | Ledger Adjustments | Main screen | general-ledger/ac-05-ledger-adjustments.html | Not started |  |
| AC-06 | Account Ledger / Summary | Main screen | general-ledger/ac-06-account-ledger-summary.html | Not started |  |
| AC-07 | Trial Balance | Main screen | general-ledger/ac-07-trial-balance.html | Not started |  |
| AC-08 | Day Book, Cash Book & Bank Book | Main screen | general-ledger/ac-08-day-book-cash-book-and-bank-book.html | Not started |  |
| AC-09 | Fixed Asset Register | Main screen | general-ledger/ac-09-fixed-asset-register.html | Not started |  |
| AC-P01 | Depreciation Run | Pop-up | general-ledger/ac-09-fixed-asset-register.html#ac-p01 | Not started |  |
| AC-10 | Transaction Lock & Month Close | Main screen | general-ledger/ac-10-transaction-lock-and-month-close.html | Not started |  |
| AC-11 | Financial Year Closing | Main screen | general-ledger/ac-11-financial-year-closing.html | Not started |  |
| AC-12 | Export to External Package | Main screen | general-ledger/ac-12-export-to-external-package.html | Not started |  |
| AC-X01 | Posting engine | Background process |  | Not started |  |
| AC-X02 | Suspense handler | Background process |  | Not started |  |
| AC-X03 | Auto-reversal | Background process |  | Not started |  |
| AC-X04 | Recurring journals | Background process |  | Not started |  |
| AC-X05 | Period lock guard | Background process |  | Not started |  |
| AC-O01 | Voucher print | Output / report | general-ledger/print/ac-o01-voucher-print.html | Not started |  |
| AC-O02 | Ledger / trial balance prints | Output / report | general-ledger/print/ac-o02-ledger-trial-balance-prints.html | Not started |  |
| AC-O03 | Fixed asset schedule | Output / report | general-ledger/print/ac-o03-fixed-asset-schedule.html | Not started |  |
| AC-R01 | Trial balance | Output / report | general-ledger/print/ac-r01-trial-balance.html | Not started |  |
| AC-R02 | General ledger | Output / report | general-ledger/print/ac-r02-general-ledger.html | Not started |  |
| AC-R03 | Day / cash / bank books | Output / report | general-ledger/print/ac-r03-day-cash-bank-books.html | Not started |  |
| AC-R04 | Department revenue and expense (USALI schedules data) | Output / report | general-ledger/print/ac-r04-department-revenue-and-expense-usali-schedules-data.html | Not started |  |
| AC-R05 | Suspense and unmapped | Output / report | general-ledger/print/ac-r05-suspense-and-unmapped.html | Not started |  |
| AC-R06 | Fixed asset register and depreciation | Output / report | general-ledger/print/ac-r06-fixed-asset-register-and-depreciation.html | Not started |  |
| AC-R07 | Voucher register with approvals | Output / report | general-ledger/print/ac-r07-voucher-register-with-approvals.html | Not started |  |
