# Minibar Module (MB) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `MB-01_Minibar_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `MB-02_Minibar_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `MB-03_Minibar_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Minibar Setup (MBS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Minibar Module** – 9 main screens, 4 sub-screens (tabs / steps / panels), 6 pop-up windows, and static result states for 5 background processes and 10 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Minibar module: checking in-room minibars, posting consumption to the guest folio, late charges after check-out, disputes and reversals, replenishment from the minibar store, expiry control, minibar locks, periodic stock counts with variance, and minibar reports.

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
4. Create **`docs/MB_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/MB_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Minibar Module build – HTML + CSS only, follow docs/MB_BUILD_INSTRUCTIONS.md and docs/MB_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/MB_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: MinibarCheck, MinibarCharge, MinibarStock / StockCount – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/MB_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `minibar/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="MB-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="mb-p01" data-code="MB-P01">`, opened by `href="#mb-p01"` (or from another page `page.html#mb-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | MB-01 | Today's checks, postings, disputes, expiry |
| Rooms | MB-02 | Room minibar status |
| Posting Queue | MB-03 | Pending and posted consumption |
| Replenishment | MB-04 | Restock lists and carts |
| Minibar Store | MB-05 | Store stock and issues |
| Expiry | MB-06 | Items expiring |
| Locks | MB-07 | Locked rooms |
| Stock Count | MB-08 | Counts and variance |
| Reports | MB-09 | Report library |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| ST-02 | MB-05 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Housekeeping Mobile App (HM) | HM-P03 count during cleaning. |
| Front Desk (FD) | Folio posting (FD-X02), late charges, dispute reversal (FD-P11), departure check request from FD-14. |
| Minibar Setup (MBS) | Items, prices, layouts, grace period, posting and lock rules, complimentary rules. |
| Stores (ST) | Minibar store requisitions and issues; cost of items. |
| Cost Control (CC) | Minibar cost and variance. |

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

