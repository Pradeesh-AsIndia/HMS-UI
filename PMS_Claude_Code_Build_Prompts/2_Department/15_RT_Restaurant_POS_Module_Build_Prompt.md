# Restaurant POS Module (RT) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `RT-01_Restaurant_POS_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `RT-02_Restaurant_POS_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `RT-03_Restaurant_POS_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Restaurant POS Setup (RTS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Restaurant POS Module** – 10 main screens, 0 sub-screens (tabs / steps / panels), 7 pop-up windows, and static result states for 6 background processes and 14 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Restaurant POS module used in every food and beverage outlet: restaurant, bar, in-room dining (room service), pool bar, lounge, cafe and takeaway. It covers shift opening, the table layout, order taking with modifiers and course timing, kitchen order tickets (KOT) to the kitchen display or printers, table booking, room-service orders, bill printing with GST, splitting and merging, discounts and complimentaries with approval, settlement by cash, card, UPI, room posting, company credit or staff meal, void and cancellation control, the outlet day close, and outlet reports including cover analysis.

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
4. Create **`docs/RT_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/RT_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Restaurant POS Module build – HTML + CSS only, follow docs/RT_BUILD_INSTRUCTIONS.md and docs/RT_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/RT_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Check / CheckLine / KOT, Bill / Settlement / OutletDay – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/RT_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `restaurant-pos/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="RT-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="rt-p01" data-code="RT-P01">`, opened by `href="#rt-p01"` (or from another page `page.html#rt-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| POS Home | RT-01 | Outlet and shift; RT-02 tables |
| Tables | RT-02 | Table layout |
| Order | RT-03 | Order taking |
| Bills | RT-05 | Bill and settlement |
| Room Service | RT-06 | In-room dining orders |
| Takeaway | RT-07 | Counter orders |
| Table Booking | RT-08 | Reservations and waitlist |
| Open Checks | RT-09 | All open orders and bills |
| Day Close | RT-10 | Shift and outlet close |
| Reports | RT-11 | Outlet reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| FD-P58 | RT-10 |
| FD-X02 | RT-05 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Kitchen Display (KT) | KOTs go to kitchen stations; ready status comes back to the POS. |
| Front Desk (FD) | Room postings to the guest folio (FD-X02); in-house guest check; credit limit; city ledger accounts. |
| Restaurant POS Setup (RTS) | Outlets, menus, items, modifiers, prices, taxes, tables, printers, discounts, payment modes. |
| Cost Control (CC) / Stores (ST) | Item sales for recipe-based consumption and food cost. |
| General Ledger (AC) / Tax (TX) | Day-close revenue and tax postings; GST invoices. |
| Guest Relations | Guest profile and preferences shown on room-service orders. |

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

##### RT-01 – POS Home
- **File:** `restaurant-pos/rt-01-pos-home.html`
- **Type:** Home  ·  **In sidebar:** Yes – Restaurant POS › POS Home
- **Purpose:** Choose outlet and shift, enter the opening float, see outlet status.
- **Used by:** All POS users
- **Opened from:** Menu: POS Home
- **Leads to:** RT-02, RT-06, RT-07, RT-09, RT-10
- **Specification:** Functional Specification section 5 › RT-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Outlet | Dropdown | M | Outlets the user can use (RTS-02) | Last used |
| Shift | Display | A | Current shift; opening requires float | — |
| Opening float | Currency | C | Cashier role on shift open | From RTS |
| Outlet status | Display | A | Open tables, open checks, covers so far, sales so far | — |
| Messages | Display | A | 86'd items (not available), specials of the day | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open shift | Records float; opens RT-02 Table Layout | RT-02 |
| Tables | Opens RT-02 Table Layout | RT-02 |
| Room service | Opens RT-06 Room Service Orders | RT-06 |
| Takeaway | Opens RT-07 Takeaway Order | RT-07 |
| Open checks | Opens RT-09 Open Checks | RT-09 |
| Day close | Opens RT-10 Day Close | RT-10 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Shift; Outlet status; Messages |
| Writes | Saves: Outlet; Opening float |
| Sends to | RT-02, RT-06, RT-07, RT-09, RT-10 |

➡ **Run the Screen Gate (A5) for RT-01. Record evidence. Mark Done. Only then start the next screen.**

