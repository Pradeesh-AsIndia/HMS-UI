# Linen & Amenities Module (LN) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `LN-01_Linen_and_Amenities_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `LN-02_Linen_and_Amenities_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `LN-03_Linen_and_Amenities_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Linen & Amenities Setup (LNS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Linen & Amenities Module** – 11 main screens, 0 sub-screens (tabs / steps / panels), 5 pop-up windows, and static result states for 3 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Linen & Amenities module: stock of linen (bed, bath, F&B), guest amenities and housekeeping supplies by location; issues to floor pantries against par; discard and condemnation of linen; physical counts; par-level monitoring and reorder; amenity consumption against occupancy; housekeeping store requisitions to the main stores; and the uniform room.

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
4. Create **`docs/LN_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/LN_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Linen & Amenities Module build – HTML + CSS only, follow docs/LN_BUILD_INSTRUCTIONS.md and docs/LN_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/LN_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: StockBalance / Movement / Discard / Count / UniformIssue – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/LN_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `linen-and-amenities/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="LN-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="ln-p01" data-code="LN-P01">`, opened by `href="#ln-p01"` (or from another page `page.html#ln-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | LN-01 | Stock health, par, alerts |
| Stock | LN-02 | Stock by location |
| Pantry Issue | LN-03 | Top-up of floor pantries |
| Amenities | LN-04 | Amenity issues; LN-P02 |
| Discard | LN-05 | Discard / condemn |
| Counts | LN-06 | Physical counts |
| Par & Reorder | LN-07 | Par monitor, reorder |
| Requisitions | LN-08 | Store requisitions |
| Consumption | LN-09 | Amenity consumption vs occupancy |
| Uniform Room | LN-10 | Uniform issue and return |
| Reports | LN-11 | Report library |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| PR-02 | LN-07 |
| ST-P01 | LN-08 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Laundry (LA) | Linen exchange, batches and vendor challans move linen between locations. |
| Housekeeping Mobile App (HM) | HM-P06 supplies used per room reduce pantry stock. |
| Housekeeping (HK) | VIP preparations (HK-23) issue VIP amenities. |
| Stores (ST) / Purchase (PR) | Requisitions and purchase requests; receipts into the linen room. |
| HR & Payroll (HR) | Employees and uniform entitlement; deductions for lost uniforms. |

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

##### LN-01 – Linen & Amenities Dashboard
- **File:** `linen-and-amenities/ln-01-linen-and-amenities-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Linen & Amenities › Dashboard
- **Purpose:** Linen par health, amenity stock and alerts.
- **Used by:** Executive Housekeeper, Linen Room Attendant
- **Opened from:** Menu: Dashboard
- **Leads to:** LN-02, LN-03, LN-05, LN-06, LN-07
- **Specification:** Functional Specification section 5 › LN-01 – build every line.

*Tiles*

| Item | What it shows / does |
|---|---|
| Linen par level | Per category: total stock ÷ par sets (e.g. 2.7 of 3 par), red below reorder point |
| Linen in circulation | In rooms, pantries, laundry, vendor, linen room |
| Amenity stock | Days of stock left at current consumption |
| Pantries below par | Count with floors |
| Discards this month | Pieces and value |
| Count due | Next physical count date |
| Uniform requests | Pending |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens LN-02, LN-03, LN-05, LN-06 or LN-07 | LN-02, LN-03, LN-05, LN-06, LN-07 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Linen par level; Linen in circulation; Amenity stock; Pantries below par; Discards this month; Count due; Uniform requests |
| Writes | Nothing (view only) |
| Sends to | LN-02, LN-03, LN-05, LN-06, LN-07 |

➡ **Run the Screen Gate (A5) for LN-01. Record evidence. Mark Done. Only then start the next screen.**

##### LN-02 – Stock by Location
- **File:** `linen-and-amenities/ln-02-stock-by-location.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Stock
- **Purpose:** Quantity of every linen and amenity item at every location.
- **Used by:** Linen Room Attendant, Executive Housekeeper, Cost Controller
- **Opened from:** Menu: Stock; LN-01
- **Leads to:** LN-P01, LN-P03
- **Specification:** Functional Specification section 5 › LN-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item category | Multi-select | O | Bed linen, Bath linen, F&B linen, Amenities, Cleaning supplies, Uniforms | All |
| Location | Multi-select | O | Linen room, Pantry floor 1…n, Laundry soiled, Laundry clean, In rooms, Vendor, Uniform room, Department (F&B, Spa…) | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Item | Name, size, colour |
| Locations | Quantity per location |
| Total | Total in circulation |
| Par / reorder point | From LNS |
| Stock in par sets | Total ÷ (rooms × per-room quantity) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Item movements | Opens LN-P01 Item Movement History | LN-P01 |
| Transfer | Opens LN-P03 Stock Transfer | LN-P03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LN-P01 | Item Movement History | Pop-up | Every movement of an item |
| LN-P03 | Stock Transfer | Pop-up | Move stock between locations |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item; Locations; Total; Par / reorder point; Stock in par sets |
| Writes | Nothing (view only) |
| Sends to | LN-P01, LN-P03 |

