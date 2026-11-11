# Receivables, Payables & Banking Module (FN) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `FN-01_Receivables,_Payables_and_Banking_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `FN-02_Receivables,_Payables_and_Banking_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `FN-03_Receivables,_Payables_and_Banking_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Finance Setup (FNS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Receivables, Payables & Banking Module** – 10 main screens, 4 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 6 background processes and 14 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Receivables, Payables & Banking module: the city ledger (accounts receivable) fed by company bills from the Front Desk and Banquets, statements and follow-up, receipts against invoices, credit notes, debtor ageing and credit control; vendor bill passing with 3-way match, debit notes, payment scheduling and payment runs, vendor advances, creditor ageing; bank and cash accounts, bank reconciliation, petty cash and imprest; and cheque / NEFT / UPI payment records.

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
4. Create **`docs/FN_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/FN_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Receivables, Payables & Banking Module build – HTML + CSS only, follow docs/FN_BUILD_INSTRUCTIONS.md and docs/FN_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/FN_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: ARAccount / ARInvoice / Receipt / Allocation / CreditNote, APBill / DebitNote / PaymentProposal / Payment / BankStatementLine / PettyVoucher – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/FN_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `receivables-payables-and-banking/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="FN-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="fn-p01" data-code="FN-P01">`, opened by `href="#fn-p01"` (or from another page `page.html#fn-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | FN-01 | Receivables, payables, bank |
| City Ledger | FN-02 | Accounts and invoices; FN-03 account |
| Receipts | FN-04 | Receipt against invoice |
| Bill Passing | FN-05 | Vendor bills |
| Payments | FN-06 | Payment proposals and runs |
| Banking | FN-07 | Bank reconciliation |
| Petty Cash | FN-08 | Imprest and cash handovers |
| Ageing | FN-09 | Debtor and creditor ageing |
| Reports | FN-10 | Finance reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Front Desk (FD) | Company bill transfers (FD-17), advance deposits (FD-35), cash handovers (FD-P58), credit limits used at check-in. |
| Banquets (BQ) | Banquet invoices transferred, advances. |
| Purchase (PR) / Stores (ST) | POs, GRNs and service certificates for 3-way match; debit note requests. |
| General Ledger (AC) | Every receipt, bill, payment and bank entry posts automatically. |
| Tax & Compliance (TX) | TDS deducted and receivable; GST on bills (ITC data). |
| Finance Setup (FNS) | Banks, credit terms, templates, approval rules, numbering. |
| Reservation (RS-19) | Company / travel agent accounts (shared master). |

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

