# Laundry Setup (LAS) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `LAS-01_Laundry_Setup_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `LAS-02_Laundry_Setup_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `LAS-03_Laundry_Setup_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Laundry Module (LA)** – the module that uses these settings
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Laundry Setup** – 10 main screens, 0 sub-screens (tabs / steps / panels), 3 pop-up windows, and static result states for 3 background processes and 2 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Laundry Setup module: the masters and settings the Laundry module (LA) needs – service types and turnaround times, guest laundry items and the price list, charge codes and tax, damage liability rules, laundry vendors and rate cards, machines, wash programmes and chemical dosage, uniform types, numbering and alerts.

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
4. Create **`docs/LAS_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/LAS_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Laundry Setup build – HTML + CSS only, follow docs/LAS_BUILD_INSTRUCTIONS.md and docs/LAS_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/LAS_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: LaundryService / LaundryItem / PriceVersion / VendorRate / Machine / Programme / ExchangeLocation – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/LAS_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `laundry-setup/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="LAS-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="las-p01" data-code="LAS-P01">`, opened by `href="#las-p01"` (or from another page `page.html#las-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Setup Home | LAS-01 | Checklist |
| Services | LAS-02 | Service types and times |
| Items & Prices | LAS-03 | Item master and price list |
| Posting & Tax | LAS-04 | Charge codes, tax, posting rules |
| Liability | LAS-05 | Damage / loss rules, laundry list terms |
| Vendors | LAS-06 | Vendor rate cards |
| Machines & Programmes | LAS-07 | Machines; LAS-08 programmes |
| Locations | LAS-09 | Departments for linen exchange |
| Numbering & Alerts | LAS-10 | Numbering, tags, prints, alerts |

For a setup module, the sidebar shows only **LAS-01** under the *Setup* group (next to RSS-01 and FDS-01); every other LAS screen opens from its card on LAS-01. If the setup home in this module is not LAS-01, use the screen marked *Setup hub*.

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| FDS-08 | LAS-04 |
| LA-O01 | LAS-10 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Laundry (LA) | Uses every setting here. |
| Front Desk Setup (FDS) | Charge codes and tax (FDS-08); laundry charge codes are linked. |
| Linen & Amenities Setup (LNS) | Linen and uniform items used in exchange and vendor rate cards. |
| Purchase (PR) / Stores (ST) | Vendor master; chemical items. |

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

##### LAS-01 – Laundry Setup Home
- **File:** `laundry-setup/las-01-laundry-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Laundry Setup › Setup Home
- **Purpose:** Checklist of laundry settings with status and links.
- **Used by:** Laundry Manager, Administrator
- **Opened from:** Menu: Setup Home
- **Leads to:** LAS-02, LAS-10, LAS-X01
- **Specification:** Functional Specification section 5 › LAS-01 – build every line.

| Item | What it shows / does |
|---|---|
| Cards | One per setup screen with status (Complete / Warning / Missing): services, price list (items without price), charge codes linked, liability text, vendors with rate cards, machines, programmes, locations, numbering |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens LAS-02 to LAS-10 | LAS-02, LAS-10 |
| Validate | Runs LAS-X01 Setup validation | LAS-X01 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Cards |
| Writes | Nothing (view only) |
| Sends to | LAS-02, LAS-10, LAS-X01 |

➡ **Run the Screen Gate (A5) for LAS-01. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-02 – Service Types
- **File:** `laundry-setup/las-02-service-types.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Services
- **Purpose:** Laundry services, turnaround and surcharges.
- **Used by:** Laundry Manager
- **Opened from:** Menu: Services; LAS-01
- **Leads to:** LAS-P01
- **Specification:** Functional Specification section 5 › LAS-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Service code / name | Text | M | REG Regular, EXP Express, SDY Same-day, PRS Pressing only, DRY Dry clean | — |
| Turnaround | Number + unit | M | Hours or next-day time (e.g. next day 18:00) | — |
| Cut-off time | Time | C | Bags received after cut-off move to next cycle | 10:00 |
| Surcharge | Number (%) | O | On the item rate | EXP 50%, SDY 25% |
| Working days | Multi-select | M | Mon–Sun; holidays from calendar | Mon–Sat |
| Available for | Multi-select | O | Guests, staff, outside | Guests |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add service | Opens LAS-P01 Service Form | LAS-P01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LAS-P01 | Service Form | Pop-up | Create or edit a service type |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Service code / name; Turnaround; Cut-off time; Surcharge; Working days; Available for; Active |
| Sends to | LAS-P01 |

