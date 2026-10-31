# Laundry Module (LA) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `LA-01_Laundry_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `LA-02_Laundry_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `LA-03_Laundry_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Laundry Setup (LAS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Laundry Module** – 11 main screens, 3 sub-screens (tabs / steps / panels), 6 pop-up windows, and static result states for 5 background processes and 15 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Laundry module: guest laundry from pickup to delivery and billing to the guest's folio, house linen exchange with floors and outlets, in-house washing batches, staff uniforms, outsourced (vendor) laundry with challans and bills, machines and chemicals, and laundry reports.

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
4. Create **`docs/LA_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/LA_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Laundry Module build – HTML + CSS only, follow docs/LA_BUILD_INSTRUCTIONS.md and docs/LA_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/LA_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: LaundryOrder, LaundryClaim, LinenExchange / WashBatch / VendorChallan / UniformExchange – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/LA_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `laundry/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="LA-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="la-p01" data-code="LA-P01">`, opened by `href="#la-p01"` (or from another page `page.html#la-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | LA-01 | Today's orders, due times, linen exchange |
| Guest Laundry | LA-02 | Orders; LA-03 order form |
| Production | LA-04 | Production board |
| Delivery | LA-05 | Deliveries and folio posting |
| House Linen | LA-06 | Linen exchange; LA-07 washing batches |
| Vendor Laundry | LA-08 | Challans |
| Uniforms | LA-09 | Uniform exchange |
| Machines | LA-10 | Machine log |
| Reports | LA-11 | Report library |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AN-P02 | LA-11 |
| FD-P09 | LA-05 |
| FD-P11 | LA-03 |
| FD-X02 | LA-03, LA-05 |
| HK-P08 | LA-10 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Housekeeping Mobile App (HM) | Pickup (HM-P04) creates orders; delivery confirmed by valets on the phone. |
| Front Desk (FD) | Folio posting (FD-08, FD-X02); checked-out guests' late charges; guest enquiry from FD-11. |
| Laundry Setup (LAS) | Items, price list, service types and times, vendors, machines, programmes, damage rules. |
| Linen & Amenities (LN) | Clean and soiled linen counts update linen stock by location. |
| Purchase / Accounts (PR / FN) | Vendor challans and bills; chemical stock. |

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

