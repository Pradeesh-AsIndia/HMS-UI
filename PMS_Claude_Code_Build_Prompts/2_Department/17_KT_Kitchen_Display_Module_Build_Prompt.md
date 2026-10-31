# Kitchen Display Module (KT) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `KT-01_Kitchen_Display_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `KT-02_Kitchen_Display_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `KT-03_Kitchen_Display_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Kitchen Display Setup (KTS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Kitchen Display Module** – 8 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 4 background processes and 4 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Kitchen Display module (KDS): screens in each kitchen station and the pass (expo) that replace paper KOTs. Orders from the Restaurant POS (RT), room service and banquets appear as tickets with items, modifiers, notes, allergens, course and timers; cooks bump items when ready; the pass sees complete orders; item availability (86) is set from the kitchen; and kitchen performance is reported.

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
4. Create **`docs/KT_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/KT_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Kitchen Display Module build – HTML + CSS only, follow docs/KT_BUILD_INSTRUCTIONS.md and docs/KT_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/KT_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: KDSTicket / KDSItem / Availability – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/KT_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `kitchen-display/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="KT-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="kt-p01" data-code="KT-P01">`, opened by `href="#kt-p01"` (or from another page `page.html#kt-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `kitchen-display/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Station | KT-02 | Station display |
| Expo | KT-03 | Pass display |
| All-day | KT-04 | All-day item counts |
| Availability | KT-05 | 86 items |
| Banquet Production | KT-06 | Production list from BEOs |
| Recall | KT-07 | Bumped tickets |
| Reports | KT-08 | Kitchen performance |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Restaurant POS (RT) | Sends KOTs, cancellations and course fires; receives ready status and 86 items. |
| Banquets & Events (BQ) | Banquet event orders feed the production list. |
| Kitchen Display Setup (KTS) | Stations, routing, timers, bump rules. |
| Cost Control (CC) | Wastage from cancelled prepared items. |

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

##### KT-01 – KDS Sign-in & Station
- **File:** `kitchen-display/kt-01-kds-sign-in-and-station.html`
- **Type:** Home  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Choose the station shown on this screen.
- **Used by:** Kitchen staff
- **Opened from:** —
- **Leads to:** KT-02, KT-03
- **Specification:** Functional Specification section 5 › KT-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Station | Dropdown | M | Stations from KTS (Hot kitchen, Tandoor, Chinese, Cold / pantry, Bakery / dessert, Bar, Expo) | Device default |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open station | Opens KT-02 Station Display or KT-03 Expo | KT-02, KT-03 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Station |
| Sends to | KT-02, KT-03 |

➡ **Run the Screen Gate (A5) for KT-01. Record evidence. Mark Done. Only then start the next screen.**

##### KT-02 – Station Display
- **File:** `kitchen-display/kt-02-station-display.html`
- **Type:** Board  ·  **In sidebar:** Yes – Kitchen Display › Station  ·  **Mobile-first**
- **Purpose:** Tickets for this station in time order.
- **Used by:** Cook, Chef de Partie
- **Opened from:** Menu: Station; KT-01
- **Leads to:** KT-07, KT-P01
- **Specification:** Functional Specification section 5 › KT-02 – build every line.

*Ticket card*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Ticket / table / outlet / steward | Display | A | KOT no., table or room, outlet, steward | — |
| Order type | Display | A | Dine-in, Room service, Takeaway, Banquet | — |
| Items | Display | A | Quantity, item, modifiers, notes; allergens highlighted; course | — |
| Timer | Display | A | Minutes since sent; colour by KTS thresholds | — |
| Flags | Display | A | Rush, VIP, Re-fire, Modified, Cancelled (strike-through) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap item | Marks item started / ready | stays on screen (show after-state) |
| Bump ticket | Marks all items ready; ticket moves to Expo and disappears from the station | stays on screen (show after-state) |
| Recall | Opens KT-07 Recall | KT-07 |
| 86 item | Opens KT-P01 Item Availability | KT-P01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| KT-P01 | Item Availability | Pop-up | Mark an item not available or set a count |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Ticket / table / outlet / steward; Order type; Items; Timer; Flags |
| Writes | Nothing (view only) |
| Sends to | KT-07, KT-P01 |

