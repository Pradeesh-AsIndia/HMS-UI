# HR & Payroll Module (HR) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `HR-01_HR_and_Payroll_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `HR-02_HR_and_Payroll_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `HR-03_HR_and_Payroll_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **HR & Payroll Setup (HRS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **HR & Payroll Module** – 12 main screens, 5 sub-screens (tabs / steps / panels), 4 pop-up windows, and static result states for 6 background processes and 15 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The HR & Payroll module: employee master and documents, joining and exit, organisation by department and designation, duty roster and shifts, attendance (biometric / mobile), overtime, leave and holidays, staff advances and loans, salary structure, monthly payroll with statutory deductions (PF, ESI, Professional Tax of Kerala, TDS on salary, Labour Welfare Fund), service charge distribution (if any), payslips, bank payment file, statutory registers and returns data, and HR reports.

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
4. Create **`docs/HR_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/HR_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “HR & Payroll Module build – HTML + CSS only, follow docs/HR_BUILD_INSTRUCTIONS.md and docs/HR_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/HR_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Employee / Attendance / Leave / Advance / PayrollRun / PayrollLine – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/HR_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `hr-and-payroll/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="HR-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="hr-p01" data-code="HR-P01">`, opened by `href="#hr-p01"` (or from another page `page.html#hr-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `hr-and-payroll/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | HR-01 | Headcount, attendance, payroll |
| Employees | HR-02 | Employee master; HR-03 employee profile |
| Joining & Exit | HR-04 | Onboarding and exit |
| Roster | HR-05 | Duty roster |
| Attendance | HR-06 | Daily attendance |
| Leave | HR-07 | Leave |
| Advances | HR-08 | Advances and loans |
| Payroll | HR-09 | Payroll run |
| Statutory | HR-10 | PF, ESI, PT, TDS, LWF |
| Self-service | HR-11 | Employee mobile |
| Reports | HR-12 | HR reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All modules | Employee list for logins, rosters, technician / attendant profiles (HKS-04, MTS-04). |
| Housekeeping (HK-07) | Housekeeping roster uses HR shifts and leave. |
| Linen & Amenities (LN-10) | Uniform issue and deductions. |
| General Ledger (AC) | Payroll journal by department. |
| Tax & Compliance (TX) | Salary TDS for 24Q. |
| Receivables, Payables & Banking (FN) | Salary payment through bank file; advances. |
| HR & Payroll Setup (HRS) | Departments, designations, structures, statutory, leave, shifts, holidays. |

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