##### LA-01 – Laundry Dashboard
- **File:** `laundry/la-01-laundry-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Laundry › Dashboard
- **Purpose:** Today's laundry at a glance: orders by status and due time, express orders, overdue deliveries, linen exchange and vendor challans.
- **Used by:** Laundry Supervisor, Laundry Attendant, Executive Housekeeper
- **Opened from:** Menu: Dashboard
- **Leads to:** LA-02, LA-03, LA-04, LA-06, LA-08
- **Specification:** Functional Specification section 5 › LA-01 – build every line.

*Tiles*

| Item | What it shows / does |
|---|---|
| Orders picked up / received / in process / ready / delivered | Counts for today; click filters LA-02 |
| Express / same-day due | Orders due in the next 2 hours, red when late |
| Departing guests with laundry | Guests checking out today with laundry not delivered |
| Not billed | Delivered orders not posted to the folio |
| Damage claims open | Count |
| House linen | Soiled received vs clean issued today by item |
| Vendor challans | Out, due back today, overdue |
| Machines | Running, idle, down |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens LA-02 Guest Laundry Orders filtered | LA-02 |
| New order | Opens LA-03 Guest Laundry Order | LA-03 |
| Production board | Opens LA-04 Production Board | LA-04 |
| Linen exchange | Opens LA-06 House Linen Exchange | LA-06 |
| Vendor challans | Opens LA-08 Vendor Laundry Challans | LA-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Orders, linen exchange, challans, machines |
| Writes | Nothing (view only) |
| Sends to | LA-02, LA-03, LA-04, LA-06, LA-08 |

➡ **Run the Screen Gate (A5) for LA-01. Record evidence. Mark Done. Only then start the next screen.**

##### LA-02 – Guest Laundry Orders
- **File:** `laundry/la-02-guest-laundry-orders.html`
- **Type:** List  ·  **In sidebar:** Yes – Laundry › Guest Laundry
- **Purpose:** All guest laundry orders with status, due time and charges.
- **Used by:** Laundry Supervisor, Laundry Attendant, Front Desk Agent (view)
- **Opened from:** Menu: Guest Laundry; LA-01
- **Leads to:** LA-03, LA-P01, LA-O02
- **Specification:** Functional Specification section 5 › LA-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date | Date range | O | Pickup date | Today |
| Status | Multi-select | O | Picked up, Received, In process, Ready, Out for delivery, Delivered, Billed, On hold, Cancelled | Open statuses |
| Service | Multi-select | O | Regular, Express, Same-day, Pressing, Dry clean | All |
| Room / guest / bag tag | Text | O | — | — |

*Columns*

| Item | What it shows / does |
|---|---|
| Order no. | LDY-YYYYMMDD-nnn |
| Room / guest | Room, guest name, departure date (red if today) |
| Bag tag / pieces | Tag no. and pieces (counted vs guest list) |
| Service / due | Service type and due time |
| Amount | Total including tax |
| Status | Status chip |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New order | Opens LA-03 Guest Laundry Order | LA-03 |
| Open | Opens LA-03 for the order | LA-03 |
| Receive bags | Opens LA-P01 Laundry Pickup / Receive to scan bags arriving from floors | LA-P01 |
| Print tags | Prints LA-O02 item tags for selected orders | LA-O02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Order no.; Room / guest; Bag tag / pieces; Service / due; Amount; Status |
| Writes | Nothing (view only) |
| Sends to | LA-03, LA-P01 |

**Pop-up LA-P01 – Laundry Pickup / Receive** (build as a `:target` modal inside `laundry/la-02-guest-laundry-orders.html`). Record bags collected from rooms or arriving at the laundry.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bag tag | Scan | M | — | — |
| Room | Lookup | M | In-house rooms | From tag |
| Pieces (approx.) | Number | M | — | — |
| Service | Radio | M | Regular, Express, Same-day, Pressing, Dry clean | Regular |
| Photo | Photo | O | Bag and guest list | — |
| Picked up by / at | Auto | A | — | User, now |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the order (Picked up) or marks it Received when scanned at the laundry | closes / returns to the page with after-state |
| Next bag | Saves and clears for the next scan | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LA-02. Record evidence. Mark Done. Only then start the next screen.**

##### LA-03 – Guest Laundry Order
- **File:** `laundry/la-03-guest-laundry-order.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One guest's laundry: items, service, instructions, condition notes, price, status and billing.
- **Used by:** Laundry Attendant, Laundry Supervisor, Front Desk Agent (create express request)
- **Opened from:** LA-01, LA-02, LA-04
- **Leads to:** LA-P02, LA-P03, LA-04, LA-O04, LA-P04, FD-X02, LA-O01, FD-P11
- **Layout:** Header (room, guest, service, due), item grid (category tabs: gentlemen, ladies, children, household), notes and photos; summary panel with total and status buttons.
- **Specification:** Functional Specification section 5 › LA-03 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Order no. | Auto | A | LDY-YYYYMMDD-nnn | Generated |
| Room | Lookup | M | In-house rooms (and day-use); checked-out allowed only for late charges with permission | From pickup |
| Guest | Display | A | Guest on the room; sharers selectable | — |
| Source | Dropdown | M | Mobile pickup, Guest call, Front desk, Laundry counter, Bag at door | Mobile pickup |
| Bag tag no. | Scan / Text | M | Unique among open orders | From pickup |
| Service | Radio | M | Regular (next day), Express (4 h), Same-day (in by 10:00, back by 19:00), Pressing only, Dry clean | Regular |
| Due date-time | Date-time | A | From LAS turnaround and cut-off; editable with permission | Calculated |
| Departure date | Display | A | Warns when due after departure | — |
| Guest list received | Radio | M | Yes / No (counted by staff) | Yes |
| Photo of guest list | Photo | O | — | From pickup |

*Items (one line per item type)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | Items from LAS price list (shirt, trousers, saree, kurta, dress, undergarment, socks, jacket, suit 2-pc, tie, handkerchief…) | — |
| Service per item | Dropdown | O | Wash & press, Dry clean, Press only | Order service |
| Guest count | Number | O | As written by the guest | — |
| Laundry count | Number | M | Counted on receipt; difference with guest count flagged | — |
| Rate | Currency | A | From price list for item and service; express surcharge added | Price list |
| Line amount | Currency | A | Laundry count × rate | Calculated |
| Condition note | Dropdown + Text | O | Stain, Tear, Missing button, Colour run risk, Delicate, Shrink risk | — |
| Photo | Photo | O | For damaged or valuable items | — |