##### RT-02 – Table Layout
- **File:** `restaurant-pos/rt-02-table-layout.html`
- **Type:** Board  ·  **In sidebar:** Yes – Restaurant POS › Tables
- **Purpose:** Floor plan of tables with live status; start or continue an order.
- **Used by:** Steward, Captain, Cashier
- **Opened from:** Menu: Tables; RT-01, RT-03
- **Leads to:** RT-P01, RT-03, RT-P02, RT-08
- **Layout:** Sections (indoor, outdoor, bar) as tabs; tables as shapes coloured by status; timer since order; covers.
- **Specification:** Functional Specification section 5 › RT-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Table | Display | A | Number, seats, section | — |
| Status | Display | A | Free, Seated, Ordered, Food served, Bill printed, Paid – to clear, Reserved, Blocked | — |
| Covers / steward / time | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap free table | Opens RT-P01 Open Table | RT-P01 |
| Tap occupied table | Opens RT-03 Order Entry for the check | RT-03 |
| Transfer table | Opens RT-P02 Transfer / Merge Tables | RT-P02 |
| Reserve / block | Opens RT-08 Table Booking for the table | RT-08 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RT-P01 | Open Table | Pop-up | Start a check for a table |
| RT-P02 | Transfer / Merge Tables | Pop-up | Move or merge checks |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Table; Status; Covers / steward / time |
| Writes | Nothing (view only) |
| Sends to | RT-P01, RT-03, RT-P02, RT-08 |

**Pop-up RT-P01 – Open Table** (build as a `:target` modal inside `restaurant-pos/rt-02-table-layout.html`; also opened from RT-08). Start a check.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Covers | Number | M | 1–seats × 2 | 2 |
| Steward | Lookup | M | — | Current user |
| Guest type | Radio | M | Walk-in, In-house guest, Table booking, Staff, Complimentary | Walk-in |
| Room no. | Lookup | C | For in-house guests (validated live; shows guest name, credit allowed) | — |
| Booking | Lookup | C | From RT-08 | — |

| Button | What happens | Goes to |
|---|---|---|
| Open | Creates the check; opens RT-03 Order Entry | RT-03 |

**Pop-up RT-P02 – Transfer / Merge Tables** (build as a `:target` modal inside `restaurant-pos/rt-02-table-layout.html`). Move a check to another table or merge checks.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| From / to table | Lookup | M | — | — |
| Action | Radio | M | Transfer, Merge, Move selected items | Transfer |
| Reason | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Moves or merges; logged | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RT-02. Record evidence. Mark Done. Only then start the next screen.**

