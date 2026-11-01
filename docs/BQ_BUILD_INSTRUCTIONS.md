# Banquets & Events Module (BQ) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `BQ-01_Banquets_and_Events_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `BQ-02_Banquets_and_Events_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `BQ-03_Banquets_and_Events_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Banquets & Events Setup (BQS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Banquets & Events Module** – 9 main screens, 6 sub-screens (tabs / steps / panels), 5 pop-up windows, and static result states for 5 background processes and 13 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Banquets & Events module: banquet enquiries and proposals, event bookings with function space, menus and packages, the venue calendar with tentative and definite holds, contracts and advance payments, the banquet event order (BEO / function prospectus) sent to every department, guaranteed numbers, changes after confirmation, event-day operations, banquet billing with GST, cancellations, and banquet analysis. Room blocks for wedding or conference guests are linked to Reservation groups.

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
4. Create **`docs/BQ_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/BQ_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Banquets & Events Module build – HTML + CSS only, follow docs/BQ_BUILD_INSTRUCTIONS.md and docs/BQ_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/BQ_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Event / Function, BEO / Charge / PaymentSchedule / Receipt / Invoice – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/BQ_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `banquets-and-events/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="BQ-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="bq-p01" data-code="BQ-P01">`, opened by `href="#bq-p01"` (or from another page `page.html#bq-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `banquets-and-events/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | BQ-01 | Pipeline, today's events, payments due |
| Enquiries | BQ-02 | Enquiry list; BQ-P01 |
| Diary | BQ-03 | Venue calendar |
| Bookings | BQ-04 | Events; BQ-05 booking |
| BEO | BQ-06 | Banquet event orders |
| Event Day | BQ-07 | Event-day sheet |
| Billing | BQ-08 | Banquet billing |
| Reports | BQ-09 | Analysis |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| FD-17 | BQ-08 |
| FD-X22 | BQ-08 |
| KT-06 | BQ-06 |
| RS-14 | BQ-05 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Reservation (RS) | Room blocks for event guests (RS-14 Group Reservation) linked to the event. |
| Kitchen Display (KT) | Banquet production list (KT-06) from BEO menus. |
| Engineering (MT), Housekeeping (HK) | BEO instructions for AV, power, set-up, cleaning. |
| Front Desk / Accounts | Advance receipts, invoice, city ledger transfer (FD-17 / FN). |
| Banquets & Events Setup (BQS) | Venues, set-ups, menus, packages, rental rates, policies, templates. |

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