*Instructions*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Special instructions | Text area | O | Starch, no starch, fold, hang, separate wash | — |
| Items found in pockets | Text | O | Recorded and returned (cash, cards, pens) | — |

*Charges*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Sub-total | Currency | A | — | Calculated |
| Express / same-day surcharge | Currency | A | % from LAS | Calculated |
| Discount / complimentary | Currency / Checkbox | O | Permission; reason; above limit needs approval | — |
| Tax (GST) | Currency | A | SAC 9971 laundry / dry-cleaning; GST rate from LAS (to confirm) | Calculated |
| Total | Currency | A | — | Calculated |
| Bill to | Radio | M | Guest folio (window), Company (routing), Complimentary | Guest folio |
| Status | Display | A | Order lifecycle | Picked up |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; status Received when the count is entered | stays on screen (show after-state) |
| Count difference | Opens LA-P02 Count Difference to record and notify the guest | LA-P02 |
| Mark damage | Opens LA-P03 Damage / Loss Claim | LA-P03 |
| Move to production | Status In process; order appears on LA-04 | LA-04 |
| Mark ready | Status Ready; packed with delivery slip LA-O04 | LA-O04 |
| Deliver | Opens LA-P04 Delivery | LA-P04 |
| Post to folio | Posts the charge to the folio window (FD-X02); status Billed; prints / sends LA-O01 laundry bill | FD-X02, LA-O01 |
| Hold | Puts the order on hold with reason (guest asked, damage check) | stays on screen (show after-state) |
| Cancel | Cancels before processing (reason); posted charges must be reversed through FD-P11 Void Posting | FD-P11 |
| Print bill | Prints LA-O01 laundry bill / voucher | LA-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LA-P02 | Count Difference | Pop-up | Record a difference between guest list and count |
| LA-P03 | Damage / Loss Claim | Pop-up | Record damage or loss and the settlement |
| LA-P04 | Delivery | Pop-up | Confirm delivery to the room |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Room and guest (FD), price list and services (LAS) |
| Writes | Order, lines, photos, status log, charge |
| Sends to | Folio (FD-08), LA-04, LA-05, guest message |

**Pop-up LA-P02 – Count Difference** (build as a `:target` modal inside `laundry/la-03-guest-laundry-order.html`). Record a difference between the guest's list and the laundry count.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / guest count / laundry count | Display | A | Lines with a difference | — |
| Action | Radio | M | Bill as counted and inform guest, Hold order and call guest | Bill as counted and inform guest |
| Informed by / how | Dropdown | M | Phone, WhatsApp, Note in bag | Phone |

| Button | What happens | Goes to |
|---|---|---|
| Save | Records the difference; optional message to the guest (LA-O06) | LA-O06 |

**Pop-up LA-P03 – Damage / Loss Claim** (build as a `:target` modal inside `laundry/la-03-guest-laundry-order.html`). Record damage or loss of a guest item and how it is settled.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | Order line | — |
| Type | Radio | M | Damaged in process, Lost, Pre-existing damage (noted at receipt) | — |
| Description / photos | Text / Photo | M | — | — |
| Guest informed | Toggle + Date-time | M | — | — |
| Settlement | Radio | M | No charge for the service, Compensation (up to the LAS liability limit, e.g. 10× the service charge), Repair, Replace | No charge |
| Amount | Currency | C | Above limit needs GM approval | — |
| Status | Dropdown | M | Open, Settled, Rejected | Open |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the claim; compensation posts as an allowance / paid-out after approval (DA-03) | DA-03 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

**Pop-up LA-P04 – Delivery** (build as a `:target` modal inside `laundry/la-03-guest-laundry-order.html`; also opened from LA-05). Confirm delivery of a finished order.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Order / room | Scan | M | — | — |
| Delivered to | Radio | M | Guest in person, Left in room (hung / on bed), Front desk (guest away) | Left in room |
| Time | Auto | A | — | Now |
| Signature | Signature | O | Guest signature when in person | — |

| Button | What happens | Goes to |
|---|---|---|
| Confirm | Status Delivered; posting to the folio happens automatically if LAS posts on delivery | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LA-03. Record evidence. Mark Done. Only then start the next screen.**

