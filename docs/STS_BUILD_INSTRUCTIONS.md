# Stores Setup (STS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `STS-01_Stores_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `STS-02_Stores_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `STS-03_Stores_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Stores & Inventory Module (ST)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Stores Setup** – 6 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 1 background processes and 0 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Stores Setup module: the item master (shared by Purchase, Stores, Cost Control, Minibar, Linen & Amenities and Engineering), item categories and GL mapping, units and conversions, stores and department sub-stores, reorder and par levels, batch / expiry settings, valuation method, tolerances, numbering and month-close settings.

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
4. Create **`docs/STS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/STS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Stores Setup build – HTML + CSS only, follow docs/STS_BUILD_INSTRUCTIONS.md and docs/STS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/STS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Item / Category / Unit / Store / Level – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/STS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `stores-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="STS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="sts-p01" data-code="STS-P01">`, opened by `href="#sts-p01"` (or from another page `page.html#sts-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Items | STS-01 | Item master; STS-P01 |
| Categories | STS-02 | Categories and GL mapping |
| Units | STS-03 | Units and conversions |
| Stores | STS-04 | Stores and sub-stores |
| Levels | STS-05 | Reorder, min, max, par |
| Valuation & Close | STS-06 | Valuation, tolerances, numbering, close |

For a setup module, the sidebar shows only **STS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other STS screen opens from its card on STS-01. If the setup home in this module is not STS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Stores (ST), Purchase (PR), Cost Control (CC), Minibar (MB), Linen & Amenities (LN), Engineering (MT) | Use the item master. |
| General Ledger Setup (ACS) | GL accounts for categories. |
| Tax Setup (TXS) | HSN and GST rates. |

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

##### STS-01 – Item Master
- **File:** `stores-setup/sts-01-item-master.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Stores Setup › Items
- **Purpose:** Items used across the hotel.
- **Used by:** Stores Manager, Cost Controller
- **Opened from:** Menu: Items
- **Leads to:** STS-P01
- **Specification:** Functional Specification section 5 › STS-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item code / name | Text | M | Unique code | — |
| Category / sub-category | Dropdown | M | STS-02 | — |
| Stock unit / purchase unit / conversion | Dropdown / Number | M | e.g. purchase case of 24 bottles = 24 units | — |
| HSN / tax class | Lookup | M | Tax Setup | — |
| Batch / expiry tracked | Toggle | O | — | Food: On |
| Shelf life (days) | Number | O | — | — |
| Preferred vendor / last rate | Lookup / Display | O | — | — |
| Storage | Dropdown | O | Dry, Chilled, Frozen, Bar, Engineering | — |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add item | Opens STS-P01 Item Form | STS-P01 |
| Import | Imports from Excel | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| STS-P01 | Item Form | Pop-up | Create or edit an item |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item code / name; Category / sub-category; Stock unit / purchase unit / conversion; HSN / tax class; Batch / expiry tracked; Shelf life (days); Preferred vendor / last rate; Storage… |
| Sends to | STS-P01 |

**Pop-up STS-P01 – Item Form** (build as a `:target` modal inside `stores-setup/sts-01-item-master.html`). Create or edit an item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Fields | Form | M | As listed on the parent screen | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the record | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for STS-01. Record evidence. Mark Done. Only then start the next screen.**

##### STS-02 – Categories & GL Mapping
- **File:** `stores-setup/sts-02-categories-and-gl-mapping.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Stores Setup › Categories
- **Purpose:** Item categories with GL accounts.
- **Used by:** Cost Controller
- **Opened from:** Menu: Categories
- **Leads to:** —
- **Specification:** Functional Specification section 5 › STS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Category | Text | M | Food (meat, seafood, vegetables, fruits, dairy, grocery), Beverage (soft, liquor, beer, wine), Tobacco, Housekeeping supplies, Guest amenities, Linen, Engineering spares, Printing & stationery, Fuel | — |
| Inventory GL / consumption GL | Lookup | M | ACS chart of accounts | — |
| Cost type | Dropdown | M | Food cost, Beverage cost, Operating supplies, Repairs & maintenance | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Category; Inventory GL / consumption GL; Cost type |
| Sends to | — |

➡ **Run the Screen Gate (A5) for STS-02. Record evidence. Mark Done. Only then start the next screen.**

