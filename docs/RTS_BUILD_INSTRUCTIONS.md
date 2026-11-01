# Restaurant POS Setup (RTS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `RTS-01_Restaurant_POS_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `RTS-02_Restaurant_POS_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `RTS-03_Restaurant_POS_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Restaurant POS Module (RT)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Restaurant POS Setup** – 10 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 3 background processes and 1 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Restaurant POS Setup module: outlets and their hours, menus and categories, items with prices, tax and charge codes, modifier groups, price levels and happy hours, tables and sections, printers and KOT routing, discounts and complimentary reasons, payment modes per outlet, bill and KOT layouts, invoice numbering, POS users and limits, and day-close settings used by Restaurant POS (RT) and Kitchen Display (KT).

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
4. Create **`docs/RTS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/RTS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Restaurant POS Setup build – HTML + CSS only, follow docs/RTS_BUILD_INSTRUCTIONS.md and docs/RTS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/RTS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Outlet / Item / ModifierGroup / PriceLevel / Table / Routing / DiscountType / InvoiceSeries – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/RTS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `restaurant-pos-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="RTS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="rts-p01" data-code="RTS-P01">`, opened by `href="#rts-p01"` (or from another page `page.html#rts-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Setup Home | RTS-01 | Checklist |
| Outlets | RTS-02 | Outlets, hours, meal periods |
| Menu & Items | RTS-03 | Categories, items; RTS-04 modifiers |
| Price Levels | RTS-05 | Price levels and happy hours |
| Tables | RTS-06 | Sections and tables |
| Printers & Routing | RTS-07 | Printers, KOT routing |
| Discounts | RTS-08 | Discounts, comps, limits |
| Payments | RTS-09 | Payment modes per outlet |
| Bills & Numbering | RTS-10 | Layouts, invoice series, charges, day close |

For a setup module, the sidebar shows only **RTS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other RTS screen opens from its card on RTS-01. If the setup home in this module is not RTS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Restaurant POS (RT) | Uses all settings. |
| Kitchen Display (KT / KTS) | Stations and routing. |
| Front Desk Setup (FDS-08, FDS-12) | Charge codes, payment modes. |
| Tax Setup (TXS) | GST rates and HSN / SAC. |
| Cost Control Setup (CCS) | Recipes linked to items. |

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