**Pop-up LN-P01 – Item Movement History** (build as a `:target` modal inside `linen-and-amenities/ln-02-stock-by-location.html`). Every movement of an item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Movements | Display | A | Date, type (receipt, issue, exchange, batch, challan, used in room, discard, count adjustment), from, to, quantity, user, document | — |

| Button | What happens | Goes to |
|---|---|---|
| Export | Excel | closes / returns to the page with after-state |

**Pop-up LN-P03 – Stock Transfer** (build as a `:target` modal inside `linen-and-amenities/ln-02-stock-by-location.html`). Move stock between locations.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| From / to location | Dropdown | M | Different locations | — |
| Items / quantity | Grid | M | Not more than available | — |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Moves stock; prints transfer slip | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LN-02. Record evidence. Mark Done. Only then start the next screen.**

##### LN-03 – Pantry Par Issue
- **File:** `linen-and-amenities/ln-03-pantry-par-issue.html`
- **Type:** Form  ·  **In sidebar:** Yes – Linen & Amenities › Pantry Issue
- **Purpose:** Top up each floor pantry to its par from the linen room.
- **Used by:** Linen Room Attendant, Floor Supervisor
- **Opened from:** Menu: Pantry Issue; LN-01
- **Leads to:** LN-O01
- **Specification:** Functional Specification section 5 › LN-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Pantry | Dropdown | M | Floor pantries (LNS) | — |
| Lines | Grid | A | Item, pantry par, current quantity, quantity to issue (= par − current) | Calculated |
| Issue quantity | Number | M | Editable; cannot exceed linen room stock | Calculated |
| Received by | Signature | M | Floor supervisor | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Issue | Moves stock from linen room to pantry; prints LN-O01 issue slip | LN-O01 |
| Issue all floors | Builds the list for every pantry | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Pantry; Issue quantity; Received by |
| Sends to | LN-O01 |

➡ **Run the Screen Gate (A5) for LN-03. Record evidence. Mark Done. Only then start the next screen.**

##### LN-04 – Amenity Issues
- **File:** `linen-and-amenities/ln-04-amenity-issues.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Amenities
- **Purpose:** Guest amenities and supplies issued to attendants, pantries and VIP preparations.
- **Used by:** Linen Room Attendant, Floor Supervisor
- **Opened from:** Menu: Amenities
- **Leads to:** LN-P02
- **Specification:** Functional Specification section 5 › LN-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Issue no. / date | Display | A | — | — |
| To | Display | A | Attendant, pantry, VIP room | — |
| Items / quantity | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New issue | Opens LN-P02 Amenity Issue | LN-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LN-P02 | Amenity Issue | Pop-up | Issue amenities |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Issue no. / date; To; Items / quantity |
| Writes | Nothing (view only) |
| Sends to | LN-P02 |

**Pop-up LN-P02 – Amenity Issue** (build as a `:target` modal inside `linen-and-amenities/ln-04-amenity-issues.html`). Issue amenities to a person, pantry or VIP room.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Issue to | Radio + Lookup | M | Attendant, Pantry, Room (VIP preparation from HK-23) | — |
| Items | Grid | M | Amenity items with quantity; VIP standard pre-filled for VIP rooms (HKS-09) | — |
| Received by | Signature | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Moves stock; VIP preparation marked “amenities issued” in HK-23 | HK-23 |

➡ **Run the Screen Gate (A5) for LN-04. Record evidence. Mark Done. Only then start the next screen.**

##### LN-05 – Linen Discard
- **File:** `linen-and-amenities/ln-05-linen-discard.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Discard
- **Purpose:** Linen taken out of use (stained, torn, worn) with reason, approval and reuse.
- **Used by:** Linen Room Attendant, Executive Housekeeper
- **Opened from:** Menu: Discard; LN-01
- **Leads to:** LN-P04
- **Specification:** Functional Specification section 5 › LN-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Discard no. / date | Display | A | — | — |
| Items / quantity / value | Display | A | — | — |
| Reason | Display | A | Stain, Tear, Worn / thin, Colour faded, Lost, Wash-life reached | — |
| Reuse | Display | A | Rags, Donate, Destroy | — |
| Status | Display | A | Draft, Pending approval, Approved, Rejected | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New discard | Opens LN-P04 Discard Entry | LN-P04 |
| Approve | Approves (Executive Housekeeper); stock and value written off; cost posted (CC) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LN-P04 | Discard Entry | Pop-up | Record linen to discard |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Discard no. / date; Items / quantity / value; Reason; Reuse; Status |
| Writes | Nothing (view only) |
| Sends to | LN-P04 |

