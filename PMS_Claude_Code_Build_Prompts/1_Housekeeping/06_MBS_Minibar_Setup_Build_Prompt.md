# Minibar Setup (MBS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `MBS-01_Minibar_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `MBS-02_Minibar_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `MBS-03_Minibar_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Minibar Module (MB)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Minibar Setup** – 7 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 3 background processes and 2 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Minibar Setup module: minibar items and prices, the layout of each room type's minibar, posting and grace-period rules, complimentary rules, late-charge and write-off rules, lock rules, stock levels and expiry warnings, and count tolerance used by the Minibar module (MB).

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
4. Create **`docs/MBS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/MBS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Minibar Setup build – HTML + CSS only, follow docs/MBS_BUILD_INSTRUCTIONS.md and docs/MBS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/MBS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: MinibarItem / PriceVersion / Layout / CompRule / MBSettings – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/MBS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `minibar-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="MBS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="mbs-p01" data-code="MBS-P01">`, opened by `href="#mbs-p01"` (or from another page `page.html#mbs-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Setup Home | MBS-01 | Checklist |
| Items & Prices | MBS-02 | Item master and price versions |
| Layouts | MBS-03 | Layout per room type |
| Posting Rules | MBS-04 | Grace period, charge code, departure check, late charges |
| Complimentary | MBS-05 | Complimentary rules |
| Stock & Count | MBS-06 | Levels, expiry, tolerance |
| Locks & Sensors | MBS-07 | Lock rules, sensor connection |

For a setup module, the sidebar shows only **MBS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other MBS screen opens from its card on MBS-01. If the setup home in this module is not MBS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Minibar (MB) | Uses all settings. |
| Stores (ST) | Item cost and store items are linked. |
| Front Desk Setup (FDS) | Charge code and tax. |
| Reservation Setup (RSS) | Room types, VIP levels, rate plans for complimentary rules. |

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

##### MBS-01 – Minibar Setup Home
- **File:** `minibar-setup/mbs-01-minibar-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Minibar Setup › Setup Home
- **Purpose:** Checklist of minibar settings.
- **Used by:** Minibar Manager, Administrator
- **Opened from:** Menu: Setup Home
- **Leads to:** MBS-02, MBS-07, MBS-X01
- **Specification:** Functional Specification section 5 › MBS-01 – build every line.

| Item | What it shows / does |
|---|---|
| Cards | Items with price (missing price warning), layouts for every room type with a minibar, posting rules, complimentary rules, stock levels, lock rules |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens MBS-02 to MBS-07 | MBS-02, MBS-07 |
| Validate | Runs MBS-X01 | MBS-X01 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Cards |
| Writes | Nothing (view only) |
| Sends to | MBS-02, MBS-07, MBS-X01 |

➡ **Run the Screen Gate (A5) for MBS-01. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-02 – Minibar Items & Prices
- **File:** `minibar-setup/mbs-02-minibar-items-and-prices.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Minibar Setup › Items & Prices
- **Purpose:** Minibar items with selling price, tax, cost link and shelf life.
- **Used by:** Minibar Manager (edit), GM (approve prices)
- **Opened from:** Menu: Items & Prices; MBS-01
- **Leads to:** MBS-P01
- **Specification:** Functional Specification section 5 › MBS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item name | Text | M | e.g. Mineral water 500 ml, Soft drink can, Juice, Beer can, Miniature spirits, Chips, Nuts, Chocolate bar, Cookies, Instant noodles | — |
| Picture | Image | O | Shown on phones | — |
| Store item | Lookup | M | Item in Stores (for cost and stock) | — |
| Unit | Dropdown | M | Bottle, Can, Pack, Bar | — |
| Selling price (incl. / excl. tax) | Currency | M | Price version | — |
| Tax category | Dropdown | M | GST rate / HSN from the charge code; liquor follows state excise rule (no GST) | — |
| Charge code | Lookup | M | FDS-08 minibar charge code (food / beverage / liquor) | MINI |
| Shelf life (days) | Number | O | For expiry warning | — |
| Alcohol | Toggle | O | Removed for alcohol-free rooms; liquor licence required | Off |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add item | Opens MBS-P01 Minibar Item Form | MBS-P01 |
| New price version | Creates a version with valid-from date; approval required | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MBS-P01 | Minibar Item Form | Pop-up | Create or edit an item |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item name; Picture; Store item; Unit; Selling price (incl. / excl. tax); Tax category; Charge code; Shelf life (days)… |
| Sends to | MBS-P01 |

