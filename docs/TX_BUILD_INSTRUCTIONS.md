# Tax & Compliance Module (TX) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `TX-01_Tax_and_Compliance_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `TX-02_Tax_and_Compliance_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `TX-03_Tax_and_Compliance_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Tax Setup (TXS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Tax & Compliance Module** – 9 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 4 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Tax & Compliance module: GST sales and purchase registers from all modules, GSTR-1 and GSTR-3B preparation data, input tax credit (ITC) reconciliation with GSTR-2B, e-invoice (IRN / QR) status and exceptions, credit / debit note registers, reverse charge, HSN / SAC summary, TDS deducted register and challans, TDS return data (24Q / 26Q), TDS receivable (26AS / AIS reconciliation), TCS where applicable, and the compliance calendar.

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
4. Create **`docs/TX_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/TX_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Tax & Compliance Module build – HTML + CSS only, follow docs/TX_BUILD_INSTRUCTIONS.md and docs/TX_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/TX_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: TaxLine / ReturnPeriod / ITCMatch / TDSDeduction / Challan / TDSReceivable – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/TX_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `tax-and-compliance/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="TX-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="tx-p01" data-code="TX-P01">`, opened by `href="#tx-p01"` (or from another page `page.html#tx-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | TX-01 | Due dates, liabilities, exceptions |
| GST Sales | TX-02 | Outward register |
| GST Purchases | TX-03 | Inward register and ITC |
| GSTR-1 / 3B | TX-04 | Return data |
| ITC Reconciliation | TX-05 | GSTR-2B match |
| E-invoices | TX-06 | IRN register |
| TDS | TX-07 | TDS deducted, challans, returns |
| TDS Receivable | TX-08 | 26AS / AIS reconciliation |
| Reports | TX-09 | Tax reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| BQ-08 | TX-02 |
| FD-16 | TX-02 |
| FD-P59 | TX-06 |
| FD-X22 | TX-06 |
| RT-05 | TX-02 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Front Desk (FD) | Room invoices, credit notes, advances, e-invoices (FD-16, FD-X03, FD-X22). |
| Restaurant POS / Banquets / Laundry / Minibar | Outlet and banquet invoices. |
| Receivables, Payables & Banking (FN) | Purchase bills, ITC, RCM, TDS deducted and receivable. |
| HR & Payroll (HR) | Salary TDS for 24Q. |
| General Ledger (AC) | GST and TDS ledgers reconciled with registers. |
| Tax Setup (TXS) | Rates, HSN / SAC, registrations, sections, rules. |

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