##### RTS-01 – POS Setup Home
- **File:** `restaurant-pos-setup/rts-01-pos-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Restaurant POS Setup › Setup Home
- **Purpose:** Checklist.
- **Used by:** F&B Manager, Administrator
- **Opened from:** Menu: Setup Home
- **Leads to:** RTS-02, RTS-10, RTS-X01, RTS-P03
- **Specification:** Functional Specification section 5 › RTS-01 – build every line.

| Item | What it shows / does |
|---|---|
| Cards | Outlets, menus with items, items without price / tax / station, tables, printers tested, discounts, payment modes, invoice series |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens RTS-02 to RTS-10 | RTS-02, RTS-10 |
| Validate | Runs RTS-X01 | RTS-X01 |
| Import menu | Opens RTS-P03 Menu Import | RTS-P03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RTS-P03 | Menu Import | Pop-up | Import categories, items, prices from Excel |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Cards |
| Writes | Nothing (view only) |
| Sends to | RTS-02, RTS-10, RTS-X01, RTS-P03 |

**Pop-up RTS-P03 – Menu Import** (build as a `:target` modal inside `restaurant-pos-setup/rts-01-pos-setup-home.html`). Import menu from Excel.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Template | Download | — | — | — |
| File | File | M | .xlsx | — |

| Button | What happens | Goes to |
|---|---|---|
| Validate / Import | Validates then imports | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RTS-01. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-02 – Outlets
- **File:** `restaurant-pos-setup/rts-02-outlets.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Outlets
- **Purpose:** Outlets with hours and posting codes.
- **Used by:** F&B Manager
- **Opened from:** Menu: Outlets; RTS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Outlet name / code | Text | M | e.g. All-day dining, Bar, In-room dining, Pool bar, Cafe | — |
| Type | Dropdown | M | Restaurant, Bar, IRD, Cafe / counter, Lounge | — |
| Hours / meal periods | Grid | M | Breakfast 06:30–10:30, Lunch 12:30–15:00, Dinner 19:00–23:00, All-day | — |
| Revenue centre / charge codes | Lookup | M | Food, beverage, liquor, tobacco (if any) charge codes (FDS-08) | — |
| Liquor licence | Toggle + Text | C | Bar licence no. and validity | — |
| Room posting allowed | Toggle | M | — | On |
| Default price level | Dropdown | M | RTS-05 | Normal |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Outlet name / code; Type; Hours / meal periods; Revenue centre / charge codes; Liquor licence; Room posting allowed; Default price level |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-02. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-03 – Menu & Items
- **File:** `restaurant-pos-setup/rts-03-menu-and-items.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Menu & Items
- **Purpose:** Categories, menus and items.
- **Used by:** F&B Manager, Executive Chef
- **Opened from:** Menu: Menu & Items
- **Leads to:** RTS-P01
- **Specification:** Functional Specification section 5 › RTS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item code / name / description | Text | M | — | — |
| Category / sub-category | Dropdown | M | Soups, Starters, Mains (Kerala, Indian, Continental), Breads, Rice, Desserts, Beverages, Liquor | — |
| Outlets / menus | Multi-select | M | Where and when sold | — |
| Veg / non-veg / egg | Radio | M | Shown with symbol | — |
| Allergens | Multi-select | O | Nuts, gluten, dairy, shellfish, egg, soy | — |
| Price per level | Currency | M | Per price level | — |
| Tax class / HSN-SAC | Lookup | M | From Tax Setup | Food |
| Station | Lookup | M | Kitchen station for KOT (KTS) | — |
| Picture | Image | O | — | — |
| Modifier groups | Multi-select | O | RTS-04 | — |
| Recipe | Lookup | O | Cost Control recipe | — |
| Available (86) | Toggle | O | Daily availability set from POS / KDS | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add item | Opens RTS-P01 Item Form | RTS-P01 |
| Copy to outlet | Copies items to another outlet | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RTS-P01 | Item Form | Pop-up | Create or edit an item |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item code / name / description; Category / sub-category; Outlets / menus; Veg / non-veg / egg; Allergens; Price per level; Tax class / HSN-SAC; Station… |
| Sends to | RTS-P01 |

**Pop-up RTS-P01 – Item Form** (build as a `:target` modal inside `restaurant-pos-setup/rts-03-menu-and-items.html`). Create or edit a menu item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Fields | Form | M | As listed on the parent screen | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the record | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RTS-03. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-04 – Modifier Groups
- **File:** `restaurant-pos-setup/rts-04-modifier-groups.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Menu & Items
- **Purpose:** Choices and add-ons for items.
- **Used by:** F&B Manager
- **Opened from:** Menu: Menu & Items
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Group | Text | M | Cooking level, Spice level, Choice of side, Add-ons, Egg style, Milk choice | — |
| Mandatory / min / max | Toggle / Number | M | — | — |
| Modifiers | Grid | M | Name, price | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Group; Mandatory / min / max; Modifiers |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-04. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-05 – Price Levels & Happy Hours
- **File:** `restaurant-pos-setup/rts-05-price-levels-and-happy-hours.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Price Levels
- **Purpose:** Price levels and their schedules.
- **Used by:** F&B Manager
- **Opened from:** Menu: Price Levels
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Price level | Text | M | Normal, Room service, Happy hour, Staff, Member | — |
| Schedule | Grid | O | Days and times (e.g. happy hour 17:00–19:00) | — |
| Outlets | Multi-select | M | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Price level; Schedule; Outlets |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-05. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-06 – Sections & Tables
- **File:** `restaurant-pos-setup/rts-06-sections-and-tables.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Tables
- **Purpose:** Table layout per outlet.
- **Used by:** F&B Manager
- **Opened from:** Menu: Tables
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Outlet / section | Dropdown / Text | M | Indoor, Outdoor, Bar counter, Private dining | — |
| Table no. / seats / shape | Text / Number / Dropdown | M | — | — |
| Position | Drag | O | On the layout canvas | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Outlet / section; Table no. / seats / shape; Position |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-06. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-07 – Printers & KOT Routing
- **File:** `restaurant-pos-setup/rts-07-printers-and-kot-routing.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Printers & Routing
- **Purpose:** Where each item's KOT goes.
- **Used by:** Administrator, Executive Chef
- **Opened from:** Menu: Printers & Routing
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Printer / device | Lookup | M | Devices (FDS-16): kitchen printers, bar printer, bill printers | — |
| Station routing | Grid | M | Outlet × station → KDS screen and / or printer; backup printer when KDS offline | — |
| Bill printer per terminal | Grid | M | — | — |
| Test print | Button | — | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Printer / device; Station routing; Bill printer per terminal |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-07. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-08 – Discounts & Complimentary
- **File:** `restaurant-pos-setup/rts-08-discounts-and-complimentary.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Discounts
- **Purpose:** Discount and comp types with limits.
- **Used by:** F&B Manager (edit), GM (approve)
- **Opened from:** Menu: Discounts
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Text | M | Guest goodwill, Corporate, Loyalty member, Staff meal, House use, Management comp, Happy hour | — |
| Kind | Dropdown | M | % or amount or 100% | — |
| Applies to | Dropdown | M | Bill, Food only, Beverage only | Bill |
| Role limits | Grid | M | Captain 10%, Outlet Manager 20%, F&B Manager 30%, GM any | — |
| Reason required | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Type; Kind; Applies to; Role limits; Reason required |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-08. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-09 – Payment Modes per Outlet
- **File:** `restaurant-pos-setup/rts-09-payment-modes-per-outlet.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Restaurant POS Setup › Payments
- **Purpose:** Which payment modes each outlet accepts.
- **Used by:** Accounts
- **Opened from:** Menu: Payments
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Outlet × mode | Grid | M | Cash, Card, UPI, Room posting, City ledger, Staff meal, House use, Voucher, Foreign currency | — |
| Card machines / UPI QR | Lookup | M | From FDS-12 | — |
| Tips allowed | Toggle | O | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Outlet × mode; Card machines / UPI QR; Tips allowed |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-09. Record evidence. Mark Done. Only then start the next screen.**

##### RTS-10 – Bills, Numbering & Day Close
- **File:** `restaurant-pos-setup/rts-10-bills-numbering-and-day-close.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Restaurant POS Setup › Bills & Numbering
- **Purpose:** Bill and KOT layouts, invoice series, charges, day close.
- **Used by:** Accounts, Administrator
- **Opened from:** Menu: Bills & Numbering; RTS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RTS-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Invoice series per outlet | Text | M | GST invoice series (max 16 characters, unique per financial year) | e.g. ADD/26-27/00001 |
| KOT numbering | Text | M | Per station per day | — |
| Bill layout | Template | M | Hotel name, GSTIN, outlet, items, tax break-up, UPI QR, footer | Standard |
| Service charge | Toggle + % | O | Optional, shown separately, removable at guest request | Off |
| Packaging / tray charge | Currency | O | — | — |
| Opening float | Currency | M | Per outlet | — |
| Card batch tolerance | Currency | M | — | 0 |
| Day close time | Time | M | — | 02:00 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves | stays on screen (show after-state) |
| Preview bill | Shows sample bill | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Invoice series per outlet; KOT numbering; Bill layout; Service charge; Packaging / tray charge; Opening float; Card batch tolerance; Day close time |
| Sends to | — |