**Pop-up MBS-P01 – Minibar Item Form** (build as a `:target` modal inside `minibar-setup/mbs-02-minibar-items-and-prices.html`). Create or edit a minibar item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item fields | Form | M | As listed in MBS-02 | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the item | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MBS-02. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-03 – Minibar Layouts
- **File:** `minibar-setup/mbs-03-minibar-layouts.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Minibar Setup › Layouts
- **Purpose:** Items and par quantity in each room type's minibar.
- **Used by:** Minibar Manager
- **Opened from:** Menu: Layouts
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MBS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Layout name | Text | M | e.g. Standard, Suite | — |
| Room types | Multi-select | M | Room types (RSS-03) using this layout | — |
| Rooms without minibar | Multi-select | O | Exceptions | — |
| Lines | Grid | M | Item, shelf / position, par quantity | — |
| Layout picture | Image | O | Photo of a correctly stocked minibar | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add layout | Adds a layout | stays on screen (show after-state) |
| Copy layout | Copies to a new layout | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Layout name; Room types; Rooms without minibar; Lines; Layout picture |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MBS-03. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-04 – Posting & Late Charge Rules
- **File:** `minibar-setup/mbs-04-posting-and-late-charge-rules.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Minibar Setup › Posting Rules
- **Purpose:** When and how minibar charges post.
- **Used by:** Minibar Manager, Accounts
- **Opened from:** Menu: Posting Rules
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MBS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Grace period | Number (minutes) | M | 0–240 | 30 |
| Departure check required | Toggle | M | Front desk warned at check-out if not checked | On |
| Post on departure check | Toggle | M | Posts immediately | On |
| Damaged / opened item | Radio | M | Charge, Do not charge | Charge |
| Late charge window | Number (days) | M | After check-out | 2 |
| Late charge methods | Multi-select | M | Card on file, Company billing, Payment link | All |
| Write-off limit without approval | Currency | M | — | 200 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves rules | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Grace period; Departure check required; Post on departure check; Damaged / opened item; Late charge window; Late charge methods; Write-off limit without approval |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MBS-04. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-05 – Complimentary Rules
- **File:** `minibar-setup/mbs-05-complimentary-rules.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Minibar Setup › Complimentary
- **Purpose:** Items given free by VIP level, room type or rate plan / package.
- **Used by:** Minibar Manager (edit), GM (approve)
- **Opened from:** Menu: Complimentary
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MBS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Rule | Text | M | — | — |
| Applies to | Multi-select | M | VIP levels, room types, rate plans / packages | — |
| Items and quantity | Grid | M | Per stay or per day | Water 2 per guest per day |
| Valid from / to | Date | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add rule | Adds a rule | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Rule; Applies to; Items and quantity; Valid from / to |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MBS-05. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-06 – Stock Levels, Expiry & Count
- **File:** `minibar-setup/mbs-06-stock-levels-expiry-and-count.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Minibar Setup › Stock & Count
- **Purpose:** Store levels, expiry warning and count tolerance.
- **Used by:** Minibar Manager, Cost Controller
- **Opened from:** Menu: Stock & Count
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MBS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Minimum / maximum per item | Grid | M | Minibar store levels | — |
| Expiry warning days | Number | M | 1–60 | 7 |
| Count frequency | Dropdown | M | Monthly, Quarterly | Monthly |
| Variance tolerance | Number (%) | M | — | 2 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves settings | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Minimum / maximum per item; Expiry warning days; Count frequency; Variance tolerance |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MBS-06. Record evidence. Mark Done. Only then start the next screen.**