**Pop-up LN-P04 – Discard Entry** (build as a `:target` modal inside `linen-and-amenities/ln-05-linen-discard.html`). Record linen to discard.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | — | — |
| Quantity | Number | M | — | — |
| Reason | Dropdown | M | LNS discard reasons | — |
| Photo | Photo | O | Sample photo | — |
| Reuse | Dropdown | M | Rags, Donate, Destroy | Rags |
| Source | Dropdown | O | Laundry, Room, Vendor (damage – claim) | Laundry |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Sends for approval | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LN-05. Record evidence. Mark Done. Only then start the next screen.**

##### LN-06 – Physical Count
- **File:** `linen-and-amenities/ln-06-physical-count.html`
- **Type:** Form  ·  **In sidebar:** Yes – Linen & Amenities › Counts
- **Purpose:** Count all linen and amenities by location and compare with the system.
- **Used by:** Linen Room Attendant, Executive Housekeeper, Cost Controller
- **Opened from:** Menu: Counts; LN-01
- **Leads to:** LN-O02
- **Specification:** Functional Specification section 5 › LN-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Count date / type | Date / Dropdown | M | Monthly (amenities), Quarterly (linen), Annual | — |
| Locations | Multi-select | M | — | All |
| Lines | Grid | M | Item, location, system qty, counted qty, variance qty and value | — |
| Variance reason | Dropdown | C | Above tolerance: Loss, Theft suspected, Unrecorded discard, Count error | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Start count | Freezes system quantities (movements after the snapshot are kept separately) | stays on screen (show after-state) |
| Submit | Sends for approval; approved variances adjust stock | stays on screen (show after-state) |
| Print count sheet | Prints LN-O02 | LN-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Count date / type; Locations; Lines; Variance reason |
| Sends to | LN-O02 |

➡ **Run the Screen Gate (A5) for LN-06. Record evidence. Mark Done. Only then start the next screen.**

##### LN-07 – Par Monitor & Reorder
- **File:** `linen-and-amenities/ln-07-par-monitor-and-reorder.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Par & Reorder
- **Purpose:** Linen and amenity stock against par and reorder points, with purchase requests.
- **Used by:** Executive Housekeeper
- **Opened from:** Menu: Par & Reorder; LN-01
- **Leads to:** PR-02
- **Specification:** Functional Specification section 5 › LN-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Display | A | — | — |
| Par / reorder point / stock | Display | A | From LNS and LN-02 | — |
| Daily usage / lead time | Display | A | Average usage, supplier lead time | — |
| Suggested order | Display | A | Par − stock (rounded to pack size) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Create purchase request | Creates a purchase requisition in Purchase (PR-02) for selected lines | PR-02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item; Par / reorder point / stock; Daily usage / lead time; Suggested order |
| Writes | Nothing (view only) |
| Sends to | PR-02 |

➡ **Run the Screen Gate (A5) for LN-07. Record evidence. Mark Done. Only then start the next screen.**

##### LN-08 – Store Requisitions
- **File:** `linen-and-amenities/ln-08-store-requisitions.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Requisitions
- **Purpose:** Requisitions from housekeeping to the main stores for supplies and amenities.
- **Used by:** Linen Room Attendant, Executive Housekeeper
- **Opened from:** Menu: Requisitions
- **Leads to:** ST-P01
- **Specification:** Functional Specification section 5 › LN-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Requisition no. / date / status | Display | A | Draft, Submitted, Approved, Issued, Part issued, Rejected | — |
| Items | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New requisition | Opens ST-P01 Material Requisition in Stores with department Housekeeping | ST-P01 |
| Receive issue | Receives the stores issue into the linen room | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Requisition no. / date / status; Items |
| Writes | Nothing (view only) |
| Sends to | ST-P01 |