##### HR-01 – HR Dashboard
- **File:** `hr-and-payroll/hr-01-hr-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – HR & Payroll › Dashboard
- **Purpose:** People position.
- **Used by:** HR Manager, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** HR-02, HR-06, HR-07, HR-09
- **Specification:** Functional Specification section 5 › HR-01 – build every line.

| Item | What it shows / does |
|---|---|
| Headcount | By department, permanent / contract / trainee / agency |
| Today | Present, absent, on leave, late, on weekly off |
| Pending approvals | Leave, overtime, regularisation |
| Joiners / exits this month |  |
| Payroll status | Not started, Attendance locked, Calculated, Approved, Paid |
| Expiring | Documents (police verification, medical fitness, contracts) in 30 days |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens HR-02, HR-06, HR-07 or HR-09 | HR-02, HR-06, HR-07, HR-09 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Headcount; Today; Pending approvals; Joiners / exits this month; Payroll status; Expiring |
| Writes | Nothing (view only) |
| Sends to | HR-02, HR-06, HR-07, HR-09 |

➡ **Run the Screen Gate (A5) for HR-01. Record evidence. Mark Done. Only then start the next screen.**

##### HR-02 – Employees
- **File:** `hr-and-payroll/hr-02-employees.html`
- **Type:** List  ·  **In sidebar:** Yes – HR & Payroll › Employees
- **Purpose:** All employees.
- **Used by:** HR Executive, HR Manager
- **Opened from:** Menu: Employees; HR-01
- **Leads to:** HR-04, HR-03
- **Specification:** Functional Specification section 5 › HR-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee no. / name / photo / department / designation / grade / type / join date / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New employee | Opens HR-04 Joining for a new hire | HR-04 |
| Open | Opens HR-03 Employee Profile | HR-03 |
| Export | Excel (permission) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Employee no. / name / photo / department / designation / grade / type / join date / status |
| Writes | Nothing (view only) |
| Sends to | HR-04, HR-03 |

➡ **Run the Screen Gate (A5) for HR-02. Record evidence. Mark Done. Only then start the next screen.**

##### HR-03 – Employee Profile
- **File:** `hr-and-payroll/hr-03-employee-profile.html` (+ one page per linked tab / step)
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Everything about one employee.
- **Used by:** HR Executive, HR Manager; Employee (own, limited)
- **Opened from:** HR-02
- **Leads to:** HR-P01, HR-P02, HR-04, HR-03-1, HR-03-2, HR-03-3, HR-03-4, HR-03-5
- **Specification:** Functional Specification section 5 › HR-03 – build every line.

*Personal (HR-03-1)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee no. | Auto | A | — | — |
| Name / father's or spouse's name / DOB / gender / marital status / blood group | Text / Date / Dropdown | M | — | — |
| Photo | Image | M | — | — |
| Mobile / email / present and permanent address | Text | M | — | — |
| Emergency contact | Text | M | — | — |

*Identity & statutory (HR-03-2)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Aadhaar | Text | M | Masked; stored encrypted | — |
| PAN | Text | C | Required for TDS; without PAN higher TDS | — |
| UAN / PF no. | Text | C | When PF applicable | — |
| ESI IP no. | Text | C | When ESI applicable | — |
| Police verification | File + Date | M | Validity tracked | — |
| Medical fitness (food handlers) | File + Date | C | FSSAI requirement for kitchen / service staff | — |

*Job (HR-03-3)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department / designation / grade / reporting manager | Lookup | M | HRS masters | — |
| Employment type | Dropdown | M | Permanent, Probation, Contract, Trainee / apprentice, Agency | — |
| Join date / confirmation date / contract end | Date | M | — | — |
| Shift pattern / weekly off | Dropdown | M | — | — |

*Pay (HR-03-4)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Salary structure | Lookup | M | HRS structure with CTC break-up | — |
| Bank account / IFSC | Text | M | Verified | — |
| Tax regime | Radio | M | New (default) / Old with declarations | New |
| Declarations | Grid | C | Old regime: 80C, 80D, HRA rent, etc. with proofs | — |

*Documents (HR-03-5)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Files | File | O | Offer, appointment, ID, certificates, contracts | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; changes to pay and bank need HR Manager approval | stays on screen (show after-state) |
| Salary revision | Opens HR-P01 Salary Revision | HR-P01 |
| Transfer / promotion | Opens HR-P02 Job Change | HR-P02 |
| Start exit | Opens HR-04 Joining & Exit with exit | HR-04 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HR-03-1 | Personal tab | Tab | Personal details |
| HR-03-2 | Identity & statutory tab | Tab | IDs and statutory numbers |
| HR-03-3 | Job tab | Tab | Department, designation, type |
| HR-03-4 | Pay tab | Tab | Structure, bank, tax |
| HR-03-5 | Documents tab | Tab | Files |
| HR-P01 | Salary Revision | Pop-up | Revise salary with effective date |
| HR-P02 | Job Change | Pop-up | Transfer, promotion, designation change |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Name / father's or spouse's name / DOB / gender / marital status / blood group; Photo; Mobile / email / present and permanent address; Emergency contact; Aadhaar; PAN; UAN / PF no.; ESI IP no.… |
| Sends to | HR-P01, HR-P02, HR-04, HR-03-1, HR-03-2, HR-03-3, HR-03-4, HR-03-5 |

**Pop-up HR-P01 – Salary Revision** (build as a `:target` modal inside `hr-and-payroll/hr-03-employee-profile.html`). Revise salary with effective date (arrears calculated).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Effective from | Date | M | Past dates create arrears | — |
| New structure / CTC | Lookup / Currency | M | — | — |
| Reason | Dropdown | M | Increment, Promotion, Correction | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | GM / HR Manager approval; payroll applies from effective date | closes / returns to the page with after-state |

**Pop-up HR-P02 – Job Change** (build as a `:target` modal inside `hr-and-payroll/hr-03-employee-profile.html`). Transfer, promotion or designation change.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Effective from | Date | M | — | — |
| New department / designation / grade / manager | Lookup | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Approval; history kept | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HR-03. Record evidence. Mark Done. Only then start the next screen.**

##### HR-04 – Joining & Exit
- **File:** `hr-and-payroll/hr-04-joining-and-exit.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – HR & Payroll › Joining & Exit
- **Purpose:** Onboarding checklist for new staff and exit with clearance and full and final settlement.
- **Used by:** HR Executive, HR Manager, HODs
- **Opened from:** Menu: Joining & Exit; HR-02, HR-03
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-04 – build every line.