##### TX-01 – Tax Dashboard
- **File:** `tax-and-compliance/tx-01-tax-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Tax & Compliance › Dashboard
- **Purpose:** Tax position and due dates.
- **Used by:** Tax Accountant, Financial Controller
- **Opened from:** Menu: Dashboard
- **Leads to:** TX-02, TX-08
- **Specification:** Functional Specification section 5 › TX-01 – build every line.

| Item | What it shows / does |
|---|---|
| Calendar | GSTR-1 (11th), GSTR-3B (20th), TDS payment (7th), TDS returns (quarterly), e-invoice IRN within the time limit; days left |
| Liability this month | Output GST by rate, ITC available, net payable |
| Exceptions | E-invoices failed, invoices without GSTIN validation, ITC mismatches, TDS not deposited |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens TX-02 to TX-08 filtered | TX-02, TX-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Calendar; Liability this month; Exceptions |
| Writes | Nothing (view only) |
| Sends to | TX-02, TX-08 |

➡ **Run the Screen Gate (A5) for TX-01. Record evidence. Mark Done. Only then start the next screen.**

##### TX-02 – GST Outward Register
- **File:** `tax-and-compliance/tx-02-gst-outward-register.html`
- **Type:** Report / List  ·  **In sidebar:** Yes – Tax & Compliance › GST Sales
- **Purpose:** All outward supplies with tax from every module.
- **Used by:** Tax Accountant
- **Opened from:** Menu: GST Sales; TX-01
- **Leads to:** FD-16, RT-05, BQ-08
- **Specification:** Functional Specification section 5 › TX-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / module / type | Filters | M | B2B, B2C, credit notes, debit notes, advances, exempt / nil | Month |
| Lines | Display | A | Invoice no., date, customer, GSTIN, place of supply, HSN / SAC, taxable, rate, CGST, SGST, IGST, cess, IRN | — |
| Validation | Display | A | GSTIN format / status, place of supply, rate vs SAC rules | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open source | Opens the source invoice (FD-16, RT-05, BQ-08) | FD-16, RT-05, BQ-08 |
| Export | Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines; Validation |
| Writes | Nothing (view only) |
| Sends to | FD-16, RT-05, BQ-08 |

➡ **Run the Screen Gate (A5) for TX-02. Record evidence. Mark Done. Only then start the next screen.**

##### TX-03 – GST Inward Register
- **File:** `tax-and-compliance/tx-03-gst-inward-register.html`
- **Type:** Report / List  ·  **In sidebar:** Yes – Tax & Compliance › GST Purchases
- **Purpose:** Purchase bills with GST and ITC eligibility.
- **Used by:** Tax Accountant
- **Opened from:** Menu: GST Purchases
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lines | Display | A | Vendor, GSTIN, invoice, date, taxable, tax, ITC eligible / blocked (sec. 17(5)), RCM, claimed month | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Change ITC flag | With reason (FC) | stays on screen (show after-state) |
| Export | Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TX-03. Record evidence. Mark Done. Only then start the next screen.**

##### TX-04 – GSTR-1 & GSTR-3B Data
- **File:** `tax-and-compliance/tx-04-gstr-1-and-gstr-3b-data.html`
- **Type:** Form  ·  **In sidebar:** Yes – Tax & Compliance › GSTR-1 / 3B
- **Purpose:** Prepare return data for the month.
- **Used by:** Tax Accountant, Financial Controller
- **Opened from:** Menu: GSTR-1 / 3B
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Dropdown | M | — | Last month |
| GSTR-1 tables | Display | A | B2B (4A), B2CL (5), B2CS (7), CDNR / CDNUR (9B), advances (11A / 11B), HSN summary (12), documents issued (13) | — |
| GSTR-3B summary | Display | A | 3.1 outward and RCM, 4 ITC available / reversed, 5 exempt, 6 payment | — |
| Status | Dropdown | M | Draft, Reviewed, Exported, Filed (ARN entered) | Draft |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export JSON / Excel | Creates the GSTN offline-tool format file | stays on screen (show after-state) |
| Mark filed | Records ARN and filing date; locks the period's tax data | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: GSTR-1 tables; GSTR-3B summary |
| Writes | Saves: Status |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TX-04. Record evidence. Mark Done. Only then start the next screen.**

##### TX-05 – ITC Reconciliation (GSTR-2B)
- **File:** `tax-and-compliance/tx-05-itc-reconciliation-gstr-2b.html`
- **Type:** Form  ·  **In sidebar:** Yes – Tax & Compliance › ITC Reconciliation
- **Purpose:** Match purchase register with GSTR-2B.
- **Used by:** Tax Accountant
- **Opened from:** Menu: ITC Reconciliation
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Import GSTR-2B | File | M | JSON / Excel from the portal | — |
| Results | Display | A | Matched, In books not in 2B, In 2B not in books, Amount / date mismatch | — |
| Action | Dropdown | C | Follow up vendor, Defer ITC, Book missing bill, Ignore (not ours) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Auto-match | Matches by GSTIN, invoice no., date, amount | stays on screen (show after-state) |
| Email vendor | Sends mismatch list to the vendor | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Results |
| Writes | Saves: Import GSTR-2B; Action |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TX-05. Record evidence. Mark Done. Only then start the next screen.**

##### TX-06 – E-invoice Register
- **File:** `tax-and-compliance/tx-06-e-invoice-register.html`
- **Type:** List  ·  **In sidebar:** Yes – Tax & Compliance › E-invoices
- **Purpose:** IRN status of e-invoices from all modules.
- **Used by:** Tax Accountant, Front Office Manager
- **Opened from:** Menu: E-invoices
- **Leads to:** FD-X22, FD-P59
- **Specification:** Functional Specification section 5 › TX-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Invoice / module / IRN / ack no. / date / status (generated, failed, cancelled) / error | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Retry | Re-sends failed invoices to the IRP (FD-X22) | FD-X22 |
| Cancel IRN | Within the IRP time limit, with reason (FD-P59) | FD-P59 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Invoice / module / IRN / ack no. / date / status (generated, failed, cancelled) / error |
| Writes | Nothing (view only) |
| Sends to | FD-X22, FD-P59 |

➡ **Run the Screen Gate (A5) for TX-06. Record evidence. Mark Done. Only then start the next screen.**

##### TX-07 – TDS Deducted, Challans & Returns
- **File:** `tax-and-compliance/tx-07-tds-deducted-challans-and-returns.html`
- **Type:** Form  ·  **In sidebar:** Yes – Tax & Compliance › TDS
- **Purpose:** TDS deducted from vendors and staff; challans; quarterly return data.
- **Used by:** Tax Accountant
- **Opened from:** Menu: TDS
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-07 – build every line.

*Deducted*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lines | Display | A | Deductee, PAN, section, payment / credit date, amount, rate, TDS, higher-rate flag (no PAN) | — |

*Challans*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Challan | Form | M | Period, section, amount, BSR code, challan serial, date, CIN | — |
| Allocation | Display | A | Deductions covered by the challan | — |

*Returns*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Quarter / form | Dropdown | M | 26Q (non-salary), 24Q (salary, from HR) | — |
| Export | Display | A | File for the return preparation utility; Form 16A data | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add challan | Records challan and allocates deductions | stays on screen (show after-state) |
| Export return data | Creates the file for the practitioner / RPU | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines; Allocation; Export |
| Writes | Saves: Challan; Quarter / form |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TX-07. Record evidence. Mark Done. Only then start the next screen.**

##### TX-08 – TDS Receivable (26AS / AIS)
- **File:** `tax-and-compliance/tx-08-tds-receivable-26as-ais.html`
- **Type:** Form  ·  **In sidebar:** Yes – Tax & Compliance › TDS Receivable
- **Purpose:** TDS deducted by customers on payments to the hotel.
- **Used by:** Tax Accountant
- **Opened from:** Menu: TDS Receivable; TX-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Import 26AS / AIS | File | M | — | — |
| Match | Display | A | Receipts with TDS (FN-04) vs 26AS entries; missing / mismatched | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Follow up customer | Sends a request for TDS certificate / correction | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Match |
| Writes | Saves: Import 26AS / AIS |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TX-08. Record evidence. Mark Done. Only then start the next screen.**

##### TX-09 – Tax Reports
- **File:** `tax-and-compliance/tx-09-tax-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Tax & Compliance › Reports
- **Purpose:** Tax reports.
- **Used by:** Tax Accountant, FC, Practitioner
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TX-09 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | TX-R01 to TX-R07 |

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