##### RT-03 – Order Entry
- **File:** `restaurant-pos/rt-03-order-entry.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Take the order: items, modifiers, notes, seats and courses; send KOTs.
- **Used by:** Steward, Captain, Bartender
- **Opened from:** RT-02, RT-06, RT-09
- **Leads to:** RT-X01, RT-P03, RT-P04, RT-05, RT-P05, RT-02
- **Layout:** Left: categories and item buttons (search on top). Right: the check with lines grouped by course; action buttons at the bottom (Send KOT, Hold, Bill, More).
- **Specification:** Functional Specification section 5 › RT-03 – build every line.

*Check header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Check no. | Auto | A | Outlet prefix + number | Generated |
| Table / covers / steward / guest type / room | Display | A | From RT-P01 | — |

*Item line*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Button / search | M | Available items of the outlet's active menu for the time (breakfast / lunch / dinner / all-day) | — |
| Quantity | Number | M | Decimal for weight-based items | 1 |
| Modifiers | Multi-select | C | Mandatory groups (e.g. cooking level, spice level, choice of side) and optional add-ons with price | — |
| Note to kitchen | Text | O | Allergy, no onion, Jain | — |
| Seat | Number | O | For split by seat | — |
| Course | Dropdown | O | Starter, Main, Dessert, Beverage; fire later | Item default |
| Price | Currency | A | From price level (normal, happy hour, room service) | Price list |
| Open item | Text + Currency | C | Only with permission; needs name, price, tax class | — |

*Totals*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Sub-total / discounts / service charge (optional, guest's choice) / GST / total | Display | A | — | Calculated |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Send KOT | Sends new lines as KOT to kitchen stations (KT) and printers (RT-X01); lines locked | RT-X01 |
| Hold / fire course | Holds a course; Fire sends it later | stays on screen (show after-state) |
| Cancel item | Opens RT-P03 Void / Cancel Item | RT-P03 |
| Discount | Opens RT-P04 Discount / Complimentary | RT-P04 |
| Print bill | Opens RT-05 Bill & Settlement and prints the bill | RT-05 |
| Split / merge | Opens RT-P05 Split Bill | RT-P05 |
| Reprint KOT | Reprints with “Duplicate” mark (logged) | stays on screen (show after-state) |
| Back to tables | Returns to RT-02 | RT-02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RT-P03 | Void / Cancel Item | Pop-up | Cancel an item before or after KOT |
| RT-P04 | Discount / Complimentary | Pop-up | Apply a discount or comp |
| RT-P05 | Split Bill | Pop-up | Split by seat, item or amount |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Menu, prices, modifiers (RTS), room / guest (FD) |
| Writes | Check, lines, KOTs |
| Sends to | Kitchen Display (KT-02), printers, RT-05 |

**Pop-up RT-P03 – Void / Cancel Item** (build as a `:target` modal inside `restaurant-pos/rt-03-order-entry.html`). Cancel items with reason; after KOT needs approval.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lines | Multi-select | M | — | — |
| Quantity | Number | M | — | Line quantity |
| Reason | Dropdown | M | Guest changed mind, Wrong order, Kitchen delay, Quality complaint, Out of stock | — |
| Prepared already | Radio | C | After KOT: Yes (wastage), No | — |
| Approver PIN | PIN | C | After KOT | — |

| Button | What happens | Goes to |
|---|---|---|
| Confirm | Cancels lines; cancellation KOT sent to the kitchen; wastage recorded for cost control when prepared | closes / returns to the page with after-state |

**Pop-up RT-P04 – Discount / Complimentary** (build as a `:target` modal inside `restaurant-pos/rt-03-order-entry.html`). Apply a discount or complimentary within limits.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Radio | M | Discount %, Discount amount, Complimentary (100%), Staff / house use, Loyalty / member discount | — |
| Applies to | Radio | M | Whole bill, Selected items, Category (food / beverage) | Whole bill |
| Value | Number | C | Within role limit; above needs approver PIN or remote approval (DA-03) | — |
| Reason / authorised by | Dropdown / Lookup | M | Discount reasons (RTS) | — |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Recalculates tax on the discounted value; logged with approver | closes / returns to the page with after-state |

**Pop-up RT-P05 – Split Bill** (build as a `:target` modal inside `restaurant-pos/rt-03-order-entry.html`). Split a check.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Method | Radio | M | By seat, By item (drag items), Equal parts (n), By amount | By item |
| Parts | Display | A | Resulting checks | — |

| Button | What happens | Goes to |
|---|---|---|
| Apply | Creates separate checks under the same table | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RT-03. Record evidence. Mark Done. Only then start the next screen.**

##### RT-05 – Bill & Settlement
- **File:** `restaurant-pos/rt-05-bill-and-settlement.html`
- **Type:** Form  ·  **In sidebar:** Yes – Restaurant POS › Bills
- **Purpose:** Print the bill and settle it with one or more payment modes.
- **Used by:** Outlet Cashier, Captain (where allowed)
- **Opened from:** Menu: Bills; RT-03, RT-07, RT-09
- **Leads to:** RT-O02, FD-X02, RT-P06, RT-P07
- **Specification:** Functional Specification section 5 › RT-05 – build every line.

*Bill*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bill no. | Auto | A | GST invoice series per outlet (RTS) | Generated |
| Items / modifiers / discounts / service charge / CGST / SGST / round-off / total | Display | A | — | Calculated |
| Customer GSTIN / name | Text | O | For B2B bill; GSTIN validated | — |
| Reprint count | Display | A | Reprints marked Duplicate; count shown | — |

*Settlement lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Mode | Dropdown | M | Cash, Card (machine), UPI (QR), Room posting, Company / city ledger, Staff meal, Complimentary (house), Voucher / gift card, Foreign currency | — |
| Amount | Currency | M | Sum must equal total (change for cash) | Balance |
| Card / UPI ref | Text | C | Approval code / UTR | — |
| Room no. / guest | Lookup | C | In-house, posting allowed, credit limit check; guest signature on bill | — |
| Company account | Lookup | C | City ledger accounts allowed for outlet charges | — |
| Tip | Currency | O | Card / UPI tips recorded for distribution | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Print bill | Prints / sends bill (RT-O02) | RT-O02 |
| Settle | Settles; room postings go to the folio (FD-X02) with outlet charge code; table becomes Paid – to clear | FD-X02 |
| Send e-bill | Sends the bill by WhatsApp / email | stays on screen (show after-state) |
| Re-open bill | Opens RT-P06 Re-open Settled Bill | RT-P06 |
| Void bill | Opens RT-P07 Void Bill | RT-P07 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| RT-P06 | Re-open Settled Bill | Pop-up | Re-open a settled bill with approval |
| RT-P07 | Void Bill | Pop-up | Void a whole bill with approval |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Check, payment modes (RTS), folio and credit (FD), accounts |
| Writes | Bill, settlement, room posting |
| Sends to | Folio (FD-08), day close, GL |

**Pop-up RT-P06 – Re-open Settled Bill** (build as a `:target` modal inside `restaurant-pos/rt-05-bill-and-settlement.html`). Re-open a settled bill (same business date) with reason and approval.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bill | Display | A | — | — |
| Reason | Dropdown | M | Wrong mode, Wrong room, Guest dispute, Discount missed | — |
| Approver PIN | PIN | M | Manager | — |

| Button | What happens | Goes to |
|---|---|---|
| Re-open | Reverses settlement (room posting reversed on folio) and re-opens the check; logged | closes / returns to the page with after-state |

**Pop-up RT-P07 – Void Bill** (build as a `:target` modal inside `restaurant-pos/rt-05-bill-and-settlement.html`). Void a whole bill; the number is kept and marked void.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bill | Display | A | — | — |
| Reason | Dropdown | M | — | — |
| Approver PIN | PIN | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Void | Bill marked void; shown in void report; KOT items recorded as wastage if prepared | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for RT-05. Record evidence. Mark Done. Only then start the next screen.**

##### RT-06 – Room Service Orders
- **File:** `restaurant-pos/rt-06-room-service-orders.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Restaurant POS › Room Service
- **Purpose:** In-room dining orders by phone with delivery tracking.
- **Used by:** Room Service Order Taker, Captain
- **Opened from:** Menu: Room Service; RT-01
- **Leads to:** RT-03
- **Specification:** Functional Specification section 5 › RT-06 – build every line.