*Joining*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Offer / appointment letter | Template | M | HRS templates | — |
| Documents collected | Checklist | M | ID, address, education, previous employment, photos, bank, PAN, UAN | — |
| Induction | Checklist | M | Hotel tour, policies, fire safety, hygiene (food handlers), grooming | — |
| Uniform and ID card | Checklist | M | Uniform issue (LN-10), ID card print | — |
| System login | Checklist | O | Request to Super Admin user management with role | — |

*Exit*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Resignation / termination date / last working day | Date | M | Notice as per policy | — |
| Clearance | Checklist | M | Department, uniform (LN), keys (HK-22), advances, cash, assets, system access removed | — |
| Full and final | Display | A | Salary to date, leave encashment, notice pay, gratuity (5 years+), bonus, recoveries | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Complete joining | Activates the employee for attendance and payroll | stays on screen (show after-state) |
| Complete exit | Calculates F&F; approval; payment through payroll / FN; relieving and experience letters | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Full and final |
| Writes | Saves: Offer / appointment letter; Documents collected; Induction; Uniform and ID card; System login; Resignation / termination date / last working day; Clearance |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-04. Record evidence. Mark Done. Only then start the next screen.**

##### HR-05 – Duty Roster
- **File:** `hr-and-payroll/hr-05-duty-roster.html`
- **Type:** Planner  ·  **In sidebar:** Yes – HR & Payroll › Roster
- **Purpose:** Weekly roster by department with shifts and weekly offs (housekeeping uses HK-07 with the same data).
- **Used by:** HODs, HR Executive
- **Opened from:** Menu: Roster
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department / week | Filters | M | — | User's department |
| Cell | Dropdown | M | Shift code, weekly off, leave (from HR-07), holiday | — |
| Coverage | Display | A | Staff per shift vs minimum (HRS) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Copy previous week | Copies pattern | stays on screen (show after-state) |
| Publish | Publishes to staff self-service | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Coverage |
| Writes | Saves: Cell |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-05. Record evidence. Mark Done. Only then start the next screen.**

##### HR-06 – Attendance
- **File:** `hr-and-payroll/hr-06-attendance.html`
- **Type:** List  ·  **In sidebar:** Yes – HR & Payroll › Attendance
- **Purpose:** Daily attendance from biometric devices or mobile punch, with exceptions.
- **Used by:** HR Executive, HODs
- **Opened from:** Menu: Attendance; HR-01
- **Leads to:** HR-X01, HR-P03, HR-P04
- **Specification:** Functional Specification section 5 › HR-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / department | Filters | M | — | Today |
| Employee lines | Display | A | Shift, in, out, hours, status (present, absent, half day, late, early leaving, on leave, weekly off, holiday, on duty), overtime hours | — |
| Exceptions | Display | A | Missing punch, unrostered, late > grace | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Import punches | Imports from biometric devices (HR-X01) | HR-X01 |
| Regularise | Opens HR-P03 Attendance Regularisation | HR-P03 |
| Approve overtime | Opens HR-P04 Overtime Approval | HR-P04 |
| Lock month | Locks attendance for payroll | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HR-P03 | Attendance Regularisation | Pop-up | Correct a missing / wrong punch with approval |
| HR-P04 | Overtime Approval | Pop-up | Approve overtime hours |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Employee lines; Exceptions |
| Writes | Nothing (view only) |
| Sends to | HR-X01, HR-P03, HR-P04 |