➡ **Run the Screen Gate (A5) for TX-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Monthly GST** – screen path: TX-02 → TX-06 → TX-05 → TX-04 → TX-X04
1. All invoices, notes and bills of the month build the registers automatically (TX-X01).
2. Exceptions are cleared: failed e-invoices, invalid GSTINs, wrong place of supply.
3. GSTR-2B is imported and ITC reconciled (TX-05).
4. GSTR-1 and 3B data are reviewed by the FC and exported (TX-04); after filing the ARN is recorded and the period locked.

**F2. TDS** – screen path: FN-05 / HR → TX-07 → TX-08
1. TDS is deducted at bill passing (FN-05) and payroll (HR); the register builds in TX-07.
2. Challans are paid by the 7th and entered; quarterly return data are exported; Form 16A data generated.
3. TDS deducted by customers is reconciled with 26AS / AIS (TX-08).

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Return period*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Data collecting | System | Reviewed |
| Reviewed | Checked by FC | FC | Exported |
| Exported | File prepared | Tax Accountant | Filed |
| Filed | ARN recorded; locked | Tax Accountant | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| TX-X01 | Tax register builder | Every invoice / bill / note | Adds lines to outward and inward registers with GST break-up |
| TX-X02 | GSTIN validator | Customer / vendor save and invoice | Checks format and (optionally) live status |
| TX-X03 | Due date reminder | Daily | Reminds of GST and TDS due dates |
| TX-X04 | Period tax lock | Return marked filed | Prevents changes to invoices of the filed period (amendments through notes) |

