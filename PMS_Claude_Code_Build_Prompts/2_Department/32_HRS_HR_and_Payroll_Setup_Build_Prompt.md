# HR & Payroll Setup (HRS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `HRS-01_HR_and_Payroll_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `HRS-02_HR_and_Payroll_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `HRS-03_HR_and_Payroll_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **HR & Payroll Module (HR)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **HR & Payroll Setup** – 8 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 2 background processes and 1 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The HR & Payroll Setup module: company and establishment registrations (PF, ESI, PT, LWF, Shops & Establishments), departments, designations and grades, employment types, salary components and structures, statutory settings, shift codes and attendance rules, leave types and policy, holidays, overtime rules, advance policy, approval chains, document types, templates and numbering.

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
4. Create **`docs/HRS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/HRS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “HR & Payroll Setup build – HTML + CSS only, follow docs/HRS_BUILD_INSTRUCTIONS.md and docs/HRS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/HRS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Department / Designation / Grade / Component / Structure / StatutoryRule / ShiftCode / LeaveType / Holiday / Policy – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/HRS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `hr-and-payroll-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="HRS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="hrs-p01" data-code="HRS-P01">`, opened by `href="#hrs-p01"` (or from another page `page.html#hrs-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Establishment | HRS-01 | Registrations |
| Organisation | HRS-02 | Departments, designations, grades, types |
| Pay Components | HRS-03 | Components and structures |
| Statutory | HRS-04 | PF, ESI, PT, LWF, TDS, bonus, gratuity |
| Shifts & Attendance | HRS-05 | Shifts, rules, devices |
| Leave & Holidays | HRS-06 | Leave policy, holidays |
| Policies | HRS-07 | Overtime, advances, approvals |
| Templates | HRS-08 | Documents, letters, numbering |

For a setup module, the sidebar shows only **HRS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other HRS screen opens from its card on HRS-01. If the setup home in this module is not HRS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| HR & Payroll (HR) | Uses all settings. |
| Housekeeping Setup (HKS-04), Engineering Setup (MTS-04) | Use departments, designations and shift codes. |
| General Ledger Setup (ACS) | Payroll heads mapped to accounts. |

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