##### BQ-01 – Banquet Dashboard
- **File:** `banquets-and-events/bq-01-banquet-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Banquets & Events › Dashboard
- **Purpose:** Pipeline and today's events.
- **Used by:** Banquet Manager, Sales, GM
- **Opened from:** Menu: Dashboard
- **Leads to:** BQ-05, BQ-P01, BQ-03
- **Specification:** Functional Specification section 5 › BQ-01 – build every line.

| Item | What it shows / does |
|---|---|
| Pipeline | Enquiries, proposals, tentative, definite by month (value and covers) |
| Today / this week | Events with venue, time, pax, BEO status |
| Options expiring | Tentative holds ending in 3 days |
| Payments due | Advances due / overdue |
| Guarantees due | Events needing final numbers |
| Venue occupancy | % of venue-sessions sold this month |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open event | Opens BQ-05 Event Booking | BQ-05 |
| New enquiry | Opens BQ-P01 Enquiry Entry | BQ-P01 |
| Diary | Opens BQ-03 Venue Diary | BQ-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Pipeline; Today / this week; Options expiring; Payments due; Guarantees due; Venue occupancy |
| Writes | Nothing (view only) |
| Sends to | BQ-05, BQ-P01, BQ-03 |

➡ **Run the Screen Gate (A5) for BQ-01. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-02 – Enquiries
- **File:** `banquets-and-events/bq-02-enquiries.html`
- **Type:** List  ·  **In sidebar:** Yes – Banquets & Events › Enquiries
- **Purpose:** Banquet enquiries with follow-ups.
- **Used by:** Banquet Sales Executive, Banquet Manager
- **Opened from:** Menu: Enquiries
- **Leads to:** BQ-P01, BQ-P02, BQ-05
- **Specification:** Functional Specification section 5 › BQ-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Enquiry no. / date / client / event type / date wanted / pax / budget / owner / status / follow-up date | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New enquiry | Opens BQ-P01 Enquiry Entry | BQ-P01 |
| Create proposal | Opens BQ-P02 Proposal | BQ-P02 |
| Convert to booking | Opens BQ-05 Event Booking pre-filled | BQ-05 |
| Mark lost | Records lost reason (price, date not available, venue, competitor) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| BQ-P01 | Enquiry Entry | Pop-up | Record an enquiry |
| BQ-P02 | Proposal | Pop-up | Build and send a quotation |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Enquiry no. / date / client / event type / date wanted / pax / budget / owner / status / follow-up date |
| Writes | Nothing (view only) |
| Sends to | BQ-P01, BQ-P02, BQ-05 |

**Pop-up BQ-P01 – Enquiry Entry** (build as a `:target` modal inside `banquets-and-events/bq-02-enquiries.html`; also opened from BQ-01). Record a banquet enquiry.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Client type | Radio | M | Company, Individual, Agency | Individual |
| Client / contact / phone / email | Lookup / Text | M | Company accounts from RS-19 or new | — |
| Event type | Dropdown | M | Wedding, Reception, Engagement, Birthday, Conference, Seminar, Product launch, Get-together, Exhibition, Social | — |
| Preferred dates / alternate dates | Date | M | — | — |
| Expected pax / budget per head | Number / Currency | M | — | — |
| Venue preference / set-up | Lookup | O | BQS venues | — |
| Rooms needed | Toggle + Number | O | Creates a link to a Reservation group | — |
| Source | Dropdown | M | Walk-in, Phone, Website, Agent, Repeat client, Referral | — |
| Follow-up date / owner | Date / Lookup | M | — | +2 days |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the enquiry; follow-up reminder set | closes / returns to the page with after-state |
| Check availability | Opens BQ-03 Venue Diary for the dates | BQ-03 |

**Pop-up BQ-P02 – Proposal** (build as a `:target` modal inside `banquets-and-events/bq-02-enquiries.html`). Build and send a quotation.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Venue / session / set-up | Lookup | M | Availability checked | — |
| Package or menu | Lookup | M | BQS packages (veg / non-veg, per plate) or à la carte menu | — |
| Pax | Number | M | — | — |
| Rental / per-plate price | Currency | A | From BQS; discount within limit | — |
| Extras | Grid | O | Decor, stage, DJ, AV (projector, mic), photography, valet, flowers, cake | — |
| Taxes | Display | A | GST on banquet services per Tax Setup (to confirm) | — |
| Validity | Date | M | — | +7 days |
| Template | Dropdown | M | BQS proposal template | — |

| Button | What happens | Goes to |
|---|---|---|
| Save and send | Generates BQ-O01 Proposal PDF; sends by email / WhatsApp; status Proposal sent | BQ-O01 |

➡ **Run the Screen Gate (A5) for BQ-02. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-03 – Venue Diary
- **File:** `banquets-and-events/bq-03-venue-diary.html`
- **Type:** Calendar  ·  **In sidebar:** Yes – Banquets & Events › Diary
- **Purpose:** Calendar of venues by session with holds and events; conflict checks.
- **Used by:** Banquet Sales, Banquet Manager, GM (view)
- **Opened from:** Menu: Diary; BQ-01, BQ-P01
- **Leads to:** BQ-05, BQ-P03
- **Layout:** Rows = venues (and combinable halls); columns = days; cells split by session (breakfast, lunch, hi-tea, dinner) coloured by status.
- **Specification:** Functional Specification section 5 › BQ-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Venue / date / session | Display | A | — | — |
| Status | Display | A | Free, Tentative, First option, Second option, Definite, Set-up / breakdown block, Maintenance block | — |
| Event / pax / owner | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Click free cell | Opens BQ-05 Event Booking with venue, date and session | BQ-05 |
| Click event | Opens BQ-05 for the event | BQ-05 |
| Block venue | Opens BQ-P03 Venue Block | BQ-P03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| BQ-P03 | Venue Block | Pop-up | Block a venue for maintenance or internal use |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Venue / date / session; Status; Event / pax / owner |
| Writes | Nothing (view only) |
| Sends to | BQ-05, BQ-P03 |

**Pop-up BQ-P03 – Venue Block** (build as a `:target` modal inside `banquets-and-events/bq-03-venue-diary.html`). Block a venue for maintenance or internal use.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Venue / from / to | Lookup / Date-time | M | No definite event in the period | — |
| Reason | Dropdown | M | Maintenance, Renovation, Internal event, Hold for VIP | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the record | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for BQ-03. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-04 – Event Bookings
- **File:** `banquets-and-events/bq-04-event-bookings.html`
- **Type:** List  ·  **In sidebar:** Yes – Banquets & Events › Bookings
- **Purpose:** All events with status, value and payments.
- **Used by:** Banquet Sales, Banquet Manager, Accounts
- **Opened from:** Menu: Bookings
- **Leads to:** BQ-05
- **Specification:** Functional Specification section 5 › BQ-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Event no. / name / client / dates / venues / pax / value / advance received / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens BQ-05 Event Booking | BQ-05 |
| New | Opens BQ-05 Event Booking | BQ-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Event no. / name / client / dates / venues / pax / value / advance received / status |
| Writes | Nothing (view only) |
| Sends to | BQ-05 |

➡ **Run the Screen Gate (A5) for BQ-04. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-05 – Event Booking
- **File:** `banquets-and-events/bq-05-event-booking.html` (+ one page per linked tab / step)
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** The event with its functions, contract, payments, room block and documents.
- **Used by:** Banquet Sales Executive, Banquet Manager
- **Opened from:** BQ-01, BQ-02, BQ-03, BQ-04
- **Leads to:** BQ-P04, BQ-06, RS-14, BQ-O02, BQ-P05, BQ-05-1, BQ-05-2, BQ-05-3, BQ-05-4, BQ-05-5, BQ-05-6
- **Layout:** Header (event, client, status); tabs: Functions, Menus & extras, Charges & payments, Rooms, Contract & documents, Changes log.
- **Specification:** Functional Specification section 5 › BQ-05 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Event no. | Auto | A | EVT-YYYY-nnnn | Generated |
| Event name / type | Text / Dropdown | M | e.g. “Arun & Meera Wedding Reception” | — |
| Client / billing account | Lookup | M | Individual or company (city ledger account if credit allowed) | — |
| Contact persons | Grid | M | Name, phone, role (bride's father, HR manager) | — |
| Status | Dropdown | M | Tentative, First option, Second option, Definite, Completed, Billed, Cancelled, Lost | Tentative |
| Option expiry | Date | C | Required for Tentative / options | +7 days |
| Sales owner | Lookup | M | — | Current user |

*Functions (one line per function) – tab BQ-05-1*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Function | Text | M | e.g. Haldi, Lunch, Reception dinner, Conference day 1 | — |
| Date / start / end | Date / Time | M | Venue free (conflict check incl. set-up and breakdown time) | — |
| Venue / set-up style | Lookup | M | Venue capacity for the set-up (theatre, classroom, U-shape, banquet rounds, cocktail, cluster) | — |
| Expected / guaranteed / set pax | Number | M | Guaranteed fixed by cut-off; set = guaranteed + over-set % | — |

*Menus & extras – tab BQ-05-2*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Menu / package | Lookup | M | Per function | — |
| Menu selections | Grid | C | Dishes chosen within package rules (e.g. 2 starters, 3 mains) | — |
| Beverages | Lookup | O | Soft beverage / bar package; liquor only with licence and permit | — |
| Extras | Grid | O | Item, quantity, rate, supplier (in-house / outside vendor) | — |

*Charges & payments – tab BQ-05-3*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Charges | Display | A | Per-plate × guaranteed (or actual if higher), rental, extras, discounts, tax | Calculated |
| Discount | Number | C | Within role limit; above needs approval | — |
| Payment schedule | Grid | M | % or amount with due dates (e.g. 25% on booking, 50% 30 days before, balance 7 days before) | From BQS |
| Receipts | Display | A | Advances received (receipt no., mode, date) | — |

*Rooms – tab BQ-05-4*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room block | Display / Link | O | Linked Reservation group (RS-14) with rooms and rates | — |

*Contract & documents – tab BQ-05-5*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Terms | Display | A | From BQS policy (cancellation, minimum guarantee, outside vendors, music time limit, damages) | — |
| Signed contract | File | C | Required to make Definite (setting) | — |
| Documents | File | O | Floor plans, ID of client, licences (liquor permit, music licence) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; holds venue as per status; conflict check | stays on screen (show after-state) |
| Make definite | Checks signed contract and first advance; status Definite; diary updated | stays on screen (show after-state) |
| Record advance | Opens BQ-P04 Advance Receipt | BQ-P04 |
| Create BEO | Opens BQ-06 Banquet Event Orders for the event (generates BEO per function) | BQ-06 |
| Room block | Opens RS-14 Group Reservation linked to the event | RS-14 |
| Send contract | Generates BQ-O02 Contract PDF and sends for e-signature / print | BQ-O02 |
| Cancel event | Opens BQ-P05 Cancellation | BQ-P05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| BQ-05-1 | Functions tab | Tab | Functions of the event |
| BQ-05-2 | Menus & extras tab | Tab | Menus and extras |
| BQ-05-3 | Charges & payments tab | Tab | Charges, schedule, receipts |
| BQ-05-4 | Rooms tab | Tab | Linked room block |
| BQ-05-5 | Contract & documents tab | Tab | Terms and files |
| BQ-05-6 | Changes log tab | Tab | Every change after Definite |
| BQ-P04 | Advance Receipt | Pop-up | Record an advance payment |
| BQ-P05 | Cancellation | Pop-up | Cancel an event with charges |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Venues, menus, packages, rates, policies (BQS), accounts (RS-19) |
| Writes | Event, functions, menus, charges, payments, documents |
| Sends to | BQ-03, BQ-06, RS-14, FN |

**Pop-up BQ-P04 – Advance Receipt** (build as a `:target` modal inside `banquets-and-events/bq-05-event-booking.html`). Record an advance for an event.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Amount / mode / reference | Currency / Dropdown / Text | M | Cash, card, UPI, bank transfer, cheque | — |
| Receipt | Auto | A | Advance receipt with GST on advance as applicable (FD-O16 format) | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Records the receipt; advance ledger updated (FD-35 / FN); receipt sent to client | FD-35 |

**Pop-up BQ-P05 – Cancellation** (build as a `:target` modal inside `banquets-and-events/bq-05-event-booking.html`). Cancel an event and calculate charges.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reason | Dropdown | M | Client cancelled, Date changed (moved), Non-payment, Hotel cancelled | — |
| Cancellation charge | Display | A | From BQS policy by days before event | — |
| Waive / reduce | Currency | C | Approval needed | — |
| Refund | Display | A | Advance − charge | — |

| Button | What happens | Goes to |
|---|---|---|
| Cancel event | Releases venues and room block; charge invoiced; refund request to Accounts | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for BQ-05. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-06 – Banquet Event Orders
- **File:** `banquets-and-events/bq-06-banquet-event-orders.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Banquets & Events › BEO
- **Purpose:** BEO per function: everything every department must do, with versions and change notices.
- **Used by:** Banquet Manager, Sales; read by all departments
- **Opened from:** Menu: BEO; BQ-05
- **Leads to:** KT-06, BQ-O04, BQ-O03
- **Specification:** Functional Specification section 5 › BQ-06 – build every line.