➡ **Run the Screen Gate (A5) for LN-08. Record evidence. Mark Done. Only then start the next screen.**

##### LN-09 – Amenity Consumption
- **File:** `linen-and-amenities/ln-09-amenity-consumption.html`
- **Type:** Analysis  ·  **In sidebar:** Yes – Linen & Amenities › Consumption
- **Purpose:** Amenity consumption per occupied room against the standard.
- **Used by:** Executive Housekeeper, Cost Controller
- **Opened from:** Menu: Consumption
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LN-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Date range | M | — | This month |
| Item | Display | A | Issued, occupied rooms, per occupied room, standard per room, variance % | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Excel / PDF | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LN-09. Record evidence. Mark Done. Only then start the next screen.**

##### LN-10 – Uniform Room
- **File:** `linen-and-amenities/ln-10-uniform-room.html`
- **Type:** List  ·  **In sidebar:** Yes – Linen & Amenities › Uniform Room
- **Purpose:** Uniform stock and issue to employees by entitlement; returns and replacements.
- **Used by:** Linen Room Attendant
- **Opened from:** Menu: Uniform Room
- **Leads to:** LN-P05
- **Specification:** Functional Specification section 5 › LN-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee | Display | A | Name, department, designation, size | — |
| Entitlement | Display | A | Sets per uniform type (LNS) | — |
| Issued / returned / due for replacement | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Issue / return | Opens LN-P05 Uniform Issue / Return | LN-P05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LN-P05 | Uniform Issue / Return | Pop-up | Issue, return or replace uniforms |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Employee; Entitlement; Issued / returned / due for replacement |
| Writes | Nothing (view only) |
| Sends to | LN-P05 |

**Pop-up LN-P05 – Uniform Issue / Return** (build as a `:target` modal inside `linen-and-amenities/ln-10-uniform-room.html`). Issue, return or replace an employee's uniform.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee | Lookup / Scan | M | — | — |
| Action | Radio | M | Issue, Return (on exit), Replace (damaged), Lost | Issue |
| Items / size / quantity | Grid | M | Within entitlement unless approved | — |
| Deduction | Toggle | C | Lost uniforms deducted through payroll (HR) when policy says | Off |
| Signature | Signature | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Updates uniform stock and the employee record; deduction sent to HR when set | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LN-10. Record evidence. Mark Done. Only then start the next screen.**

##### LN-11 – Linen & Amenities Reports
- **File:** `linen-and-amenities/ln-11-linen-and-amenities-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Linen & Amenities › Reports
- **Purpose:** All reports.
- **Used by:** Executive Housekeeper, Cost Controller, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LN-11 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | LN-R01 to LN-R07 |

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

➡ **Run the Screen Gate (A5) for LN-11. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Pantry top-up** – screen path: LN-03 → HM-P06 → LN-02
1. Each morning the linen room builds the pantry issue list from pantry par minus current stock (LN-03).
2. Linen is issued; the floor supervisor signs; stock moves from the linen room to the pantry.
3. Attendants use linen and amenities in rooms (HM-P06); pantry stock reduces.

**F2. Linen discard** – screen path: LA-06 / HM-P06 → LN-P04 → LN-05
1. Stained or torn linen found at the laundry or in rooms is set aside and recorded (LN-P04) with reason and reuse.
2. The Executive Housekeeper approves; stock is written off and the value goes to linen cost.

**F3. Count and reorder** – screen path: LN-06 → LN-07 → PR-02
1. On the count date stock is frozen and counted by location (LN-06); variances above tolerance need a reason.
2. After approval stock is adjusted.
3. LN-07 shows items below reorder point; purchase requests are created in Purchase.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Discard request*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | Entered | Linen attendant | Pending approval |
| Pending approval | Waiting | System | Approved, Rejected |
| Approved | Written off | Executive Housekeeper | — |
| Rejected | Returned to stock | Executive Housekeeper | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| LN-X01 | Stock movement engine | Every issue, exchange, batch, challan, room use, discard, count | Moves quantities between locations with a document reference |
| LN-X02 | Par and reorder monitor | Daily | Calculates par sets and reorder points; alerts when below |
| LN-X03 | Wash-life counter (optional, RFID) | Each wash batch | Counts washes per item batch; suggests retirement at the wash limit |

Build each output / report as a print-ready page in `linen-and-amenities/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| LN-O01 | Pantry issue slip | Items issued to a pantry | Print |
| LN-O02 | Count sheet | Items by location for counting | Print |
| LN-O03 | Discard note | Items discarded, reason, approval | PDF |
| LN-R01 | Linen inventory and par | Stock by location and par sets | Date |
| LN-R02 | Linen loss and discard | Discards and losses by reason, value | Period |
| LN-R03 | Count variance | Variance by item and location | Count |
| LN-R04 | Amenity consumption per occupied room | vs standard | Period |
| LN-R05 | Pantry issues | By floor and item | Period |
| LN-R06 | Uniform issue and replacement | By department | Period |
| LN-R07 | Linen and amenity cost | Cost per occupied room | Month |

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

