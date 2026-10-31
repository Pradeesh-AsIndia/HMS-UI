# Owner App & Multi-property Module (OW) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `OW-01_Owner_App_and_Multi-property_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `OW-02_Owner_App_and_Multi-property_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `OW-03_Owner_App_and_Multi-property_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Owner App & Multi-property Setup (OWS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Owner App & Multi-property Module** – 9 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 4 background processes and 6 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Owner App & Multi-property module: the owner's mobile app (and web view) with live KPIs, revenue, bookings on the books, collections, outstanding and cash, approvals above GM limits, the monthly owner pack, documents, and the group (portfolio) view across several hotels with comparisons and consolidated figures. It also covers the cross-property functions used by group management: property switcher, shared guest profiles and company accounts (where enabled), group-level reports and central rate overview.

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
4. Create **`docs/OW_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/OW_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Owner App & Multi-property Module build – HTML + CSS only, follow docs/OW_BUILD_INSTRUCTIONS.md and docs/OW_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/OW_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: GroupKPI / OwnerComment – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/OW_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `owner-app-and-multi-property/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="OW-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="ow-p01" data-code="OW-P01">`, opened by `href="#ow-p01"` (or from another page `page.html#ow-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `owner-app-and-multi-property/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Home | OW-01 | KPIs |
| Revenue | OW-02 | Revenue and statistics |
| On the Books | OW-03 | Forward business |
| Money | OW-04 | Collections, outstanding, cash |
| Approvals | OW-05 | Owner approvals |
| Alerts | OW-06 | Owner alerts |
| Owner Pack | OW-07 | Packs and documents |
| Portfolio | OW-08 | Group view |
| Group Reports | OW-09 | Consolidated reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AN-03 | OW-02 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Dashboards & Approvals (DA) | Owner approvals and alerts; same inbox routed to the owner level. |
| Analytics & Reports (AN) / MIS & Budgeting (MS) | Flash, manager's report, MIS pack. |
| Revenue Management (RV) | OTB and forecast. |
| Receivables, Payables & Banking (FN) | Collections, outstanding, cash. |
| Super Admin – Property Administration | Properties and shared-data settings. |
| Owner App & Multi-property Setup (OWS) | Owner access, groups, consolidation. |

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

##### OW-01 – Owner Home
- **File:** `owner-app-and-multi-property/ow-01-owner-home.html`
- **Type:** Mobile dashboard  ·  **In sidebar:** Yes – Owner App & Multi-property › Home  ·  **Mobile-first**
- **Purpose:** Today and month at a glance for one hotel or the group.
- **Used by:** Owner, Group Head
- **Opened from:** Menu: Home; OW-08
- **Leads to:** OW-02, OW-03, OW-04, OW-05
- **Specification:** Functional Specification section 5 › OW-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Property / group | Dropdown | M | Owner's properties or group | Last used |
| KPI cards | Display | A | Occupancy, ADR, RevPAR, total revenue, GOP MTD (after month close), collections today, outstanding > 60 days, cash | — |
| Trend | Display | A | 30-day occupancy and revenue sparkline | — |
| Pending approvals / alerts | Display | A | Counts | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap a card | Opens OW-02, OW-03 or OW-04 | OW-02, OW-03, OW-04 |
| Approvals | Opens OW-05 Owner Approvals | OW-05 |
| Switch property | Changes the selected hotel / group | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: KPI cards; Trend; Pending approvals / alerts |
| Writes | Saves: Property / group |
| Sends to | OW-02, OW-03, OW-04, OW-05 |

➡ **Run the Screen Gate (A5) for OW-01. Record evidence. Mark Done. Only then start the next screen.**

##### OW-02 – Revenue & Statistics
- **File:** `owner-app-and-multi-property/ow-02-revenue-and-statistics.html`
- **Type:** Mobile report  ·  **In sidebar:** Yes – Owner App & Multi-property › Revenue  ·  **Mobile-first**
- **Purpose:** Revenue and statistics for day, MTD and YTD vs budget and last year.
- **Used by:** Owner, Group Head
- **Opened from:** Menu: Revenue; OW-01
- **Leads to:** AN-03
- **Specification:** Functional Specification section 5 › OW-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lines | Display | A | Rooms, F&B, banquets, other; occupancy, ADR, RevPAR, covers, average check; vs budget and LY | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Flash report | Opens the latest AN-03 flash (PDF) | AN-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines |
| Writes | Nothing (view only) |
| Sends to | AN-03 |