*BEO header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| BEO no. / version | Auto | A | BEO-EVTnnnn-01, version 1, 2… | — |
| Event / function / date / time / venue / set-up | Display | A | From booking | — |
| Contact on the day | Display | A | — | — |
| Pax: expected / guaranteed / set | Display | A | — | — |

*Department sections*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Kitchen | Text | M | Menu with quantities, service style (buffet / plated), timings, special meals (Jain, vegan, child), allergies | — |
| F&B service | Text | M | Staff count, service timings, beverage service, cake cutting | — |
| Housekeeping | Text | O | Venue cleaning, washrooms, linen colours, flowers | — |
| Engineering / AV | Text | O | Power load, generator back-up, projector, mics, lights, AC timings | — |
| Front office / security | Text | O | Signage, guest list, parking, valet, VIP arrivals, crowd control | — |
| Billing | Text | M | Bill to, extras approved on the day, payment terms | — |
| Outside vendors | Text | O | Decorator, DJ, photographer: entry times, contact | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Issue BEO | Status Issued; sent to department heads (in-app + email); kitchen production updated (KT-06) | KT-06 |
| Revise | New version; changes highlighted; change notice sent (BQ-O04) | BQ-O04 |
| Acknowledge | Each department head acknowledges | stays on screen (show after-state) |
| Print | Prints BQ-O03 BEO | BQ-O03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Event / function / date / time / venue / set-up; Contact on the day; Pax: expected / guaranteed / set |
| Writes | Saves: Kitchen; F&B service; Housekeeping; Engineering / AV; Front office / security; Billing; Outside vendors |
| Sends to | KT-06, BQ-O04, BQ-O03 |