*New order*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room no. | Lookup | M | In-house; shows guest name, VIP, preferences, allergies, posting allowed | — |
| Caller / covers | Text / Number | M | — | — |
| Items / modifiers / notes | As RT-03 | M | Room-service menu and price level; tray charge | — |
| Requested time | Radio | M | ASAP, Scheduled (breakfast door-knob order) | ASAP |
| Promised time | Display | A | Kitchen time + delivery minutes | Calculated |

*Tracking*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Status | Display | A | Ordered, In kitchen, Ready, Out for delivery, Delivered, Tray to clear, Tray cleared | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Send KOT | As RT-03 | RT-03 |
| Assign delivery | Assigns a server; status Out for delivery | stays on screen (show after-state) |
| Delivered | Records time; bill signed and posted to the room (or paid) | stays on screen (show after-state) |
| Tray clearance | Creates a tray pick-up reminder after N minutes (RTS) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Promised time; Status |
| Writes | Saves: Room no.; Caller / covers; Items / modifiers / notes; Requested time |
| Sends to | RT-03 |

➡ **Run the Screen Gate (A5) for RT-06. Record evidence. Mark Done. Only then start the next screen.**

##### RT-07 – Takeaway / Counter Order
- **File:** `restaurant-pos/rt-07-takeaway-counter-order.html`
- **Type:** Form  ·  **In sidebar:** Yes – Restaurant POS › Takeaway
- **Purpose:** Quick orders without a table (counter, cafe, takeaway, delivery partner).
- **Used by:** Cashier
- **Opened from:** Menu: Takeaway; RT-01
- **Leads to:** RT-05
- **Specification:** Functional Specification section 5 › RT-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Customer name / phone | Text | O | — | — |
| Order type | Radio | M | Takeaway, Counter, Delivery partner | Takeaway |
| Items | As RT-03 | M | Packaging charge where set | — |
| Token no. | Auto | A | Shown on kitchen display | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Send KOT and settle | Sends KOT; opens RT-05 for payment | RT-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Customer name / phone; Order type; Items |
| Sends to | RT-05 |

➡ **Run the Screen Gate (A5) for RT-07. Record evidence. Mark Done. Only then start the next screen.**

