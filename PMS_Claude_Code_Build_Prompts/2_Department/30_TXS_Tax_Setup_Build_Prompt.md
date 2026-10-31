# Tax Setup (TXS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `TXS-01_Tax_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `TXS-02_Tax_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `TXS-03_Tax_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Tax & Compliance Module (TX)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Tax Setup** – 7 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 2 background processes and 1 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Tax Setup module: GST registrations, tax classes and rates with effective dates, HSN / SAC codes, rules for rates that depend on value (e.g. room tariff slabs) and on place of supply, blocked-credit rules, reverse-charge services, e-invoice settings, TDS / TCS sections with rates and thresholds, and the compliance calendar. All rates must be confirmed by the hotel's tax practitioner before go-live and on every change notified by the government.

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
4. Create **`docs/TXS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/TXS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Tax Setup build – HTML + CSS only, follow docs/TXS_BUILD_INSTRUCTIONS.md and docs/TXS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/TXS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Registration / TaxClass / RateRow / SacHsn / TaxRule / TDSSection – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/TXS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `tax-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="TXS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="txs-p01" data-code="TXS-P01">`, opened by `href="#txs-p01"` (or from another page `page.html#txs-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Registrations | TXS-01 | GSTINs |
| Tax Classes & Rates | TXS-02 | Classes, rates, history |
| HSN / SAC | TXS-03 | Codes and mapping |
| Rules | TXS-04 | Value-based rates, place of supply, blocked credits, RCM |
| E-invoice | TXS-05 | IRP settings |
| TDS / TCS | TXS-06 | Sections and rates |
| Calendar | TXS-07 | Due dates |

For a setup module, the sidebar shows only **TXS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other TXS screen opens from its card on TXS-01. If the setup home in this module is not TXS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All billing modules | Use tax classes and rates. |
| Tax & Compliance (TX) | Uses registrations, calendar, sections. |
| Front Desk Setup FDS-08 / FDS-11 | Charge codes and invoice settings link to tax classes. |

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

##### TXS-01 – GST Registrations
- **File:** `tax-setup/txs-01-gst-registrations.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Tax Setup › Registrations
- **Purpose:** Hotel GST registrations.
- **Used by:** Financial Controller
- **Opened from:** Menu: Registrations
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| GSTIN / legal name / trade name / state code | Text | M | 32AACCE1226H1Z9 (Kerala, state 32) | — |
| Registration type | Dropdown | M | Regular | Regular |
| E-invoice applicable | Toggle | M | As per aggregate turnover notification (to confirm) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: GSTIN / legal name / trade name / state code; Registration type; E-invoice applicable |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-01. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-02 – Tax Classes & Rates
- **File:** `tax-setup/txs-02-tax-classes-and-rates.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Tax Setup › Tax Classes & Rates
- **Purpose:** Tax classes with rates and effective dates.
- **Used by:** Financial Controller (edit), Tax Practitioner (confirm)
- **Opened from:** Menu: Tax Classes & Rates
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Tax class | Text | M | e.g. Room accommodation, Restaurant service, Outdoor catering / banquet, Laundry, Alcoholic liquor (outside GST – state excise / VAT), Goods (by HSN), Exempt | — |
| Rate rows | Grid | M | Effective from, CGST %, SGST %, IGST %, cess % | — |
| Confirmed by | Text + Date | M | Practitioner's confirmation before use | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add rate row | Adds a new rate from a future date; old rate kept for history | stays on screen (show after-state) |
| Confirm | Records the practitioner confirmation | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Tax class; Rate rows; Confirmed by |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-02. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-03 – HSN / SAC Codes
- **File:** `tax-setup/txs-03-hsn-sac-codes.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Tax Setup › HSN / SAC
- **Purpose:** HSN and SAC codes and mapping.
- **Used by:** Financial Controller
- **Opened from:** Menu: HSN / SAC
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Code | Text | M | e.g. SAC 996311 accommodation, 996331 restaurant services, 996334 banquet / catering, 9971xx laundry (to confirm exact codes) | — |
| Description / tax class | Text / Lookup | M | — | — |
| Mapped charge codes / items | Display | A | From FDS-08, RTS, STS | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Mapped charge codes / items |
| Writes | Saves: Code; Description / tax class |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-03. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-04 – Tax Rules
- **File:** `tax-setup/txs-04-tax-rules.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Tax Setup › Rules
- **Purpose:** Rules that change rates by value or place.
- **Used by:** Financial Controller, Tax Practitioner
- **Opened from:** Menu: Rules
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room tariff slabs | Grid | M | Value per unit per day ranges × tax class; based on transaction value (to confirm current slabs) | — |
| Restaurant in hotel rule | Grid | O | Rate depends on whether the hotel has rooms above a declared tariff (to confirm) | — |
| Place of supply | Display | A | Accommodation: location of the hotel; B2B inter-state customer for other services as per rules | — |
| Blocked credits | Multi-select | M | Food & beverages, outdoor catering, club memberships, motor vehicles, personal consumption, works contract for immovable property (as applicable) | — |
| RCM services | Multi-select | M | GTA, legal services, security (from non-body corporate), renting of motor vehicle (as applicable) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves after practitioner confirmation | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Place of supply |
| Writes | Saves: Room tariff slabs; Restaurant in hotel rule; Blocked credits; RCM services |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-04. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-05 – E-invoice Settings
- **File:** `tax-setup/txs-05-e-invoice-settings.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Tax Setup › E-invoice
- **Purpose:** Invoice Registration Portal connection.
- **Used by:** System Administrator, Financial Controller
- **Opened from:** Menu: E-invoice
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| IRP / GSP provider | Dropdown | M | — | — |
| Credentials | Secure fields | M | Stored encrypted | — |
| Applies to | Multi-select | M | B2B invoices, credit / debit notes | B2B, notes |
| Test mode | Toggle | O | — | On until go-live |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Test connection | Sends a test request | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: IRP / GSP provider; Credentials; Applies to; Test mode |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-05. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-06 – TDS / TCS Sections
- **File:** `tax-setup/txs-06-tds-tcs-sections.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Tax Setup › TDS / TCS
- **Purpose:** Sections, rates and thresholds.
- **Used by:** Financial Controller
- **Opened from:** Menu: TDS / TCS
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Section | Text | M | 192 (salary), 194C (contractors), 194J (professional / technical), 194I (rent), 194H (commission), 194Q (purchase of goods), 194O (e-commerce) and others as needed | — |
| Rate (individual / others) / threshold | Number / Currency | M | As per current Finance Act (to confirm) | — |
| No-PAN rate | Number | M | Sec. 206AA | 20 |
| Lower-deduction certificates | Grid | O | Vendor, section, rate, limit, validity | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Section; Rate (individual / others) / threshold; No-PAN rate; Lower-deduction certificates |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-06. Record evidence. Mark Done. Only then start the next screen.**