**Pop-up LAS-P01 – Service Form** (build as a `:target` modal inside `laundry-setup/las-02-service-types.html`). Create or edit a laundry service.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Code / name | Text | M | Unique | — |
| Turnaround / cut-off | Number / Time | M | — | — |
| Surcharge % | Number | O | 0–200 | 0 |
| Working days | Multi-select | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the service | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LAS-02. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-03 – Items & Price List
- **File:** `laundry-setup/las-03-items-and-price-list.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Items & Prices
- **Purpose:** Guest laundry items and prices for each service, with validity dates.
- **Used by:** Laundry Manager (edit), Executive Housekeeper (approve)
- **Opened from:** Menu: Items & Prices
- **Leads to:** LAS-P02, LAS-O01
- **Layout:** Grid: items as rows grouped by category (Gentlemen, Ladies, Children, Household); one price column per service; validity from date on top.
- **Specification:** Functional Specification section 5 › LAS-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item | Text | M | e.g. Shirt, T-shirt, Trousers, Jeans, Shorts, Suit (2 pc), Blazer, Tie, Kurta, Saree, Salwar suit, Dress, Skirt, Blouse, Night suit, Undergarment, Socks (pair), Handkerchief, Jacket, Sweater | — |
| Category | Dropdown | M | Gentlemen, Ladies, Children, Household | — |
| Price per service | Currency | C | Price for each active service (blank = not offered) | — |
| Dry-clean only | Toggle | O | Item allowed only with dry clean | Off |
| Valid from | Date | M | New price list versions apply from this date | — |
| Image | Image | O | Shown on the mobile pickup | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add item | Opens LAS-P02 Item Form | LAS-P02 |
| New price version | Copies the current list to a new version with a future valid-from date; approval required | stays on screen (show after-state) |
| Print laundry list | Prints LAS-O01 guest laundry list (form placed in rooms) | LAS-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LAS-P02 | Item Form | Pop-up | Create or edit an item and its prices |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Item; Category; Price per service; Dry-clean only; Valid from; Image |
| Sends to | LAS-P02, LAS-O01 |

**Pop-up LAS-P02 – Item Form** (build as a `:target` modal inside `laundry-setup/las-03-items-and-price-list.html`). Create or edit a laundry item.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item name | Text | M | Unique in category | — |
| Category | Dropdown | M | — | — |
| Prices | Currency per service | C | — | — |
| Dry-clean only | Toggle | O | — | Off |
| Sort order | Number | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the item | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LAS-03. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-04 – Posting & Tax
- **File:** `laundry-setup/las-04-posting-and-tax.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Laundry Setup › Posting & Tax
- **Purpose:** How laundry charges post to folios.
- **Used by:** Accounts, Laundry Manager
- **Opened from:** Menu: Posting & Tax
- **Leads to:** FDS-08
- **Specification:** Functional Specification section 5 › LAS-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Charge code (laundry) | Lookup | M | FDS-08 charge code with SAC 9971 | LDRY |
| Charge code (dry cleaning) | Lookup | M | FDS-08 | LDRC |
| GST rate | Display | A | From the charge code (to confirm with the hotel's tax adviser) | Charge code |
| Post when | Radio | M | On delivery, When ready | On delivery |
| Itemised posting | Radio | M | One line per order, One line per item | One line per order |
| Late charge window | Number (days) | M | Days after check-out a late charge can be posted | 2 |
| Staff laundry charged | Toggle | O | Staff laundry billed through payroll deduction (HR) | Off |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves posting rules | stays on screen (show after-state) |
| Open charge codes | Opens FDS-08 Charge Codes | FDS-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: GST rate |
| Writes | Saves: Charge code (laundry); Charge code (dry cleaning); Post when; Itemised posting; Late charge window; Staff laundry charged |
| Sends to | FDS-08 |

➡ **Run the Screen Gate (A5) for LAS-04. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-05 – Liability & Laundry List Terms
- **File:** `laundry-setup/las-05-liability-and-laundry-list-terms.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Laundry Setup › Liability
- **Purpose:** Damage and loss rules and the terms printed on the laundry list.
- **Used by:** Executive Housekeeper (edit), GM (approve)
- **Opened from:** Menu: Liability
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LAS-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Liability limit | Number | M | Multiple of the service charge for the item | 10 |
| Claims accepted within | Number (hours) | M | After delivery | 24 |
| Count rule | Radio | M | Laundry count is final; Guest count if signed | Laundry count is final |
| Not responsible for | Text area | M | Shrinkage, colour fastness, buttons and ornaments, items left in pockets | Standard text |
| Terms text | Text area | M | Printed on the laundry list and bill | Standard text |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; change needs approval | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Liability limit; Claims accepted within; Count rule; Not responsible for; Terms text |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LAS-05. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-06 – Laundry Vendors & Rate Cards
- **File:** `laundry-setup/las-06-laundry-vendors-and-rate-cards.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Vendors
- **Purpose:** Outside laundries and their rates.
- **Used by:** Laundry Manager, Accounts
- **Opened from:** Menu: Vendors
- **Leads to:** LAS-P03
- **Specification:** Functional Specification section 5 › LAS-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Vendor | Lookup | M | From the vendor master (Purchase) | — |
| Services | Multi-select | M | Linen washing, Dry cleaning, Guest laundry | — |
| Turnaround (days) | Number | M | — | 1 |
| Rate card | Grid | M | Item (linen / uniform / guest item) × rate per piece or per kg; valid from | — |
| Shortage charge rule | Text | O | Value recovered for lost pieces | — |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add vendor | Opens LAS-P03 Vendor Rate Card | LAS-P03 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LAS-P03 | Vendor Rate Card | Pop-up | Rates of a vendor |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Vendor; Services; Turnaround (days); Rate card; Shortage charge rule; Active |
| Sends to | LAS-P03 |

**Pop-up LAS-P03 – Vendor Rate Card** (build as a `:target` modal inside `laundry-setup/las-06-laundry-vendors-and-rate-cards.html`). Enter a vendor's rates.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Vendor | Lookup | M | — | — |
| Item / rate / unit | Grid | M | Per piece or per kg | — |
| Valid from | Date | M | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves the rate card | closes / returns to the page with after-state |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LAS-06. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-07 – Machines
- **File:** `laundry-setup/las-07-machines.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Machines & Programmes
- **Purpose:** Laundry machines and capacities.
- **Used by:** Laundry Manager, Chief Engineer
- **Opened from:** Menu: Machines & Programmes
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LAS-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Machine | Text | M | e.g. Washer-extractor 25 kg, Tumble dryer 35 kg, Flatwork ironer, Steam press, Dry-cleaning machine | — |
| Type | Dropdown | M | Washer, Dryer, Ironer, Press, Dry-cleaning | — |
| Capacity (kg) | Number | C | — | — |
| Asset no. | Lookup | O | Asset in Engineering (MTS) for maintenance | — |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add machine | Adds a row | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Machine; Type; Capacity (kg); Asset no.; Active |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LAS-07. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-08 – Wash Programmes & Dosage
- **File:** `laundry-setup/las-08-wash-programmes-and-dosage.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Machines & Programmes
- **Purpose:** Wash programmes and chemical dosage per kg.
- **Used by:** Laundry Manager
- **Opened from:** Menu: Machines & Programmes
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LAS-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Programme | Text | M | White cotton, Coloured, Heavily soiled, Delicates, F&B linen, Kitchen cloths, Stain treatment | — |
| Temperature / time | Number | O | °C and minutes | — |
| Chemicals | Grid | M | Chemical item (Stores) and dose per kg | — |
| Suitable items | Multi-select | O | Linen items | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add programme | Adds a row | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Programme; Temperature / time; Chemicals; Suitable items |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LAS-08. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-09 – Linen Exchange Locations
- **File:** `laundry-setup/las-09-linen-exchange-locations.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Laundry Setup › Locations
- **Purpose:** Departments and locations that exchange linen with the laundry.
- **Used by:** Laundry Manager
- **Opened from:** Menu: Locations
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LAS-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Location | Text | M | Floor pantries (each floor), Restaurant, Bar, Banquets, Kitchen, Spa, Gym, Pool, Front office, Uniform room | — |
| Department / cost centre | Lookup | M | For linen cost by department | — |
| Exchange days / times | Text | O | — | Daily 09:00 |
| Active | Toggle | M | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add location | Adds a row | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Location; Department / cost centre; Exchange days / times; Active |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LAS-09. Record evidence. Mark Done. Only then start the next screen.**

##### LAS-10 – Numbering, Prints & Alerts
- **File:** `laundry-setup/las-10-numbering-prints-and-alerts.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Laundry Setup › Numbering & Alerts
- **Purpose:** Number series, tag and print layouts, alert thresholds.
- **Used by:** System Administrator
- **Opened from:** Menu: Numbering & Alerts; LAS-01
- **Leads to:** LA-O01
- **Specification:** Functional Specification section 5 › LAS-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Order number format | Text | M | — | LDY-YYYYMMDD-nnn |
| Challan number format | Text | M | — | LCH-YYYY-nnnn |
| Tag printer | Lookup | O | Device from FDS-16 | — |
| Bill layout | Template | M | LA-O01 template | Standard |
| Alert: express due in | Number (minutes) | M | — | 60 |
| Alert: guest departing with laundry | Toggle | M | — | On |
| Alert: challan overdue after | Number (days) | M | — | 1 |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves settings | stays on screen (show after-state) |
| Preview bill | Shows LA-O01 with sample data | LA-O01 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Order number format; Challan number format; Tag printer; Bill layout; Alert: express due in; Alert: guest departing with laundry; Alert: challan overdue after |
| Sends to | LA-O01 |

➡ **Run the Screen Gate (A5) for LAS-10. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up laundry before go-live** – screen path: LAS-02 → LAS-03 → LAS-04 → LAS-05 → LAS-06 … LAS-10 → LAS-01
1. Services, turnaround and surcharges are created (LAS-02).
2. Items and prices are entered or imported and the price list is approved (LAS-03).
3. Charge codes and posting rules are linked with Accounts (LAS-04).
4. Liability rules and laundry list terms are approved (LAS-05); the guest laundry list is printed for rooms.
5. Vendors, machines, programmes and exchange locations are entered (LAS-06 to LAS-09); numbering and alerts set (LAS-10).
6. Validation on LAS-01 shows no missing items.

**F2. Changing prices** – screen path: LAS-03 → DA-03 → LAS-X02
1. The Laundry Manager creates a new price version with a future valid-from date.
2. The version goes for approval to the Executive Housekeeper (and GM when set).
3. On the valid-from date LAS-X02 activates it; orders before that date keep the old prices.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Price list version*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Draft | New version being prepared | Laundry Manager | Pending approval |
| Pending approval | Waiting for approval | System | Approved, Draft (rejected) |
| Approved | Will apply from valid-from date | Approver | Active |
| Active | In use | LAS-X02 | Superseded |
| Superseded | Replaced by a newer version | LAS-X02 | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| LAS-X01 | Setup validation | Validate on LAS-01 | Checks services, prices for every active item, charge codes linked, liability text |
| LAS-X02 | Price version switch | Midnight of valid-from date | Activates the new price list version |
| LAS-X03 | Setup audit logger | Every change | Old and new values, user, time |

Build each output / report as a print-ready page in `laundry-setup/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| LAS-O01 | Guest laundry list (room form) | Items, prices, services, terms | Print / PDF |
| LAS-O02 | Price list | All prices by service | PDF |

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

1. **`docs/LAS_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/LAS_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/LAS_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/LAS_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Laundry Setup is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/LAS_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LAS-01 | Laundry Setup Home | Main screen | laundry-setup/las-01-laundry-setup-home.html | Not started |  |
| LAS-02 | Service Types | Main screen | laundry-setup/las-02-service-types.html | Not started |  |
| LAS-P01 | Service Form | Pop-up | laundry-setup/las-02-service-types.html#las-p01 | Not started |  |
| LAS-03 | Items & Price List | Main screen | laundry-setup/las-03-items-and-price-list.html | Not started |  |
| LAS-P02 | Item Form | Pop-up | laundry-setup/las-03-items-and-price-list.html#las-p02 | Not started |  |
| LAS-04 | Posting & Tax | Main screen | laundry-setup/las-04-posting-and-tax.html | Not started |  |
| LAS-05 | Liability & Laundry List Terms | Main screen | laundry-setup/las-05-liability-and-laundry-list-terms.html | Not started |  |
| LAS-06 | Laundry Vendors & Rate Cards | Main screen | laundry-setup/las-06-laundry-vendors-and-rate-cards.html | Not started |  |
| LAS-P03 | Vendor Rate Card | Pop-up | laundry-setup/las-06-laundry-vendors-and-rate-cards.html#las-p03 | Not started |  |
| LAS-07 | Machines | Main screen | laundry-setup/las-07-machines.html | Not started |  |
| LAS-08 | Wash Programmes & Dosage | Main screen | laundry-setup/las-08-wash-programmes-and-dosage.html | Not started |  |
| LAS-09 | Linen Exchange Locations | Main screen | laundry-setup/las-09-linen-exchange-locations.html | Not started |  |
| LAS-10 | Numbering, Prints & Alerts | Main screen | laundry-setup/las-10-numbering-prints-and-alerts.html | Not started |  |
| LAS-X01 | Setup validation | Background process |  | Not started |  |
| LAS-X02 | Price version switch | Background process |  | Not started |  |
| LAS-X03 | Setup audit logger | Background process |  | Not started |  |
| LAS-O01 | Guest laundry list (room form) | Output / report | laundry-setup/print/las-o01-guest-laundry-list-room-form.html | Not started |  |
| LAS-O02 | Price list | Output / report | laundry-setup/print/las-o02-price-list.html | Not started |  |