**Pop-up KT-P01 – Item Availability** (build as a `:target` modal inside `kitchen-display/kt-02-station-display.html`; also opened from KT-05). Mark an item not available (86) or set the count left.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | Items of the station | — |
| Status | Radio | M | Available, Not available (86), Limited count | — |
| Count left | Number | C | For limited | — |
| Until | Dropdown | O | End of meal period, End of day, Manual | End of day |

| Button | What happens | Goes to |
|---|---|---|
| Save | Updates POS menus immediately (RT shows item greyed / count) | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for KT-02. Record evidence. Mark Done. Only then start the next screen.**

##### KT-03 – Expo / Pass Display
- **File:** `kitchen-display/kt-03-expo-pass-display.html`
- **Type:** Board  ·  **In sidebar:** Yes – Kitchen Display › Expo  ·  **Mobile-first**
- **Purpose:** Complete view of each order across stations; call service when everything is ready.
- **Used by:** Expediter, Sous Chef
- **Opened from:** Menu: Expo; KT-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › KT-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Order card | Display | A | Table / room, all items with station and status (waiting, cooking, ready), timer | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Ready – call steward | Sends a ready alert to the steward's POS / handheld; room-service orders go to Ready for delivery | stays on screen (show after-state) |
| Served | Closes the order on the display | stays on screen (show after-state) |
| Re-fire | Sends an item back to its station with Re-fire flag | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Order card |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for KT-03. Record evidence. Mark Done. Only then start the next screen.**

##### KT-04 – All-day Count
- **File:** `kitchen-display/kt-04-all-day-count.html`
- **Type:** Board  ·  **In sidebar:** Yes – Kitchen Display › All-day  ·  **Mobile-first**
- **Purpose:** Total quantity of each item still to prepare across open tickets.
- **Used by:** Chef de Partie
- **Opened from:** Menu: All-day
- **Leads to:** —
- **Specification:** Functional Specification section 5 › KT-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / quantity waiting / quantity cooking | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Filter station | Shows a station's items | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item / quantity waiting / quantity cooking |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for KT-04. Record evidence. Mark Done. Only then start the next screen.**

##### KT-05 – Item Availability
- **File:** `kitchen-display/kt-05-item-availability.html`
- **Type:** List  ·  **In sidebar:** Yes – Kitchen Display › Availability  ·  **Mobile-first**
- **Purpose:** All items marked not available or limited.
- **Used by:** Sous Chef, Executive Chef
- **Opened from:** Menu: Availability
- **Leads to:** KT-P01
- **Specification:** Functional Specification section 5 › KT-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / status / count / since / by | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Change | Opens KT-P01 Item Availability | KT-P01 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item / status / count / since / by |
| Writes | Nothing (view only) |
| Sends to | KT-P01 |

➡ **Run the Screen Gate (A5) for KT-05. Record evidence. Mark Done. Only then start the next screen.**

##### KT-06 – Banquet Production List
- **File:** `kitchen-display/kt-06-banquet-production-list.html`
- **Type:** List  ·  **In sidebar:** Yes – Kitchen Display › Banquet Production  ·  **Mobile-first**
- **Purpose:** Dishes and quantities to prepare today for banquet functions, from BEOs.
- **Used by:** Executive Chef, Banquet Chef
- **Opened from:** Menu: Banquet Production
- **Leads to:** —
- **Specification:** Functional Specification section 5 › KT-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Function / time / venue / guaranteed covers | Display | A | From BQ-05 BEO | — |
| Menu items / quantity to prepare | Display | A | Covers × portion; allergen notes; special meals (Jain, vegan, child) | — |
| Status | Dropdown | O | Planned, In preparation, Ready, Dispatched | Planned |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Print | Prints the production sheet | stays on screen (show after-state) |
| Mark dispatched | Records dispatch time to the venue | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Function / time / venue / guaranteed covers; Menu items / quantity to prepare |
| Writes | Saves: Status |
| Sends to | — |

➡ **Run the Screen Gate (A5) for KT-06. Record evidence. Mark Done. Only then start the next screen.**

##### KT-07 – Recall
- **File:** `kitchen-display/kt-07-recall.html`
- **Type:** List  ·  **In sidebar:** Yes – Kitchen Display › Recall  ·  **Mobile-first**
- **Purpose:** Recently bumped tickets to bring back.
- **Used by:** Cook
- **Opened from:** Menu: Recall; KT-02
- **Leads to:** —
- **Specification:** Functional Specification section 5 › KT-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Ticket / bumped at | Display | A | Last 2 hours | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Recall | Returns the ticket to the station | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Ticket / bumped at |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for KT-07. Record evidence. Mark Done. Only then start the next screen.**