➡ **Run the Screen Gate (A5) for RTS-10. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up an outlet** – screen path: RTS-02 → RTS-03 → RTS-04 → RTS-05 → RTS-06 → RTS-07 → RTS-08 → RTS-09 → RTS-10 → RTS-01
1. The outlet is created with hours, meal periods and charge codes (RTS-02).
2. Items are imported or entered with price, tax and station (RTS-03); modifiers set (RTS-04).
3. Tables are drawn (RTS-06); printers and routing tested (RTS-07).
4. Discounts, payment modes, invoice series and layouts are set (RTS-08 to RTS-10).
5. Validation passes; a test order is run end to end.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Menu item*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Active | Sold | F&B Manager | Inactive, 86'd |
| 86'd | Not available today | POS / KDS | Active (next day / manual) |
| Inactive | Removed from menu | F&B Manager | Active |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| RTS-X01 | Setup validation | On RTS-01 | Items have price, tax class, station; outlets have charge codes, series, printers |
| RTS-X02 | Menu publisher | On save | Pushes menu and price changes to POS terminals |
| RTS-X03 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `restaurant-pos-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| RTS-O01 | Printed menu export | Menu by outlet with prices | PDF |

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

1. **`docs/RTS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/RTS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/RTS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/RTS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Restaurant POS Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/RTS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| RTS-01 | POS Setup Home | Main screen | restaurant-pos-setup/rts-01-pos-setup-home.html | Not started |  |
| RTS-P03 | Menu Import | Pop-up | restaurant-pos-setup/rts-01-pos-setup-home.html#rts-p03 | Not started |  |
| RTS-02 | Outlets | Main screen | restaurant-pos-setup/rts-02-outlets.html | Not started |  |
| RTS-03 | Menu & Items | Main screen | restaurant-pos-setup/rts-03-menu-and-items.html | Not started |  |
| RTS-P01 | Item Form | Pop-up | restaurant-pos-setup/rts-03-menu-and-items.html#rts-p01 | Not started |  |
| RTS-04 | Modifier Groups | Main screen | restaurant-pos-setup/rts-04-modifier-groups.html | Not started |  |
| RTS-05 | Price Levels & Happy Hours | Main screen | restaurant-pos-setup/rts-05-price-levels-and-happy-hours.html | Not started |  |
| RTS-06 | Sections & Tables | Main screen | restaurant-pos-setup/rts-06-sections-and-tables.html | Not started |  |
| RTS-07 | Printers & KOT Routing | Main screen | restaurant-pos-setup/rts-07-printers-and-kot-routing.html | Not started |  |
| RTS-08 | Discounts & Complimentary | Main screen | restaurant-pos-setup/rts-08-discounts-and-complimentary.html | Not started |  |
| RTS-09 | Payment Modes per Outlet | Main screen | restaurant-pos-setup/rts-09-payment-modes-per-outlet.html | Not started |  |
| RTS-10 | Bills, Numbering & Day Close | Main screen | restaurant-pos-setup/rts-10-bills-numbering-and-day-close.html | Not started |  |
| RTS-X01 | Setup validation | Background process |  | Not started |  |
| RTS-X02 | Menu publisher | Background process |  | Not started |  |
| RTS-X03 | Setup audit logger | Background process |  | Not started |  |
| RTS-O01 | Printed menu export | Output / report | restaurant-pos-setup/print/rts-o01-printed-menu-export.html | Not started |  |