➡ **Run the Screen Gate (A5) for OW-02. Record evidence. Mark Done. Only then start the next screen.**

##### OW-03 – Business on the Books
- **File:** `owner-app-and-multi-property/ow-03-business-on-the-books.html`
- **Type:** Mobile report  ·  **In sidebar:** Yes – Owner App & Multi-property › On the Books  ·  **Mobile-first**
- **Purpose:** Forward bookings for 30 / 90 days.
- **Used by:** Owner, Group Head
- **Opened from:** Menu: On the Books; OW-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| By month / week | Display | A | Rooms OTB, occupancy, revenue OTB vs budget and STLY; group and banquet business booked | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Change period | 30 / 60 / 90 days | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: By month / week |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for OW-03. Record evidence. Mark Done. Only then start the next screen.**

##### OW-04 – Money
- **File:** `owner-app-and-multi-property/ow-04-money.html`
- **Type:** Mobile report  ·  **In sidebar:** Yes – Owner App & Multi-property › Money  ·  **Mobile-first**
- **Purpose:** Collections, outstanding and cash.
- **Used by:** Owner, Group Finance
- **Opened from:** Menu: Money; OW-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Collections | Display | A | Today, MTD by mode | — |
| Outstanding | Display | A | City ledger ageing buckets, top 10 debtors | — |
| Cash and bank | Display | A | Balances by account; payments due this week | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Ageing detail | Shows debtor list | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Collections; Outstanding; Cash and bank |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for OW-04. Record evidence. Mark Done. Only then start the next screen.**

##### OW-05 – Owner Approvals
- **File:** `owner-app-and-multi-property/ow-05-owner-approvals.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Owner App & Multi-property › Approvals  ·  **Mobile-first**
- **Purpose:** Requests needing the owner's decision (above GM limits).
- **Used by:** Owner
- **Opened from:** Menu: Approvals; OW-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Request | Display | A | Same as DA-04: module, title, amount, reason, GM comment, attachments | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Approve / reject / ask | Decision recorded in DA; module completes the action | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Request |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for OW-05. Record evidence. Mark Done. Only then start the next screen.**

##### OW-06 – Owner Alerts
- **File:** `owner-app-and-multi-property/ow-06-owner-alerts.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Owner App & Multi-property › Alerts  ·  **Mobile-first**
- **Purpose:** Alerts chosen for the owner.
- **Used by:** Owner
- **Opened from:** Menu: Alerts
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alert | Display | A | e.g. daily revenue below 70% of budget, cash below threshold, major complaint, fire / safety incident, licence expiry, large write-off | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens detail / related report | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Alert |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for OW-06. Record evidence. Mark Done. Only then start the next screen.**

##### OW-07 – Owner Pack & Documents
- **File:** `owner-app-and-multi-property/ow-07-owner-pack-and-documents.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Owner App & Multi-property › Owner Pack  ·  **Mobile-first**
- **Purpose:** Monthly MIS packs and important documents.
- **Used by:** Owner, Group Head
- **Opened from:** Menu: Owner Pack
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Packs | Display | A | Monthly MIS pack (MS-08), budget book, audit reports | — |
| Documents | Display | A | Licences, insurance, contracts, valuation; expiry dates | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open / download | PDF | stays on screen (show after-state) |
| Comment | Owner comment sent to GM / FC | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Packs; Documents |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for OW-07. Record evidence. Mark Done. Only then start the next screen.**

##### OW-08 – Portfolio View
- **File:** `owner-app-and-multi-property/ow-08-portfolio-view.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Owner App & Multi-property › Portfolio  ·  **Mobile-first**
- **Purpose:** All hotels of the group side by side.
- **Used by:** Owner, Group Head, Group Finance
- **Opened from:** Menu: Portfolio
- **Leads to:** OW-01
- **Specification:** Functional Specification section 5 › OW-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Hotels | Display | A | Each hotel: occupancy, ADR, RevPAR, revenue, GOP %, collections, outstanding vs budget | — |
| Ranking | Display | A | Sort by any KPI; traffic-light vs budget | — |
| Consolidated totals | Display | A | Group totals and weighted averages | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open hotel | Switches to that hotel (OW-01) | OW-01 |
| Export | PDF / Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Hotels; Ranking; Consolidated totals |
| Writes | Nothing (view only) |
| Sends to | OW-01 |

➡ **Run the Screen Gate (A5) for OW-08. Record evidence. Mark Done. Only then start the next screen.**