##### FN-01 – Finance Dashboard
- **File:** `receivables-payables-and-banking/fn-01-finance-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Dashboard
- **Purpose:** Money position.
- **Used by:** Financial Controller, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** FN-02, FN-06, FN-07, FN-08, FN-09
- **Specification:** Functional Specification section 5 › FN-01 – build every line.

| Item | What it shows / does |
|---|---|
| Receivables | Total, overdue by bucket, top 10 debtors, accounts over limit |
| Payables | Due this week, overdue, MSME due within 45 days |
| Bank and cash | Balances per account; unreconciled items |
| Today | Receipts, payments, cash handovers pending |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens FN-02, FN-06, FN-07, FN-08 or FN-09 | FN-02, FN-06, FN-07, FN-08, FN-09 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Receivables; Payables; Bank and cash; Today |
| Writes | Nothing (view only) |
| Sends to | FN-02, FN-06, FN-07, FN-08, FN-09 |

➡ **Run the Screen Gate (A5) for FN-01. Record evidence. Mark Done. Only then start the next screen.**

##### FN-02 – City Ledger
- **File:** `receivables-payables-and-banking/fn-02-city-ledger.html`
- **Type:** List  ·  **In sidebar:** Yes – Receivables, Payables & Banking › City Ledger
- **Purpose:** Company, agent and OTA accounts with balances.
- **Used by:** AR Executive, Financial Controller
- **Opened from:** Menu: City Ledger; FN-01
- **Leads to:** FN-03, FN-O01
- **Specification:** Functional Specification section 5 › FN-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Account / type / credit limit / balance / overdue / last receipt / status (active, on hold) | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open account | Opens FN-03 Account Ledger | FN-03 |
| Send statements | Sends statements to selected accounts (FN-O01) | FN-O01 |
| Put on hold | Blocks further credit (Front Desk and Banquets check) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Account / type / credit limit / balance / overdue / last receipt / status (active, on hold) |
| Writes | Nothing (view only) |
| Sends to | FN-03, FN-O01 |

➡ **Run the Screen Gate (A5) for FN-02. Record evidence. Mark Done. Only then start the next screen.**

##### FN-03 – Account Ledger
- **File:** `receivables-payables-and-banking/fn-03-account-ledger.html` (+ one page per linked tab / step)
- **Type:** View / Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One account's invoices, receipts, credit notes and follow-up.
- **Used by:** AR Executive
- **Opened from:** FN-02
- **Leads to:** FN-04, FN-P01, FN-O01, FN-03-1, FN-03-2, FN-03-3, FN-03-4
- **Specification:** Functional Specification section 5 › FN-03 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Account | Display | A | Name, GSTIN, contact, credit terms (days), credit limit, balance, overdue | — |

*Tabs*

| Item | What it shows / does |
|---|---|
| Open invoices (FN-03-1) | Invoice no., date, source (FD / BQ / OTA commission), guest / event, amount, received, balance, age, dispute flag |
| Transactions (FN-03-2) | All invoices, receipts, credit notes, adjustments |
| Follow-up (FN-03-3) | Reminders sent, calls, promised date, notes |
| Documents (FN-03-4) | Bills, PO from company, credit agreement |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Record receipt | Opens FN-04 Receipt | FN-04 |
| Credit note / write-off | Opens FN-P01 Credit Note / Write-off | FN-P01 |
| Mark dispute | Flags an invoice as disputed with reason; excluded from dunning | stays on screen (show after-state) |
| Log follow-up | Adds a call or note with promise date | stays on screen (show after-state) |
| Statement | Prints / sends FN-O01 Statement of account | FN-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| FN-03-1 | Open invoices tab | Tab | Unpaid invoices |
| FN-03-2 | Transactions tab | Tab | All transactions |
| FN-03-3 | Follow-up tab | Tab | Collection follow-up |
| FN-03-4 | Documents tab | Tab | Files |
| FN-P01 | Credit Note / Write-off | Pop-up | Reduce an invoice with approval |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Open invoices (FN-03-1); Transactions (FN-03-2); Follow-up (FN-03-3); Documents (FN-03-4); Account |
| Writes | Nothing (view only) |
| Sends to | FN-04, FN-P01, FN-O01, FN-03-1, FN-03-2, FN-03-3, FN-03-4 |

**Pop-up FN-P01 – Credit Note / Write-off** (build as a `:target` modal inside `receivables-payables-and-banking/fn-03-account-ledger.html`). Reduce or write off an invoice.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Invoice | Lookup | M | — | — |
| Type | Radio | M | Credit note (GST credit note), Write-off (bad debt), Discount allowed | — |
| Amount / reason | Currency / Dropdown | M | Within role limit; above needs approval | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Approval as per FNS; on approval posts to GL; GST credit note through FD-16 / TX | FD-16 |

➡ **Run the Screen Gate (A5) for FN-03. Record evidence. Mark Done. Only then start the next screen.**

##### FN-04 – Receipt
- **File:** `receivables-payables-and-banking/fn-04-receipt.html`
- **Type:** Form  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Receipts
- **Purpose:** Record money received from a debtor and allocate it to invoices.
- **Used by:** AR Executive, Finance Cashier
- **Opened from:** Menu: Receipts; FN-03
- **Leads to:** FN-O02
- **Specification:** Functional Specification section 5 › FN-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Receipt no. | Auto | A | RCT-YYYY-nnnnn | Generated |
| Account | Lookup | M | — | — |
| Date / mode / bank / reference | Date / Dropdown / Lookup / Text | M | NEFT / RTGS (UTR), cheque (no., date, bank), UPI, card, cash | — |
| Amount received | Currency | M | — | — |
| TDS deducted by customer | Currency | O | Section and rate; claimed in TX (Form 26AS / AIS match) | — |
| Bank charges | Currency | O | — | — |
| Allocation | Grid | M | Invoices with amount allocated; balance kept on account | Oldest first |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Posts receipt; invoices updated; GL entries (bank Dr, debtor Cr, TDS receivable Dr) | stays on screen (show after-state) |
| Print receipt | FN-O02 | FN-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Account; Date / mode / bank / reference; Amount received; TDS deducted by customer; Bank charges; Allocation |
| Sends to | FN-O02 |

➡ **Run the Screen Gate (A5) for FN-04. Record evidence. Mark Done. Only then start the next screen.**

##### FN-05 – Bill Passing
- **File:** `receivables-payables-and-banking/fn-05-bill-passing.html`
- **Type:** Form  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Bill Passing
- **Purpose:** Pass a vendor bill after matching it with the PO and GRN (or service certificate).
- **Used by:** AP Executive, Financial Controller
- **Opened from:** Menu: Bill Passing
- **Leads to:** FN-P02
- **Specification:** Functional Specification section 5 › FN-05 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bill no. (internal) | Auto | A | BIL-YYYY-nnnnn | Generated |
| Vendor / invoice no. / date | Lookup / Text / Date | M | Invoice no. unique per vendor and financial year | — |
| Type | Radio | M | Against PO + GRN, Against service certificate, Expense (no PO, permission) | Against PO + GRN |

*Match*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PO / GRN / certificate | Lookup | C | Open GRNs of the vendor not yet billed | — |
| Lines | Grid | A | Item, PO rate, GRN qty, invoice qty, invoice rate, difference | — |
| Match result | Display | A | Matched, Quantity difference, Rate difference (tolerance from FNS) | — |

*Tax and amounts*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Taxable value / CGST / SGST / IGST | Currency | M | From invoice; ITC eligible flag (blocked credits e.g. food & beverages for staff per GST rules) | — |
| RCM | Toggle | C | Reverse charge for notified services / unregistered vendors | — |
| TDS | Display | A | Section and rate from vendor / Tax Setup (e.g. 194C 1% / 2%, 194J 10%, 194I 10%, 194Q 0.1%); lower-deduction certificate | — |
| Net payable | Display | A | Total − TDS | — |
| Due date | Date | A | Invoice date + payment terms; MSME max 45 days | — |
| Expense account / department | Lookup | C | For expense bills | — |
| Invoice copy | File | M | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Pass bill | Posts the bill (expense / inventory clearing Dr, GST input Dr, vendor Cr, TDS payable Cr) | stays on screen (show after-state) |
| Hold / dispute | With reason; vendor informed | stays on screen (show after-state) |
| Raise debit note | Opens FN-P02 Debit Note | FN-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| FN-P02 | Debit Note | Pop-up | Debit note to a vendor |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Match result; TDS; Net payable |
| Writes | Saves: Vendor / invoice no. / date; Type; PO / GRN / certificate; Taxable value / CGST / SGST / IGST; RCM; Expense account / department; Invoice copy |
| Sends to | FN-P02 |

**Pop-up FN-P02 – Debit Note** (build as a `:target` modal inside `receivables-payables-and-banking/fn-05-bill-passing.html`). Debit note for returns, shortages or rate differences.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Vendor / reference bill / GRN return | Lookup | M | — | — |
| Reason / amount / GST | Dropdown / Currency | M | Return, Shortage, Rate difference, Quality claim | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Posts and sends FN-O03 to the vendor | FN-O03 |

➡ **Run the Screen Gate (A5) for FN-05. Record evidence. Mark Done. Only then start the next screen.**

##### FN-06 – Payments
- **File:** `receivables-payables-and-banking/fn-06-payments.html`
- **Type:** List / Wizard  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Payments
- **Purpose:** Propose, approve and execute vendor payments and advances.
- **Used by:** AP Executive, Financial Controller, GM
- **Opened from:** Menu: Payments; FN-01
- **Leads to:** FN-O04
- **Specification:** Functional Specification section 5 › FN-06 – build every line.

*Proposal*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Due up to | Date | M | — | Next Friday |
| Bills | Grid | A | Due bills with net payable, MSME flag, holds; select lines | — |
| Advances | Grid | O | Advance payments against POs (approval) | — |
| Bank account | Lookup | M | Hotel bank account | Default |
| Mode | Radio | M | NEFT / RTGS (bank file), Cheque, UPI | NEFT |

*Approval*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Approvers | Display | A | By total value (FNS) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Create proposal | Builds the payment proposal | stays on screen (show after-state) |
| Submit for approval | Routes to approvers (mobile) | stays on screen (show after-state) |
| Generate bank file | After approval, creates the bank upload file / cheque print; status Paid on confirmation | stays on screen (show after-state) |
| Mark paid | Records UTR / cheque no.; posts (vendor Dr, bank Cr); payment advice to vendor (FN-O04) | FN-O04 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Approvers |
| Writes | Saves: Due up to; Advances; Bank account; Mode |
| Sends to | FN-O04 |

➡ **Run the Screen Gate (A5) for FN-06. Record evidence. Mark Done. Only then start the next screen.**

##### FN-07 – Bank Reconciliation
- **File:** `receivables-payables-and-banking/fn-07-bank-reconciliation.html`
- **Type:** Form  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Banking
- **Purpose:** Match bank statement lines with book entries.
- **Used by:** Finance Cashier, Financial Controller
- **Opened from:** Menu: Banking; FN-01
- **Leads to:** FN-X03, FN-O05
- **Specification:** Functional Specification section 5 › FN-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bank account / statement period | Lookup / Date range | M | — | — |
| Import statement | File | M | CSV / Excel / MT940 from the bank | — |
| Matching | Grid | A | Auto-matched by amount, date, reference (UTR, cheque no.); unmatched on both sides | — |
| Book balance / bank balance / difference | Display | A | Reconciliation statement | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Auto-match | Runs FN-X03 | FN-X03 |
| Match manually | Pairs selected lines | stays on screen (show after-state) |
| Create entry | Creates bank charges / interest / card settlement entries for unmatched bank lines | stays on screen (show after-state) |
| Finalise | Locks the reconciliation; prints FN-O05 BRS | FN-O05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Book balance / bank balance / difference |
| Writes | Saves: Bank account / statement period; Import statement |
| Sends to | FN-X03, FN-O05 |

➡ **Run the Screen Gate (A5) for FN-07. Record evidence. Mark Done. Only then start the next screen.**

##### FN-08 – Petty Cash & Cash Handovers
- **File:** `receivables-payables-and-banking/fn-08-petty-cash-and-cash-handovers.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Petty Cash
- **Purpose:** Imprest accounts, petty expenses, replenishment and cash received from front desk / outlets.
- **Used by:** Finance Cashier
- **Opened from:** Menu: Petty Cash; FN-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › FN-08 – build every line.