**Pop-up HR-P03 – Attendance Regularisation** (build as a `:target` modal inside `hr-and-payroll/hr-06-attendance.html`). Correct attendance with reason.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / correct in / out / status | Date / Time / Dropdown | M | — | — |
| Reason | Dropdown | M | Forgot punch, Device failure, On duty outside, Other | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | HOD approves; attendance updated | closes / returns to the page with after-state |

**Pop-up HR-P04 – Overtime Approval** (build as a `:target` modal inside `hr-and-payroll/hr-06-attendance.html`). Approve overtime.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee / date / hours / reason | Display / Number | M | Hours beyond shift; OT rate as per law (twice the ordinary rate where applicable) | — |

| Button | What happens | Goes to |
|---|---|---|
| Approve / reject | Approved hours go to payroll | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HR-06. Record evidence. Mark Done. Only then start the next screen.**

##### HR-07 – Leave
- **File:** `hr-and-payroll/hr-07-leave.html`
- **Type:** List  ·  **In sidebar:** Yes – HR & Payroll › Leave
- **Purpose:** Leave applications, approvals and balances.
- **Used by:** Employee, HOD, HR Executive
- **Opened from:** Menu: Leave; HR-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Application | Form | M | Leave type (casual, sick, earned / privilege, maternity, paternity, compensatory off, LOP), from / to, half day, reason, attachment (medical) | — |
| Balance | Display | A | By type; accrual per HRS policy | — |
| Status | Display | A | Pending, Approved, Rejected, Cancelled | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Apply | Sends to HOD | stays on screen (show after-state) |
| Approve / reject | HOD; roster updated | stays on screen (show after-state) |
| Leave encashment | Per policy at year end / exit | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Balance; Status |
| Writes | Saves: Application |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-07. Record evidence. Mark Done. Only then start the next screen.**

##### HR-08 – Advances & Loans
- **File:** `hr-and-payroll/hr-08-advances-and-loans.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – HR & Payroll › Advances
- **Purpose:** Salary advances and loans with recovery.
- **Used by:** HR Executive, HR Manager, Financial Controller
- **Opened from:** Menu: Advances
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee / type (salary advance, festival advance, loan) / amount / date / instalments / balance / status | Mixed | M | Within policy limit; approval | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New request | Employee or HR raises; approval; paid through FN | stays on screen (show after-state) |
| Recovery | Deducted automatically in payroll | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Employee / type (salary advance, festival advance, loan) / amount / date / instalments / balance / status |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-08. Record evidence. Mark Done. Only then start the next screen.**

##### HR-09 – Payroll Run
- **File:** `hr-and-payroll/hr-09-payroll-run.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – HR & Payroll › Payroll
- **Purpose:** Monthly payroll from attendance to payment and posting.
- **Used by:** Payroll Executive, HR Manager, Financial Controller, GM
- **Opened from:** Menu: Payroll; HR-01
- **Leads to:** HR-X02, HR-O01
- **Specification:** Functional Specification section 5 › HR-09 – build every line.

*Step 1 – Inputs*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Month | Dropdown | M | — | Last month |
| Attendance locked | Display | A | Required | — |
| Variable inputs | Grid | O | Overtime, incentives, arrears, deductions (uniform, canteen, mess), service charge share | — |

*Step 2 – Calculate*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee results | Display | A | Paid days, LOP, each earning, gross, PF (12% employee on PF wages up to ceiling / as set), ESI (0.75% employee if gross ≤ ₹21,000), PT (Kerala half-yearly slab), LWF, TDS (projected annual tax, regime), advances recovery, net pay; employer PF 12% (EPS 8.33% / EPF 3.67%), employer ESI 3.25%, gratuity and bonus provisions | — |
| Exceptions | Display | A | Negative net, missing bank, missing PAN (TDS), new joiners / exits, changes vs last month > 20% | — |