➡ **Run the Screen Gate (A5) for BQ-06. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-07 – Event-day Sheet
- **File:** `banquets-and-events/bq-07-event-day-sheet.html`
- **Type:** Form (Mobile)  ·  **In sidebar:** Yes – Banquets & Events › Event Day  ·  **Mobile-first**
- **Purpose:** On the day: set-up check, actual pax, extras, incidents.
- **Used by:** Banquet Operations Manager, Captain
- **Opened from:** Menu: Event Day
- **Leads to:** BQ-08
- **Specification:** Functional Specification section 5 › BQ-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Set-up checklist | Checkbox | M | Set-up as per BEO, AV tested, washrooms ready, signage | — |
| Actual pax (by count / plates) | Number | M | Billing uses higher of actual and guaranteed | — |
| Extras added | Grid | O | Item, quantity, approved by client signature | — |
| Incidents | Text | O | Damage, complaint, accident | — |
| Client sign-off | Signature | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Close function | Sends actual pax and extras to billing (BQ-08); status Completed | BQ-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Set-up checklist; Actual pax (by count / plates); Extras added; Incidents; Client sign-off |
| Sends to | BQ-08 |

➡ **Run the Screen Gate (A5) for BQ-07. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-08 – Banquet Billing
- **File:** `banquets-and-events/bq-08-banquet-billing.html`
- **Type:** Form  ·  **In sidebar:** Yes – Banquets & Events › Billing
- **Purpose:** Final bill for the event with advance adjustment and settlement or transfer to city ledger.
- **Used by:** Banquet Manager, Accounts / Cashier
- **Opened from:** Menu: Billing; BQ-07
- **Leads to:** BQ-O05, FD-X22, FD-17
- **Specification:** Functional Specification section 5 › BQ-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lines | Display | A | Per function: pax billed, per-plate, rental, beverages, extras, discounts | — |
| Tax | Display | A | GST per Tax Setup (CGST / SGST / IGST for out-of-state companies) | — |
| Advances adjusted | Display | A | Receipts and GST on advance adjusted | — |
| Balance | Display | A | — | — |
| Bill to | Radio | M | Client (pay now), Company (city ledger transfer), Split | Client |
| GSTIN / place of supply | Text / Dropdown | C | B2B invoice; e-invoice when the hotel's turnover requires (IRN / QR) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Generate invoice | Creates the GST invoice (BQ-O05) in the banquet series; e-invoice via FD-X22 when applicable | BQ-O05, FD-X22 |
| Settle | Opens payment entry (cash, card, UPI, bank) | stays on screen (show after-state) |
| Transfer to city ledger | Sends the balance to Receivables (FN) as with FD-17 | FD-17 |
| Credit note | For corrections after invoicing (approval) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lines; Tax; Advances adjusted; Balance |
| Writes | Saves: Bill to; GSTIN / place of supply |
| Sends to | BQ-O05, FD-X22, FD-17 |