##### KT-08 – Kitchen Performance
- **File:** `kitchen-display/kt-08-kitchen-performance.html`
- **Type:** Report  ·  **In sidebar:** Yes – Kitchen Display › Reports  ·  **Mobile-first**
- **Purpose:** Ticket times by station, item and meal period.
- **Used by:** Executive Chef, F&B Manager
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › KT-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period / outlet / station | Filters | O | — | Today |
| Average and 90th percentile ticket time | Display | A | Sent to bump; target from KTS | — |
| Late tickets / re-fires / cancellations after start | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Average and 90th percentile ticket time; Late tickets / re-fires / cancellations after start |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for KT-08. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. From KOT to the pass** – screen path: RT-03 → KT-X01 → KT-02 → KT-03 → KT-X04 → RT
1. The steward sends a KOT from the POS; KT-X01 splits it to the right stations.
2. Each station sees its items with modifiers, notes and allergens; timers colour the ticket.
3. Cooks start and bump items; bumped tickets go to the expo.
4. The expediter sees the whole order; when complete, Ready calls the steward.
5. Cancellations appear struck through; prepared cancellations are logged as wastage.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Ticket item*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| New | Received at station | KT-X01 | Cooking, Cancelled |
| Cooking | Started | Cook | Ready |
| Ready | Bumped | Cook | Served, Re-fire |
| Served | Collected at pass | Expediter | — |
| Re-fire | Sent back | Expediter | Cooking |
| Cancelled | Cancelled from POS | POS | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| KT-X01 | Ticket receiver | KOT from POS / BEO | Splits KOT lines to stations by routing; shows cancellations / modifications |
| KT-X02 | Timer and colour | Every second | Colours tickets by waiting time; alerts sous chef when red |
| KT-X03 | Printer fallback | Screen offline | Prints the KOT on the station's backup printer |
| KT-X04 | Ready notifier | Bump / expo ready | Notifies the steward or room service |

Build each output / report as a print-ready page in `kitchen-display/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| KT-O01 | Production sheet | Banquet production list | Print |
| KT-R01 | Kitchen ticket times | Average, 90th percentile, late % by station | Period |
| KT-R02 | Re-fires and cancellations | By reason and station | Period |
| KT-R03 | 86 log | Items unavailable and duration | Period |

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

1. **`docs/KT_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/KT_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/KT_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/KT_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Kitchen Display Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/KT_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| KT-01 | KDS Sign-in & Station | Main screen | kitchen-display/kt-01-kds-sign-in-and-station.html | Not started |  |
| KT-02 | Station Display | Main screen | kitchen-display/kt-02-station-display.html | Not started |  |
| KT-P01 | Item Availability | Pop-up | kitchen-display/kt-02-station-display.html#kt-p01 | Not started |  |
| KT-03 | Expo / Pass Display | Main screen | kitchen-display/kt-03-expo-pass-display.html | Not started |  |
| KT-04 | All-day Count | Main screen | kitchen-display/kt-04-all-day-count.html | Not started |  |
| KT-05 | Item Availability | Main screen | kitchen-display/kt-05-item-availability.html | Not started |  |
| KT-06 | Banquet Production List | Main screen | kitchen-display/kt-06-banquet-production-list.html | Not started |  |
| KT-07 | Recall | Main screen | kitchen-display/kt-07-recall.html | Not started |  |
| KT-08 | Kitchen Performance | Main screen | kitchen-display/kt-08-kitchen-performance.html | Not started |  |
| KT-X01 | Ticket receiver | Background process |  | Not started |  |
| KT-X02 | Timer and colour | Background process |  | Not started |  |
| KT-X03 | Printer fallback | Background process |  | Not started |  |
| KT-X04 | Ready notifier | Background process |  | Not started |  |
| KT-O01 | Production sheet | Output / report | kitchen-display/print/kt-o01-production-sheet.html | Not started |  |
| KT-R01 | Kitchen ticket times | Output / report | kitchen-display/print/kt-r01-kitchen-ticket-times.html | Not started |  |
| KT-R02 | Re-fires and cancellations | Output / report | kitchen-display/print/kt-r02-re-fires-and-cancellations.html | Not started |  |
| KT-R03 | 86 log | Output / report | kitchen-display/print/kt-r03-86-log.html | Not started |  |