*Step 3 – Approve and pay*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Approval | Display | A | HR Manager → FC → GM | — |
| Bank file | Display | A | Salary transfer file for the bank | — |
| Journal | Display | A | Salary expense by department, statutory payables, net pay payable | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Calculate | Runs HR-X02 Payroll engine | HR-X02 |
| Approve | Moves through approvers | stays on screen (show after-state) |
| Generate payslips | Payslips HR-O01 to self-service and email | HR-O01 |
| Generate bank file | Creates the bank file (FN payment) | stays on screen (show after-state) |
| Post journal | Posts to GL (AC) | stays on screen (show after-state) |
| Lock payroll | Locks the month | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Attendance locked; Employee results; Exceptions; Approval; Bank file; Journal |
| Writes | Saves: Month; Variable inputs |
| Sends to | HR-X02, HR-O01 |

➡ **Run the Screen Gate (A5) for HR-09. Record evidence. Mark Done. Only then start the next screen.**

##### HR-10 – Statutory
- **File:** `hr-and-payroll/hr-10-statutory.html`
- **Type:** Form  ·  **In sidebar:** Yes – HR & Payroll › Statutory
- **Purpose:** Statutory contributions and returns data.
- **Used by:** Payroll Executive
- **Opened from:** Menu: Statutory
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| PF | Display | A | ECR file data (UAN, wages, contributions); challan due 15th | — |
| ESI | Display | A | Contribution data; due 15th | — |
| Professional Tax (Kerala) | Display | A | Half-yearly deduction by slab; return to local body | — |
| Labour Welfare Fund (Kerala) | Display | A | As per HRS setting | — |
| TDS on salary | Display | A | Monthly deduction; 24Q quarterly data to TX; Form 16 annual | — |
| Bonus / gratuity | Display | A | Bonus (Payment of Bonus Act eligibility), gratuity provision | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export ECR / ESI / PT files | Creates upload files | stays on screen (show after-state) |
| Send TDS to TX | Sends 24Q data | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: PF; ESI; Professional Tax (Kerala); Labour Welfare Fund (Kerala); TDS on salary; Bonus / gratuity |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-10. Record evidence. Mark Done. Only then start the next screen.**

##### HR-11 – Employee Self-service
- **File:** `hr-and-payroll/hr-11-employee-self-service.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – HR & Payroll › Self-service  ·  **Mobile-first**
- **Purpose:** Staff phone screens: punch, roster, leave, payslips, profile.
- **Used by:** Employee
- **Opened from:** Menu: Self-service
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Punch in / out | Button | C | With geofence / selfie when mobile punch is enabled (HRS) | — |
| My roster / attendance / leave balance / payslips / Form 16 / advances | Display | A | — | — |
| Requests | Form | O | Leave, regularisation, advance, profile change | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Punch | Records attendance | stays on screen (show after-state) |
| Apply leave | Opens leave request | stays on screen (show after-state) |
| Download payslip | PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: My roster / attendance / leave balance / payslips / Form 16 / advances |
| Writes | Saves: Requests |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HR-11. Record evidence. Mark Done. Only then start the next screen.**

##### HR-12 – HR Reports
- **File:** `hr-and-payroll/hr-12-hr-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – HR & Payroll › Reports
- **Purpose:** HR and payroll reports.
- **Used by:** HR Manager, FC, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HR-12 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | HR-R01 to HR-R10 |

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

➡ **Run the Screen Gate (A5) for HR-12. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Monthly payroll** – screen path: HR-06 → HR-P03 / HR-P04 → HR-09 → HR-10 → AC / TX / FN
1. Attendance is imported daily (HR-X01); exceptions are regularised and overtime approved by HODs.
2. At month end HR locks attendance (HR-06) and enters variable inputs (HR-09 step 1).
3. The payroll engine calculates earnings, statutory deductions and TDS (HR-X02); exceptions are reviewed.
4. The HR Manager, FC and GM approve; payslips are published; the bank file is generated and paid.
5. The payroll journal posts to the GL; statutory files (PF ECR, ESI, PT) are generated and paid by due dates; TDS goes to TX.