##### MB-01 – Minibar Dashboard
- **File:** `minibar/mb-01-minibar-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Minibar › Dashboard
- **Purpose:** Minibar position today.
- **Used by:** Minibar Manager, Minibar Attendant
- **Opened from:** Menu: Dashboard
- **Leads to:** MB-02, MB-03, MB-06, MB-05, MB-P01, MB-04
- **Specification:** Functional Specification section 5 › MB-01 – build every line.

*Tiles*

| Item | What it shows / does |
|---|---|
| Rooms checked / to check | Departures and stayovers due for a check today |
| Departure checks pending | Guests checking out without a minibar check |
| Pending postings | Consumption within the grace period |
| Posted today | Amount and items |
| Late charges | Charges after check-out, amount, not recovered |
| Disputes | Open disputes |
| Expiring this week | Items and rooms |
| Store stock low | Items below minimum in the minibar store |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens MB-02, MB-03, MB-06 or MB-05 filtered | MB-02, MB-03, MB-06, MB-05 |
| New count | Opens MB-P01 Minibar Count Entry | MB-P01 |
| Replenishment list | Opens MB-04 Replenishment | MB-04 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Rooms checked / to check; Departure checks pending; Pending postings; Posted today; Late charges; Disputes; Expiring this week; Store stock low |
| Writes | Nothing (view only) |
| Sends to | MB-02, MB-03, MB-06, MB-05, MB-P01, MB-04 |

➡ **Run the Screen Gate (A5) for MB-01. Record evidence. Mark Done. Only then start the next screen.**

##### MB-02 – Room Minibar Status
- **File:** `minibar/mb-02-room-minibar-status.html`
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Rooms
- **Purpose:** Every room's minibar: last check, stock against layout, consumption today, lock and complimentary flags.
- **Used by:** Minibar Attendant, Minibar Manager, Front Desk (view)
- **Opened from:** Menu: Rooms; MB-01
- **Leads to:** MB-P01, MB-P04, MB-P05
- **Specification:** Functional Specification section 5 › MB-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Floor / room type | Multi-select | O | — | All |
| Check due | Dropdown | O | Departure today, Stayover, Not checked > 24 h | — |

*Columns*

| Item | What it shows / does |
|---|---|
| Room / guest status | Room, occupancy, departure today flag |
| Layout | Minibar layout (MBS) and par items |
| Last check | Date-time and by whom |
| Missing vs layout | Items to replenish |
| Today's consumption | Items and amount (pending / posted) |
| Flags | Locked, Alcohol-free, Complimentary, Sensor fault |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Count | Opens MB-P01 Minibar Count Entry for the room | MB-P01 |
| Lock / unlock | Opens MB-P04 Lock / Unlock | MB-P04 |
| Room history | Opens MB-P05 Room Minibar History | MB-P05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MB-P01 | Minibar Count Entry | Pop-up | Record consumption and replenishment |
| MB-P04 | Lock / Unlock | Pop-up | Lock a minibar or mark alcohol-free |
| MB-P05 | Room Minibar History | Pop-up | Checks and postings of a room |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room / guest status; Layout; Last check; Missing vs layout; Today's consumption; Flags |
| Writes | Nothing (view only) |
| Sends to | MB-P01, MB-P04, MB-P05 |

**Pop-up MB-P01 – Minibar Count Entry** (build as a `:target` modal inside `minibar/mb-02-room-minibar-status.html`; also opened from MB-01). Record what was consumed and what was refilled in a room.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Lookup / Scan | M | — | Selected |
| Check type | Radio | M | Daily, Departure, Arrival (pre-check), Audit | Daily |
| Item lines | Grid | A | Items of the room layout with picture, par, price | MBS |
| Consumed | Number | O | 0 to par | 0 |
| Refilled now | Number | O | Up to consumed + missing | Consumed |
| Expired swapped | Number | O | Not charged; recorded for expiry write-off | 0 |
| Damaged / opened not consumed | Number | O | Charged as per MBS rule | 0 |
| Complimentary | Display | A | Items marked complimentary for this stay (VIP / package) are posted at zero | — |
| Nothing consumed | Button | — | Records a zero check | — |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates consumption lines in the posting queue (MB-03); posts automatically after the grace period (MB-X01); refills reduce cart stock | MB-03, MB-X01 |
| Post now | Posts immediately (departure check, guest at desk) | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up MB-P04 – Lock / Unlock** (build as a `:target` modal inside `minibar/mb-02-room-minibar-status.html`; also opened from MB-07). Lock a minibar (guest request, credit control, minor) or mark the room alcohol-free.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Display | A | — | — |
| Action | Radio | M | Lock, Unlock, Alcohol-free (remove alcohol), Restore | Lock |
| Reason | Dropdown | M | Guest request, Credit / no deposit, Minor guests, Religious / dietary, Management | — |
| Until | Date | O | Default: departure | Departure |

| Button | What happens | Goes to |
|---|---|---|
| Save | Sets the flag; minibar attendant task created to lock / remove items; shown on FD-06 and MB-02 | FD-06, MB-02 |

**Pop-up MB-P05 – Room Minibar History** (build as a `:target` modal inside `minibar/mb-02-room-minibar-status.html`). Checks, postings and corrections of a room for a period.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Date range | M | — | Current stay |
| Lines | Display | A | Date, check type, by, items, amount, posting status, disputes | — |

| Button | What happens | Goes to |
|---|---|---|
| Dispute a line | Opens MB-P02 Dispute / Correction | MB-P02 |
| Close | Closes | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MB-02. Record evidence. Mark Done. Only then start the next screen.**

##### MB-03 – Posting Queue
- **File:** `minibar/mb-03-posting-queue.html` (+ one page per linked tab / step)
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Posting Queue
- **Purpose:** Consumption waiting for the grace period, posted, failed or disputed.
- **Used by:** Minibar Manager, Front Desk Agent
- **Opened from:** Menu: Posting Queue; MB-01
- **Leads to:** MB-P03, MB-P02, MB-03-1, MB-03-2, MB-03-3, MB-03-4
- **Specification:** Functional Specification section 5 › MB-03 – build every line.

*Tabs*

| Item | What it shows / does |
|---|---|
| Pending (MB-03-1) | Within grace period; time left |
| Posted (MB-03-2) | Posted to folio with posting no. |
| Failed (MB-03-3) | Room checked out / folio closed / no folio – needs late-charge decision |
| Disputed (MB-03-4) | Guest disputes |

*Columns*

| Item | What it shows / does |
|---|---|
| Room / guest |  |
| Items / amount | Item, quantity, price, tax, total |
| Counted by / at |  |
| Status | Pending, Posted, Failed, Disputed, Reversed, Written off |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Post now | Posts selected pending lines | stays on screen (show after-state) |
| Late charge | Opens MB-P03 Late Charge | MB-P03 |
| Dispute | Opens MB-P02 Dispute / Correction | MB-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MB-03-1 | Pending tab | Tab | Lines inside the grace period |
| MB-03-2 | Posted tab | Tab | Lines posted |
| MB-03-3 | Failed tab | Tab | Lines that could not post |
| MB-03-4 | Disputed tab | Tab | Lines disputed by guests |
| MB-P02 | Dispute / Correction | Pop-up | Reverse or correct a charge |
| MB-P03 | Late Charge | Pop-up | Post or write off a charge after check-out |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Pending (MB-03-1); Posted (MB-03-2); Failed (MB-03-3); Disputed (MB-03-4); Room / guest; Items / amount; Counted by / at; Status |
| Writes | Nothing (view only) |
| Sends to | MB-P03, MB-P02, MB-03-1, MB-03-2, MB-03-3, MB-03-4 |

**Pop-up MB-P02 – Dispute / Correction** (build as a `:target` modal inside `minibar/mb-03-posting-queue.html`; also opened from MB-P05). Reverse or correct a minibar charge disputed by a guest or entered wrongly.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Line | Display | A | Room, item, quantity, amount, counted by | — |
| Outcome | Radio | M | Reverse fully, Reduce quantity, Keep charge (guest informed) | — |
| Reason | Dropdown | M | Guest did not consume, Counting error, Item expired / damaged, Goodwill, Other | — |
| Note | Text | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Reverses through FD-P11 Void Posting or allowance FD-P10 (after posting); above the user's limit sends to approval (DA-03); counter is shown on the attendant's quality report | FD-P11, FD-P10, DA-03 |

**Pop-up MB-P03 – Late Charge** (build as a `:target` modal inside `minibar/mb-03-posting-queue.html`). Decide what to do with consumption found after the guest checked out.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Line | Display | A | Room, guest, departure time, items, amount | — |
| Action | Radio | M | Post to closed folio as late charge (card on file / company), Send payment link to guest, Write off | — |
| Write-off reason | Dropdown | C | Below recovery limit, Guest unreachable, Goodwill | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Posts late charge (FD-P09) and sends the invoice, or sends a payment link (CM payment gateway), or writes off (approval above limit) | FD-P09 |

➡ **Run the Screen Gate (A5) for MB-03. Record evidence. Mark Done. Only then start the next screen.**

##### MB-04 – Replenishment
- **File:** `minibar/mb-04-replenishment.html`
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Replenishment
- **Purpose:** Items to refill per floor and room, cart loading list and cart return.
- **Used by:** Minibar Attendant
- **Opened from:** Menu: Replenishment; MB-01
- **Leads to:** MB-05
- **Specification:** Functional Specification section 5 › MB-04 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Floor | Multi-select | O | — | All |

*Columns*

| Item | What it shows / does |
|---|---|
| Room | Room and access status (DND, occupied, vacant) |
| Items to refill | Item and quantity (consumed + missing vs layout) |
| Done | Tick when refilled |

*Cart*

| Item | What it shows / does |
|---|---|
| Cart load | Totals by item for the selected floors (pick list from minibar store) |
| Cart return | Items brought back at end of shift |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Load cart | Issues the cart load from the minibar store (MB-05) to the attendant | MB-05 |
| Mark refilled | Updates room stock | stays on screen (show after-state) |
| Return cart | Returns unused items to the store; cart variance shown | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room; Items to refill; Done; Cart load; Cart return |
| Writes | Nothing (view only) |
| Sends to | MB-05 |

➡ **Run the Screen Gate (A5) for MB-04. Record evidence. Mark Done. Only then start the next screen.**

##### MB-05 – Minibar Store & Cart Stock
- **File:** `minibar/mb-05-minibar-store-and-cart-stock.html`
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Minibar Store
- **Purpose:** Stock in the minibar store and on carts, requisitions from main stores.
- **Used by:** Minibar Manager, Minibar Attendant
- **Opened from:** Menu: Minibar Store; MB-01, MB-04
- **Leads to:** ST-02, MB-P06
- **Specification:** Functional Specification section 5 › MB-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Display | A | Item, unit, cost, selling price | — |
| Store stock / cart stock / in rooms | Display | A | Quantities by location | — |
| Minimum / maximum | Display | A | From MBS | — |
| Below minimum | Display | A | Flag | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Requisition from stores | Creates a material requisition to Stores (ST-02) for items below minimum | ST-02 |
| Receive issue | Receives the store issue into the minibar store | stays on screen (show after-state) |
| Stock adjustment | Opens MB-P06 Stock Adjustment (breakage, expiry write-off) | MB-P06 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| MB-P06 | Stock Adjustment | Pop-up | Breakage, expiry or correction |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item; Store stock / cart stock / in rooms; Minimum / maximum; Below minimum |
| Writes | Nothing (view only) |
| Sends to | ST-02, MB-P06 |

**Pop-up MB-P06 – Stock Adjustment** (build as a `:target` modal inside `minibar/mb-05-minibar-store-and-cart-stock.html`; also opened from MB-06). Adjust minibar stock with reason.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Location | Dropdown | M | Store, Cart, Room | Store |
| Item / quantity | Lookup / Number | M | Quantity + or − | — |
| Reason | Dropdown | M | Expired, Breakage, Correction, Spoilt, Theft suspected | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Adjusts stock; value above limit needs approval; cost posted to minibar cost (CC) | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for MB-05. Record evidence. Mark Done. Only then start the next screen.**

##### MB-06 – Expiry Tracking
- **File:** `minibar/mb-06-expiry-tracking.html`
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Expiry
- **Purpose:** Items in rooms, carts and store that expire soon, by batch.
- **Used by:** Minibar Manager, Minibar Attendant
- **Opened from:** Menu: Expiry; MB-01
- **Leads to:** MB-P06
- **Specification:** Functional Specification section 5 › MB-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / batch / expiry date | Display | A | — | — |
| Location | Display | A | Room / cart / store | — |
| Days left | Display | A | Red under MBS warning days | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Swap list | Creates a swap task for rooms with items expiring within the warning days | stays on screen (show after-state) |
| Write off | Opens MB-P06 Stock Adjustment with reason Expired | MB-P06 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item / batch / expiry date; Location; Days left |
| Writes | Nothing (view only) |
| Sends to | MB-P06 |

➡ **Run the Screen Gate (A5) for MB-06. Record evidence. Mark Done. Only then start the next screen.**

##### MB-07 – Locked & Alcohol-free Rooms
- **File:** `minibar/mb-07-locked-and-alcohol-free-rooms.html`
- **Type:** List  ·  **In sidebar:** Yes – Minibar › Locks
- **Purpose:** Rooms with locked minibars or alcohol removed.
- **Used by:** Front Desk Agent, Minibar Manager
- **Opened from:** Menu: Locks
- **Leads to:** MB-P04
- **Specification:** Functional Specification section 5 › MB-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room / guest / flag / reason / until / by | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Unlock | Opens MB-P04 Lock / Unlock | MB-P04 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room / guest / flag / reason / until / by |
| Writes | Nothing (view only) |
| Sends to | MB-P04 |

➡ **Run the Screen Gate (A5) for MB-07. Record evidence. Mark Done. Only then start the next screen.**

##### MB-08 – Minibar Stock Count
- **File:** `minibar/mb-08-minibar-stock-count.html`
- **Type:** Form  ·  **In sidebar:** Yes – Minibar › Stock Count
- **Purpose:** Periodic count of all minibar stock (rooms, carts, store) and variance against the system.
- **Used by:** Minibar Manager, Cost Controller
- **Opened from:** Menu: Stock Count
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MB-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Count date | Date | M | — | Today |
| Scope | Multi-select | M | Store, Carts, Rooms (all or floors) | All |
| Lines | Grid | M | Item, location, system quantity, counted quantity | — |
| Variance | Display | A | Counted − system, value at cost | — |
| Variance reason | Dropdown | C | Required above tolerance (MBS) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Freeze system stock | Takes the system snapshot at count start | stays on screen (show after-state) |
| Submit count | Posts variance adjustments after Cost Controller approval | stays on screen (show after-state) |
| Print count sheet | Prints the count sheet | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Variance |
| Writes | Saves: Count date; Scope; Lines; Variance reason |
| Sends to | — |

➡ **Run the Screen Gate (A5) for MB-08. Record evidence. Mark Done. Only then start the next screen.**

##### MB-09 – Minibar Reports
- **File:** `minibar/mb-09-minibar-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Minibar › Reports
- **Purpose:** All minibar reports.
- **Used by:** Minibar Manager, Executive Housekeeper, Accounts, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › MB-09 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | MB-R01 to MB-R07 with filters, PDF / Excel, schedule |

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