##### RT-08 – Table Booking
- **File:** `restaurant-pos/rt-08-table-booking.html`
- **Type:** Calendar / List  ·  **In sidebar:** Yes – Restaurant POS › Table Booking
- **Purpose:** Table reservations and waitlist.
- **Used by:** Captain, Outlet Manager, Front Desk (for guests)
- **Opened from:** Menu: Table Booking; RT-02
- **Leads to:** RT-P01
- **Specification:** Functional Specification section 5 › RT-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date / time / covers | Date / Time / Number | M | Outlet hours and capacity | — |
| Guest name / phone / room | Text / Lookup | M | — | — |
| Table / section preference | Lookup | O | — | — |
| Occasion / notes | Text | O | Birthday, anniversary, allergy | — |
| Status | Dropdown | A | Booked, Confirmed, Seated, No-show, Cancelled, Waitlist | Booked |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New booking | Saves; confirmation message to guest (optional) | stays on screen (show after-state) |
| Seat | Opens RT-P01 Open Table for the booking | RT-P01 |
| No-show / cancel | Updates status | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Date / time / covers; Guest name / phone / room; Table / section preference; Occasion / notes |
| Sends to | RT-P01 |

➡ **Run the Screen Gate (A5) for RT-08. Record evidence. Mark Done. Only then start the next screen.**

##### RT-09 – Open Checks
- **File:** `restaurant-pos/rt-09-open-checks.html`
- **Type:** List  ·  **In sidebar:** Yes – Restaurant POS › Open Checks
- **Purpose:** All open checks and unsettled bills of the outlet.
- **Used by:** Cashier, Outlet Manager
- **Opened from:** Menu: Open Checks; RT-01
- **Leads to:** RT-03, RT-05
- **Specification:** Functional Specification section 5 › RT-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Check / table / steward / opened at / amount / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens RT-03 Order Entry | RT-03 |
| Settle | Opens RT-05 Bill & Settlement | RT-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Check / table / steward / opened at / amount / status |
| Writes | Nothing (view only) |
| Sends to | RT-03, RT-05 |

➡ **Run the Screen Gate (A5) for RT-09. Record evidence. Mark Done. Only then start the next screen.**

##### RT-10 – Day Close
- **File:** `restaurant-pos/rt-10-day-close.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – Restaurant POS › Day Close
- **Purpose:** Close the shift and the outlet's business day.
- **Used by:** Outlet Cashier, Outlet Manager, Income Auditor
- **Opened from:** Menu: Day Close; RT-01
- **Leads to:** RT-O03, FD-P58
- **Specification:** Functional Specification section 5 › RT-10 – build every line.

*Step 1 – Checks*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Open checks | Display | A | Must be zero (settle, transfer to next shift with approval, or void) | — |
| Unsent KOTs / not-billed KOTs | Display | A | KOTs without a bill flagged (control) | — |

*Step 2 – Cash count*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Denominations | Grid | M | Count of notes and coins | — |
| Expected cash | Display | A | Float + cash sales − paid-outs | — |
| Difference | Display | A | Reason required if non-zero | — |

*Step 3 – Summary*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Sales by mode / category / covers / discounts / voids | Display | A | — | — |
| Card machine batch total | Currency | M | Entered from the terminal settlement slip; must match card sales | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Close shift | Closes the cashier shift; prints RT-O03 shift report; cash handed to finance (FD-P58 style slip) | RT-O03, FD-P58 |
| Close outlet day | Locks the business date for the outlet; revenue and tax summary sent to General Ledger (AC) and item sales to Cost Control | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Open checks; Unsent KOTs / not-billed KOTs; Expected cash; Difference; Sales by mode / category / covers / discounts / voids |
| Writes | Saves: Denominations; Card machine batch total |
| Sends to | RT-O03, FD-P58 |

➡ **Run the Screen Gate (A5) for RT-10. Record evidence. Mark Done. Only then start the next screen.**

##### RT-11 – Outlet Reports
- **File:** `restaurant-pos/rt-11-outlet-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Restaurant POS › Reports
- **Purpose:** Outlet reports.
- **Used by:** Outlet Manager, F&B Manager, GM, Accounts
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › RT-11 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | RT-R01 to RT-R10 |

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