*Cash handovers*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Handover | Display | A | From FD / outlet cashier shift: amount by denomination, slip no. (FD-O17), status | — |
| Received amount | Currency | M | Difference requires reason | — |

*Petty cash*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Imprest account | Lookup | M | Front office, Stores, Engineering, HR | — |
| Vouchers | Grid | M | Date, payee, purpose, account, amount, bill | — |
| Replenish | Display | A | Total spent to restore imprest | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Receive handover | Confirms cash received; posts cash-in-hand | stays on screen (show after-state) |
| Bank deposit | Records deposit slip to bank | stays on screen (show after-state) |
| Approve replenishment | Pays the imprest top-up; posts expenses | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Handover; Replenish |
| Writes | Saves: Received amount; Imprest account; Vouchers |
| Sends to | — |

➡ **Run the Screen Gate (A5) for FN-08. Record evidence. Mark Done. Only then start the next screen.**

##### FN-09 – Ageing
- **File:** `receivables-payables-and-banking/fn-09-ageing.html`
- **Type:** Report  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Ageing
- **Purpose:** Debtor and creditor ageing.
- **Used by:** Financial Controller, AR / AP
- **Opened from:** Menu: Ageing; FN-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › FN-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Radio | M | Debtors, Creditors | Debtors |
| As on / buckets | Date / Display | M | 0–30, 31–60, 61–90, 91–180, > 180 | Today |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Type; As on / buckets |
| Sends to | — |