➡ **Run the Screen Gate (A5) for MB-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Daily minibar check and posting** – screen path: HM-P03 / MB-P01 → MB-03 → MB-X01 → FD-08 → MB-04
1. During room cleaning the attendant counts the minibar on the phone (HM-P03), or the minibar attendant uses MB-P01.
2. Consumption lines go to the posting queue as Pending; complimentary items are posted at zero.
3. After the grace period MB-X01 posts the charges to the guest folio with GST.
4. Refill lines are created; the minibar attendant loads the cart and refills rooms (MB-04).

**F2. Departure check** – screen path: FD-14 → MB-X02 → MB-P01 → MB-03
1. For guests due out, MB-X02 creates a departure check task.
2. The front desk can ask for a check when the guest is at the desk; the result posts immediately (Post now).
3. If the guest leaves before the check, consumption found later goes to the Failed tab for a late-charge decision.

**F3. Dispute and reversal** – screen path: FD-08 → MB-P02 → DA-03 → FD-P11
1. The guest disputes a minibar charge at the desk.
2. The agent opens the line (MB-P02), chooses the outcome and reason; reversals above the agent's limit go for approval.
3. Reversals count against the attendant who counted (quality report).

**F4. Stock control** – screen path: MB-05 → ST-02 → MB-06 → MB-08
1. The minibar store requisitions from main stores when below minimum (MB-05 → ST).
2. Expiring items are swapped (MB-06) and written off with reason.
3. Each month the full minibar stock is counted (MB-08); variances above tolerance need a reason and Cost Controller approval.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Minibar consumption line*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Pending | Counted; within grace period | Count entry | Posted, Disputed |
| Posted | On the folio | MB-X01 / Post now | Disputed, Reversed |
| Failed | Could not post (checked out / folio closed) | MB-X01 | Late charge, Written off |
| Disputed | Guest disputes | Front desk | Reversed, Posted (kept) |
| Reversed | Charge removed | Front desk / supervisor | — |
| Late charge | Posted after check-out | Front desk | — |
| Written off | Not recovered | Manager | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| MB-X01 | Grace-period poster | Every 5 minutes | Posts pending consumption to the folio after the MBS grace period (e.g. 30 minutes) through FD-X02; failed postings go to MB-03-3 |
| MB-X02 | Departure check reminder | Guest due out | Creates a departure check task and alerts the front desk if no check before check-out |
| MB-X03 | Expiry monitor | Night audit | Flags items within the warning days and creates swap tasks |
| MB-X04 | Replenishment builder | After each check | Builds refill lines and cart pick lists |
| MB-X05 | Sensor interface (optional) | Sensor event | Receives item removal / door events from smart minibars; creates pending consumption |