➡ **Run the Screen Gate (A5) for RT-11. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Dine-in order to settlement** – screen path: RT-02 → RT-P01 → RT-03 → KT-02 → RT-05 → RT-X02 → FD-08
1. The steward opens a table (RT-P01) with covers and guest type; in-house guests are validated by room number.
2. Items are added with modifiers and notes (RT-03); Send KOT routes lines to kitchen stations (RT-X01).
3. The kitchen prepares on the display (KT) and marks ready; the steward serves.
4. The bill is printed (RT-05) with GST; discounts within limit or with approval.
5. The cashier settles by cash, card, UPI, room posting or company account; room postings reach the guest folio at once.
6. The table is cleared and becomes free.

**F2. In-room dining** – screen path: RT-06 → KT-02 → RT-X02 → FD-08
1. The order taker validates the room and takes the order with requested time (RT-06).
2. KOT goes to the kitchen; promised time shown to the guest.
3. The server delivers; the guest signs; the charge posts to the room.
4. A tray clearance reminder is created for housekeeping / room service.

**F3. Void and cancellation control** – screen path: RT-P03 / RT-P06 / RT-P07 → RT-R04
1. Before KOT, stewards can remove items freely.
2. After KOT, cancellation needs a reason and manager PIN; the kitchen gets a cancellation KOT; prepared food is recorded as wastage.
3. Settled bills can be re-opened only on the same business date with approval; whole bills can be voided only with approval.
4. All voids, cancels and re-opens appear in the income audit reports.

**F4. Outlet day close** – screen path: RT-09 → RT-10 → RT-X06 → AC / CC
1. At the end of the shift the cashier settles or transfers all open checks; KOTs without bills are explained.
2. Cash is counted by denomination and compared with expected cash; card batch totals are entered.
3. The shift report is printed and cash handed over.
4. The outlet day is closed; revenue and tax summaries post to the General Ledger and item sales go to Cost Control.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Check / bill*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Open | Table opened, ordering | Steward | Bill printed, Void |
| Bill printed | Bill given to guest | Steward / cashier | Settled, Open (add items with reprint control) |
| Settled | Paid / posted | Cashier | Re-opened (same day, approval) |
| Re-opened | Back to open | Manager | Bill printed |
| Void | Cancelled whole bill | Manager | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| RT-X01 | KOT router | Send KOT | Sends each line to its kitchen station (KDS) and / or printer by RTS routing; prints when KDS is offline |
| RT-X02 | Room posting | Settle to room | Validates in-house guest and credit; posts to folio with outlet charge code via FD-X02 |
| RT-X03 | Price engine | Line added | Applies price level, happy hour, modifiers, discounts and GST rules |
| RT-X04 | Offline sync | Connection change | Queues orders locally and syncs; blocks room posting while offline |
| RT-X05 | Not-billed KOT monitor | Day close / every 30 min | Lists KOTs without bills for audit |
| RT-X06 | Day-close poster | Outlet day close | Sends revenue, tax, discounts, payment summary to GL; item sales to Cost Control |

