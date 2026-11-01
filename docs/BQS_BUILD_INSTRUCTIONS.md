# Banquets & Events Setup (BQS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `BQS-01_Banquets_and_Events_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `BQS-02_Banquets_and_Events_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `BQS-03_Banquets_and_Events_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Banquets & Events Module (BQ)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Banquets & Events Setup** – 7 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 2 background processes and 1 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Banquets & Events Setup module: venues and combinable halls, set-up styles with capacities, sessions, rental rates, banquet menus and packages, extras and outside vendor charges, event types, payment schedules, guarantee and over-set rules, cancellation policies, contract and proposal templates, BEO department sections, numbering and tax mapping used by Banquets & Events (BQ).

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
4. Create **`docs/BQS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/BQS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Banquets & Events Setup build – HTML + CSS only, follow docs/BQS_BUILD_INSTRUCTIONS.md and docs/BQS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/BQS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Venue / Session / RentalRate / Package / Extra / Policy / Template – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/BQS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `banquets-and-events-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="BQS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="bqs-p01" data-code="BQS-P01">`, opened by `href="#bqs-p01"` (or from another page `page.html#bqs-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Venues | BQS-01 | Venues, set-ups, capacities |
| Sessions & Rates | BQS-02 | Sessions and rental rates |
| Menus & Packages | BQS-03 | Menus and packages |
| Extras | BQS-04 | Extras and vendor charges |
| Policies | BQS-05 | Payments, guarantee, cancellation |
| Templates | BQS-06 | Proposal, contract, BEO |
| Codes & Numbering | BQS-07 | Event types, lost reasons, numbering, tax |

For a setup module, the sidebar shows only **BQS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other BQS screen opens from its card on BQS-01. If the setup home in this module is not BQS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Banquets & Events (BQ) | Uses all settings. |
| Tax Setup / Front Desk Setup | Charge codes and tax. |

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

##### BQS-01 – Venues & Set-ups
- **File:** `banquets-and-events-setup/bqs-01-venues-and-set-ups.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Venues
- **Purpose:** Venues with capacities by set-up style.
- **Used by:** Banquet Manager
- **Opened from:** Menu: Venues
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Venue | Text | M | Halls, lawns, poolside, boardroom (names to confirm) | — |
| Area (sq ft) / floor | Number / Dropdown | O | — | — |
| Capacities | Grid | M | Theatre, Classroom, U-shape, Boardroom, Banquet rounds, Cocktail, Cluster | — |
| Combinable with | Multi-select | O | Combined halls block both parts | — |
| Set-up / breakdown buffer | Number (hours) | M | — | 2 / 1 |
| Photos / floor plan | File | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Venue; Area (sq ft) / floor; Capacities; Combinable with; Set-up / breakdown buffer; Photos / floor plan |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-01. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-02 – Sessions & Rental Rates
- **File:** `banquets-and-events-setup/bqs-02-sessions-and-rental-rates.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Sessions & Rates
- **Purpose:** Sessions and venue rental.
- **Used by:** Banquet Manager (edit), GM (approve)
- **Opened from:** Menu: Sessions & Rates
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Session | Text / Time | M | Breakfast 07:00–10:00, Lunch 12:00–16:00, Hi-tea 16:00–19:00, Dinner 19:00–23:00, Full day | — |
| Rental rate | Grid | M | Venue × session × day type (weekday / weekend / muhurtham dates) × season | — |
| Rental waived above | Number | O | Pax × per-plate above which rental is waived | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Session; Rental rate; Rental waived above |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-02. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-03 – Menus & Packages
- **File:** `banquets-and-events-setup/bqs-03-menus-and-packages.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Menus & Packages
- **Purpose:** Banquet menus and packages.
- **Used by:** Banquet Manager, Executive Chef
- **Opened from:** Menu: Menus & Packages
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Package | Text | M | Veg Silver / Gold / Platinum, Non-veg Silver / Gold / Platinum, Kerala Sadya, Conference full-day (2 tea breaks + lunch), Hi-tea | — |
| Per-plate price | Currency | M | Valid from / to | — |
| Choice rules | Grid | M | Course × number of choices (e.g. 2 soups, 3 starters, 4 mains, 2 desserts) | — |
| Dish list | Grid | M | Dishes per course (linked to recipes) | — |
| Minimum pax | Number | O | — | 50 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Package; Per-plate price; Choice rules; Dish list; Minimum pax |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-03. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-04 – Extras & Vendor Charges
- **File:** `banquets-and-events-setup/bqs-04-extras-and-vendor-charges.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Extras
- **Purpose:** Extras sold and outside vendor rules.
- **Used by:** Banquet Manager
- **Opened from:** Menu: Extras
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Extra | Text | M | Stage, backdrop, flower decor, DJ, LED wall, projector, mic, podium, photography, valet, cake, welcome drinks, live counter | — |
| Rate / unit | Currency / Text | M | — | — |
| In-house or vendor | Radio | M | — | — |
| Outside vendor fee | Currency | O | Charged when client brings own decorator / DJ | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Extra; Rate / unit; In-house or vendor; Outside vendor fee |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-04. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-05 – Policies
- **File:** `banquets-and-events-setup/bqs-05-policies.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Banquets & Events Setup › Policies
- **Purpose:** Payment schedule, guarantee and cancellation.
- **Used by:** Banquet Manager (edit), GM (approve)
- **Opened from:** Menu: Policies
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Payment schedule | Grid | M | % and due (on booking, days before event) | 25% / 50% at 30 d / 25% at 7 d |
| Definite requires | Multi-select | M | Signed contract, First advance | Both |
| Option period | Number (days) | M | — | 7 |
| Guarantee cut-off | Number (hours) | M | — | 72 |
| Over-set | Number (%) | M | — | 5 |
| Bill on | Radio | M | Higher of guaranteed and actual | Higher |
| Cancellation slabs | Grid | M | Days before event × charge % | > 60: 10%; 30–60: 50%; < 30: 100% |
| Music cut-off | Time | O | — | 22:00 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; approval required | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Payment schedule; Definite requires; Option period; Guarantee cut-off; Over-set; Bill on; Cancellation slabs; Music cut-off |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-05. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-06 – Templates
- **File:** `banquets-and-events-setup/bqs-06-templates.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Templates
- **Purpose:** Proposal, contract and BEO templates.
- **Used by:** Banquet Manager
- **Opened from:** Menu: Templates
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Proposal template | Template | M | Placeholders for client, venue, menu, prices, terms | — |
| Contract template | Template | M | Terms, signatures | — |
| BEO sections and recipients | Grid | M | Kitchen → Executive Chef; Service → F&B Manager; Housekeeping → Executive Housekeeper; Engineering → Chief Engineer; Security → Security Manager; Front office → FOM; Accounts → Income Auditor | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Proposal template; Contract template; BEO sections and recipients |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-06. Record evidence. Mark Done. Only then start the next screen.**