##### LA-04 – Production Board
- **File:** `laundry/la-04-production-board.html`
- **Type:** Board  ·  **In sidebar:** Yes – Laundry › Production
- **Purpose:** Orders by production stage, oldest and express first, so the team knows what to do next.
- **Used by:** Laundry Attendant, Laundry Supervisor
- **Opened from:** Menu: Production; LA-01, LA-03
- **Leads to:** LA-03, LA-P05
- **Layout:** Columns by stage (Received, Sorting, Washing / Dry clean, Drying, Ironing, Quality check, Packed); cards move by drag or scan.
- **Specification:** Functional Specification section 5 › LA-04 – build every line.

*Card*

| Item | What it shows / does |
|---|---|
| Order / room / service | Order no., room, service, due time (red when within 1 hour) |
| Pieces | Count |
| Stage time | Minutes in the current stage |
| Notes | Condition notes and instructions |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Drag card / scan | Moves the order to the next stage with time | stays on screen (show after-state) |
| Open order | Opens LA-03 Guest Laundry Order | LA-03 |
| Rewash | Opens LA-P05 Rewash / Stain Record | LA-P05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LA-P05 | Rewash / Stain Record | Pop-up | Send items back for rewash and record why |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Order / room / service; Pieces; Stage time; Notes |
| Writes | Nothing (view only) |
| Sends to | LA-03, LA-P05 |

**Pop-up LA-P05 – Rewash / Stain Record** (build as a `:target` modal inside `laundry/la-04-production-board.html`). Send an item back for rewash or stain treatment.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Items | Multi-select | M | Order lines | — |
| Reason | Dropdown | M | Stain remaining, Not clean, Wrinkled, Colour run, Guest complaint | — |
| Note | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Moves items back to Washing; rewash counted in LA-R04 | LA-R04 |

➡ **Run the Screen Gate (A5) for LA-04. Record evidence. Mark Done. Only then start the next screen.**

##### LA-05 – Delivery & Billing
- **File:** `laundry/la-05-delivery-and-billing.html` (+ one page per linked tab / step)
- **Type:** List  ·  **In sidebar:** Yes – Laundry › Delivery
- **Purpose:** Orders ready to deliver and delivered orders to post to folios, including late charges for checked-out guests.
- **Used by:** Laundry Supervisor, Front Desk Agent
- **Opened from:** Menu: Delivery
- **Leads to:** LA-P04, FD-X02, FD-P09, LA-05-1, LA-05-2, LA-05-3
- **Specification:** Functional Specification section 5 › LA-05 – build every line.

*Tabs*

| Item | What it shows / does |
|---|---|
| Ready to deliver (LA-05-1) | Orders Ready by floor and due time |
| Delivered – not billed (LA-05-2) | Orders delivered but not posted |
| Late charges (LA-05-3) | Orders of guests who checked out before billing |

*Columns*

| Item | What it shows / does |
|---|---|
| Order / room / guest |  |
| Amount | Total |
| Folio | Folio window or routing |
| Status |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Deliver | Opens LA-P04 Delivery | LA-P04 |
| Post selected | Posts charges to folios (FD-X02) | FD-X02 |
| Late charge | Posts to the closed folio as a late charge via FD-P09 Post Charge (permission), or to the company account, or writes off with approval | FD-P09 |
| Print run sheet | Prints the delivery run sheet by floor | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LA-05-1 | Ready to deliver tab | Tab | Orders ready |
| LA-05-2 | Delivered – not billed tab | Tab | Orders to post |
| LA-05-3 | Late charges tab | Tab | Checked-out guests |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Ready to deliver (LA-05-1); Delivered – not billed (LA-05-2); Late charges (LA-05-3); Order / room / guest; Amount; Folio; Status |
| Writes | Nothing (view only) |
| Sends to | Folio (FD-08), FD-R… late charge report |

➡ **Run the Screen Gate (A5) for LA-05. Record evidence. Mark Done. Only then start the next screen.**

##### LA-06 – House Linen Exchange
- **File:** `laundry/la-06-house-linen-exchange.html`
- **Type:** Form  ·  **In sidebar:** Yes – Laundry › House Linen
- **Purpose:** Soiled linen received from floors, F&B and other departments and clean linen issued back, counted by item.
- **Used by:** Laundry Attendant, Linen Room Attendant, Floor Supervisor
- **Opened from:** Menu: House Linen; LA-01
- **Leads to:** LA-O05, LA-07
- **Specification:** Functional Specification section 5 › LA-06 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Exchange no. | Auto | A | LEX-YYYYMMDD-nn | Generated |
| Department / location | Dropdown | M | Floor pantries, Restaurant, Banquets, Kitchen, Spa, Gym, Pool, Front office | — |
| Type | Radio | M | Soiled received, Clean issued, Exchange (both) | Exchange |