Build each output / report as a print-ready page in `restaurant-pos/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| RT-O01 | KOT / BOT | Items by station with table, steward, notes, time | Kitchen printer / KDS |
| RT-O02 | Bill (GST invoice) | Items, tax, total, GSTIN, QR for UPI | Print / e-bill |
| RT-O03 | Shift report | Sales and cash by mode | Print / PDF |
| RT-O04 | Room service tray slip | Order and delivery | Print |
| RT-R01 | Outlet sales summary | Sales by outlet, meal period, category, mode | Date range · PDF / Excel |
| RT-R02 | Item sales (menu engineering) | Quantity, revenue, contribution by item | Period |
| RT-R03 | Covers and average check | Covers, average check by meal period | Period |
| RT-R04 | Voids and cancellations | KOT cancels, void bills with reason and approver | Period |
| RT-R05 | Discounts and complimentary | By reason, approver | Period |
| RT-R06 | Not-billed KOTs | KOTs without bills | Date |
| RT-R07 | Room postings | Outlet charges posted to rooms | Date |
| RT-R08 | Steward performance | Sales, covers, upsell | Period |
| RT-R09 | Room service timing | Order to delivery minutes | Period |
| RT-R10 | GST outlet sales register | Bills with tax for returns | Month |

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

1. **`docs/RT_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/RT_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/RT_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/RT_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Restaurant POS Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/RT_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| RT-01 | POS Home | Main screen | restaurant-pos/rt-01-pos-home.html | Not started |  |
| RT-02 | Table Layout | Main screen | restaurant-pos/rt-02-table-layout.html | Not started |  |
| RT-P01 | Open Table | Pop-up | restaurant-pos/rt-02-table-layout.html#rt-p01 | Not started |  |
| RT-P02 | Transfer / Merge Tables | Pop-up | restaurant-pos/rt-02-table-layout.html#rt-p02 | Not started |  |
| RT-03 | Order Entry | Main screen | restaurant-pos/rt-03-order-entry.html | Not started |  |
| RT-P03 | Void / Cancel Item | Pop-up | restaurant-pos/rt-03-order-entry.html#rt-p03 | Not started |  |
| RT-P04 | Discount / Complimentary | Pop-up | restaurant-pos/rt-03-order-entry.html#rt-p04 | Not started |  |
| RT-P05 | Split Bill | Pop-up | restaurant-pos/rt-03-order-entry.html#rt-p05 | Not started |  |
| RT-05 | Bill & Settlement | Main screen | restaurant-pos/rt-05-bill-and-settlement.html | Not started |  |
| RT-P06 | Re-open Settled Bill | Pop-up | restaurant-pos/rt-05-bill-and-settlement.html#rt-p06 | Not started |  |
| RT-P07 | Void Bill | Pop-up | restaurant-pos/rt-05-bill-and-settlement.html#rt-p07 | Not started |  |
| RT-06 | Room Service Orders | Main screen | restaurant-pos/rt-06-room-service-orders.html | Not started |  |
| RT-07 | Takeaway / Counter Order | Main screen | restaurant-pos/rt-07-takeaway-counter-order.html | Not started |  |
| RT-08 | Table Booking | Main screen | restaurant-pos/rt-08-table-booking.html | Not started |  |
| RT-09 | Open Checks | Main screen | restaurant-pos/rt-09-open-checks.html | Not started |  |
| RT-10 | Day Close | Main screen | restaurant-pos/rt-10-day-close.html | Not started |  |
| RT-11 | Outlet Reports | Main screen | restaurant-pos/rt-11-outlet-reports.html | Not started |  |
| RT-X01 | KOT router | Background process |  | Not started |  |
| RT-X02 | Room posting | Background process |  | Not started |  |
| RT-X03 | Price engine | Background process |  | Not started |  |
| RT-X04 | Offline sync | Background process |  | Not started |  |
| RT-X05 | Not-billed KOT monitor | Background process |  | Not started |  |
| RT-X06 | Day-close poster | Background process |  | Not started |  |
| RT-O01 | KOT / BOT | Output / report | restaurant-pos/print/rt-o01-kot-bot.html | Not started |  |
| RT-O02 | Bill (GST invoice) | Output / report | restaurant-pos/print/rt-o02-bill-gst-invoice.html | Not started |  |
| RT-O03 | Shift report | Output / report | restaurant-pos/print/rt-o03-shift-report.html | Not started |  |
| RT-O04 | Room service tray slip | Output / report | restaurant-pos/print/rt-o04-room-service-tray-slip.html | Not started |  |
| RT-R01 | Outlet sales summary | Output / report | restaurant-pos/print/rt-r01-outlet-sales-summary.html | Not started |  |
| RT-R02 | Item sales (menu engineering) | Output / report | restaurant-pos/print/rt-r02-item-sales-menu-engineering.html | Not started |  |
| RT-R03 | Covers and average check | Output / report | restaurant-pos/print/rt-r03-covers-and-average-check.html | Not started |  |
| RT-R04 | Voids and cancellations | Output / report | restaurant-pos/print/rt-r04-voids-and-cancellations.html | Not started |  |
| RT-R05 | Discounts and complimentary | Output / report | restaurant-pos/print/rt-r05-discounts-and-complimentary.html | Not started |  |
| RT-R06 | Not-billed KOTs | Output / report | restaurant-pos/print/rt-r06-not-billed-kots.html | Not started |  |
| RT-R07 | Room postings | Output / report | restaurant-pos/print/rt-r07-room-postings.html | Not started |  |
| RT-R08 | Steward performance | Output / report | restaurant-pos/print/rt-r08-steward-performance.html | Not started |  |
| RT-R09 | Room service timing | Output / report | restaurant-pos/print/rt-r09-room-service-timing.html | Not started |  |
| RT-R10 | GST outlet sales register | Output / report | restaurant-pos/print/rt-r10-gst-outlet-sales-register.html | Not started |  |