Build each output / report as a print-ready page in `minibar/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| MB-O01 | Minibar voucher | Items consumed and amount (guest copy on request) | Print / PDF |
| MB-O02 | Cart pick list | Items to load per floor | Print / phone |
| MB-O03 | Count sheet | Items by location for counting | Print |
| MB-R01 | Minibar sales | Items, quantity, revenue, by room type and period | Period · PDF / Excel |
| MB-R02 | Late charges and recovery | Late charges, recovered, written off | Period |
| MB-R03 | Disputes and reversals | By reason and attendant | Period |
| MB-R04 | Stock and variance | Count results, variance value | Count date |
| MB-R05 | Expiry write-offs | Items and value written off | Period |
| MB-R06 | Departure check compliance | Departures checked before check-out % | Period |
| MB-R07 | Minibar cost % | Cost of sales ÷ revenue | Month |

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

1. **`docs/MB_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/MB_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/MB_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/MB_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Minibar Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/MB_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MB-01 | Minibar Dashboard | Main screen | minibar/mb-01-minibar-dashboard.html | Not started |  |
| MB-02 | Room Minibar Status | Main screen | minibar/mb-02-room-minibar-status.html | Not started |  |
| MB-P01 | Minibar Count Entry | Pop-up | minibar/mb-02-room-minibar-status.html#mb-p01 | Not started |  |
| MB-P04 | Lock / Unlock | Pop-up | minibar/mb-02-room-minibar-status.html#mb-p04 | Not started |  |
| MB-P05 | Room Minibar History | Pop-up | minibar/mb-02-room-minibar-status.html#mb-p05 | Not started |  |
| MB-03 | Posting Queue | Main screen | minibar/mb-03-posting-queue.html | Not started |  |
| MB-03-1 | Pending tab | Sub-screen | minibar/mb-03-posting-queue.html#mb-03-1 | Not started |  |
| MB-03-2 | Posted tab | Sub-screen | minibar/mb-03-posting-queue.html#mb-03-2 | Not started |  |
| MB-03-3 | Failed tab | Sub-screen | minibar/mb-03-posting-queue.html#mb-03-3 | Not started |  |
| MB-03-4 | Disputed tab | Sub-screen | minibar/mb-03-posting-queue.html#mb-03-4 | Not started |  |
| MB-P02 | Dispute / Correction | Pop-up | minibar/mb-03-posting-queue.html#mb-p02 | Not started |  |
| MB-P03 | Late Charge | Pop-up | minibar/mb-03-posting-queue.html#mb-p03 | Not started |  |
| MB-04 | Replenishment | Main screen | minibar/mb-04-replenishment.html | Not started |  |
| MB-05 | Minibar Store & Cart Stock | Main screen | minibar/mb-05-minibar-store-and-cart-stock.html | Not started |  |
| MB-P06 | Stock Adjustment | Pop-up | minibar/mb-05-minibar-store-and-cart-stock.html#mb-p06 | Not started |  |
| MB-06 | Expiry Tracking | Main screen | minibar/mb-06-expiry-tracking.html | Not started |  |
| MB-07 | Locked & Alcohol-free Rooms | Main screen | minibar/mb-07-locked-and-alcohol-free-rooms.html | Not started |  |
| MB-08 | Minibar Stock Count | Main screen | minibar/mb-08-minibar-stock-count.html | Not started |  |
| MB-09 | Minibar Reports | Main screen | minibar/mb-09-minibar-reports.html | Not started |  |
| MB-X01 | Grace-period poster | Background process |  | Not started |  |
| MB-X02 | Departure check reminder | Background process |  | Not started |  |
| MB-X03 | Expiry monitor | Background process |  | Not started |  |
| MB-X04 | Replenishment builder | Background process |  | Not started |  |
| MB-X05 | Sensor interface (optional) | Background process |  | Not started |  |
| MB-O01 | Minibar voucher | Output / report | minibar/print/mb-o01-minibar-voucher.html | Not started |  |
| MB-O02 | Cart pick list | Output / report | minibar/print/mb-o02-cart-pick-list.html | Not started |  |
| MB-O03 | Count sheet | Output / report | minibar/print/mb-o03-count-sheet.html | Not started |  |
| MB-R01 | Minibar sales | Output / report | minibar/print/mb-r01-minibar-sales.html | Not started |  |
| MB-R02 | Late charges and recovery | Output / report | minibar/print/mb-r02-late-charges-and-recovery.html | Not started |  |
| MB-R03 | Disputes and reversals | Output / report | minibar/print/mb-r03-disputes-and-reversals.html | Not started |  |
| MB-R04 | Stock and variance | Output / report | minibar/print/mb-r04-stock-and-variance.html | Not started |  |
| MB-R05 | Expiry write-offs | Output / report | minibar/print/mb-r05-expiry-write-offs.html | Not started |  |
| MB-R06 | Departure check compliance | Output / report | minibar/print/mb-r06-departure-check-compliance.html | Not started |  |
| MB-R07 | Minibar cost % | Output / report | minibar/print/mb-r07-minibar-cost.html | Not started |  |