*Item lines*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Lookup | M | Linen items from LNS (bed sheet king / single, duvet cover, pillow case, bath towel, hand towel, face towel, bath mat, bathrobe, table cloth, napkin, chef coat…) | — |
| Soiled received | Number | C | — | 0 |
| Stained / torn (sent to rewash or discard check) | Number | O | — | 0 |
| Clean issued | Number | C | Normally equal to soiled received (one-for-one) | Soiled received |
| Difference | Display | A | Clean issued − soiled received; shortage flagged | — |
| Received / issued by | Signature | M | Both parties | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Updates linen stock by location in LN (soiled at laundry, clean at the department) | stays on screen (show after-state) |
| Print slip | Prints LA-O05 Linen exchange slip | LA-O05 |
| Send to batch | Adds soiled linen to a washing batch in LA-07 | LA-07 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Difference |
| Writes | Linen exchange, stock movements |
| Sends to | LN-02 stock by location, LA-07 |

➡ **Run the Screen Gate (A5) for LA-06. Record evidence. Mark Done. Only then start the next screen.**

##### LA-07 – Washing Batches
- **File:** `laundry/la-07-washing-batches.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Laundry › House Linen
- **Purpose:** Machine loads of house linen and guest laundry with programme, weight, chemicals and result.
- **Used by:** Laundry Attendant, Laundry Supervisor
- **Opened from:** Menu: House Linen; LA-06, LA-10
- **Leads to:** LA-10
- **Specification:** Functional Specification section 5 › LA-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Batch no. | Auto | A | WB-YYYYMMDD-nn | Generated |
| Machine | Dropdown | M | Machines from LAS (washer-extractor, dryer, flatwork ironer, dry-cleaning machine) | — |
| Programme | Dropdown | M | Wash programmes from LAS (white cotton, coloured, heavily soiled, delicates, F&B linen) | — |
| Load weight (kg) | Number | M | Up to the machine capacity | — |
| Items | Grid | O | Linen items and quantities, or guest orders | — |
| Chemicals used | Grid | A | From programme dosage; editable | Programme |
| Start / end | Date-time | A | — | — |
| Result | Radio | M | OK, Rewash needed (pieces) | OK |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Start batch | Records start; machine Running on LA-10 | LA-10 |
| End batch | Records end and result; chemicals consumed reduce stock in Stores | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Batch, chemical consumption |
| Sends to | LA-10, ST stock |

➡ **Run the Screen Gate (A5) for LA-07. Record evidence. Mark Done. Only then start the next screen.**

##### LA-08 – Vendor Laundry Challans
- **File:** `laundry/la-08-vendor-laundry-challans.html`
- **Type:** List / Form  ·  **In sidebar:** Yes – Laundry › Vendor Laundry
- **Purpose:** Linen and guest items sent to an outside laundry: challan out, receipt back, shortages and damages, and the vendor's bill.
- **Used by:** Laundry Supervisor, Accounts (bill)
- **Opened from:** Menu: Vendor Laundry; LA-01
- **Leads to:** LA-O03, LA-P06
- **Specification:** Functional Specification section 5 › LA-08 – build every line.

*Challan*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Challan no. | Auto | A | LCH-YYYY-nnnn | Generated |
| Vendor | Lookup | M | Laundry vendors from LAS | — |
| Date / due back | Date | M | Due from vendor turnaround | Today / +1 day |
| Items | Grid | M | Item, quantity sent, rate (vendor rate card) | — |
| Quantity received | Number | C | On receipt; shortage = sent − received | — |
| Damaged | Number | O | With photos | — |
| Amount | Currency | A | Received quantity × rate | Calculated |
| Status | Display | A | Sent, Part received, Received, Billed, Closed | Sent |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New challan | Creates a challan; prints LA-O03 | LA-O03 |
| Receive | Opens LA-P06 Challan Receipt | LA-P06 |
| Match vendor bill | Matches the vendor's invoice with challans; sends to Accounts Payable bill passing (FN) | stays on screen (show after-state) |
| Shortage claim | Raises a debit note request to Accounts for missing / damaged items | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LA-P06 | Challan Receipt | Pop-up | Record items received back from the vendor |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Status |
| Writes | Saves: Vendor; Date / due back; Items; Quantity received; Damaged |
| Sends to | FN bill passing, LN stock |

**Pop-up LA-P06 – Challan Receipt** (build as a `:target` modal inside `laundry/la-08-vendor-laundry-challans.html`). Record items received back from a vendor.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Challan | Lookup | M | Open challans | — |
| Item lines | Number | M | Quantity received, damaged | — |
| Remarks | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Updates the challan status and linen stock | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LA-08. Record evidence. Mark Done. Only then start the next screen.**

##### LA-09 – Uniform Exchange
- **File:** `laundry/la-09-uniform-exchange.html`
- **Type:** Form  ·  **In sidebar:** Yes – Laundry › Uniforms
- **Purpose:** Staff uniforms received soiled and issued clean, by employee and uniform type.
- **Used by:** Laundry Attendant, Linen Room Attendant
- **Opened from:** Menu: Uniforms
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LA-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee | Lookup / Scan ID | M | Active staff (HR) | — |
| Uniform item | Lookup | M | Uniform types from LNS (shirt, trousers, saree, apron, chef coat…) | — |
| Soiled received / clean issued | Number | M | One-for-one rule; extra needs entitlement check | — |
| Condition | Dropdown | O | OK, Damaged, Replace | OK |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Records the exchange; damaged items go to LN uniform room for replacement | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Employee; Uniform item; Soiled received / clean issued; Condition |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LA-09. Record evidence. Mark Done. Only then start the next screen.**

##### LA-10 – Machines & Run Log
- **File:** `laundry/la-10-machines-and-run-log.html`
- **Type:** List  ·  **In sidebar:** Yes – Laundry › Machines
- **Purpose:** Machines, their runs, utilisation and downtime.
- **Used by:** Laundry Supervisor
- **Opened from:** Menu: Machines; LA-07
- **Leads to:** HK-P08, LA-07
- **Specification:** Functional Specification section 5 › LA-10 – build every line.

| Item | What it shows / does |
|---|---|
| Machine | Name, type, capacity |
| Status | Running, Idle, Down |
| Today | Batches, kg processed, hours running |
| Downtime | Since, reason, work order |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Report breakdown | Opens HK-P08 Raise Work Order with the machine as location (Engineering) | HK-P08 |
| Open batches | Opens LA-07 Washing Batches for the machine | LA-07 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Machine; Status; Today; Downtime |
| Writes | Nothing (view only) |
| Sends to | HK-P08, LA-07 |

➡ **Run the Screen Gate (A5) for LA-10. Record evidence. Mark Done. Only then start the next screen.**

##### LA-11 – Laundry Reports
- **File:** `laundry/la-11-laundry-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Laundry › Reports
- **Purpose:** All laundry reports.
- **Used by:** Laundry Supervisor, Executive Housekeeper, GM, Accounts
- **Opened from:** Menu: Reports
- **Leads to:** AN-P02
- **Specification:** Functional Specification section 5 › LA-11 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | LA-R01 to LA-R09 with filters, PDF / Excel, schedule |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Shows the report | stays on screen (show after-state) |
| Schedule | Opens AN-P02 Report Schedule | AN-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Reports |
| Writes | Nothing (view only) |
| Sends to | AN-P02 |