➡ **Run the Screen Gate (A5) for FN-09. Record evidence. Mark Done. Only then start the next screen.**

##### FN-10 – Finance Reports
- **File:** `receivables-payables-and-banking/fn-10-finance-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Receivables, Payables & Banking › Reports
- **Purpose:** Finance reports.
- **Used by:** Financial Controller, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › FN-10 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | FN-R01 to FN-R09 |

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

➡ **Run the Screen Gate (A5) for FN-10. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. City ledger: bill to cash** – screen path: FD-17 / BQ-08 → FN-X01 → FN-03 → FN-04 → FN-X04
1. At check-out the front desk transfers the company bill to the city ledger (FD-17); banquets transfer event bills (BQ-08); FN-X01 creates the invoice.
2. Statements go to the company with invoices attached (FN-O01); reminders follow by schedule (FN-X02).
3. The payment arrives; the receipt is recorded with TDS deducted and allocated to invoices (FN-04).
4. Disputes are recorded and resolved, by credit note if needed (FN-P01).
5. Available credit for the company updates for the next booking (FN-X04).

**F2. Purchase to pay** – screen path: ST-03 / PR-09 → FN-05 → FN-06 → AC
1. Goods are received against the PO (ST-03) or services certified (PR-09).
2. The vendor invoice is entered and matched (FN-05); differences are held or debit-noted.
3. Passed bills with TDS appear in the payment proposal by due date; MSME bills within 45 days.
4. The proposal is approved and paid by bank file or cheque (FN-06); payment advice goes to the vendor.

**F3. Cash and bank** – screen path: FD-P58 → FN-08 → FN-07
1. Front desk and outlet cashiers hand over cash at shift close; finance receives and counts (FN-08), then deposits to the bank.
2. Bank statements are imported and reconciled (FN-07); card settlements and charges are matched.
3. Petty cash is spent against vouchers and replenished on approval.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*City ledger invoice*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Open | Transferred, unpaid | FN-X01 | Part paid, Paid, Disputed |
| Part paid | Partly received | Receipt | Paid |
| Disputed | Under dispute | AR | Open, Credit noted |
| Paid | Fully received | Receipt | — |
| Credit noted / Written off | Reduced | Approval | — |

*Vendor bill*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Received | Entered | AP | Matched, On hold |
| Matched | 3-way match OK | AP | Passed |
| On hold | Difference / dispute | AP | Matched |
| Passed | Liability booked | AP | Scheduled |
| Scheduled | In payment proposal | AP | Paid |
| Paid | Paid | Finance | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| FN-X01 | City ledger receiver | FD-17 / BQ-08 transfer | Creates the invoice in the account; checks credit limit; notifies AR |
| FN-X02 | Dunning scheduler | Daily | Sends reminders by template at due, +7, +15, +30 days; escalates to sales / GM |
| FN-X03 | Bank auto-match | Statement import | Matches by amount, date and reference |
| FN-X04 | Credit limit sync | Every receipt / invoice | Updates available credit used by Front Desk and Banquets |
| FN-X05 | GL poster | Every receipt, bill, payment, note | Posts journal lines to AC with document link |
| FN-X06 | MSME due monitor | Daily | Flags MSME bills nearing 45 days |

Build each output / report as a print-ready page in `receivables-payables-and-banking/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| FN-O01 | Statement of account | Open invoices and ageing | PDF / email |
| FN-O02 | Receipt | Money received | PDF |
| FN-O03 | Debit note | To vendor | PDF |
| FN-O04 | Payment advice | Bills paid, TDS deducted | Email |
| FN-O05 | Bank reconciliation statement | BRS | PDF |
| FN-R01 | Debtor ageing | By account and bucket | Date |
| FN-R02 | Collections | Receipts by account and period | Period |
| FN-R03 | City ledger transfers | From FD / BQ | Period |
| FN-R04 | Creditor ageing | By vendor and bucket | Date |
| FN-R05 | Bills passed / pending | With match status | Period |
| FN-R06 | Payments register | With TDS | Period |
| FN-R07 | Bank book and BRS | Per account | Period |
| FN-R08 | Petty cash register | Per imprest | Period |
| FN-R09 | Cash flow forecast | Receivables and payables due next 4 weeks | Date |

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