##### OW-09 – Group Reports
- **File:** `owner-app-and-multi-property/ow-09-group-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Owner App & Multi-property › Group Reports  ·  **Mobile-first**
- **Purpose:** Consolidated reports across properties.
- **Used by:** Group Head, Group Finance
- **Opened from:** Menu: Group Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › OW-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reports | Display | A | OW-R01 to OW-R05; filters by property, period | — |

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

➡ **Run the Screen Gate (A5) for OW-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Owner's daily and monthly view** – screen path: FD-21 → OW-X01 → OW-01 → OW-05 → OW-07
1. After each hotel's night audit, OW-X01 aggregates KPIs; the owner gets a push with the flash summary.
2. The owner checks OW-01 / OW-08, opens alerts and decides approvals routed above the GM's limit (OW-05).
3. Each month the MIS pack is published by the GM (MS-08) and appears in OW-07; the owner can comment.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Owner approval*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Waiting | With owner | DA-X01 | Approved, Rejected, Question asked |
| Question asked | Owner asked GM | Owner | Waiting (answered) |
| Approved / Rejected | Decided | Owner | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| OW-X01 | Group aggregator | Night audit of each property / hourly | Collects KPIs from each property into the group data set |
| OW-X02 | Currency and calendar alignment | Aggregation | Aligns business dates (and currency if any property uses another) |
| OW-X03 | Owner notifier | Approval / alert / pack | Push notifications to the owner app |
| OW-X04 | Shared profile sync (optional) | Profile change | Shares guest / company profiles across properties when enabled in OWS |

Build each output / report as a print-ready page in `owner-app-and-multi-property/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| OW-O01 | Portfolio summary | Group KPIs | PDF |
| OW-R01 | Group flash | All hotels yesterday | Date |
| OW-R02 | Group revenue and statistics | MTD / YTD vs budget | Period |
| OW-R03 | Group outstanding | By hotel and ageing | Date |
| OW-R04 | Group forward business | OTB by hotel | Next 90 days |
| OW-R05 | Group GOP | After month close | Month |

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

1. **`docs/OW_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/OW_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/OW_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/OW_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Owner App & Multi-property Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/OW_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| OW-01 | Owner Home | Main screen | owner-app-and-multi-property/ow-01-owner-home.html | Not started |  |
| OW-02 | Revenue & Statistics | Main screen | owner-app-and-multi-property/ow-02-revenue-and-statistics.html | Not started |  |
| OW-03 | Business on the Books | Main screen | owner-app-and-multi-property/ow-03-business-on-the-books.html | Not started |  |
| OW-04 | Money | Main screen | owner-app-and-multi-property/ow-04-money.html | Not started |  |
| OW-05 | Owner Approvals | Main screen | owner-app-and-multi-property/ow-05-owner-approvals.html | Not started |  |
| OW-06 | Owner Alerts | Main screen | owner-app-and-multi-property/ow-06-owner-alerts.html | Not started |  |
| OW-07 | Owner Pack & Documents | Main screen | owner-app-and-multi-property/ow-07-owner-pack-and-documents.html | Not started |  |
| OW-08 | Portfolio View | Main screen | owner-app-and-multi-property/ow-08-portfolio-view.html | Not started |  |
| OW-09 | Group Reports | Main screen | owner-app-and-multi-property/ow-09-group-reports.html | Not started |  |
| OW-X01 | Group aggregator | Background process |  | Not started |  |
| OW-X02 | Currency and calendar alignment | Background process |  | Not started |  |
| OW-X03 | Owner notifier | Background process |  | Not started |  |
| OW-X04 | Shared profile sync (optional) | Background process |  | Not started |  |
| OW-O01 | Portfolio summary | Output / report | owner-app-and-multi-property/print/ow-o01-portfolio-summary.html | Not started |  |
| OW-R01 | Group flash | Output / report | owner-app-and-multi-property/print/ow-r01-group-flash.html | Not started |  |
| OW-R02 | Group revenue and statistics | Output / report | owner-app-and-multi-property/print/ow-r02-group-revenue-and-statistics.html | Not started |  |
| OW-R03 | Group outstanding | Output / report | owner-app-and-multi-property/print/ow-r03-group-outstanding.html | Not started |  |
| OW-R04 | Group forward business | Output / report | owner-app-and-multi-property/print/ow-r04-group-forward-business.html | Not started |  |
| OW-R05 | Group GOP | Output / report | owner-app-and-multi-property/print/ow-r05-group-gop.html | Not started |  |