1. **`docs/LN_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/LN_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/LN_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/LN_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Linen & Amenities Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/LN_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LN-01 | Linen & Amenities Dashboard | Main screen | linen-and-amenities/ln-01-linen-and-amenities-dashboard.html | Not started |  |
| LN-02 | Stock by Location | Main screen | linen-and-amenities/ln-02-stock-by-location.html | Not started |  |
| LN-P01 | Item Movement History | Pop-up | linen-and-amenities/ln-02-stock-by-location.html#ln-p01 | Not started |  |
| LN-P03 | Stock Transfer | Pop-up | linen-and-amenities/ln-02-stock-by-location.html#ln-p03 | Not started |  |
| LN-03 | Pantry Par Issue | Main screen | linen-and-amenities/ln-03-pantry-par-issue.html | Not started |  |
| LN-04 | Amenity Issues | Main screen | linen-and-amenities/ln-04-amenity-issues.html | Not started |  |
| LN-P02 | Amenity Issue | Pop-up | linen-and-amenities/ln-04-amenity-issues.html#ln-p02 | Not started |  |
| LN-05 | Linen Discard | Main screen | linen-and-amenities/ln-05-linen-discard.html | Not started |  |
| LN-P04 | Discard Entry | Pop-up | linen-and-amenities/ln-05-linen-discard.html#ln-p04 | Not started |  |
| LN-06 | Physical Count | Main screen | linen-and-amenities/ln-06-physical-count.html | Not started |  |
| LN-07 | Par Monitor & Reorder | Main screen | linen-and-amenities/ln-07-par-monitor-and-reorder.html | Not started |  |
| LN-08 | Store Requisitions | Main screen | linen-and-amenities/ln-08-store-requisitions.html | Not started |  |
| LN-09 | Amenity Consumption | Main screen | linen-and-amenities/ln-09-amenity-consumption.html | Not started |  |
| LN-10 | Uniform Room | Main screen | linen-and-amenities/ln-10-uniform-room.html | Not started |  |
| LN-P05 | Uniform Issue / Return | Pop-up | linen-and-amenities/ln-10-uniform-room.html#ln-p05 | Not started |  |
| LN-11 | Linen & Amenities Reports | Main screen | linen-and-amenities/ln-11-linen-and-amenities-reports.html | Not started |  |
| LN-X01 | Stock movement engine | Background process |  | Not started |  |
| LN-X02 | Par and reorder monitor | Background process |  | Not started |  |
| LN-X03 | Wash-life counter (optional, RFID) | Background process |  | Not started |  |
| LN-O01 | Pantry issue slip | Output / report | linen-and-amenities/print/ln-o01-pantry-issue-slip.html | Not started |  |
| LN-O02 | Count sheet | Output / report | linen-and-amenities/print/ln-o02-count-sheet.html | Not started |  |
| LN-O03 | Discard note | Output / report | linen-and-amenities/print/ln-o03-discard-note.html | Not started |  |
| LN-R01 | Linen inventory and par | Output / report | linen-and-amenities/print/ln-r01-linen-inventory-and-par.html | Not started |  |
| LN-R02 | Linen loss and discard | Output / report | linen-and-amenities/print/ln-r02-linen-loss-and-discard.html | Not started |  |
| LN-R03 | Count variance | Output / report | linen-and-amenities/print/ln-r03-count-variance.html | Not started |  |
| LN-R04 | Amenity consumption per occupied room | Output / report | linen-and-amenities/print/ln-r04-amenity-consumption-per-occupied-room.html | Not started |  |
| LN-R05 | Pantry issues | Output / report | linen-and-amenities/print/ln-r05-pantry-issues.html | Not started |  |
| LN-R06 | Uniform issue and replacement | Output / report | linen-and-amenities/print/ln-r06-uniform-issue-and-replacement.html | Not started |  |
| LN-R07 | Linen and amenity cost | Output / report | linen-and-amenities/print/ln-r07-linen-and-amenity-cost.html | Not started |  |