1. **`docs/FN_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/FN_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/FN_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/FN_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Receivables, Payables & Banking Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/FN_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| FN-01 | Finance Dashboard | Main screen | receivables-payables-and-banking/fn-01-finance-dashboard.html | Not started |  |
| FN-02 | City Ledger | Main screen | receivables-payables-and-banking/fn-02-city-ledger.html | Not started |  |
| FN-03 | Account Ledger | Main screen | receivables-payables-and-banking/fn-03-account-ledger.html | Not started |  |
| FN-03-1 | Open invoices tab | Sub-screen | receivables-payables-and-banking/fn-03-account-ledger.html#fn-03-1 | Not started |  |
| FN-03-2 | Transactions tab | Sub-screen | receivables-payables-and-banking/fn-03-account-ledger.html#fn-03-2 | Not started |  |
| FN-03-3 | Follow-up tab | Sub-screen | receivables-payables-and-banking/fn-03-account-ledger.html#fn-03-3 | Not started |  |
| FN-03-4 | Documents tab | Sub-screen | receivables-payables-and-banking/fn-03-account-ledger.html#fn-03-4 | Not started |  |
| FN-P01 | Credit Note / Write-off | Pop-up | receivables-payables-and-banking/fn-03-account-ledger.html#fn-p01 | Not started |  |
| FN-04 | Receipt | Main screen | receivables-payables-and-banking/fn-04-receipt.html | Not started |  |
| FN-05 | Bill Passing | Main screen | receivables-payables-and-banking/fn-05-bill-passing.html | Not started |  |
| FN-P02 | Debit Note | Pop-up | receivables-payables-and-banking/fn-05-bill-passing.html#fn-p02 | Not started |  |
| FN-06 | Payments | Main screen | receivables-payables-and-banking/fn-06-payments.html | Not started |  |
| FN-07 | Bank Reconciliation | Main screen | receivables-payables-and-banking/fn-07-bank-reconciliation.html | Not started |  |
| FN-08 | Petty Cash & Cash Handovers | Main screen | receivables-payables-and-banking/fn-08-petty-cash-and-cash-handovers.html | Not started |  |
| FN-09 | Ageing | Main screen | receivables-payables-and-banking/fn-09-ageing.html | Not started |  |
| FN-10 | Finance Reports | Main screen | receivables-payables-and-banking/fn-10-finance-reports.html | Not started |  |
| FN-X01 | City ledger receiver | Background process |  | Not started |  |
| FN-X02 | Dunning scheduler | Background process |  | Not started |  |
| FN-X03 | Bank auto-match | Background process |  | Not started |  |
| FN-X04 | Credit limit sync | Background process |  | Not started |  |
| FN-X05 | GL poster | Background process |  | Not started |  |
| FN-X06 | MSME due monitor | Background process |  | Not started |  |
| FN-O01 | Statement of account | Output / report | receivables-payables-and-banking/print/fn-o01-statement-of-account.html | Not started |  |
| FN-O02 | Receipt | Output / report | receivables-payables-and-banking/print/fn-o02-receipt.html | Not started |  |
| FN-O03 | Debit note | Output / report | receivables-payables-and-banking/print/fn-o03-debit-note.html | Not started |  |
| FN-O04 | Payment advice | Output / report | receivables-payables-and-banking/print/fn-o04-payment-advice.html | Not started |  |
| FN-O05 | Bank reconciliation statement | Output / report | receivables-payables-and-banking/print/fn-o05-bank-reconciliation-statement.html | Not started |  |
| FN-R01 | Debtor ageing | Output / report | receivables-payables-and-banking/print/fn-r01-debtor-ageing.html | Not started |  |
| FN-R02 | Collections | Output / report | receivables-payables-and-banking/print/fn-r02-collections.html | Not started |  |
| FN-R03 | City ledger transfers | Output / report | receivables-payables-and-banking/print/fn-r03-city-ledger-transfers.html | Not started |  |
| FN-R04 | Creditor ageing | Output / report | receivables-payables-and-banking/print/fn-r04-creditor-ageing.html | Not started |  |
| FN-R05 | Bills passed / pending | Output / report | receivables-payables-and-banking/print/fn-r05-bills-passed-pending.html | Not started |  |
| FN-R06 | Payments register | Output / report | receivables-payables-and-banking/print/fn-r06-payments-register.html | Not started |  |
| FN-R07 | Bank book and BRS | Output / report | receivables-payables-and-banking/print/fn-r07-bank-book-and-brs.html | Not started |  |
| FN-R08 | Petty cash register | Output / report | receivables-payables-and-banking/print/fn-r08-petty-cash-register.html | Not started |  |
| FN-R09 | Cash flow forecast | Output / report | receivables-payables-and-banking/print/fn-r09-cash-flow-forecast.html | Not started |  |