➡ **Run the Screen Gate (A5) for LA-11. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Guest laundry from pickup to bill** – screen path: HM-P04 / LA-P01 → LA-03 → LA-P02 → LA-04 → LA-P05 → LA-P04 → LA-05 → FD-08
1. The guest leaves the bag with the filled laundry list; the attendant records the pickup on the phone (HM-P04) or the valet in LA-P01.
2. At the laundry the bag is scanned (Received) and items are counted against the guest's list in LA-03; differences are recorded (LA-P02) and the guest informed.
3. Condition notes and photos are taken for stains or damage before processing.
4. The order moves through the production board (LA-04); rewash is recorded in LA-P05.
5. The order is packed with the delivery slip and delivered (LA-P04).
6. The charge posts to the guest's folio with GST (LA-X02); the guest receives the laundry bill.
7. If the guest checked out before billing, the charge appears under late charges (LA-05-3).

**F2. Express laundry requested at the desk** – screen path: FD-11 → LA-03 → LA-04 → LA-X03
1. The guest calls the front desk for express service; the agent opens LA-03 with service Express and the bag is collected.
2. The due time (e.g. 4 hours) is calculated; the order shows red on LA-04 when within an hour of due.
3. If the order will miss the guest's departure, LA-X03 alerts the laundry supervisor and the front desk.