##### MBS-07 – Locks & Sensors
- **File:** `minibar-setup/mbs-07-locks-and-sensors.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Minibar Setup › Locks & Sensors
- **Purpose:** Lock rules and smart minibar connection.
- **Used by:** Minibar Manager, Administrator
- **Opened from:** Menu: Locks & Sensors; MBS-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MBS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Auto-lock when no deposit / credit | Toggle | O | Locks for guests without card or deposit | Off |
| Auto alcohol-free when guest under 25 / minors only | Toggle | O | — | Off |
| Sensor minibars installed | Toggle | O | — | Off |
| Sensor vendor / endpoint / key | Text | C | — | — |
| Disable sensor charges after check-out | Toggle | C | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves settings | stays on screen (show after-state) |
| Test connection | Calls the sensor endpoint | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Auto-lock when no deposit / credit; Auto alcohol-free when guest under 25 / minors only; Sensor minibars installed; Sensor vendor / endpoint / key; Disable sensor charges after check-out |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MBS-07. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up the minibar** – screen path: ST → MBS-02 → MBS-03 → MBS-04 → MBS-05 → MBS-06 → MBS-07 → MBS-01
1. Store items are created in Stores; minibar items are linked to them with prices, tax and charge codes (MBS-02).
2. Layouts are created per room type (MBS-03); the menu card is printed for rooms (MBS-O01).
3. Posting, late-charge, complimentary, stock and lock rules are set (MBS-04 to MBS-07).
4. Validation on MBS-01 passes; GM approves prices.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Price version*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Being prepared | Minibar Manager | Pending approval |
| Pending approval | Waiting | System | Approved, Draft |
| Approved | Applies from date | GM | Active |
| Active | In use | MBS-X02 | Superseded |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| MBS-X01 | Setup validation | On MBS-01 | Every minibar room type has a layout; every layout item has a price and charge code |
| MBS-X02 | Price version switch | Valid-from date | Activates the new prices |
| MBS-X03 | Setup audit logger | Every change | Old and new values |

Build each output / report as a print-ready page in `minibar-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| MBS-O01 | Minibar menu card | Items and prices placed in rooms | PDF |
| MBS-O02 | Layout chart | Picture and par per layout for attendants | PDF |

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

1. **`docs/MBS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/MBS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/MBS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/MBS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Minibar Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/MBS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MBS-01 | Minibar Setup Home | Main screen | minibar-setup/mbs-01-minibar-setup-home.html | Not started |  |
| MBS-02 | Minibar Items & Prices | Main screen | minibar-setup/mbs-02-minibar-items-and-prices.html | Not started |  |
| MBS-P01 | Minibar Item Form | Pop-up | minibar-setup/mbs-02-minibar-items-and-prices.html#mbs-p01 | Not started |  |
| MBS-03 | Minibar Layouts | Main screen | minibar-setup/mbs-03-minibar-layouts.html | Not started |  |
| MBS-04 | Posting & Late Charge Rules | Main screen | minibar-setup/mbs-04-posting-and-late-charge-rules.html | Not started |  |
| MBS-05 | Complimentary Rules | Main screen | minibar-setup/mbs-05-complimentary-rules.html | Not started |  |
| MBS-06 | Stock Levels, Expiry & Count | Main screen | minibar-setup/mbs-06-stock-levels-expiry-and-count.html | Not started |  |
| MBS-07 | Locks & Sensors | Main screen | minibar-setup/mbs-07-locks-and-sensors.html | Not started |  |
| MBS-X01 | Setup validation | Background process |  | Not started |  |
| MBS-X02 | Price version switch | Background process |  | Not started |  |
| MBS-X03 | Setup audit logger | Background process |  | Not started |  |
| MBS-O01 | Minibar menu card | Output / report | minibar-setup/print/mbs-o01-minibar-menu-card.html | Not started |  |
| MBS-O02 | Layout chart | Output / report | minibar-setup/print/mbs-o02-layout-chart.html | Not started |  |