Build each output / report as a print-ready page in `tax-and-compliance/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| TX-O01 | GSTR-1 JSON / Excel | Return data | File |
| TX-O02 | 26Q / 24Q return data | Return utility file | File |
| TX-O03 | ITC mismatch letter | To vendor | Email / PDF |
| TX-R01 | GST outward summary by rate and SAC | — | Month |
| TX-R02 | GST inward and ITC | — | Month |
| TX-R03 | HSN / SAC summary | — | Month |
| TX-R04 | E-invoice exceptions | — | Period |
| TX-R05 | TDS deducted and deposited | — | Quarter |
| TX-R06 | TDS receivable reconciliation | — | Year |
| TX-R07 | GST ledger vs register reconciliation | — | Month |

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

1. **`docs/TX_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/TX_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/TX_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/TX_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Tax & Compliance Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/TX_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| TX-01 | Tax Dashboard | Main screen | tax-and-compliance/tx-01-tax-dashboard.html | Not started |  |
| TX-02 | GST Outward Register | Main screen | tax-and-compliance/tx-02-gst-outward-register.html | Not started |  |
| TX-03 | GST Inward Register | Main screen | tax-and-compliance/tx-03-gst-inward-register.html | Not started |  |
| TX-04 | GSTR-1 & GSTR-3B Data | Main screen | tax-and-compliance/tx-04-gstr-1-and-gstr-3b-data.html | Not started |  |
| TX-05 | ITC Reconciliation (GSTR-2B) | Main screen | tax-and-compliance/tx-05-itc-reconciliation-gstr-2b.html | Not started |  |
| TX-06 | E-invoice Register | Main screen | tax-and-compliance/tx-06-e-invoice-register.html | Not started |  |
| TX-07 | TDS Deducted, Challans & Returns | Main screen | tax-and-compliance/tx-07-tds-deducted-challans-and-returns.html | Not started |  |
| TX-08 | TDS Receivable (26AS / AIS) | Main screen | tax-and-compliance/tx-08-tds-receivable-26as-ais.html | Not started |  |
| TX-09 | Tax Reports | Main screen | tax-and-compliance/tx-09-tax-reports.html | Not started |  |
| TX-X01 | Tax register builder | Background process |  | Not started |  |
| TX-X02 | GSTIN validator | Background process |  | Not started |  |
| TX-X03 | Due date reminder | Background process |  | Not started |  |
| TX-X04 | Period tax lock | Background process |  | Not started |  |
| TX-O01 | GSTR-1 JSON / Excel | Output / report | tax-and-compliance/print/tx-o01-gstr-1-json-excel.html | Not started |  |
| TX-O02 | 26Q / 24Q return data | Output / report | tax-and-compliance/print/tx-o02-26q-24q-return-data.html | Not started |  |
| TX-O03 | ITC mismatch letter | Output / report | tax-and-compliance/print/tx-o03-itc-mismatch-letter.html | Not started |  |
| TX-R01 | GST outward summary by rate and SAC | Output / report | tax-and-compliance/print/tx-r01-gst-outward-summary-by-rate-and-sac.html | Not started |  |
| TX-R02 | GST inward and ITC | Output / report | tax-and-compliance/print/tx-r02-gst-inward-and-itc.html | Not started |  |
| TX-R03 | HSN / SAC summary | Output / report | tax-and-compliance/print/tx-r03-hsn-sac-summary.html | Not started |  |
| TX-R04 | E-invoice exceptions | Output / report | tax-and-compliance/print/tx-r04-e-invoice-exceptions.html | Not started |  |
| TX-R05 | TDS deducted and deposited | Output / report | tax-and-compliance/print/tx-r05-tds-deducted-and-deposited.html | Not started |  |
| TX-R06 | TDS receivable reconciliation | Output / report | tax-and-compliance/print/tx-r06-tds-receivable-reconciliation.html | Not started |  |
| TX-R07 | GST ledger vs register reconciliation | Output / report | tax-and-compliance/print/tx-r07-gst-ledger-vs-register-reconciliation.html | Not started |  |