##### STS-03 – Units & Conversions
- **File:** `stores-setup/sts-03-units-and-conversions.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Stores Setup › Units
- **Purpose:** Units of measure.
- **Used by:** Stores Manager
- **Opened from:** Menu: Units
- **Leads to:** —
- **Specification:** Functional Specification section 5 › STS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Unit | Text | M | kg, g, litre, ml, nos, bottle, case, packet, dozen, box | — |
| Conversion | Grid | O | From → to factor | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Unit; Conversion |
| Sends to | — |

➡ **Run the Screen Gate (A5) for STS-03. Record evidence. Mark Done. Only then start the next screen.**

##### STS-04 – Stores & Sub-stores
- **File:** `stores-setup/sts-04-stores-and-sub-stores.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Stores Setup › Stores
- **Purpose:** Stores and department sub-stores.
- **Used by:** Stores Manager
- **Opened from:** Menu: Stores
- **Leads to:** —
- **Specification:** Functional Specification section 5 › STS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Store | Text | M | Main store, Kitchen store, Bar store, Minibar store, Engineering store, Housekeeping / linen store | — |
| Type | Dropdown | M | Main, Sub-store (department) | — |
| Responsible | Lookup | M | — | — |
| Tracked as stock | Toggle | M | Sub-store stock tracked, or issues expensed | Main: On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Store; Type; Responsible; Tracked as stock |
| Sends to | — |

➡ **Run the Screen Gate (A5) for STS-04. Record evidence. Mark Done. Only then start the next screen.**

##### STS-05 – Reorder & Par Levels
- **File:** `stores-setup/sts-05-reorder-and-par-levels.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Stores Setup › Levels
- **Purpose:** Levels per store and item.
- **Used by:** Stores Manager
- **Opened from:** Menu: Levels
- **Leads to:** —
- **Specification:** Functional Specification section 5 › STS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Store × item | Grid | M | Reorder level, minimum, maximum, par (for outlet / bar) | — |
| Lead time (days) | Number | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add | Adds a row | stays on screen (show after-state) |
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Store × item; Lead time (days) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for STS-05. Record evidence. Mark Done. Only then start the next screen.**

##### STS-06 – Valuation, Tolerances & Close
- **File:** `stores-setup/sts-06-valuation-tolerances-and-close.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Stores Setup › Valuation & Close
- **Purpose:** Valuation and closing rules.
- **Used by:** Financial Controller, Cost Controller
- **Opened from:** Menu: Valuation & Close
- **Leads to:** —
- **Specification:** Functional Specification section 5 › STS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Valuation method | Radio | M | Weighted average, FIFO | Weighted average |
| Negative stock | Radio | M | Block, Allow with warning | Block |
| Receipt tolerance (%) | Number | M | — | 0 |
| Count variance tolerance (%) | Number | M | — | 1 |
| Numbering | Text | M | MR, GRN, ISS, TRF, RTV, ADJ series | — |
| Month close day | Number | M | Day of next month by which the close is done | 5 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Valuation method; Negative stock; Receipt tolerance (%); Count variance tolerance (%); Numbering; Month close day |
| Sends to | — |

➡ **Run the Screen Gate (A5) for STS-06. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up stores** – screen path: STS-02 → STS-03 → STS-01 → STS-04 → STS-05 → STS-06 → ST-07
1. Categories with GL mapping (STS-02) and units (STS-03) are created first.
2. Items are imported (STS-01); stores and sub-stores created (STS-04); levels set (STS-05).
3. Valuation and close settings approved (STS-06); opening stock is entered through a verification (ST-07).

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Item*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Active | Usable | Stores Manager | Inactive |
| Inactive | Not for new documents | Stores Manager | Active |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| STS-X01 | Item validation | Item save | HSN, category, units present; duplicate name warning |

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

1. **`docs/STS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/STS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/STS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/STS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Stores Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/STS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| STS-01 | Item Master | Main screen | stores-setup/sts-01-item-master.html | Not started |  |
| STS-P01 | Item Form | Pop-up | stores-setup/sts-01-item-master.html#sts-p01 | Not started |  |
| STS-02 | Categories & GL Mapping | Main screen | stores-setup/sts-02-categories-and-gl-mapping.html | Not started |  |
| STS-03 | Units & Conversions | Main screen | stores-setup/sts-03-units-and-conversions.html | Not started |  |
| STS-04 | Stores & Sub-stores | Main screen | stores-setup/sts-04-stores-and-sub-stores.html | Not started |  |
| STS-05 | Reorder & Par Levels | Main screen | stores-setup/sts-05-reorder-and-par-levels.html | Not started |  |
| STS-06 | Valuation, Tolerances & Close | Main screen | stores-setup/sts-06-valuation-tolerances-and-close.html | Not started |  |
| STS-X01 | Item validation | Background process |  | Not started |  |