➡ **Run the Screen Gate (A5) for BQ-08. Record evidence. Mark Done. Only then start the next screen.**

##### BQ-09 – Banquet Reports
- **File:** `banquets-and-events/bq-09-banquet-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Banquets & Events › Reports
- **Purpose:** Banquet analysis.
- **Used by:** Banquet Manager, GM, Accounts
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQ-09 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | BQ-R01 to BQ-R08 |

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

➡ **Run the Screen Gate (A5) for BQ-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Enquiry to definite booking** – screen path: BQ-P01 → BQ-03 → BQ-P02 → BQ-05 → BQ-P04 → RS-14
1. The sales executive records the enquiry (BQ-P01) and checks the venue diary (BQ-03).
2. A proposal with venue, package and extras is sent (BQ-P02); follow-ups are reminded.
3. On acceptance the event is created as Tentative with an option date (BQ-05); BQ-X01 holds the venue.
4. The contract is sent and signed; the first advance is received (BQ-P04); the event becomes Definite.
5. Rooms for guests are blocked through a linked Reservation group (RS-14).

**F2. BEO and event day** – screen path: BQ-06 → BQ-X05 → KT-06 → BQ-07
1. Menus are confirmed with the chef; the BEO per function is issued to all departments (BQ-06); department heads acknowledge.
2. Guaranteed pax are fixed at the cut-off (BQ-X04); changes after issue create new BEO versions with change notices.
3. The kitchen production list (KT-06) is built from the BEO.
4. On the day the operations manager checks set-up, counts actual pax and records extras signed by the client (BQ-07).

**F3. Billing** – screen path: BQ-07 → BQ-08 → FN
1. After the function, billing takes the higher of guaranteed and actual pax, adds extras, and adjusts advances (BQ-08).
2. The GST invoice is generated; companies with credit are transferred to the city ledger; others settle.
3. Overpaid advances are refunded through Accounts.

**F4. Cancellation** – screen path: BQ-05 → BQ-P05 → DA-03 → FN
1. The client cancels; BQ-P05 calculates the charge from the policy by days before the event.
2. Waivers need approval; venues and room blocks are released; charge invoiced and refund processed.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Event*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Enquiry | Request recorded | Sales | Proposal sent, Lost |
| Proposal sent | Quotation sent | Sales | Tentative, Lost |
| Tentative / Option | Venue held until option date | Sales | Definite, Released, Lost |
| Definite | Contract and advance received | Banquet Manager | Completed, Cancelled |
| Completed | Event done | Operations | Billed |
| Billed | Invoice issued | Accounts | — |
| Lost / Cancelled | No business / cancelled with charges | Sales / Manager | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| BQ-X01 | Venue conflict checker | Save / status change | Prevents double booking of a venue incl. set-up and breakdown times and combined halls |
| BQ-X02 | Option expiry | Daily | Releases expired tentative holds; reminds owner 2 days before |
| BQ-X03 | Payment schedule reminder | Daily | Reminds owner and client before / after due dates |
| BQ-X04 | Guarantee cut-off | Daily | Asks for guaranteed pax N days before (BQS); locks guaranteed number after cut-off |
| BQ-X05 | BEO distributor | Issue / revise | Sends BEO and change notices to departments; tracks acknowledgements |

Build each output / report as a print-ready page in `banquets-and-events/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| BQ-O01 | Proposal / quotation | Venue, menu, prices, terms | PDF / email / WhatsApp |
| BQ-O02 | Contract | Event details, charges, schedule, terms, signatures | PDF |
| BQ-O03 | Banquet event order (BEO) | Department instructions | Print / PDF |
| BQ-O04 | BEO change notice | Changes since last version | In-app / email |
| BQ-O05 | Banquet GST invoice | Final bill | PDF / e-invoice |
| BQ-R01 | Banquet revenue | By month, event type, venue; F&B vs rental vs extras | Period |
| BQ-R02 | Pipeline and conversion | Enquiries → proposals → definite; lost reasons | Period |
| BQ-R03 | Venue utilisation | Sessions sold per venue | Period |
| BQ-R04 | Covers and average spend | Pax and per-head revenue | Period |
| BQ-R05 | Advances and outstanding | Received, due, overdue | Date |
| BQ-R06 | Events this week / BEO status | Issued, acknowledged | Week |
| BQ-R07 | Cancellations | Charges, refunds | Period |
| BQ-R08 | Sales executive performance | Bookings, value | Period |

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