**F2. Joining and exit** – screen path: HR-04 → LN-10 / HK-22 → HR-09
1. HR issues the offer and appointment letters; documents and police verification are collected; induction, uniform, ID card and system login complete the joining (HR-04).
2. On exit, departments clear uniforms, keys, advances and assets; access is removed; F&F is calculated and paid; letters issued.

**F3. Leave** – screen path: HR-11 → HR-07 → HR-05 → HR-09
1. The employee applies on the phone (HR-11); the HOD approves; the roster shows the leave; balances update; LOP is applied in payroll when no balance.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Payroll month*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Not started | Month open | System | Inputs |
| Inputs | Attendance locked, inputs entered | Payroll | Calculated |
| Calculated | Engine run | Payroll | Approved, Inputs (recalculate) |
| Approved | All approvals | GM | Paid |
| Paid | Bank file confirmed | Finance | Locked |
| Locked | Posted and locked | Payroll | — |

*Leave application*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Pending | Applied | Employee | Approved, Rejected |
| Approved | Approved | HOD | Cancelled |
| Rejected / Cancelled | End | — | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| HR-X01 | Attendance import | Every 15 minutes | Pulls punches from biometric devices and mobile; applies shift rules (grace, half day) |
| HR-X02 | Payroll engine | Calculate | Pro-rata earnings, LOP, overtime, statutory deductions by HRS rules, TDS projection, recoveries |
| HR-X03 | Leave accrual | Monthly | Credits leave per policy; year-end carry forward / lapse |
| HR-X04 | Document expiry monitor | Daily | Police verification, medical fitness, contract end reminders |
| HR-X05 | Payroll journal poster | Post | Journal to GL by department and component |
| HR-X06 | Login sync | Join / exit | Requests user creation / deactivation in Super Admin |