##### TXS-07 – Compliance Calendar
- **File:** `tax-setup/txs-07-compliance-calendar.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Tax Setup › Calendar
- **Purpose:** Due dates.
- **Used by:** Financial Controller
- **Opened from:** Menu: Calendar
- **Leads to:** —
- **Specification:** Functional Specification section 5 › TXS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Text | M | GSTR-1 (11th), GSTR-3B (20th), TDS payment (7th; March by 30 April), TDS returns (31 Jul, 31 Oct, 31 Jan, 31 May), annual GSTR-9 / 9C | — |
| Reminder days | Number list | M | — | 5, 2 |
| Owner | Lookup | M | — | Tax Accountant |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item; Reminder days; Owner |
| Sends to | — |

➡ **Run the Screen Gate (A5) for TXS-07. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting and changing tax rates** – screen path: TXS-02 → TXS-03 → TXS-04 → TXS-O01 → TXS-X01
1. The FC enters tax classes, rates, SAC / HSN and rules (TXS-02 to TXS-04).
2. The configuration summary (TXS-O01) is signed off by the tax practitioner; rows become Confirmed.
3. On a government rate change, a new row is added with the effective date; TXS-X01 switches automatically.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Rate row*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Entered | FC | Confirmed |
| Confirmed | Practitioner confirmed | FC | Active |
| Active | In use from effective date | TXS-X01 | Superseded |
| Superseded | Replaced | TXS-X01 | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| TXS-X01 | Rate switch | Effective date | New rates apply to documents dated on or after the effective date |
| TXS-X02 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `tax-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| TXS-O01 | Tax configuration summary | Classes, rates, codes, rules for practitioner sign-off | PDF |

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

1. **`docs/TXS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/TXS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/TXS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/TXS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Tax Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/TXS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| TXS-01 | GST Registrations | Main screen | tax-setup/txs-01-gst-registrations.html | Not started |  |
| TXS-02 | Tax Classes & Rates | Main screen | tax-setup/txs-02-tax-classes-and-rates.html | Not started |  |
| TXS-03 | HSN / SAC Codes | Main screen | tax-setup/txs-03-hsn-sac-codes.html | Not started |  |
| TXS-04 | Tax Rules | Main screen | tax-setup/txs-04-tax-rules.html | Not started |  |
| TXS-05 | E-invoice Settings | Main screen | tax-setup/txs-05-e-invoice-settings.html | Not started |  |
| TXS-06 | TDS / TCS Sections | Main screen | tax-setup/txs-06-tds-tcs-sections.html | Not started |  |
| TXS-07 | Compliance Calendar | Main screen | tax-setup/txs-07-compliance-calendar.html | Not started |  |
| TXS-X01 | Rate switch | Background process |  | Not started |  |
| TXS-X02 | Setup audit logger | Background process |  | Not started |  |
| TXS-O01 | Tax configuration summary | Output / report | tax-setup/print/txs-o01-tax-configuration-summary.html | Not started |  |