##### BQS-07 – Codes & Numbering
- **File:** `banquets-and-events-setup/bqs-07-codes-and-numbering.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Banquets & Events Setup › Codes & Numbering
- **Purpose:** Event types, lost reasons, numbering and tax.
- **Used by:** Accounts, Banquet Manager
- **Opened from:** Menu: Codes & Numbering
- **Leads to:** —
- **Specification:** Functional Specification section 5 › BQS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Event types | List | M | Wedding, Reception, Engagement, Birthday, Conference, Seminar, Product launch, Exhibition, Social | — |
| Lost reasons | List | M | Price, Date not available, Venue size, Competitor, Event cancelled | — |
| Event / BEO / invoice numbering | Text | M | EVT-YYYY-nnnn; BEO-…; banquet invoice series | — |
| Charge codes / tax class | Lookup | M | Banquet food, beverage, rental, extras (FDS-08 / TXS) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Event types; Lost reasons; Event / BEO / invoice numbering; Charge codes / tax class |
| Sends to | — |

➡ **Run the Screen Gate (A5) for BQS-07. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up banquets** – screen path: BQS-01 → BQS-02 → BQS-03 → BQS-04 → BQS-05 → BQS-06 → BQS-07
1. Venues with capacities and buffers are created (BQS-01); sessions and rental rates set (BQS-02).
2. Packages and menus are created with the chef (BQS-03); extras listed (BQS-04).
3. Policies are approved by the GM (BQS-05); templates and codes set (BQS-06, BQS-07).
4. The banquet kit (BQS-O01) is produced for the sales team.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Rate / package version*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared | Banquet Manager | Pending approval |
| Pending approval | Waiting | System | Active, Draft |
| Active | In use | GM | Expired |
| Expired | Past valid-to | System | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| BQS-X01 | Setup validation | On save | Venues have capacities; packages have prices and dishes; policies set |
| BQS-X02 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `banquets-and-events-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| BQS-O01 | Banquet kit | Venues, capacities, packages and prices for sales | PDF |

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

1. **`docs/BQS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/BQS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/BQS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/BQS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Banquets & Events Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/BQS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| BQS-01 | Venues & Set-ups | Main screen | banquets-and-events-setup/bqs-01-venues-and-set-ups.html | Not started |  |
| BQS-02 | Sessions & Rental Rates | Main screen | banquets-and-events-setup/bqs-02-sessions-and-rental-rates.html | Not started |  |
| BQS-03 | Menus & Packages | Main screen | banquets-and-events-setup/bqs-03-menus-and-packages.html | Not started |  |
| BQS-04 | Extras & Vendor Charges | Main screen | banquets-and-events-setup/bqs-04-extras-and-vendor-charges.html | Not started |  |
| BQS-05 | Policies | Main screen | banquets-and-events-setup/bqs-05-policies.html | Not started |  |
| BQS-06 | Templates | Main screen | banquets-and-events-setup/bqs-06-templates.html | Not started |  |
| BQS-07 | Codes & Numbering | Main screen | banquets-and-events-setup/bqs-07-codes-and-numbering.html | Not started |  |
| BQS-X01 | Setup validation | Background process |  | Not started |  |
| BQS-X02 | Setup audit logger | Background process |  | Not started |  |
| BQS-O01 | Banquet kit | Output / report | banquets-and-events-setup/print/bqs-o01-banquet-kit.html | Not started |  |