Build each output / report as a print-ready page in `hr-and-payroll/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| HR-O01 | Payslip | Earnings, deductions, net, YTD | PDF / self-service |
| HR-O02 | Bank salary file | Transfers | Bank format |
| HR-O03 | Letters | Offer, appointment, confirmation, increment, relieving, experience | PDF |
| HR-O04 | Statutory files | ECR, ESI, PT | Upload files |
| HR-O05 | Form 16 data | Annual TDS certificate data | File / PDF |
| HR-R01 | Headcount and attrition | By department | Month |
| HR-R02 | Attendance and absenteeism | By department | Period |
| HR-R03 | Overtime | By department | Period |
| HR-R04 | Leave balances | — | Date |
| HR-R05 | Payroll register | Earnings and deductions | Month |
| HR-R06 | Salary cost by department (USALI payroll schedule data / FTE) | — | Month |
| HR-R07 | Statutory register (PF, ESI, PT, LWF) | — | Month |
| HR-R08 | Advances outstanding | — | Date |
| HR-R09 | Document expiry | — | Date |
| HR-R10 | Joiners and exits | — | Period |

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

1. **`docs/HR_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/HR_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/HR_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/HR_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The HR & Payroll Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/HR_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| HR-01 | HR Dashboard | Main screen | hr-and-payroll/hr-01-hr-dashboard.html | Not started |  |
| HR-02 | Employees | Main screen | hr-and-payroll/hr-02-employees.html | Not started |  |
| HR-03 | Employee Profile | Main screen | hr-and-payroll/hr-03-employee-profile.html | Not started |  |
| HR-03-1 | Personal tab | Sub-screen | hr-and-payroll/hr-03-employee-profile.html#hr-03-1 | Not started |  |
| HR-03-2 | Identity & statutory tab | Sub-screen | hr-and-payroll/hr-03-employee-profile.html#hr-03-2 | Not started |  |
| HR-03-3 | Job tab | Sub-screen | hr-and-payroll/hr-03-employee-profile.html#hr-03-3 | Not started |  |
| HR-03-4 | Pay tab | Sub-screen | hr-and-payroll/hr-03-employee-profile.html#hr-03-4 | Not started |  |
| HR-03-5 | Documents tab | Sub-screen | hr-and-payroll/hr-03-employee-profile.html#hr-03-5 | Not started |  |
| HR-P01 | Salary Revision | Pop-up | hr-and-payroll/hr-03-employee-profile.html#hr-p01 | Not started |  |
| HR-P02 | Job Change | Pop-up | hr-and-payroll/hr-03-employee-profile.html#hr-p02 | Not started |  |
| HR-04 | Joining & Exit | Main screen | hr-and-payroll/hr-04-joining-and-exit.html | Not started |  |
| HR-05 | Duty Roster | Main screen | hr-and-payroll/hr-05-duty-roster.html | Not started |  |
| HR-06 | Attendance | Main screen | hr-and-payroll/hr-06-attendance.html | Not started |  |
| HR-P03 | Attendance Regularisation | Pop-up | hr-and-payroll/hr-06-attendance.html#hr-p03 | Not started |  |
| HR-P04 | Overtime Approval | Pop-up | hr-and-payroll/hr-06-attendance.html#hr-p04 | Not started |  |
| HR-07 | Leave | Main screen | hr-and-payroll/hr-07-leave.html | Not started |  |
| HR-08 | Advances & Loans | Main screen | hr-and-payroll/hr-08-advances-and-loans.html | Not started |  |
| HR-09 | Payroll Run | Main screen | hr-and-payroll/hr-09-payroll-run.html | Not started |  |
| HR-10 | Statutory | Main screen | hr-and-payroll/hr-10-statutory.html | Not started |  |
| HR-11 | Employee Self-service | Main screen | hr-and-payroll/hr-11-employee-self-service.html | Not started |  |
| HR-12 | HR Reports | Main screen | hr-and-payroll/hr-12-hr-reports.html | Not started |  |
| HR-X01 | Attendance import | Background process |  | Not started |  |
| HR-X02 | Payroll engine | Background process |  | Not started |  |
| HR-X03 | Leave accrual | Background process |  | Not started |  |
| HR-X04 | Document expiry monitor | Background process |  | Not started |  |
| HR-X05 | Payroll journal poster | Background process |  | Not started |  |
| HR-X06 | Login sync | Background process |  | Not started |  |
| HR-O01 | Payslip | Output / report | hr-and-payroll/print/hr-o01-payslip.html | Not started |  |
| HR-O02 | Bank salary file | Output / report | hr-and-payroll/print/hr-o02-bank-salary-file.html | Not started |  |
| HR-O03 | Letters | Output / report | hr-and-payroll/print/hr-o03-letters.html | Not started |  |
| HR-O04 | Statutory files | Output / report | hr-and-payroll/print/hr-o04-statutory-files.html | Not started |  |
| HR-O05 | Form 16 data | Output / report | hr-and-payroll/print/hr-o05-form-16-data.html | Not started |  |
| HR-R01 | Headcount and attrition | Output / report | hr-and-payroll/print/hr-r01-headcount-and-attrition.html | Not started |  |
| HR-R02 | Attendance and absenteeism | Output / report | hr-and-payroll/print/hr-r02-attendance-and-absenteeism.html | Not started |  |
| HR-R03 | Overtime | Output / report | hr-and-payroll/print/hr-r03-overtime.html | Not started |  |
| HR-R04 | Leave balances | Output / report | hr-and-payroll/print/hr-r04-leave-balances.html | Not started |  |
| HR-R05 | Payroll register | Output / report | hr-and-payroll/print/hr-r05-payroll-register.html | Not started |  |
| HR-R06 | Salary cost by department (USALI payroll schedule data / FTE) | Output / report | hr-and-payroll/print/hr-r06-salary-cost-by-department-usali-payroll-schedule-data-fte.html | Not started |  |
| HR-R07 | Statutory register (PF, ESI, PT, LWF) | Output / report | hr-and-payroll/print/hr-r07-statutory-register-pf-esi-pt-lwf.html | Not started |  |
| HR-R08 | Advances outstanding | Output / report | hr-and-payroll/print/hr-r08-advances-outstanding.html | Not started |  |
| HR-R09 | Document expiry | Output / report | hr-and-payroll/print/hr-r09-document-expiry.html | Not started |  |
| HR-R10 | Joiners and exits | Output / report | hr-and-payroll/print/hr-r10-joiners-and-exits.html | Not started |  |