**F3. Damage or loss claim** – screen path: LA-03 → LA-P03 → DA-03 → FD-P10
1. Damage noticed at receipt is recorded as pre-existing and the guest informed before processing.
2. Damage or loss caused during processing is recorded in LA-P03 with photos; the supervisor agrees a settlement within the LAS liability limit.
3. Compensation above the limit needs GM approval (DA-03); the amount posts as an allowance or paid-out.

**F4. House linen exchange and washing** – screen path: LA-06 → LA-07 → LN-02
1. Floors and outlets bring soiled linen to the laundry; counts are entered in LA-06 and the same number of clean pieces are issued.
2. Stained or torn pieces are separated for rewash or the discard check in Linen & Amenities.
3. Soiled linen is loaded in washing batches (LA-07) with programme and chemicals; results are recorded.
4. Linen stock by location is updated automatically in LN.

**F5. Outsourced laundry** – screen path: LA-08 → LA-P06 → FN
1. Items to be sent out are listed on a challan (LA-08) and the challan is printed.
2. When the vendor returns them, quantities received and damaged are recorded (LA-P06); shortages are flagged.
3. The vendor's bill is matched to the challans and sent to Accounts Payable; shortages become debit notes.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Guest laundry order*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Picked up | Bag collected from the room | Attendant / valet | Received, Cancelled |
| Received | Bag at laundry, items counted | Laundry | In process, On hold |
| In process | In production stages | Laundry | Ready |
| Ready | Packed with slip | Laundry | Out for delivery |
| Out for delivery | With the valet | Valet | Delivered |
| Delivered | Returned to the guest | Valet | Billed |
| Billed | Charge posted to folio | System / supervisor | — |
| On hold | Waiting guest answer or claim | Supervisor | In process, Cancelled |
| Cancelled | Not processed | Supervisor | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| LA-X01 | Due time calculator | Order saved | Calculates the due time from service, pickup time, cut-off and Sunday / holiday rules (LAS) |
| LA-X02 | Folio posting | Delivery (or Post to folio) | Posts the laundry charge with SAC and GST to the folio window through FD-X02; writes the posting link |
| LA-X03 | Overdue and departure alerts | Every 10 minutes | Alerts for orders near due, overdue, and guests departing with laundry not delivered |
| LA-X04 | Vendor challan reconciliation | Challan received / bill matched | Calculates shortages and amounts; flags differences |
| LA-X05 | Linen stock update | Exchange, batch, challan | Moves linen quantities between locations in LN |