##### HRS-01 – Establishment
- **File:** `hr-and-payroll-setup/hrs-01-establishment.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Establishment
- **Purpose:** Registrations.
- **Used by:** HR Manager
- **Opened from:** Menu: Establishment
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Legal entity / PAN / TAN | Text | M | — | — |
| PF establishment code | Text | M | — | — |
| ESI employer code | Text | M | — | — |
| PT registration (local body) | Text | M | — | — |
| Shops & Establishments / LWF registration | Text | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Legal entity / PAN / TAN; PF establishment code; ESI employer code; PT registration (local body); Shops & Establishments / LWF registration |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-01. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-02 – Organisation
- **File:** `hr-and-payroll-setup/hrs-02-organisation.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Organisation
- **Purpose:** Departments, designations, grades, employment types.
- **Used by:** HR Manager
- **Opened from:** Menu: Organisation
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Departments | List | M | Front office, Housekeeping, F&B service, Kitchen, Engineering, Security, Sales & marketing, Accounts, HR, IT, Stores & purchase, Management | — |
| Designations | List | M | Linked to department and grade | — |
| Grades | List | M | e.g. G1 trainee … G8 management | — |
| Employment types | List | M | Permanent, Probation, Contract, Trainee / apprentice, Agency | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Departments; Designations; Grades; Employment types |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-02. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-03 – Pay Components & Structures
- **File:** `hr-and-payroll-setup/hrs-03-pay-components-and-structures.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Pay Components
- **Purpose:** Salary components and structures.
- **Used by:** HR Manager, Payroll Executive (edit), FC (approve)
- **Opened from:** Menu: Pay Components
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Component | Text | M | Basic, DA, HRA, Conveyance, Special allowance, Uniform / washing allowance, Night shift allowance, Overtime, Incentive, Service charge share, Bonus, Leave encashment; Deductions: PF, ESI, PT, LWF, TDS, Advance recovery, Canteen, Uniform recovery | — |
| Type / calculation | Dropdown / Formula | M | Fixed, % of another, attendance-based, input | — |
| Taxable / PF wage / ESI wage | Toggle | M | — | — |
| GL head | Lookup | M | ACS mapping | — |
| Structures | Grid | M | Grade → components with values / formulas; CTC preview | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add component | Adds | stays on screen (show after-state) |
| Preview CTC | Shows break-up for a sample CTC | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Component; Type / calculation; Taxable / PF wage / ESI wage; GL head; Structures |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-03. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-04 – Statutory Settings
- **File:** `hr-and-payroll-setup/hrs-04-statutory-settings.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – HR & Payroll Setup › Statutory
- **Purpose:** Statutory rates and rules (to be confirmed by the payroll adviser).
- **Used by:** HR Manager, Payroll Executive
- **Opened from:** Menu: Statutory
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PF | Grid | M | Employee 12%; employer 12% (EPS 8.33% up to ceiling, EPF balance); wage ceiling ₹15,000; on actual wages option; EDLI and admin charges | — |
| ESI | Grid | M | Coverage gross ≤ ₹21,000; employee 0.75%; employer 3.25%; contribution periods | — |
| Professional Tax (Kerala) | Grid | M | Half-yearly slabs (e.g. up to ₹11,999 nil … above ₹1,25,000 ₹1,250); deduction months | — |
| LWF (Kerala) | Grid | O | Rates and periodicity | — |
| TDS | Grid | M | Default regime (new), standard deduction, declaration window, proof deadline | — |
| Bonus | Grid | M | Eligibility wage, minimum 8.33% / maximum 20% | — |
| Gratuity | Grid | M | 15/26 × last drawn × years (5 years+); provision monthly | — |
| Labour codes 2025 | Note | O | Wage definition and other changes to be applied when rules are notified for Kerala (to confirm) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves with effective date; FC approval | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: PF; ESI; Professional Tax (Kerala); LWF (Kerala); TDS; Bonus; Gratuity; Labour codes 2025 |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-04. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-05 – Shifts & Attendance
- **File:** `hr-and-payroll-setup/hrs-05-shifts-and-attendance.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Shifts & Attendance
- **Purpose:** Shift codes and attendance rules.
- **Used by:** HR Manager
- **Opened from:** Menu: Shifts & Attendance
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Shift codes | Grid | M | Code, start, end, break, night shift flag (shared with HKS-04) | — |
| Grace / late / half day | Number | M | Grace 10 min; half day under 4 h | — |
| Weekly off pattern | Dropdown | M | Fixed day, rotating | Rotating |
| Minimum staff per shift | Grid | O | Department × shift | — |
| Biometric devices | Grid | O | Device ID, location, IP / cloud key | — |
| Mobile punch | Toggle + geofence | O | Radius 150 m around the hotel; selfie | Off |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Shift codes; Grace / late / half day; Weekly off pattern; Minimum staff per shift; Biometric devices; Mobile punch |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-05. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-06 – Leave & Holidays
- **File:** `hr-and-payroll-setup/hrs-06-leave-and-holidays.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Leave & Holidays
- **Purpose:** Leave policy and holidays.
- **Used by:** HR Manager
- **Opened from:** Menu: Leave & Holidays
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Leave types | Grid | M | Casual, Sick, Earned / privilege, Maternity (26 weeks), Paternity, Compensatory off, LOP; accrual, max carry forward, encashable | — |
| Holiday calendar | Grid | M | National and festival holidays for Kerala (e.g. Onam, Vishu, Christmas, Republic Day, Independence Day, Gandhi Jayanti); work-on-holiday compensation | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Leave types; Holiday calendar |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-06. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-07 – Overtime, Advances & Approvals
- **File:** `hr-and-payroll-setup/hrs-07-overtime-advances-and-approvals.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Policies
- **Purpose:** Policies.
- **Used by:** HR Manager (edit), FC (approve)
- **Opened from:** Menu: Policies
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Overtime | Grid | M | Eligible grades; rate (2× ordinary); daily / weekly limits | — |
| Advances | Grid | M | Types, maximum (e.g. one month's net), instalments | — |
| Approval chains | Grid | M | Leave → HOD; OT → HOD → HR; advance → HRM → FC; payroll → HRM → FC → GM | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Overtime; Advances; Approval chains |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-07. Record evidence. Mark Done. Only then start the next screen.**

##### HRS-08 – Documents, Templates & Numbering
- **File:** `hr-and-payroll-setup/hrs-08-documents-templates-and-numbering.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – HR & Payroll Setup › Templates
- **Purpose:** Document types and templates.
- **Used by:** HR Manager
- **Opened from:** Menu: Templates
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HRS-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Document types | List | M | ID, address, education, police verification (validity 1–2 years), medical fitness (food handlers, yearly), contract | — |
| Letter templates | Template | M | Offer, appointment, confirmation, increment, warning, relieving, experience | — |
| Employee number format | Text | M | — | FKO-nnnn |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Document types; Letter templates; Employee number format |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HRS-08. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up HR and payroll** – screen path: HRS-01 → HRS-02 → HRS-03 → HRS-04 → HRS-05 → HRS-06 → HRS-07 → HRS-08 → HR-02 import
1. Registrations and organisation are entered (HRS-01, HRS-02).
2. Components and structures are built and approved (HRS-03); statutory settings confirmed by the payroll adviser (HRS-04).
3. Shifts, devices, leave, holidays, policies and templates are set (HRS-05 to HRS-08).
4. Employees are imported with structures and opening leave balances; a parallel payroll is run for one month before go-live.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Policy / rate version*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Edited | HR Manager | Pending approval |
| Pending approval | Waiting | System | Active |
| Active | In use from date | FC / GM | Superseded |
| Superseded | Replaced | System | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| HRS-X01 | Statutory rate switch | Effective date | Applies new statutory rates from the date |
| HRS-X02 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `hr-and-payroll-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| HRS-O01 | Salary structure sheet | Components by grade | PDF |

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

1. **`docs/HRS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/HRS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/HRS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/HRS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The HR & Payroll Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/HRS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| HRS-01 | Establishment | Main screen | hr-and-payroll-setup/hrs-01-establishment.html | Not started |  |
| HRS-02 | Organisation | Main screen | hr-and-payroll-setup/hrs-02-organisation.html | Not started |  |
| HRS-03 | Pay Components & Structures | Main screen | hr-and-payroll-setup/hrs-03-pay-components-and-structures.html | Not started |  |
| HRS-04 | Statutory Settings | Main screen | hr-and-payroll-setup/hrs-04-statutory-settings.html | Not started |  |
| HRS-05 | Shifts & Attendance | Main screen | hr-and-payroll-setup/hrs-05-shifts-and-attendance.html | Not started |  |
| HRS-06 | Leave & Holidays | Main screen | hr-and-payroll-setup/hrs-06-leave-and-holidays.html | Not started |  |
| HRS-07 | Overtime, Advances & Approvals | Main screen | hr-and-payroll-setup/hrs-07-overtime-advances-and-approvals.html | Not started |  |
| HRS-08 | Documents, Templates & Numbering | Main screen | hr-and-payroll-setup/hrs-08-documents-templates-and-numbering.html | Not started |  |
| HRS-X01 | Statutory rate switch | Background process |  | Not started |  |
| HRS-X02 | Setup audit logger | Background process |  | Not started |  |
| HRS-O01 | Salary structure sheet | Output / report | hr-and-payroll-setup/print/hrs-o01-salary-structure-sheet.html | Not started |  |