1. **`docs/BQ_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/BQ_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/BQ_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/BQ_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Banquets & Events Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/BQ_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| BQ-01 | Banquet Dashboard | Main screen | banquets-and-events/bq-01-banquet-dashboard.html | Not started |  |
| BQ-02 | Enquiries | Main screen | banquets-and-events/bq-02-enquiries.html | Not started |  |
| BQ-P01 | Enquiry Entry | Pop-up | banquets-and-events/bq-02-enquiries.html#bq-p01 | Not started |  |
| BQ-P02 | Proposal | Pop-up | banquets-and-events/bq-02-enquiries.html#bq-p02 | Not started |  |
| BQ-03 | Venue Diary | Main screen | banquets-and-events/bq-03-venue-diary.html | Not started |  |
| BQ-P03 | Venue Block | Pop-up | banquets-and-events/bq-03-venue-diary.html#bq-p03 | Not started |  |
| BQ-04 | Event Bookings | Main screen | banquets-and-events/bq-04-event-bookings.html | Not started |  |
| BQ-05 | Event Booking | Main screen | banquets-and-events/bq-05-event-booking.html | Not started |  |
| BQ-05-1 | Functions tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-1 | Not started |  |
| BQ-05-2 | Menus & extras tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-2 | Not started |  |
| BQ-05-3 | Charges & payments tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-3 | Not started |  |
| BQ-05-4 | Rooms tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-4 | Not started |  |
| BQ-05-5 | Contract & documents tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-5 | Not started |  |
| BQ-05-6 | Changes log tab | Sub-screen | banquets-and-events/bq-05-event-booking.html#bq-05-6 | Not started |  |
| BQ-P04 | Advance Receipt | Pop-up | banquets-and-events/bq-05-event-booking.html#bq-p04 | Not started |  |
| BQ-P05 | Cancellation | Pop-up | banquets-and-events/bq-05-event-booking.html#bq-p05 | Not started |  |
| BQ-06 | Banquet Event Orders | Main screen | banquets-and-events/bq-06-banquet-event-orders.html | Not started |  |
| BQ-07 | Event-day Sheet | Main screen | banquets-and-events/bq-07-event-day-sheet.html | Not started |  |
| BQ-08 | Banquet Billing | Main screen | banquets-and-events/bq-08-banquet-billing.html | Not started |  |
| BQ-09 | Banquet Reports | Main screen | banquets-and-events/bq-09-banquet-reports.html | Not started |  |
| BQ-X01 | Venue conflict checker | Background process |  | Not started |  |
| BQ-X02 | Option expiry | Background process |  | Not started |  |
| BQ-X03 | Payment schedule reminder | Background process |  | Not started |  |
| BQ-X04 | Guarantee cut-off | Background process |  | Not started |  |
| BQ-X05 | BEO distributor | Background process |  | Not started |  |
| BQ-O01 | Proposal / quotation | Output / report | banquets-and-events/print/bq-o01-proposal-quotation.html | Not started |  |
| BQ-O02 | Contract | Output / report | banquets-and-events/print/bq-o02-contract.html | Not started |  |
| BQ-O03 | Banquet event order (BEO) | Output / report | banquets-and-events/print/bq-o03-banquet-event-order-beo.html | Not started |  |
| BQ-O04 | BEO change notice | Output / report | banquets-and-events/print/bq-o04-beo-change-notice.html | Not started |  |
| BQ-O05 | Banquet GST invoice | Output / report | banquets-and-events/print/bq-o05-banquet-gst-invoice.html | Not started |  |
| BQ-R01 | Banquet revenue | Output / report | banquets-and-events/print/bq-r01-banquet-revenue.html | Not started |  |
| BQ-R02 | Pipeline and conversion | Output / report | banquets-and-events/print/bq-r02-pipeline-and-conversion.html | Not started |  |
| BQ-R03 | Venue utilisation | Output / report | banquets-and-events/print/bq-r03-venue-utilisation.html | Not started |  |
| BQ-R04 | Covers and average spend | Output / report | banquets-and-events/print/bq-r04-covers-and-average-spend.html | Not started |  |
| BQ-R05 | Advances and outstanding | Output / report | banquets-and-events/print/bq-r05-advances-and-outstanding.html | Not started |  |
| BQ-R06 | Events this week / BEO status | Output / report | banquets-and-events/print/bq-r06-events-this-week-beo-status.html | Not started |  |
| BQ-R07 | Cancellations | Output / report | banquets-and-events/print/bq-r07-cancellations.html | Not started |  |
| BQ-R08 | Sales executive performance | Output / report | banquets-and-events/print/bq-r08-sales-executive-performance.html | Not started |  |