Build each output / report as a print-ready page in `laundry/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| LA-O01 | Laundry bill / voucher | Order items, rates, tax, total; guest copy | Print / PDF / email |
| LA-O02 | Bag and item tags | Tag labels with order no. and room | Label printer |
| LA-O03 | Vendor challan | Items and quantities sent | Print (2 copies) |
| LA-O04 | Delivery slip | Items returned, packed | Print |
| LA-O05 | Linen exchange slip | Department exchange counts | Print |
| LA-O06 | Guest message | Count difference / ready / delay message | WhatsApp / SMS |
| LA-R01 | Guest laundry sales | Orders, pieces, revenue by service and item | Period · PDF / Excel |
| LA-R02 | Turnaround and late deliveries | On-time % by service | Period |
| LA-R03 | Not billed / late charges | Delivered not posted; checked-out | Date |
| LA-R04 | Rewash and damage | Rewash count, damage claims, compensation | Period |
| LA-R05 | House linen processed | Pieces / kg by item and department | Period |
| LA-R06 | Vendor challans | Sent, received, shortages, amounts | Period, vendor |
| LA-R07 | Machine utilisation | Runs, kg, hours, downtime | Period |
| LA-R08 | Chemical consumption | Per kg linen | Period |
| LA-R09 | Cost per kg | Chemicals, utilities (entered), labour vs kg | Month |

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

1. **`docs/LA_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/LA_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/LA_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/LA_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Laundry Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/LA_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LA-01 | Laundry Dashboard | Main screen | laundry/la-01-laundry-dashboard.html | Not started |  |
| LA-02 | Guest Laundry Orders | Main screen | laundry/la-02-guest-laundry-orders.html | Not started |  |
| LA-03 | Guest Laundry Order | Main screen | laundry/la-03-guest-laundry-order.html | Not started |  |
| LA-P02 | Count Difference | Pop-up | laundry/la-03-guest-laundry-order.html#la-p02 | Not started |  |
| LA-P03 | Damage / Loss Claim | Pop-up | laundry/la-03-guest-laundry-order.html#la-p03 | Not started |  |
| LA-P04 | Delivery | Pop-up | laundry/la-03-guest-laundry-order.html#la-p04 | Not started |  |
| LA-P01 | Laundry Pickup / Receive | Pop-up | laundry/la-02-guest-laundry-orders.html#la-p01 | Not started |  |
| LA-04 | Production Board | Main screen | laundry/la-04-production-board.html | Not started |  |
| LA-P05 | Rewash / Stain Record | Pop-up | laundry/la-04-production-board.html#la-p05 | Not started |  |
| LA-05 | Delivery & Billing | Main screen | laundry/la-05-delivery-and-billing.html | Not started |  |
| LA-05-1 | Ready to deliver tab | Sub-screen | laundry/la-05-delivery-and-billing.html#la-05-1 | Not started |  |
| LA-05-2 | Delivered – not billed tab | Sub-screen | laundry/la-05-delivery-and-billing.html#la-05-2 | Not started |  |
| LA-05-3 | Late charges tab | Sub-screen | laundry/la-05-delivery-and-billing.html#la-05-3 | Not started |  |
| LA-06 | House Linen Exchange | Main screen | laundry/la-06-house-linen-exchange.html | Not started |  |
| LA-07 | Washing Batches | Main screen | laundry/la-07-washing-batches.html | Not started |  |
| LA-08 | Vendor Laundry Challans | Main screen | laundry/la-08-vendor-laundry-challans.html | Not started |  |
| LA-P06 | Challan Receipt | Pop-up | laundry/la-08-vendor-laundry-challans.html#la-p06 | Not started |  |
| LA-09 | Uniform Exchange | Main screen | laundry/la-09-uniform-exchange.html | Not started |  |
| LA-10 | Machines & Run Log | Main screen | laundry/la-10-machines-and-run-log.html | Not started |  |
| LA-11 | Laundry Reports | Main screen | laundry/la-11-laundry-reports.html | Not started |  |
| LA-X01 | Due time calculator | Background process |  | Not started |  |
| LA-X02 | Folio posting | Background process |  | Not started |  |
| LA-X03 | Overdue and departure alerts | Background process |  | Not started |  |
| LA-X04 | Vendor challan reconciliation | Background process |  | Not started |  |
| LA-X05 | Linen stock update | Background process |  | Not started |  |
| LA-O01 | Laundry bill / voucher | Output / report | laundry/print/la-o01-laundry-bill-voucher.html | Not started |  |
| LA-O02 | Bag and item tags | Output / report | laundry/print/la-o02-bag-and-item-tags.html | Not started |  |
| LA-O03 | Vendor challan | Output / report | laundry/print/la-o03-vendor-challan.html | Not started |  |
| LA-O04 | Delivery slip | Output / report | laundry/print/la-o04-delivery-slip.html | Not started |  |
| LA-O05 | Linen exchange slip | Output / report | laundry/print/la-o05-linen-exchange-slip.html | Not started |  |
| LA-O06 | Guest message | Output / report | laundry/print/la-o06-guest-message.html | Not started |  |
| LA-R01 | Guest laundry sales | Output / report | laundry/print/la-r01-guest-laundry-sales.html | Not started |  |
| LA-R02 | Turnaround and late deliveries | Output / report | laundry/print/la-r02-turnaround-and-late-deliveries.html | Not started |  |
| LA-R03 | Not billed / late charges | Output / report | laundry/print/la-r03-not-billed-late-charges.html | Not started |  |
| LA-R04 | Rewash and damage | Output / report | laundry/print/la-r04-rewash-and-damage.html | Not started |  |
| LA-R05 | House linen processed | Output / report | laundry/print/la-r05-house-linen-processed.html | Not started |  |
| LA-R06 | Vendor challans | Output / report | laundry/print/la-r06-vendor-challans.html | Not started |  |
| LA-R07 | Machine utilisation | Output / report | laundry/print/la-r07-machine-utilisation.html | Not started |  |
| LA-R08 | Chemical consumption | Output / report | laundry/print/la-r08-chemical-consumption.html | Not started |  |
| LA-R09 | Cost per kg | Output / report | laundry/print/la-r09-cost-per-kg.html | Not started |  |
