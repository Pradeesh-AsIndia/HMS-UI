# Front Desk Setup & Front Desk – Build Instructions for Claude Code (HTML + CSS only)

> **How to use:** open the existing project folder in VS Code (the one that already has the Reservation and Reservation Setup screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”** Put these documents in `docs/` first:
> - `Front_Desk_Setup_and_Front_Desk_Functional_Specification.pdf` (and the `.md` version) – **the field-level source of truth for every new screen**
> - `Reservation_Module_Functional_Specification.pdf` – screen flow, menu and actions of the existing Reservation screens
> - Any earlier project documents you already have in `docs/` (screen inventory, GM approval PDFs, build tracker)

## Part A – How you must work

You are extending an existing hotel PMS **front-end prototype**. The Reservation (RS) and Reservation Setup (RSS) screens already exist. You will:

1. Learn the project, its design system and **every correction the user has already given** (A1).
2. Fix the navigation of the existing screens so that only entry screens are in the sidebar and every other screen opens from its buttons (Part C).
3. Build the **Front Desk Setup (FDS, 29 screens)** and **Front Desk (FD, 38 screens)** modules and 4 common screens, **one screen at a time**, verifying each one completely before starting the next (Parts D–F).
4. Connect every screen flow, action flow, data flow and workflow across all four modules (Part G).
5. Audit and polish the design of the whole app until it is client-ready (Part H).
6. Deliver the navigation map, flow index and final verification report (Part I).

**Hard rules**
- **HTML and CSS only for all new work. No JavaScript** – no `<script>` tags, no `onclick`/`on*` attributes, no `javascript:` links, no frameworks, no libraries, no CDN links, no build step, no backend. Everything must work by clicking links, submitting forms, and pure-CSS interactions (Part B).
- **Use the existing design system only.** Do not create new colours, fonts, type scale, spacing scale, radii, shadows or component styles. Reuse the existing CSS tokens and classes. If a component is missing, compose it from existing tokens and document it in `docs/DESIGN_SYSTEM_REFERENCE.md`.
- **Never mark anything Done without verifying it in Chrome** (A4) and recording the evidence.
- **Never skip a field, option or rule** in the specification. If something is impossible without JavaScript, build the closest static equivalent (B6) and record it under *Decisions* in the tracker – never drop it silently.
- Do not change the meaning of existing Reservation screens; only fix navigation, flow links and design flaws.

### A1. Start-up – learn the project and the user's corrections (do once, before any code)
1. **Read the memory and history of this project:** `CLAUDE.md` in the project (and any in sub-folders), the user-level `~/.claude/CLAUDE.md`, the `.claude/` folder, Claude Code's project memory files (e.g. `MEMORY.md` in the project's memory folder, if present), `docs/BUILD_LOG.md`, `docs/BUILD_TRACKER.md`, any `docs/*DECISION*`, `docs/*FEEDBACK*`, `docs/*AUDIT*` files, README, and `git log` messages.
2. Write **`docs/DESIGN_RULES_FROM_FEEDBACK.md`**: every correction or preference the user has given so far (e.g. layout, spacing, alignment, wording, sizes, colours, things they disliked), each as a short rule with its source. These rules **override** defaults in this file. Re-read this file before every screen.
3. **Study the existing design system and screens:** CSS token files, component styles, page layouts, the app shell (sidebar, top bar), form, table, card, modal, tab, chip, button styles, and 3–4 finished Reservation screens. Write **`docs/DESIGN_SYSTEM_REFERENCE.md`**: tokens, class names and the exact markup patterns to copy (page header, form section, field, table, toolbar, card, KPI tile, status chip, modal, tabs, wizard steps, empty state, toast).
4. Find out how the existing sidebar / top bar is produced (static markup or JavaScript). Record it under *Decisions*. See C2.
5. Create **`docs/FD_BUILD_TRACKER.md`** from Part J (one row per code; status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. This file is the single source of truth for progress. If the session ends, re-read this file, `CLAUDE.md`, `docs/DESIGN_RULES_FROM_FEEDBACK.md` and continue from the first item that is not `Done`.
6. Add a short section to `CLAUDE.md`: “Front Desk build – HTML + CSS only, follow docs/FD_BUILD_INSTRUCTIONS.md and docs/FD_BUILD_TRACKER.md”. Save this file as `docs/FD_BUILD_INSTRUCTIONS.md`.
7. Ask the user to start VS Code **Live Server** (“Go Live”) and check that Chrome control works (`/chrome`). If it is not connected, tell the user once how to connect the Claude in Chrome extension and use the headless checks in A4 meanwhile.

### A2. Demo data (one consistent story)
Without JavaScript, data flow is shown by **the same records appearing consistently on every screen**. Before building, write **`docs/FD_DEMO_DATA.md`** using the hotel name, room types, room numbers, rates and guests already used by the existing Reservation screens (reuse them; add new ones only where needed). It must define, with exact values used everywhere:
- Business date, hotel GSTIN, counters, the current user and shift.
- **Arrivals today** (at least 8): one VIP, one foreign guest (passport, visa, Form III data), one OCI cardholder, one group of 4 rooms, one company-billed guest, one online check-in guest, one guest whose room is not ready (queue), one walk-in created during the demo.
- **In-house guests** (at least 12) with folio postings (room, tax, F&B, laundry, a paid-out, an allowance, a transfer), payments, routing (company pays room, guest pays extras), balances, one above credit limit.
- **Departures today** (at least 6): zero balance, company bill, balance to pay, late check-out, foreign guest (Form III departure), express check-out.
- Room statuses for every room on the board, OOO and OOS rooms, requests, complaints, messages, wake-up calls, traces, log entries, lost & found items, luggage, lockers, visitors, paymasters, shifts, cash book, FX transactions, invoices (B2B with IRN, B2C), credit note, night audit state.
- Every figure must add up (nights × rate + GST slab per night = folio total; folio totals = invoice totals; shift totals = sum of payments; dashboard counts = list counts).
- For each action, the **“after” state** shown on the destination page (e.g. after finishing check-in of the VIP, FD-07 shows the VIP in room 305 highlighted with a “Checked in” toast; FD-01 counts change accordingly in the “after” version of the page or via the toast message).

### A3. The build loop – ONE screen at a time
For each main screen, in the order of Parts D–F:
1. **Read** its screen card here and **its full section in the specification** (fields with type / required / rules / default, information displayed, options and actions, pop-ups, rules). List every field, displayed item, option and rule in the tracker under the screen.
2. **Plan** in the tracker: page files (main page, tab pages, step pages, print pages), pop-ups, every link in and out, demo records used, the “after” state of each action.
3. **Build** the page(s), its sub-screens, pop-ups and outputs with HTML + CSS only, using the existing design system.
4. **Verify** with the **Screen Gate (A5)**. Fix and re-verify until every check passes.
5. **Regression:** re-run the link and markup checks (A4) for all screens already Done.
6. **Record evidence** in the tracker (what you clicked, what opened, screenshots checked, checks run) and mark the screen and all its sub-screens, pop-ups and outputs `Done`.
7. Post the user a 3–5 line progress note. Then start the next screen.

Status values: `Not started` → `Building` → `Verifying` → `Done`. `Blocked` only with a reason; then continue with a screen that does not depend on it.

### A4. How to verify
- **In Chrome (preferred):** open `http://localhost:5500/...` and click **every** link, button, row, tab, step and pop-up trigger; submit every form both empty (native validation must stop it and show messages) and filled (must go to the right next page); check the browser console shows no errors.
- **Screenshots for design review:** check each page at 1440×900, 1280×800 and 1024×768 (Chrome window or headless):
  - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --window-size=1440,900 --screenshot="shots\fd-03.png" "http://localhost:5500/front-desk/fd-03-check-in.html"`
  - macOS: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --window-size=1440,900 --screenshot=shots/fd-03.png "http://localhost:5500/front-desk/fd-03-check-in.html"`
  Read the PNGs yourself and fix anything in the Design checklist (H2). Keep `shots/` out of the app.
- **Automated static checks** (write them once in `tools/` – not part of the app, never linked from it; use Python, Node or PowerShell, whichever exists; if none exists, do the same checks with your own Grep/Glob tools):
  1. every `href` and form `action` points to an existing file, and every `#fragment` exists in the target page;
  2. no `<script`, `on…=` attributes or `javascript:` in any new or changed page;
  3. every code in Part J appears as `data-code="CODE"` on its element (page `<body>`, tab, step, modal, print page);
  4. the sidebar and top bar markup is identical on every page except the active item (C2);
  5. demo values (guest names, rooms, totals, numbers) match `docs/FD_DEMO_DATA.md`;
  6. every page has `<title>`, one `<h1>`, labels for every input, `alt` on images.
  Save results to `docs/checks/` and fix every failure.

### A5. Screen Gate (all must pass before `Done`)
**1. Completeness**
- [ ] Every field in the specification for this screen and its pop-ups exists with the right control type, label, required mark, default / sample value, placeholder or help text, and native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type`).
- [ ] Every “information displayed” item, column and badge is shown with demo data.
- [ ] Every option / button in the specification exists and works; every rule is visible (helper text, warning banner, disabled state with explanation, or approval pop-up).
- [ ] Every sub-screen, pop-up and output listed in the screen card exists with its `data-code`.
- [ ] Re-read the specification section line by line and tick each line in the tracker.

**2. Screen flow**
- [ ] Every “Opened from” screen that is built links here (button / row / tile / menu) with the right record.
- [ ] Every “Leads to” target opens. If the target is not built yet, link to it anyway and list it under *Open links* (a temporary “Coming next” page with the target's code and name is allowed); re-check these links when the target is built.
- [ ] Back, Cancel, breadcrumb and close-pop-up links return to the correct place.
- [ ] The screen is in the sidebar **only** if its card says “In sidebar: Yes”.

**3. Action flow**
- [ ] Each primary action (Save, Finish, Post, Pay, Check out, Approve…) is a form submit that is blocked by native validation when required fields are empty, and goes to the correct next page / state when filled.
- [ ] Every action shows its result: destination page with a success toast (`#done`-style `:target` message) and the “after” data from the demo story.
- [ ] Actions above a limit open Request Approval (CM-P04) and then show the request in Approvals (RS-20).
- [ ] Destructive actions open Confirm (CM-P07) first.

**4. Data flow**
- [ ] The records on this screen match `docs/FD_DEMO_DATA.md` and the other screens that show the same records (same names, rooms, dates, amounts, statuses, counts).
- [ ] Data written by this screen appears on every screen that reads it per the specification's data flow (section 7.1): e.g. after check-in the guest is in FD-07, room is Occupied on FD-06, FD-01 counts and RS-07 status show Checked-in; Form III due appears in FD-20 for foreign guests.

**5. Workflows**
- [ ] Every workflow in specification section 4 that involves this screen and whose screens are all built works end to end by clicking only. Others are listed under *Pending workflows* and run at the stage gate.

**6. Design (H2 checklist)**
- [ ] Follows `docs/DESIGN_SYSTEM_REFERENCE.md` and `docs/DESIGN_RULES_FROM_FEEDBACK.md`; looks consistent with the best existing screens; no misalignment, no oversized or empty-looking sections, no overflow, no horizontal scroll at 1280 px, readable at 1024 px; light and dark (if the system has dark), focus visible, contrast AA.
- [ ] Console clean; static checks (A4) pass.

### A6. Stage gate (end of each stage)
- [ ] Every item of the stage is `Done` with evidence; *Open links* into this stage now re-checked and removed from the list.
- [ ] All workflows whose screens are now built are clicked end to end in Chrome.
- [ ] Static checks pass for the whole app; screenshots of every page of the stage reviewed together side by side for consistency.
- [ ] Short stage report to the user.

### A7. Honesty rules
- Never say a screen, stage or the project is complete until its gate is passed and recorded.
- If something cannot be built without JavaScript, build the static equivalent from B6, note it under *Decisions*, and tell the user.
- If the specification and an existing screen disagree, follow the specification for new screens, keep existing behaviour for old ones, and note it under *Decisions*.

## Part B – HTML + CSS techniques (no JavaScript)

**B1. Pages and files**
- One HTML page per main screen in `front-desk-setup/`, `front-desk/`, `common/` named `<code>-<name>.html` (the File line in each screen card). Each tab and each wizard step that can be linked from elsewhere is **its own page** (e.g. `fd-02-arrivals-queue.html`, `fd-03-check-in-step-3-form-iii.html`) sharing the same header so it looks like one screen with tabs / steps.
- `<body data-code="FD-03">`; every tab/step page also carries its own `data-code` (e.g. `FD-03-3`).
- Reuse the existing CSS files; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions**
- Links and buttons that navigate: `<a class="btn …" href="…">`.
- Actions that submit data: `<form action="next-page.html#done" method="get">` + `<button type="submit">`. Native HTML validation (`required`, `pattern`, `min`, `max`, `minlength`, `maxlength`, `type="email|tel|date|time|number"`) blocks invalid submits; style errors with `:user-invalid` and show the rule as help text under the field.
- Success message on the destination page: an element `id="done"` (or a specific id like `checked-in`) styled hidden by default and shown with `:target` – this is the toast.
- Row clicks: make the main cell (or the whole row content) an `<a>`; keep action buttons as separate links.

**B3. Pop-ups, menus, tabs, accordions**
- **Pop-ups (FD-Pxx, FDS-Pxx, CM-Pxx):** `:target` modals – `<section class="modal" id="fd-p09" data-code="FD-P09">` inside the page, opened with `href="#fd-p09"` (or from another page `fd-08-guest-folio.html#fd-p09`), closed with a link back to the page (`href="#"`). The modal's Save is a form submit to the next page / state. Use the existing modal styles.
- **Pop-ups used on several screens** (e.g. FD-P09 Post Charge from FD-07 and FD-08, CM-P04 Request Approval everywhere): keep one canonical copy in `partials/modals/<code>.html` and include the same markup in every page that opens it, so it opens in place; the `tools/` stamp script keeps the copies identical.
- **Dropdown menus, user menu, notifications, + New:** the HTML Popover API (`<button popovertarget="menu-new">` + `<div popover id="menu-new">`) – no JavaScript needed.
- **Local tabs inside one page** (not linked from elsewhere): radio-button tabs with `:has()` / `:checked` CSS; **linked tabs and wizard steps:** separate pages (B1).
- **Accordions / collapsible sections:** `<details><summary>`.
- **Conditional fields** (e.g. Form III only for foreign / OCI, card fields only for card mode): CSS `:has()` – e.g. `form:has(#nationality option[value="foreign"]:checked) .form-iii { display:block }` or radio-driven sections. Where a choice decides the next step, submit to different pages (two buttons with `formaction`).

**B4. Wizards (FD-03, FD-04, FD-15, FD-21)**
- One page per step; a shared step bar shows done / current / next with links back to completed steps; **Next** is a submit to the next step page (validation per step); steps that do not apply are skipped by the submit target (e.g. Indian guest: step 2 submits to step 4 via `formaction`).

**B5. Lists, filters, boards**
- Filters are GET forms to the same page; show the filtered demo state on the same page (it is a prototype) and keep the filter values in the markup.
- Room board and timeline: CSS grid; tiles are links; status colour + icon + label from the design system.
- Print outputs: separate print-ready pages with `@media print` (e.g. `fd-o03-gst-invoice.html`); the Print button links to them and the user prints with Ctrl+P.

**B6. Things that need a backend or JavaScript – show the static equivalent**
- Calculations (totals, GST, variance, countdown): show the correct pre-computed demo values and label them as calculated.
- Devices (ID scanner, webcam, signature pad, key encoder, card terminal): show the pop-up with a sample captured result and a “Captured” state page.
- Live updates, timers, escalations, messages sent, IRN generation, Form III reminders, night audit progress: show the resulting state (badges, alerts, logs, success pages) using the demo story.
- Role-based permissions: show the agent view by default; disabled buttons have visible explanation text (“Needs Supervisor approval”) and lead to CM-P04.

## Part C – Fix the existing Reservation and Reservation Setup navigation first

**C1. Sidebar = entry screens only** (specification section 3.1). Change the existing sidebar so it contains only:

| Menu group | Menu items |
|---|---|
| Home | Home launcher (CM-06) – built in Part F; until then link to the existing home |
| Front Desk | FD-01 Home, FD-02 Arrivals, FD-06 Room Board, FD-07 In-house, FD-14 Departures, FD-32 House Status, FD-20 Form III Register, FD-27 Log Book |
| Guest Services | FD-11 Requests & Complaints, FD-12 Messages & Wake-up, FD-28 Traces, FD-30 Concierge & Services, FD-31 Loyalty Desk, FD-38 Guest Communication, FD-23 Lost & Found, FD-24 Left Luggage, FD-25 Lockers, FD-26 Visitor Register |
| Cashier & Billing | FD-18 Cashier Shift, FD-36 Cash Book, FD-19 Foreign Exchange, FD-16 Invoices & Credit Notes, FD-17 Company Billing, FD-33 Paymaster, FD-34 Folio History, FD-35 Advance Deposits |
| Night Audit | FD-21 Night Audit Console, FD-37 Account Posting |
| Reports | FD-22 Front Desk Reports |
| Reservations | RS-01 Dashboard, RS-06 Reservations, RS-04 Availability, RS-17 Room Calendar, RS-03 Enquiries, RS-14 Groups (list), RS-16 Waitlist, RS-23 Channel Queue, RS-20 Approvals, RS-18 Guests (list), RS-19 Companies & Agents (list), RS-21 Reports |
| Setup | RSS-01 Reservation Setup (hub), FDS-01 Front Desk Setup (hub) |
| Tools | CM-03 Address Book, CM-04 Help & Support |

- **Remove from the sidebar** every action screen: RS-02 New Enquiry, RS-05 New Reservation, RS-07 Details, RS-08 Modify, RS-09 Room Assignment, RS-10 Payments, RS-11 Confirmation, RS-12 Cancellation, RS-13 No-show, RS-14 new-group form, RS-15 Rooming List, every RSS screen except RSS-01, and later every FD/FDS action screen.
- Make sure each removed screen is reachable from its buttons as in the Reservation specification (e.g. RS-05 from RS-01 “New Reservation”, RS-04 “Book”, RS-02 “Convert”, RS-16 “Convert”, RS-17 empty cell, top bar **+ New**; RS-07 from any reservation row/number; RS-08…RS-13 from RS-07 action buttons; every RSS screen from its RSS-01 card). Add any missing button.
- Menu items for Front Desk groups that are not built yet link to a temporary “Coming next” page with the code and name; list them under *Open links*.
- The top bar keeps **+ New** (New Reservation RS-05, New Enquiry RS-02, Walk-in FD-04, New Request FD-P20), global search, notifications, shift indicator (links to FD-18), help (i) and the user menu (My Profile CM-05).

**C2. One shell for all pages, without JavaScript.** Keep the canonical sidebar + top bar markup in `partials/app-shell.html` (reference copy). Every page contains the same static markup (only the active item differs, marked with `aria-current="page"`). Write a small developer tool in `tools/` that stamps the canonical shell into every page and checks they are identical (A4 check 4). If the existing Reservation pages build the sidebar with JavaScript, replace that part with the same static markup so the whole app has one menu that works without JavaScript; leave their other existing behaviour as it is unless it breaks a flow (note it under *Decisions*).

**C3. Reservation flow check.** Click through the Reservation specification's screen flow (its section 3 and workflows 4.2–4.10) and fix broken or missing links. Add the cross-module links needed later: RS-07 “Check-in” (arrival day) → FD-03, RS-01 tiles → FD-02 / FD-14 where relevant, RS-10 deposits ↔ FD-35.

**C4. Design flaws in existing screens.** Screenshot every existing page (A4), list design issues in the tracker (*Design issues*) using the H2 checklist and the user's past corrections, and fix them.

➡ **Gate C:** sidebar matches C1 on every page; every removed screen is reachable from its buttons; static checks pass for all existing pages; design issues fixed; user informed.

## Part D – Front Desk Setup (FDS) – build one screen at a time

Every FDS screen is opened from the FDS-01 hub card (never from the sidebar). Each list screen has: toolbar (search, filter, Add, export, change log), table with demo rows, row → edit modal, Deactivate (confirm). Each form screen has Save / Cancel / Change log. Build in this order:

##### FDS-01 – Front Desk Setup Home
- **File:** `front-desk-setup/fds-01-front-desk-setup-home.html`
- **Type:** Setup hub  ·  **In sidebar:** Yes – Setup
- **Purpose:** Checklist of every front desk setting with status, warnings and a card that opens each setup screen
- **Opened from:** Sidebar › Setup › Front Desk Setup
- **Leads to:** All FDS screens
- **Specification:** section 5 › FDS-01 – build every field, displayed item, option and rule listed there.

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FDS-O06 | Settings audit report | Report | FDS-01 |

➡ **Run the Screen Gate (A5) for FDS-01. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-02 – Room Status Settings
- **File:** `front-desk-setup/fds-02-room-status-settings.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Room status codes, colours, icons, sellable / occupied rules, inspection rule, who can set each status
- **Opened from:** FDS-01
- **Leads to:** FDS-P01
- **Specification:** section 5 › FDS-02 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P01 | Room Status Form | FDS-02 | Code, colour, icon and rules of one status |

➡ **Run the Screen Gate (A5) for FDS-02. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-03 – Room Features, Floors & Blocks
- **File:** `front-desk-setup/fds-03-room-features-floors-blocks.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Floors, blocks / wings, room features, bed types used by rooms, room board and assignment
- **Opened from:** FDS-01
- **Leads to:** FDS-P02
- **Specification:** section 5 › FDS-03 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P02 | Floor / Block / Feature Form | FDS-03 | Add or edit a floor, block, feature or bed type |

➡ **Run the Screen Gate (A5) for FDS-03. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-04 – Check-in & Check-out Rules
- **File:** `front-desk-setup/fds-04-check-in-check-out-rules.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Standard times, early / late rules, deposit rules, dirty-room rule, queue, cancel check-in, post-stay charges
- **Opened from:** FDS-01
- **Leads to:** FDS-04a
- **Specification:** section 5 › FDS-04 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-04a | Early / Late Charge Slabs | Time slabs and charges for early check-in and late check-out |

➡ **Run the Screen Gate (A5) for FDS-04. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-05 – Registration Card Settings
- **File:** `front-desk-setup/fds-05-registration-card-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Registration card (GRC) fields, house rules, consent text, signature, photo, numbering, paper
- **Opened from:** FDS-01
- **Leads to:** FDS-05a
- **Specification:** section 5 › FDS-05 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-05a | Registration Card Layout Preview | Live A4 / A5 preview of the card |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FDS-O01 | Registration card template | Template | FDS-05 |

➡ **Run the Screen Gate (A5) for FDS-05. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-06 – ID Document Rules
- **File:** `front-desk-setup/fds-06-id-document-rules.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Accepted ID types, who must show ID, verification method, Aadhaar masking, retention and access
- **Opened from:** FDS-01
- **Leads to:** FDS-P03
- **Specification:** section 5 › FDS-06 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P03 | ID Type Form | FDS-06 | ID type, number format, sides, masking, who may use it |

➡ **Run the Screen Gate (A5) for FDS-06. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-07 – Form C / Form III Settings
- **File:** `front-desk-setup/fds-07-form-c-form-iii-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Foreigner reporting: e-FRRO account, 24-hour arrival and departure rules, visa types, purposes, OCI rule
- **Opened from:** FDS-01
- **Leads to:** FDS-07a
- **Specification:** section 5 › FDS-07 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-07a | Visa Types & Purposes of Visit | Lists used on Form C / Form III |

➡ **Run the Screen Gate (A5) for FDS-07. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-08 – Charge Codes
- **File:** `front-desk-setup/fds-08-charge-codes.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Every chargeable item: group, outlet, SAC / HSN, GST rule, price, posting rights, GL code
- **Opened from:** FDS-01
- **Leads to:** FDS-P04
- **Specification:** section 5 › FDS-08 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P04 | Charge Code Form | FDS-08 | Code, group, outlet, SAC, GST rule, price, rights |

➡ **Run the Screen Gate (A5) for FDS-08. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-09 – Allowance & Paid-out Codes
- **File:** `front-desk-setup/fds-09-allowance-paid-out-codes.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Allowance (discount after posting) types and paid-out types with limits and rules
- **Opened from:** FDS-01
- **Leads to:** FDS-P05, FDS-P06
- **Specification:** section 5 › FDS-09 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P05 | Allowance Code Form | FDS-09 | Type, applies to, reason and approval rule |
| FDS-P06 | Paid-out Code Form | FDS-09 | Type, limit, receipt rule, posting code |

➡ **Run the Screen Gate (A5) for FDS-09. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-10 – Bill Windows, Routing & Paymaster Types
- **File:** `front-desk-setup/fds-10-bill-windows-routing-paymaster-types.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Folio windows, default routing templates, paymaster (house account) types
- **Opened from:** FDS-01
- **Leads to:** FDS-P07, FDS-P26
- **Specification:** section 5 › FDS-10 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P07 | Routing Template Form | FDS-10 | Windows, payees and charge groups |
| FDS-P26 | Paymaster Type Form | FDS-10 | House account type and rules |

➡ **Run the Screen Gate (A5) for FDS-10. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-11 – Invoice & Credit Note Settings
- **File:** `front-desk-setup/fds-11-invoice-credit-note-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** GST invoice particulars, number series, B2B / B2C rules, e-invoice (IRN / QR), layout, rounding
- **Opened from:** FDS-01
- **Leads to:** FDS-11a
- **Specification:** section 5 › FDS-11 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-11a | Invoice Layout Preview | Preview of B2B, B2C and credit note layouts |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FDS-O02 | Invoice templates (B2B / B2C) | Template | FDS-11 |
| FDS-O03 | Credit note template | Template | FDS-11 |
| FDS-O04 | Receipt, advance receipt and paid-out voucher templates | Template | FDS-11 |

➡ **Run the Screen Gate (A5) for FDS-11. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-12 – Payment Modes, Cards & Card Machines
- **File:** `front-desk-setup/fds-12-payment-modes-cards-card-machines.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Front desk payment modes, card types, card terminals and their counters
- **Opened from:** FDS-01
- **Leads to:** FDS-P08, FDS-P09
- **Specification:** section 5 › FDS-12 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P08 | Payment Mode / Card Type Form | FDS-12 | Mode settings |
| FDS-P09 | Card Machine Form | FDS-12 | Bank, terminal ID, counter |

➡ **Run the Screen Gate (A5) for FDS-12. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-13 – Cashier Counters & Shifts
- **File:** `front-desk-setup/fds-13-cashier-counters-shifts.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Counters, opening float, shift timings, cash denominations, close and variance rules
- **Opened from:** FDS-01
- **Leads to:** FDS-13a, FDS-13b, FDS-P10
- **Specification:** section 5 › FDS-13 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-13a | Shift Timings | Morning, evening, night shift times |
| FDS-13b | Cash Denominations | Notes and coins used in the cash count |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P10 | Counter Form | FDS-13 | Counter name, float, devices |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FDS-O05 | Cashier shift report template | Template | FDS-13 |

➡ **Run the Screen Gate (A5) for FDS-13. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-14 – Foreign Exchange Settings
- **File:** `front-desk-setup/fds-14-foreign-exchange-settings.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Licence details, currencies bought, daily buy rates, commission, limits, encashment certificate
- **Opened from:** FDS-01
- **Leads to:** FDS-P11
- **Specification:** section 5 › FDS-14 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P11 | Exchange Rate Entry | FDS-14 | Currency, buy rate, effective date |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FDS-O07 | Encashment certificate template | Template | FDS-14 |

➡ **Run the Screen Gate (A5) for FDS-14. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-15 – Door Lock & Key Settings
- **File:** `front-desk-setup/fds-15-door-lock-key-settings.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Lock system, encoders, keys per room, expiry, common-area access, lost-key fee
- **Opened from:** FDS-01
- **Leads to:** FDS-P12
- **Specification:** section 5 › FDS-15 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P12 | Lock System Connection Test | FDS-15 | Test key encoding |

➡ **Run the Screen Gate (A5) for FDS-15. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-16 – Devices & Printers
- **File:** `front-desk-setup/fds-16-devices-printers.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** ID scanner, passport reader, webcam, signature pad, printers and encoders per counter
- **Opened from:** FDS-01
- **Leads to:** FDS-P13
- **Specification:** section 5 › FDS-16 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P13 | Device Setup & Test | FDS-16 | Connect and test a device or printer |

➡ **Run the Screen Gate (A5) for FDS-16. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-17 – Guest Request & Complaint Types
- **File:** `front-desk-setup/fds-17-guest-request-complaint-types.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Request and complaint types, departments, time limits (SLA), escalation chain, charges
- **Opened from:** FDS-01
- **Leads to:** FDS-P14, FDS-P15
- **Specification:** section 5 › FDS-17 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P14 | Request Type Form | FDS-17 | Department, time limit, charge |
| FDS-P15 | Complaint Type Form | FDS-17 | Severity, escalation chain |

➡ **Run the Screen Gate (A5) for FDS-17. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-18 – Wake-up Call & Message Settings
- **File:** `front-desk-setup/fds-18-wake-up-call-message-settings.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Wake-up reminder and retry rules, guest message delivery and expiry
- **Opened from:** FDS-01
- **Leads to:** FDS-01
- **Specification:** section 5 › FDS-18 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for FDS-18. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-19 – Front Desk Reason Codes
- **File:** `front-desk-setup/fds-19-front-desk-reason-codes.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Reasons for moves, waivers, voids, refunds, re-opens, overrides, cash differences and more
- **Opened from:** FDS-01
- **Leads to:** FDS-P16
- **Specification:** section 5 › FDS-19 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P16 | Reason Code Form | FDS-19 | Reason type, code, text |

➡ **Run the Screen Gate (A5) for FDS-19. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-20 – Night Audit Settings
- **File:** `front-desk-setup/fds-20-night-audit-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Audit time, step list, blocking checks, no-show rule, automatic postings, countdown, reports
- **Opened from:** FDS-01
- **Leads to:** FDS-20a
- **Specification:** section 5 › FDS-20 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-20a | Night Audit Checklist Builder | Checks and steps that must pass before day close |

➡ **Run the Screen Gate (A5) for FDS-20. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-21 – House Information
- **File:** `front-desk-setup/fds-21-house-information.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Outlet timings, Wi-Fi, amenities, house rules, parking, emergency numbers for staff and messages
- **Opened from:** FDS-01
- **Leads to:** FDS-01
- **Specification:** section 5 › FDS-21 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for FDS-21. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-22 – Front Desk Roles & Limits
- **File:** `front-desk-setup/fds-22-front-desk-roles-limits.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup grid  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Money and action limits per role, escalation time and next approver
- **Opened from:** FDS-01
- **Leads to:** FDS-22a
- **Specification:** section 5 › FDS-22 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-22a | Limits by Role | Grid of limits per role and action |

➡ **Run the Screen Gate (A5) for FDS-22. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-23 – Report Distribution
- **File:** `front-desk-setup/fds-23-report-distribution.html`
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Which reports are sent to whom, in which format, and when
- **Opened from:** FDS-01
- **Leads to:** FDS-P17
- **Specification:** section 5 › FDS-23 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P17 | Report Schedule Form | FDS-23 | Report, time, format, recipients |

➡ **Run the Screen Gate (A5) for FDS-23. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-24 – Lost & Found, Luggage & Locker Settings
- **File:** `front-desk-setup/fds-24-lost-found-luggage-locker-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Lost & found categories and retention, storage locations, luggage tags and charges, locker list
- **Opened from:** FDS-01
- **Leads to:** FDS-24a, FDS-24b, FDS-P18, FDS-P19, FDS-P20
- **Specification:** section 5 › FDS-24 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-24a | Lost & Found Categories & Locations | Categories, retention days, storage places |
| FDS-24b | Luggage & Locker Setup | Luggage tag series, storage rooms, charges; locker list |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P18 | Lost & Found Category Form | FDS-24 | Category, retention, storage |
| FDS-P19 | Storage Location Form | FDS-24 | Store room / safe / luggage room |
| FDS-P20 | Locker Form | FDS-24 | Locker number, size, location |

➡ **Run the Screen Gate (A5) for FDS-24. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-25 – Visitor & Log Book Settings
- **File:** `front-desk-setup/fds-25-visitor-log-book-settings.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Visitor policy and pass numbering; log book and trace categories, priorities, acknowledgement rule
- **Opened from:** FDS-01
- **Leads to:** FDS-P21
- **Specification:** section 5 › FDS-25 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P21 | Log / Trace Category Form | FDS-25 | Category, department, priority |

➡ **Run the Screen Gate (A5) for FDS-25. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-26 – Concierge & Transport Setup
- **File:** `front-desk-setup/fds-26-concierge-transport-setup.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup list  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Transport vendors, vehicle types and rates, tours and activities, concierge service types
- **Opened from:** FDS-01
- **Leads to:** FDS-26a, FDS-26b, FDS-P22, FDS-P23
- **Specification:** section 5 › FDS-26 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-26a | Transport Vendors & Vehicles | Vendors, vehicle types, rates per trip |
| FDS-26b | Tours & Activities | Tours, timings, prices, vendors |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P22 | Transport Vendor / Vehicle Form | FDS-26 | Vendor, vehicle type, rates |
| FDS-P23 | Tour / Activity Form | FDS-26 | Tour details and price |

➡ **Run the Screen Gate (A5) for FDS-26. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-27 – Loyalty Programme Settings
- **File:** `front-desk-setup/fds-27-loyalty-programme-settings.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Hotel / brand loyalty programmes, tiers, benefits shown at check-in, enrolment rules
- **Opened from:** FDS-01
- **Leads to:** FDS-27a, FDS-P24
- **Specification:** section 5 › FDS-27 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-27a | Loyalty Tiers & Benefits | Tier names, colours, benefits shown at check-in |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P24 | Loyalty Tier Form | FDS-27 | Tier, colour, benefits |

➡ **Run the Screen Gate (A5) for FDS-27. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-28 – Online Check-in Settings
- **File:** `front-desk-setup/fds-28-online-check-in-settings.html`
- **Type:** Setup form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** What guests fill online, when the link is sent, ID upload rules, desk verification rule
- **Opened from:** FDS-01
- **Leads to:** FDS-01
- **Specification:** section 5 › FDS-28 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for FDS-28. Record evidence. Mark Done. Only then start the next screen.**

##### FDS-29 – Finance Posting Mapping
- **File:** `front-desk-setup/fds-29-finance-posting-mapping.html` (+ one page per tab / wizard step, see B4)
- **Type:** Setup grid  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Mapping of charge codes, taxes, payment modes and ledgers to finance accounts for account posting
- **Opened from:** FDS-01
- **Leads to:** FDS-29a, FDS-P25
- **Specification:** section 5 › FDS-29 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FDS-29a | Account Mapping Grid | Item → finance account grid with check for unmapped items |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FDS-P25 | Account Mapping Form | FDS-29 | Item and finance account |

➡ **Run the Screen Gate (A5) for FDS-29. Record evidence. Mark Done. Only then start the next screen.**

**Background processes of this module (show their effect statically – B6):**

| Code | Process | Runs when | Shown as |
|---|---|---|---|
| FDS-X01 | Door lock interface | Key requested | Encodes key cards with room and expiry |
| FDS-X02 | ID scanner interface | ID scanned | Reads ID / passport details into the form |
| FDS-X03 | Card terminal interface | Card payment | Sends amount, receives approval |
| FDS-X04 | Printer service | Print requested | Routes documents to the right printer |
| FDS-X05 | Night audit scheduler | Audit time | Reminds the auditor and opens the console |
| FDS-X06 | Report distribution scheduler | Schedule | Sends reports to recipients |
| FDS-X07 | Setup audit logger | Every change | Records who changed which setting, old and new |
| FDS-X08 | Setup validation | FDS-01 opened / nightly | Finds missing or conflicting settings (e.g. charge code without GL mapping) |

➡ **Stage gate D (A6)** – plus: every FDS-01 card opens its screen; the Setup Home progress and warnings match the demo data.

## Part E – Front Desk (FD) – build one screen at a time

Build in this order. The order follows the guest journey so each screen's main “Opened from” screen already exists.

### Stage 3A – Arrival

##### FD-01 – Front Desk Home
- **File:** `front-desk/fd-01-front-desk-home.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Day at a glance: arrivals, departures, in-house, rooms ready / dirty, VIPs, Form III due, high balances, queue, alerts
- **Opened from:** Sidebar › Front Desk › Home; landing page for front desk roles
- **Leads to:** FD-02, 04, 06, 07, 14, 18, 20, 21, 27, 29, 32
- **Specification:** section 6 › FD-01 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for FD-01. Record evidence. Mark Done. Only then start the next screen.**

##### FD-02 – Arrivals
- **File:** `front-desk/fd-02-arrivals.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Today's expected guests, queue, pre-registration, room-ready filter; start check-in
- **Opened from:** FD-01, sidebar
- **Leads to:** FD-03, FD-05, FD-04, RS-07, RS-09
- **Specification:** section 6 › FD-02 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-02-1 | Expected arrivals tab | Arrivals not yet checked in |
| FD-02-2 | Queue tab | Guests who have arrived and wait for a room to be ready |
| FD-02-3 | Arrived today tab | Guests already checked in today |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P39 | Add to Queue | FD-02 | Guest waiting for room; promised time; notify when ready |
| FD-P49 | Pre-registration / Print Registration Cards | FD-02 | Print cards in advance for selected arrivals |

➡ **Run the Screen Gate (A5) for FD-02. Record evidence. Mark Done. Only then start the next screen.**

##### FD-03 – Check-in
- **File:** `front-desk/fd-03-check-in.html` (+ one page per tab / wizard step, see B4)
- **Type:** Wizard (7 steps)  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Guest, ID, Form III, room & rate, deposit, registration card & signature, key
- **Opened from:** FD-02, FD-05, FD-06, FD-29, RS-07 (arrival day)
- **Leads to:** FD-07, FD-20, FD-08
- **Specification:** section 6 › FD-03 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-03-1 | Step 1 – Guest details | Confirm guest, contact, address, nationality, GSTIN, loyalty, purpose |
| FD-03-2 | Step 2 – ID & documents | ID for every adult, scan or upload, photo |
| FD-03-3 | Step 3 – Form III details | Passport, visa, arrival in India, next destination (foreign / OCI guests) |
| FD-03-4 | Step 4 – Room & rate | Assign clean room, confirm rate, upgrade with reason |
| FD-03-5 | Step 5 – Deposit / pre-authorisation | Cash, card, UPI, payment link or card pre-authorisation |
| FD-03-6 | Step 6 – Registration card & signature | Print or e-sign the registration card |
| FD-03-7 | Step 7 – Key card & finish | Encode keys; finish; welcome message |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P01 | ID Scan / Upload | FD-03, FD-29, FD-26 | Scan or upload ID front and back; read details |
| FD-P02 | Guest Photo Capture | FD-03 | Webcam photo |
| FD-P03 | Signature Capture | FD-03, FD-15, FD-25 | Sign on tablet |
| FD-P04 | Key Card Encode / Re-issue | FD-03, FD-07, FD-09, FD-29 | Make, add or re-issue key cards; lost key fee |
| FD-P05 | Card Pre-authorisation | FD-03, FD-15, FD-07 | Block an amount on the guest's card; top-up; release |
| FD-P06 | Dirty Room Override | FD-03 | Check in to a not-ready room with reason and approval |
| FD-P07 | Early Check-in Charge | FD-03 | Apply or waive early check-in charge |
| FD-P08 | Add Sharer / Accompanying Guest | FD-03, FD-07 | Add another adult or child to the room |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O01 | Registration card | Print / PDF | FD-03, FD-P49 |

➡ **Run the Screen Gate (A5) for FD-03. Record evidence. Mark Done. Only then start the next screen.**

##### FD-04 – Walk-in Check-in
- **File:** `front-desk/fd-04-walk-in-check-in.html` (+ one page per tab / wizard step, see B4)
- **Type:** Wizard  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Availability and rate, guest and booking details, then check-in steps
- **Opened from:** FD-01, FD-02, FD-06 (vacant room), top bar + New
- **Leads to:** FD-03 (steps 2–7)
- **Specification:** section 6 › FD-04 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-04-1 | Walk-in – Availability & rate | Free rooms and rates for tonight |
| FD-04-2 | Walk-in – Guest & booking details | Minimum booking fields before check-in steps |

➡ **Run the Screen Gate (A5) for FD-04. Record evidence. Mark Done. Only then start the next screen.**

##### FD-05 – Group Check-in
- **File:** `front-desk/fd-05-group-check-in.html` (+ one page per tab / wizard step, see B4)
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Check in all or selected members of a group
- **Opened from:** FD-02 (group row)
- **Leads to:** FD-03 (per member), FD-07
- **Specification:** section 6 › FD-05 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-05-1 | Group member list | Members with rooms, status, ID status |
| FD-05-2 | Room allocation review | Check and swap rooms before group check-in |

➡ **Run the Screen Gate (A5) for FD-05. Record evidence. Mark Done. Only then start the next screen.**

##### FD-29 – Online Check-in Arrivals
- **File:** `front-desk/fd-29-online-check-in-arrivals.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Guests who pre-registered online; verify ID and hand over key
- **Opened from:** FD-01, FD-02
- **Leads to:** FD-P50, FD-03 (step 4, 7)
- **Specification:** section 6 › FD-29 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-29-1 | Pre-checked-in list | Online check-ins waiting for desk verification |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P50 | Online Check-in Verification | FD-29 | Verify uploaded ID against original, approve, go to key |

➡ **Run the Screen Gate (A5) for FD-29. Record evidence. Mark Done. Only then start the next screen.**

##### FD-06 – Room Board
- **File:** `front-desk/fd-06-room-board.html` (+ one page per tab / wizard step, see B4)
- **Type:** Board  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** All rooms: grid by floor (front view) and timeline (registration board); click a room to act
- **Opened from:** FD-01, sidebar
- **Leads to:** FD-03, FD-04, FD-07, FD-09, FD-P33
- **Specification:** section 6 › FD-06 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-06-1 | Room detail panel | Guest, status, next arrival, actions for one room |
| FD-06-2 | Registration board (timeline) | Rooms × dates tape chart with front desk colour legend |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P33 | Room Status Change | FD-06, FD-32, FD-21 | Change status (e.g. Vacant Dirty → Clean, Out of Order) with reason |

➡ **Run the Screen Gate (A5) for FD-06. Record evidence. Mark Done. Only then start the next screen.**

##### FD-32 – House Status (Live)
- **File:** `front-desk/fd-32-house-status-live.html`
- **Type:** Summary  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Occupied, vacant, out of order, due-out, arrivals left, house count, by room type
- **Opened from:** FD-01, sidebar
- **Leads to:** FD-02, FD-06, FD-07, FD-14
- **Specification:** section 6 › FD-32 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for FD-32. Record evidence. Mark Done. Only then start the next screen.**

➡ **Stage 3A gate (A6).**

### Stage 3B – Stay

##### FD-07 – In-house Guests
- **File:** `front-desk/fd-07-in-house-guests.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Guests staying now with balance; start any stay action
- **Opened from:** FD-01, FD-03 (after check-in), FD-06, sidebar
- **Leads to:** FD-08 to FD-13, FD-15, FD-28, FD-38
- **Specification:** section 6 › FD-07 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-07-1 | In-house guest panel | Guest, balance, requests, traces, quick actions |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P34 | Cancel Check-in | FD-07 | Undo a check-in made in error (same business day) |
| FD-P36 | Rate Change During Stay | FD-07, FD-08 | Change rate for remaining nights with reason (approval) |

➡ **Run the Screen Gate (A5) for FD-07. Record evidence. Mark Done. Only then start the next screen.**

##### FD-08 – Guest Folio
- **File:** `front-desk/fd-08-guest-folio.html` (+ one page per tab / wizard step, see B4)
- **Type:** View / form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Charges, payments, windows, routing, fixed charges, invoices, history; print bill
- **Opened from:** FD-07, FD-13, FD-15, FD-16, FD-19, FD-33, FD-34
- **Leads to:** FD-15, FD-16, pop-ups P09–P15, P36–P38
- **Specification:** section 6 › FD-08 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-08-1 | Charges (by bill window) | Date-wise charges per window |
| FD-08-2 | Payments | Deposits and payments |
| FD-08-3 | Routing | Which charges go to which window or payee |
| FD-08-4 | Invoices | Invoices and credit notes issued for this stay |
| FD-08-5 | Folio history | Every posting, void, transfer and change |
| FD-08-6 | Fixed charges | Recurring charges posted automatically (e.g. parking per night) |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P09 | Post Charge | FD-08, FD-07, FD-33 | Charge code, quantity, amount, window, remark |
| FD-P10 | Allowance | FD-08 | Reduce a posted charge with reason (approval above limit) |
| FD-P11 | Void Posting | FD-08 | Same-day void with reason (approval) |
| FD-P12 | Transfer Posting | FD-08 | Move postings to another room, group master or paymaster |
| FD-P13 | Split / Route Charges | FD-08 | Split by type, percentage or date; move between windows |
| FD-P14 | Payment Entry | FD-08, FD-15, FD-03, FD-33 | Mode, amount, reference; receipt; payment link |
| FD-P15 | Refund | FD-08, FD-15 | Refund to original mode with reason (approval) |
| FD-P37 | Fixed Charge Entry | FD-08 | Recurring charge with schedule |
| FD-P38 | Print / Email Bill Options | FD-08, FD-15, FD-33 | Interim or final, windows, detail or summary, language |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O02 | Guest bill (folio) – interim / final | Print / PDF | FD-08, FD-P38 |
| FD-O05 | Payment receipt | Print / PDF | FD-P14 |

➡ **Run the Screen Gate (A5) for FD-08. Record evidence. Mark Done. Only then start the next screen.**

##### FD-09 – Room Move
- **File:** `front-desk/fd-09-room-move.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Move guest to another room with reason and rate decision
- **Opened from:** FD-07, FD-06
- **Leads to:** FD-P17, FD-07
- **Specification:** section 6 › FD-09 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P17 | Room Move Confirm | FD-09 | New room, reason, keep or change rate, keys |

➡ **Run the Screen Gate (A5) for FD-09. Record evidence. Mark Done. Only then start the next screen.**

##### FD-10 – Extend / Shorten Stay
- **File:** `front-desk/fd-10-extend-shorten-stay.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Change departure; availability and price checked
- **Opened from:** FD-07, FD-14
- **Leads to:** FD-P19, FD-07
- **Specification:** section 6 › FD-10 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P19 | Early Departure | FD-10 | Reason, penalty per policy |

➡ **Run the Screen Gate (A5) for FD-10. Record evidence. Mark Done. Only then start the next screen.**

##### FD-13 – Paid-outs
- **File:** `front-desk/fd-13-paid-outs.html`
- **Type:** List + form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Cash paid on behalf of a guest and added to the bill
- **Opened from:** FD-07, FD-08, FD-18
- **Leads to:** FD-P23, FD-08
- **Specification:** section 6 › FD-13 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P23 | Paid-out Entry | FD-13, FD-08 | Type, amount, receipt |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O06 | Paid-out voucher | Print | FD-P23 |

➡ **Run the Screen Gate (A5) for FD-13. Record evidence. Mark Done. Only then start the next screen.**

##### FD-11 – Requests & Complaints
- **File:** `front-desk/fd-11-requests-complaints.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Record, route to department, SLA timer, escalation, guest callback
- **Opened from:** FD-07, FD-01, sidebar
- **Leads to:** FD-P20, FD-11-1
- **Specification:** section 6 › FD-11 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-11-1 | Request detail & timeline | Status, department, times, escalation, callback |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P20 | Request / Complaint Entry | FD-11, FD-07 | Type, details, department, priority |

➡ **Run the Screen Gate (A5) for FD-11. Record evidence. Mark Done. Only then start the next screen.**

##### FD-12 – Messages & Wake-up Calls
- **File:** `front-desk/fd-12-messages-wake-up-calls.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Messages left for guests and the wake-up call schedule
- **Opened from:** FD-07, FD-01, sidebar
- **Leads to:** FD-P21, FD-P22
- **Specification:** section 6 › FD-12 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-12-1 | Messages tab | Messages for guests, delivered / not delivered |
| FD-12-2 | Wake-up schedule tab | Wake-up calls by time with status |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P21 | Message Entry | FD-12, FD-07 | Message for a guest |
| FD-P22 | Wake-up Call Entry | FD-12, FD-07 | Room, date, time, repeat |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O09 | Message slip / wake-up list | Print | FD-12 |

➡ **Run the Screen Gate (A5) for FD-12. Record evidence. Mark Done. Only then start the next screen.**

##### FD-28 – Traces
- **File:** `front-desk/fd-28-traces.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Dated reminders on a booking or room for a department (e.g. deliver cake at 7 pm)
- **Opened from:** Sidebar, FD-07, FD-01
- **Leads to:** FD-P47
- **Specification:** section 6 › FD-28 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-28-1 | Due today tab | Traces due today |
| FD-28-2 | By department tab | Traces grouped by department |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P47 | Trace Entry | FD-28, FD-07 | Department, date, time, task |

➡ **Run the Screen Gate (A5) for FD-28. Record evidence. Mark Done. Only then start the next screen.**

##### FD-30 – Concierge & Services
- **File:** `front-desk/fd-30-concierge-services.html` (+ one page per tab / wizard step, see B4)
- **Type:** Tabs  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Services schedule (all add-ons by time), transport, tours, concierge log; charge to folio
- **Opened from:** Sidebar, FD-07, FD-01
- **Leads to:** FD-P51, FD-08
- **Specification:** section 6 › FD-30 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-30-1 | Services schedule tab | All booked services and add-ons by time with status |
| FD-30-2 | Transport tab | Pickups, drops, cabs |
| FD-30-3 | Tours & activities tab | Tours booked for guests |
| FD-30-4 | Concierge log tab | Restaurant bookings, tickets, other requests |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P51 | Transport / Tour Booking | FD-30 | Pickup, drop, cab or tour with vendor and charge |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O15 | Transport / tour booking slip | Print / message | FD-P51 |

➡ **Run the Screen Gate (A5) for FD-30. Record evidence. Mark Done. Only then start the next screen.**

##### FD-31 – Loyalty Desk
- **File:** `front-desk/fd-31-loyalty-desk.html` (+ one page per tab / wizard step, see B4)
- **Type:** Form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Member lookup, enrolment, attach membership to stay, loyalty log
- **Opened from:** Sidebar, FD-03 step 1, FD-07
- **Leads to:** FD-P52, RS-18
- **Specification:** section 6 › FD-31 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-31-1 | Member lookup | Find member by number, mobile, email |
| FD-31-2 | Loyalty log | Enrolments, attachments, sync results |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P52 | Loyalty Enrolment | FD-31 | Enrol guest in programme; consent |

➡ **Run the Screen Gate (A5) for FD-31. Record evidence. Mark Done. Only then start the next screen.**

##### FD-38 – Guest Communication
- **File:** `front-desk/fd-38-guest-communication.html` (+ one page per tab / wizard step, see B4)
- **Type:** Form + log  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Send template messages (pre-arrival, directions, invoice, feedback) and see the message log
- **Opened from:** Sidebar, FD-07, FD-02
- **Leads to:** FD-P56
- **Specification:** section 6 › FD-38 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-38-1 | Message log | All messages with delivery status; resend |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P56 | Send Guest Message | FD-38, FD-07, FD-02 | Template, channel, preview, send |

➡ **Run the Screen Gate (A5) for FD-38. Record evidence. Mark Done. Only then start the next screen.**

➡ **Stage 3B gate (A6).**

### Stage 3C – Departure & billing

##### FD-14 – Departures
- **File:** `front-desk/fd-14-departures.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Due-outs, balances, pending postings, late check-out, express and bulk check-out, checked-out today
- **Opened from:** FD-01, sidebar
- **Leads to:** FD-15, FD-10, FD-P18, FD-P30, FD-P35
- **Specification:** section 6 › FD-14 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-14-1 | Due out tab | Guests due to leave today |
| FD-14-2 | Checked out today tab | Guests who left today; reinstate |
| FD-14-3 | Express / bulk check-out tab | Zero-balance and company-billed rooms checked out together |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P18 | Late Check-out Request | FD-14, FD-07 | Time, charge or waiver |
| FD-P30 | Express Check-out Confirm | FD-14 | Close zero-balance or company-billed stays without counter visit |
| FD-P35 | Reinstate Check-out | FD-14 | Bring back a guest checked out by mistake (same day) |

➡ **Run the Screen Gate (A5) for FD-14. Record evidence. Mark Done. Only then start the next screen.**

##### FD-15 – Check-out & Settlement
- **File:** `front-desk/fd-15-check-out-settlement.html` (+ one page per tab / wizard step, see B4)
- **Type:** Wizard (4 steps)  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Bill review, settlement or company transfer, GST invoice & key return, feedback
- **Opened from:** FD-14, FD-07, FD-08
- **Leads to:** FD-16, FD-17, FD-14
- **Specification:** section 6 › FD-15 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-15-1 | Step 1 – Bill review | All windows; pending postings check |
| FD-15-2 | Step 2 – Settlement | Payment, refund, company transfer, paymaster transfer |
| FD-15-3 | Step 3 – Invoice & key return | GST invoice, IRN for B2B, keys, locker check |
| FD-15-4 | Step 4 – Feedback & thank-you | Feedback request and thank-you message |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P28 | Company Bill Transfer | FD-15, FD-17 | Credit check and transfer to company / agent |
| FD-P29 | Send Invoice | FD-15, FD-16 | Email / WhatsApp the invoice |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O03 | GST tax invoice (B2B / B2C) | Print / PDF / message | FD-15, FD-16 |

➡ **Run the Screen Gate (A5) for FD-15. Record evidence. Mark Done. Only then start the next screen.**

##### FD-16 – Invoices & Credit Notes
- **File:** `front-desk/fd-16-invoices-credit-notes.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + view  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Search, print, send GST invoices; IRN status; credit notes; re-open
- **Opened from:** FD-15, FD-08, sidebar
- **Leads to:** FD-08, FD-P16, FD-P27, FD-P29, FD-P59
- **Specification:** section 6 › FD-16 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-16-1 | Invoices tab | All invoices with status |
| FD-16-2 | Credit notes tab | Credit notes with approval |
| FD-16-3 | E-invoice (IRN) status tab | IRN generated, failed, cancelled |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P16 | Re-open Settled Bill | FD-16, FD-34 | Same-business-day re-open with reason (approval) |
| FD-P27 | Credit Note | FD-16 | Correct an issued invoice (approval) |
| FD-P59 | Cancel IRN | FD-16 | Cancel e-invoice within allowed time with reason |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O04 | Credit note | Print / PDF | FD-16 |

➡ **Run the Screen Gate (A5) for FD-16. Record evidence. Mark Done. Only then start the next screen.**

##### FD-17 – Company Billing (City Ledger Transfer)
- **File:** `front-desk/fd-17-company-billing-city-ledger-transfer.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Bills moved to company / agent accounts; pending transfers and credit checks
- **Opened from:** FD-15, sidebar
- **Leads to:** FD-P28, RS-19
- **Specification:** section 6 › FD-17 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-17-1 | Pending transfers tab | Bills waiting for credit approval |
| FD-17-2 | Transferred bills tab | Bills moved to company accounts |

➡ **Run the Screen Gate (A5) for FD-17. Record evidence. Mark Done. Only then start the next screen.**

##### FD-34 – Folio History & Tracking
- **File:** `front-desk/fd-34-folio-history-tracking.html` (+ one page per tab / wizard step, see B4)
- **Type:** Search + view  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Closed folios, reprint invoices, folio trail of who posted, moved, split or re-opened
- **Opened from:** Sidebar, FD-16
- **Leads to:** FD-08 (read-only), FD-16
- **Specification:** section 6 › FD-34 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-34-1 | Closed folios tab | Search closed folios and invoices |
| FD-34-2 | Folio tracking tab | Trail of every posting, transfer, split, re-open |

➡ **Run the Screen Gate (A5) for FD-34. Record evidence. Mark Done. Only then start the next screen.**

##### FD-35 – Advance Deposit Ledger
- **File:** `front-desk/fd-35-advance-deposit-ledger.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Advances held for future and in-house bookings, GST on advance, applied and refunded
- **Opened from:** Sidebar, RS-10
- **Leads to:** FD-P57, RS-07, FD-08
- **Specification:** section 6 › FD-35 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-35-1 | Deposits held tab | Advances not yet applied |
| FD-35-2 | Applied / refunded tab | Advances moved to folio or refunded |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P57 | Advance Deposit Receipt | FD-35 | Receipt with GST on advance where applicable |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O16 | Advance receipt (with GST on advance) | Print / PDF | FD-P57 |
| FD-R21 | Advance deposit ledger | Report | FD-35, FD-22 |

➡ **Run the Screen Gate (A5) for FD-35. Record evidence. Mark Done. Only then start the next screen.**

##### FD-33 – Paymaster (House Accounts)
- **File:** `front-desk/fd-33-paymaster-house-accounts.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + folio  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Non-room folios (events, staff meals, walk-in F&B); open, post, settle, carry forward
- **Opened from:** Sidebar, FD-21 (open paymasters step)
- **Leads to:** FD-08 (paymaster mode), FD-P53
- **Specification:** section 6 › FD-33 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-33-1 | Paymaster list | House accounts with balance |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P53 | Paymaster Open / Close | FD-33 | Create or close a house account |

➡ **Run the Screen Gate (A5) for FD-33. Record evidence. Mark Done. Only then start the next screen.**

➡ **Stage 3C gate (A6).**

### Stage 3D – Cashier, compliance & day close

##### FD-18 – Cashier Shift
- **File:** `front-desk/fd-18-cashier-shift.html` (+ one page per tab / wizard step, see B4)
- **Type:** Console  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Open shift with float, see collections, close shift with cash count and variance
- **Opened from:** FD-01, sidebar (forced on first payment action)
- **Leads to:** FD-P24, FD-P25, FD-36, FD-13
- **Specification:** section 6 › FD-18 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-18-1 | Open shift | Counter, opening float, cash count |
| FD-18-2 | Shift activity | Collections, refunds, paid-outs, exchange during shift |
| FD-18-3 | Close shift | Cash count, card / UPI totals, variance |
| FD-18-4 | Shift report | Printable report for supervisor |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P24 | Cash Count | FD-18 | Count by denomination |
| FD-P25 | Cash Difference Reason | FD-18 | Reason and supervisor approval |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-R05 | Cashier shift report | Report | FD-18 |

➡ **Run the Screen Gate (A5) for FD-18. Record evidence. Mark Done. Only then start the next screen.**

##### FD-36 – Front Desk Cash Book
- **File:** `front-desk/fd-36-front-desk-cash-book.html` (+ one page per tab / wizard step, see B4)
- **Type:** Ledger  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Day cash book: opening, receipts, paid-outs, exchange, handover to finance, closing
- **Opened from:** Sidebar, FD-18
- **Leads to:** FD-P58
- **Specification:** section 6 › FD-36 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-36-1 | Day cash book | Opening, receipts, payments, closing by date |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P58 | Cash Handover to Finance | FD-36 | Amount, denominations, finance receiver, slip |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O17 | Cash handover slip | Print | FD-P58 |
| FD-R22 | Front desk cash book | Report | FD-36 |

➡ **Run the Screen Gate (A5) for FD-36. Record evidence. Mark Done. Only then start the next screen.**

##### FD-19 – Foreign Exchange
- **File:** `front-desk/fd-19-foreign-exchange.html`
- **Type:** List + form  ·  **In sidebar:** Yes – Cashier & Billing
- **Purpose:** Buy foreign currency from in-house guests; encashment certificate
- **Opened from:** FD-01, FD-07, sidebar
- **Leads to:** FD-P26, FD-08
- **Specification:** section 6 › FD-19 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P26 | Foreign Exchange Entry | FD-19 | Currency, notes, rate, INR paid, certificate |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O07 | Encashment certificate | Print | FD-P26 |

➡ **Run the Screen Gate (A5) for FD-19. Record evidence. Mark Done. Only then start the next screen.**

##### FD-20 – Form C / Form III Register
- **File:** `front-desk/fd-20-form-c-form-iii-register.html` (+ one page per tab / wizard step, see B4)
- **Type:** List  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Foreign guests: arrival and departure reports due within 24 hours, submitted references
- **Opened from:** FD-01, FD-03 (after check-in), sidebar
- **Leads to:** FD-P32, FD-P48, FD-03
- **Specification:** section 6 › FD-20 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-20-1 | Arrival reports due tab | Form III arrival entries due |
| FD-20-2 | Departure reports due tab | Form III departure entries due |
| FD-20-3 | Submitted tab | Submitted with reference, kept one year |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P32 | Form III Arrival Submitted | FD-20 | Mark arrival report submitted with reference |
| FD-P48 | Form III Departure Submitted | FD-20 | Mark departure report submitted with reference |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O08 | Form III data sheet | PDF | FD-20 |

➡ **Run the Screen Gate (A5) for FD-20. Record evidence. Mark Done. Only then start the next screen.**

##### FD-21 – Night Audit Console
- **File:** `front-desk/fd-21-night-audit-console.html` (+ one page per tab / wizard step, see B4)
- **Type:** Console (step bar)  ·  **In sidebar:** Yes – Night Audit
- **Purpose:** Step-by-step day close: checkout, room status, arrivals, over-booking, bills, paymasters, cashiers, post room & tax, roll date, reports, history
- **Opened from:** FD-01, sidebar
- **Leads to:** FD-22, FD-37, step fix screens
- **Specification:** section 6 › FD-21 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-21-1 | Step – Start | Business date, auditor, summary of all steps |
| FD-21-2 | Step – Checkout | Due-outs not checked out: extend, check out or mark late |
| FD-21-3 | Step – Room status | Desk vs housekeeping mismatches |
| FD-21-4 | Step – Expected arrivals | Arrivals not checked in: no-show, move date, keep |
| FD-21-5 | Step – Over-booking | Over-sold dates: move or walk guests |
| FD-21-6 | Step – Pending bills | Open folios, unposted outlet checks, rate variance |
| FD-21-7 | Step – Pending banquet bookings | Unbilled functions (only if banquet is used) |
| FD-21-8 | Step – Open paymasters | House accounts with balance: settle or carry forward |
| FD-21-9 | Step – Cashiers & card batch | All shifts closed; card terminal batches settled |
| FD-21-10 | Step – Pre-audit & process | Room & tax posting preview, countdown, process, rollback |
| FD-21-11 | Step – Finish & reports | Date rolled, flash report, reports sent, account posting |
| FD-21-12 | Audit history | Past audits, duration, user, reprint |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P31 | Night Audit Blocker Detail | FD-21 | What stops the step and the screen that fixes it |
| FD-P54 | Night Audit Process Countdown | FD-21 | Countdown, lock warning, progress |
| FD-P55 | Walk Guest (Relocation) | FD-21, FD-02 | Move an over-booked guest to another hotel with arrangements |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-R12 | Flash report (occupancy, ADR, RevPAR, revenue) | Report | FD-21 |
| FD-R13 | Night audit report pack | Report | FD-21 |
| FD-R18 | Rate variance / rate check | Report | FD-21, FD-22 |

➡ **Run the Screen Gate (A5) for FD-21. Record evidence. Mark Done. Only then start the next screen.**

##### FD-37 – Account Posting
- **File:** `front-desk/fd-37-account-posting.html` (+ one page per tab / wizard step, see B4)
- **Type:** Console  ·  **In sidebar:** Yes – Night Audit
- **Purpose:** Preview and post daily revenue, taxes, collections and advances to finance; error list
- **Opened from:** Sidebar, FD-21 (finish)
- **Leads to:** FDS-29 (fix mapping)
- **Specification:** section 6 › FD-37 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-37-1 | Posting preview | Summary by finance account for the date |
| FD-37-2 | Error list | Items without mapping or out of balance |
| FD-37-3 | Posting history | Dates posted, by whom |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-R25 | Account posting summary | Report | FD-37 |

➡ **Run the Screen Gate (A5) for FD-37. Record evidence. Mark Done. Only then start the next screen.**

##### FD-22 – Front Desk Reports
- **File:** `front-desk/fd-22-front-desk-reports.html` (+ one page per tab / wizard step, see B4)
- **Type:** Report gallery  ·  **In sidebar:** Yes – Reports
- **Purpose:** All front desk reports with filters, print and export
- **Opened from:** FD-01, FD-21, sidebar
- **Leads to:** FD-22-1
- **Specification:** section 6 › FD-22 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-22-1 | Report viewer | Filters, result, print, export |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-R01 | Arrivals / in-house / departures lists | Report | FD-22 |
| FD-R02 | Room status report | Report | FD-22 |
| FD-R03 | VIP & special requests / expected arrivals | Report | FD-22 |
| FD-R04 | Form III pending (arrival and departure) | Report | FD-22 |
| FD-R06 | Payments by mode | Report | FD-22 |
| FD-R07 | Allowances, voids & re-opens (with approver) | Report | FD-22 |
| FD-R08 | Paid-outs | Report | FD-22 |
| FD-R09 | High balance / guest ledger | Report | FD-22 |
| FD-R10 | Company bills (city ledger transfers) | Report | FD-22 |
| FD-R11 | No-show & cancellation (front desk) | Report | FD-22 |
| FD-R14 | Lost & found register | Report | FD-22 |
| FD-R15 | Visitor register | Report | FD-22 |
| FD-R16 | Log book / handover report | Report | FD-22 |
| FD-R17 | Police / guest register (all guests) | Report | FD-22 |
| FD-R19 | Complimentary & house use rooms | Report | FD-22 |
| FD-R20 | Credit transaction register | Report | FD-22 |
| FD-R23 | Concierge & transport report | Report | FD-22 |
| FD-R24 | Loyalty enrolments & stays | Report | FD-22 |
| FD-R26 | Room move & upgrade report | Report | FD-22 |
| FD-R27 | Requests & complaints with SLA | Report | FD-22 |
| FD-R28 | Occupancy performance (by date / room type) | Report | FD-22 |

➡ **Run the Screen Gate (A5) for FD-22. Record evidence. Mark Done. Only then start the next screen.**

➡ **Stage 3D gate (A6).**

### Stage 3E – Guest service registers

##### FD-23 – Lost & Found
- **File:** `front-desk/fd-23-lost-found.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Found items and guest-reported lost items; claim, return, dispose
- **Opened from:** Sidebar, FD-07
- **Leads to:** FD-P40, FD-P41
- **Specification:** section 6 › FD-23 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-23-1 | Found items tab | Items found in the hotel |
| FD-23-2 | Reported lost tab | Items guests say they lost; match to found items |
| FD-23-3 | Closed tab | Returned, shipped, disposed |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P40 | Lost / Found Item Entry | FD-23 | Record a found item or a guest's lost report |
| FD-P41 | Return / Ship / Dispose Item | FD-23 | Close an item with verification |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O11 | Lost & found tag and claim slip | Print | FD-P40, FD-P41 |

➡ **Run the Screen Gate (A5) for FD-23. Record evidence. Mark Done. Only then start the next screen.**

##### FD-24 – Left Luggage
- **File:** `front-desk/fd-24-left-luggage.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Luggage stored for guests with tag numbers; release
- **Opened from:** Sidebar, FD-14, FD-07
- **Leads to:** FD-P42, FD-P43
- **Specification:** section 6 › FD-24 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-24-1 | In storage tab | Bags held |
| FD-24-2 | Released tab | Bags handed back |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P42 | Luggage Deposit | FD-24 | Bags, tags, expected pickup, signature |
| FD-P43 | Luggage Release | FD-24 | Tag check, ID check, signature, charge |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O12 | Luggage tag and receipt | Print | FD-P42 |

➡ **Run the Screen Gate (A5) for FD-24. Record evidence. Mark Done. Only then start the next screen.**

##### FD-25 – Safe Deposit Lockers
- **File:** `front-desk/fd-25-safe-deposit-lockers.html` (+ one page per tab / wizard step, see B4)
- **Type:** Board + list  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Assign lockers, record access, release at check-out
- **Opened from:** Sidebar, FD-07, FD-15 (check)
- **Leads to:** FD-P44
- **Specification:** section 6 › FD-25 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-25-1 | Locker map | Lockers with status |
| FD-25-2 | Access log | Every opening with guest signature |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P44 | Locker Issue / Access / Surrender | FD-25 | Assign, log access, surrender locker |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O13 | Locker agreement / receipt | Print | FD-P44 |

➡ **Run the Screen Gate (A5) for FD-25. Record evidence. Mark Done. Only then start the next screen.**

##### FD-26 – Visitor Register
- **File:** `front-desk/fd-26-visitor-register.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Guest Services
- **Purpose:** Visitors to in-house guests: entry, exit, ID, pass
- **Opened from:** Sidebar, FD-07
- **Leads to:** FD-P45
- **Specification:** section 6 › FD-26 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-26-1 | Visitors inside tab | Visitors not yet exited |
| FD-26-2 | Visitor history tab | All visits |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P45 | Visitor Entry / Exit | FD-26 | Visitor details, guest consent, pass, exit time |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O14 | Visitor pass | Print | FD-P45 |

➡ **Run the Screen Gate (A5) for FD-26. Record evidence. Mark Done. Only then start the next screen.**

##### FD-27 – Front Office Log Book
- **File:** `front-desk/fd-27-front-office-log-book.html` (+ one page per tab / wizard step, see B4)
- **Type:** List + form  ·  **In sidebar:** Yes – Front Desk
- **Purpose:** Shift handover notes and open items with owner, due time and acknowledgement
- **Opened from:** Sidebar, FD-01, FD-18 (shift close)
- **Leads to:** FD-P46
- **Specification:** section 6 › FD-27 – build every field, displayed item, option and rule listed there.

Sub-screens:

| Code | Sub-screen | Purpose |
|---|---|---|
| FD-27-1 | Open items tab | Items with owner and due time |
| FD-27-2 | All entries tab | Full log |

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| FD-P46 | Log Entry | FD-27 | Note or open item with owner and due time |

Outputs (print-ready pages):

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O18 | Shift handover log print | Print | FD-27 |

➡ **Run the Screen Gate (A5) for FD-27. Record evidence. Mark Done. Only then start the next screen.**

➡ **Stage 3E gate (A6).**


**Reports and other outputs (print-ready pages opened from FD-22 or the producing screen):**

| Code | Output | Type | Produced by |
|---|---|---|---|
| FD-O10 | Welcome / thank-you / feedback messages | Message | FD-X08 |

**Background processes (show their effect statically – B6):**

| Code | Process | Runs when | What it does |
|---|---|---|---|
| FD-X01 | Room status sync | Check-in / out / move / status change | Updates room board and housekeeping status |
| FD-X02 | Charge posting & tax engine | Any charge posted | Applies GST per charge code and routing to the right window |
| FD-X03 | GST invoice generator | Check-out / invoice request | Invoice number, GST split, place of supply |
| FD-X04 | Credit limit & high-balance monitor | Charges posted | Alerts when balance passes credit limit or pre-authorisation |
| FD-X05 | Form III 24-hour arrival reminder | Foreign / OCI guest checked in | Reminds until arrival report marked submitted |
| FD-X06 | Request escalation timer | Request not closed in time | Escalates per complaint / request type |
| FD-X07 | Wake-up reminder | Wake-up time | Alerts front desk; retries; escalates |
| FD-X08 | Guest message sender | Check-in / check-out / manual | Welcome, invoice, thank-you, feedback messages |
| FD-X09 | Department notifier | Check-in / out / VIP / request | Informs housekeeping, F&B, engineering, security |
| FD-X10 | Night audit room & tax posting | Night audit process | Posts room, tax, fixed charges and packages |
| FD-X11 | Business date roll | Night audit finish | Moves business date forward; locks previous date |
| FD-X12 | Morning report sender | After night audit | Flash and audit reports to managers |
| FD-X13 | Reservation status update | Check-in / out / move / extend | Updates the reservation in the Reservation module |
| FD-X14 | Audit logger | Every change | Records user, time, old and new values |
| FD-X15 | Form III departure reminder | Foreign / OCI guest checked out | Reminds until departure report marked submitted |
| FD-X16 | Lost & found retention monitor | Daily | Lists items past retention for disposal |
| FD-X17 | Trace & log due alerts | Due time | Alerts owner / department; overdue to supervisor |
| FD-X18 | Queue room-ready notifier | Room marked ready | Alerts desk (and guest if chosen) for queued arrivals |
| FD-X19 | Online check-in receiver | Guest submits online check-in | Adds pre-registration to FD-29 |
| FD-X20 | Loyalty sync | Enrolment / stay attach / check-out | Sends membership and stay data to the loyalty programme |
| FD-X21 | Account posting export | Account posting | Sends daily totals to finance |
| FD-X22 | E-invoice (IRP) connector | B2B invoice issued / cancelled | Gets IRN and QR; cancels IRN |
| FD-X23 | Open-shift guard | Logout / payment action | Forces shift open before payments and close before logout |

## Part F – Common screens

##### CM-03 – Address Book
- **File:** `common/cm-03-address-book.html`
- **Type:** List  ·  **In sidebar:** Yes – Tools
- **Purpose:** Search guests, companies, agents, vendors and staff extensions; click to call / WhatsApp
- **Opened from:** Top bar › Tools
- **Leads to:** CM-P10
- **Specification:** section 6 (Common screens) › CM-03 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| CM-P10 | Contact Detail | CM-03 | Contact card with call / WhatsApp / email |

➡ **Run the Screen Gate (A5) for CM-03. Record evidence. Mark Done. Only then start the next screen.**

##### CM-04 – Help & Support
- **File:** `common/cm-04-help-support.html`
- **Type:** View + form  ·  **In sidebar:** Yes – Tools
- **Purpose:** Help articles, raise a support ticket with screenshot, remote access request
- **Opened from:** Top bar › (i) Help
- **Leads to:** CM-P11, CM-P13
- **Specification:** section 6 (Common screens) › CM-04 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| CM-P11 | Raise Support Ticket | CM-04 | Subject, description, screenshot, priority |
| CM-P13 | Remote Access Request | CM-04 | Request a remote support session |

➡ **Run the Screen Gate (A5) for CM-04. Record evidence. Mark Done. Only then start the next screen.**

##### CM-05 – My Profile
- **File:** `common/cm-05-my-profile.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Photo, mobile, signature for documents, language, notification settings, change password
- **Opened from:** User menu
- **Leads to:** CM-P12
- **Specification:** section 6 (Common screens) › CM-05 – build every field, displayed item, option and rule listed there.

Pop-ups (build as `:target` modals inside this page, see B3):

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| CM-P12 | Change Password | CM-05 | Old, new, confirm password |

➡ **Run the Screen Gate (A5) for CM-05. Record evidence. Mark Done. Only then start the next screen.**

##### CM-06 – Home Launcher
- **File:** `common/cm-06-home-launcher.html`
- **Type:** Launcher  ·  **In sidebar:** Yes – Home
- **Purpose:** Module tiles, support contact, change property, recently used screens
- **Opened from:** Logo / Home icon; after login for multi-module users
- **Leads to:** FD-01, RS-01, RSS-01, FDS-01, CM-03, CM-04
- **Specification:** section 6 (Common screens) › CM-06 – build every field, displayed item, option and rule listed there.

➡ **Run the Screen Gate (A5) for CM-06. Record evidence. Mark Done. Only then start the next screen.**

## Part G – Connect every flow across all modules

After all screens are built, click through **every workflow** in the specification's section 4 and the Reservation specification's section 4, plus these cross-module journeys, using only clicks and form submits:
1. **Booked guest:** RS-01 › RS-05 New Reservation › RS-07 › (arrival day) FD-02 Arrivals › FD-03 steps 1–7 › FD-07 › FD-08 post charge, payment › FD-14 › FD-15 steps 1–4 › FD-16 invoice › RS-07 shows Checked-out.
2. **Foreign / OCI guest:** FD-03 with step 3 › FD-20 arrival due › mark submitted › check-out › FD-20 departure due › mark submitted.
3. **Walk-in:** FD-01 › FD-04 › reservation created (RS-06 shows it) › FD-03 steps 2–7 › FD-07.
4. **Group:** RS-14 › RS-15 › FD-02 group row › FD-05 › FD-03 per member › group master folio.
5. **Online check-in:** FD-01 › FD-29 › FD-P50 › FD-03 (room, keys) › FD-07.
6. **Queue:** FD-02 › FD-P39 › FD-02-2 › room ready › FD-03.
7. **During stay:** FD-07 › move (FD-09), extend (FD-10), rate change (FD-P36 with approval › RS-20), request (FD-P20 › FD-11), wake-up (FD-P22), trace (FD-P47), paid-out (FD-13), FX (FD-19), transport (FD-30).
8. **Company billing:** FD-15 › FD-P28 (credit check, approval) › FD-17 › RS-19.
9. **Bill correction:** FD-16 › FD-P16 re-open › FD-08 › new invoice; and FD-P27 credit note.
10. **Cashier:** FD-18 open › payments › FD-13 › FD-18 close › FD-P24 › FD-P25 › FD-36 › FD-P58.
11. **Night audit:** FD-21 steps 1–11 with each Fix link (FD-15, FD-10, FD-P33, RS-13, RS-09, FD-P55, FD-08, FD-33, FD-18) › FD-P54 › finish › FD-22 / FD-37.
12. **Registers:** FD-23, FD-24, FD-25, FD-26, FD-27, FD-28 entries and closures; FD-15 warnings for locker / luggage.
13. **Setup effect:** each FDS screen's settings are visible where they are used (e.g. FDS-04 slabs on FD-P07 / FD-P18, FDS-08 codes in FD-P09, FDS-12 modes in FD-P14, FDS-19 reasons in every reason dropdown, FDS-22 limits in approval messages).
Record each journey with the exact click path in `docs/FLOW_INDEX.md` and fix anything broken. A journey is Done only when every click works and every data value is consistent.

## Part H – Design audit and polish (client-ready)

**H1. Process.** Screenshot every page of all four modules at 1440, 1280 and 1024 px. Review them in groups (all lists together, all forms together, all modals together, all dashboards together) against H2, the design system and `docs/DESIGN_RULES_FROM_FEEDBACK.md`. Log every issue in `docs/DESIGN_AUDIT.md` (page, issue, fix, before/after screenshot names), fix all of them, and re-screenshot.

**H2. Design checklist (premium, consistent, aligned)**
- Same page header pattern on every screen (title, one-line description, code chip, primary action top-right); breadcrumbs correct.
- Everything aligns to the existing spacing scale and grid; left edges of headers, cards, tables and forms line up; equal gaps between cards; no element touching another.
- **No oversized or empty-looking sections:** cards and panels sized to their content; KPI tiles equal height; no giant headers, banners or empty columns; tables use the space well; forms use two columns at ≥ 1280 px where the existing system does; long forms use sections with headings; field widths match content (PIN, time, amount short; address long).
- Numbers right-aligned with tabular figures; ₹ with Indian grouping (₹1,23,456.00); dates DD-MM-YYYY; times 24 h.
- Status always shown with colour + icon + label using the existing status styles.
- Buttons: one primary per area; secondary and destructive styles as in the system; consistent order (primary right); icons consistent.
- Tables: consistent row height, header style, zebra/hover as in the system, sticky header on long lists, empty state designed.
- Modals: consistent width per size, title, close link, footer buttons aligned; never taller than the screen without internal scroll.
- Typography only from the existing scale; no orphan headings; no text overflow or clipping; truncated text has a `title`.
- Focus visible on every interactive element; contrast AA; labels on every input; keyboard order logical.
- No horizontal scroll at 1280 px; usable at 1024 px; print pages look like real documents.
- Consistent wording (same label for the same thing everywhere), plain English, no placeholder text like “Lorem” or “TODO”.

## Part I – Final deliverables and final gate

1. **`docs/NAVIGATION_MAP.md`** – for **every page**: a table of every link, button, row link, tab, step, menu item, pop-up trigger and form submit, with columns: *Element* · *Label* · *Type* (link / submit / pop-up / tab / menu) · *Goes to* (file and code) · *Result shown* (e.g. “FD-07 with toast ‘Checked in’”). Grouped by module and screen code.
2. **`site-map.html`** (in the app, linked from Help) – a clean page listing all four modules, every screen and pop-up with its code, a link to it, and its click path from the sidebar (e.g. “Front Desk › Arrivals › row ‘Check-in’ › FD-03 Step 1”). Pure HTML + CSS.
3. **`docs/FLOW_INDEX.md`** – every workflow and journey from Part G with numbered click paths and the data that must appear at each step.
4. **`docs/SCREEN_COVERAGE.md`** – every code in Part J with file, status, verification date and evidence reference.
5. **`docs/DESIGN_AUDIT.md`** and **`docs/FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, known limits (static equivalents), how to run.

**Final gate – the only point where you may say the work is complete**
- [ ] Every code in `docs/FD_BUILD_TRACKER.md` is `Done` with evidence; no *Open links*, no *Pending workflows*, no open *Design issues*.
- [ ] Static checks (A4) pass for every page of all four modules; no JavaScript in any new page.
- [ ] Every journey in Part G clicked end to end in Chrome with consistent data.
- [ ] Line-by-line re-read of the Front Desk specification: every field, display item, option and rule is implemented (or its static equivalent is recorded).
- [ ] Navigation map, site map, flow index, coverage, design audit and final verification written.
Then tell the user: “All Front Desk Setup and Front Desk screens are built, connected and verified”, with the counts and where to find the navigation map.

## Part J – Tracker list (create `docs/FD_BUILD_TRACKER.md` from this)

Total items: **346** (main screens 71). Add the existing-screen tasks of Part C at the top (C1 sidebar, C2 shell, C3 reservation flow check, C4 design fixes).

| # | Part / stage | Code | Name | Type | File | Status | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | D – FDS | FDS-01 | Front Desk Setup Home | Main screen | `front-desk-setup/fds-01-front-desk-setup-home.html` | Not started |  |
| 2 | D – FDS | FDS-O06 | Settings audit report | Output of FDS-01 |  | Not started |  |
| 3 | D – FDS | FDS-02 | Room Status Settings | Main screen | `front-desk-setup/fds-02-room-status-settings.html` | Not started |  |
| 4 | D – FDS | FDS-P01 | Room Status Form | Pop-up of FDS-02 |  | Not started |  |
| 5 | D – FDS | FDS-03 | Room Features, Floors & Blocks | Main screen | `front-desk-setup/fds-03-room-features-floors-blocks.html` | Not started |  |
| 6 | D – FDS | FDS-P02 | Floor / Block / Feature Form | Pop-up of FDS-03 |  | Not started |  |
| 7 | D – FDS | FDS-04 | Check-in & Check-out Rules | Main screen | `front-desk-setup/fds-04-check-in-check-out-rules.html` | Not started |  |
| 8 | D – FDS | FDS-04a | Early / Late Charge Slabs | Sub-screen of FDS-04 |  | Not started |  |
| 9 | D – FDS | FDS-05 | Registration Card Settings | Main screen | `front-desk-setup/fds-05-registration-card-settings.html` | Not started |  |
| 10 | D – FDS | FDS-05a | Registration Card Layout Preview | Sub-screen of FDS-05 |  | Not started |  |
| 11 | D – FDS | FDS-O01 | Registration card template | Output of FDS-05 |  | Not started |  |
| 12 | D – FDS | FDS-06 | ID Document Rules | Main screen | `front-desk-setup/fds-06-id-document-rules.html` | Not started |  |
| 13 | D – FDS | FDS-P03 | ID Type Form | Pop-up of FDS-06 |  | Not started |  |
| 14 | D – FDS | FDS-07 | Form C / Form III Settings | Main screen | `front-desk-setup/fds-07-form-c-form-iii-settings.html` | Not started |  |
| 15 | D – FDS | FDS-07a | Visa Types & Purposes of Visit | Sub-screen of FDS-07 |  | Not started |  |
| 16 | D – FDS | FDS-08 | Charge Codes | Main screen | `front-desk-setup/fds-08-charge-codes.html` | Not started |  |
| 17 | D – FDS | FDS-P04 | Charge Code Form | Pop-up of FDS-08 |  | Not started |  |
| 18 | D – FDS | FDS-09 | Allowance & Paid-out Codes | Main screen | `front-desk-setup/fds-09-allowance-paid-out-codes.html` | Not started |  |
| 19 | D – FDS | FDS-P05 | Allowance Code Form | Pop-up of FDS-09 |  | Not started |  |
| 20 | D – FDS | FDS-P06 | Paid-out Code Form | Pop-up of FDS-09 |  | Not started |  |
| 21 | D – FDS | FDS-10 | Bill Windows, Routing & Paymaster Types | Main screen | `front-desk-setup/fds-10-bill-windows-routing-paymaster-types.html` | Not started |  |
| 22 | D – FDS | FDS-P07 | Routing Template Form | Pop-up of FDS-10 |  | Not started |  |
| 23 | D – FDS | FDS-P26 | Paymaster Type Form | Pop-up of FDS-10 |  | Not started |  |
| 24 | D – FDS | FDS-11 | Invoice & Credit Note Settings | Main screen | `front-desk-setup/fds-11-invoice-credit-note-settings.html` | Not started |  |
| 25 | D – FDS | FDS-11a | Invoice Layout Preview | Sub-screen of FDS-11 |  | Not started |  |
| 26 | D – FDS | FDS-O02 | Invoice templates (B2B / B2C) | Output of FDS-11 |  | Not started |  |
| 27 | D – FDS | FDS-O03 | Credit note template | Output of FDS-11 |  | Not started |  |
| 28 | D – FDS | FDS-O04 | Receipt, advance receipt and paid-out voucher templates | Output of FDS-11 |  | Not started |  |
| 29 | D – FDS | FDS-12 | Payment Modes, Cards & Card Machines | Main screen | `front-desk-setup/fds-12-payment-modes-cards-card-machines.html` | Not started |  |
| 30 | D – FDS | FDS-P08 | Payment Mode / Card Type Form | Pop-up of FDS-12 |  | Not started |  |
| 31 | D – FDS | FDS-P09 | Card Machine Form | Pop-up of FDS-12 |  | Not started |  |
| 32 | D – FDS | FDS-13 | Cashier Counters & Shifts | Main screen | `front-desk-setup/fds-13-cashier-counters-shifts.html` | Not started |  |
| 33 | D – FDS | FDS-13a | Shift Timings | Sub-screen of FDS-13 |  | Not started |  |
| 34 | D – FDS | FDS-13b | Cash Denominations | Sub-screen of FDS-13 |  | Not started |  |
| 35 | D – FDS | FDS-P10 | Counter Form | Pop-up of FDS-13 |  | Not started |  |
| 36 | D – FDS | FDS-O05 | Cashier shift report template | Output of FDS-13 |  | Not started |  |
| 37 | D – FDS | FDS-14 | Foreign Exchange Settings | Main screen | `front-desk-setup/fds-14-foreign-exchange-settings.html` | Not started |  |
| 38 | D – FDS | FDS-P11 | Exchange Rate Entry | Pop-up of FDS-14 |  | Not started |  |
| 39 | D – FDS | FDS-O07 | Encashment certificate template | Output of FDS-14 |  | Not started |  |
| 40 | D – FDS | FDS-15 | Door Lock & Key Settings | Main screen | `front-desk-setup/fds-15-door-lock-key-settings.html` | Not started |  |
| 41 | D – FDS | FDS-P12 | Lock System Connection Test | Pop-up of FDS-15 |  | Not started |  |
| 42 | D – FDS | FDS-16 | Devices & Printers | Main screen | `front-desk-setup/fds-16-devices-printers.html` | Not started |  |
| 43 | D – FDS | FDS-P13 | Device Setup & Test | Pop-up of FDS-16 |  | Not started |  |
| 44 | D – FDS | FDS-17 | Guest Request & Complaint Types | Main screen | `front-desk-setup/fds-17-guest-request-complaint-types.html` | Not started |  |
| 45 | D – FDS | FDS-P14 | Request Type Form | Pop-up of FDS-17 |  | Not started |  |
| 46 | D – FDS | FDS-P15 | Complaint Type Form | Pop-up of FDS-17 |  | Not started |  |
| 47 | D – FDS | FDS-18 | Wake-up Call & Message Settings | Main screen | `front-desk-setup/fds-18-wake-up-call-message-settings.html` | Not started |  |
| 48 | D – FDS | FDS-19 | Front Desk Reason Codes | Main screen | `front-desk-setup/fds-19-front-desk-reason-codes.html` | Not started |  |
| 49 | D – FDS | FDS-P16 | Reason Code Form | Pop-up of FDS-19 |  | Not started |  |
| 50 | D – FDS | FDS-20 | Night Audit Settings | Main screen | `front-desk-setup/fds-20-night-audit-settings.html` | Not started |  |
| 51 | D – FDS | FDS-20a | Night Audit Checklist Builder | Sub-screen of FDS-20 |  | Not started |  |
| 52 | D – FDS | FDS-21 | House Information | Main screen | `front-desk-setup/fds-21-house-information.html` | Not started |  |
| 53 | D – FDS | FDS-22 | Front Desk Roles & Limits | Main screen | `front-desk-setup/fds-22-front-desk-roles-limits.html` | Not started |  |
| 54 | D – FDS | FDS-22a | Limits by Role | Sub-screen of FDS-22 |  | Not started |  |
| 55 | D – FDS | FDS-23 | Report Distribution | Main screen | `front-desk-setup/fds-23-report-distribution.html` | Not started |  |
| 56 | D – FDS | FDS-P17 | Report Schedule Form | Pop-up of FDS-23 |  | Not started |  |
| 57 | D – FDS | FDS-24 | Lost & Found, Luggage & Locker Settings | Main screen | `front-desk-setup/fds-24-lost-found-luggage-locker-settings.html` | Not started |  |
| 58 | D – FDS | FDS-24a | Lost & Found Categories & Locations | Sub-screen of FDS-24 |  | Not started |  |
| 59 | D – FDS | FDS-24b | Luggage & Locker Setup | Sub-screen of FDS-24 |  | Not started |  |
| 60 | D – FDS | FDS-P18 | Lost & Found Category Form | Pop-up of FDS-24 |  | Not started |  |
| 61 | D – FDS | FDS-P19 | Storage Location Form | Pop-up of FDS-24 |  | Not started |  |
| 62 | D – FDS | FDS-P20 | Locker Form | Pop-up of FDS-24 |  | Not started |  |
| 63 | D – FDS | FDS-25 | Visitor & Log Book Settings | Main screen | `front-desk-setup/fds-25-visitor-log-book-settings.html` | Not started |  |
| 64 | D – FDS | FDS-P21 | Log / Trace Category Form | Pop-up of FDS-25 |  | Not started |  |
| 65 | D – FDS | FDS-26 | Concierge & Transport Setup | Main screen | `front-desk-setup/fds-26-concierge-transport-setup.html` | Not started |  |
| 66 | D – FDS | FDS-26a | Transport Vendors & Vehicles | Sub-screen of FDS-26 |  | Not started |  |
| 67 | D – FDS | FDS-26b | Tours & Activities | Sub-screen of FDS-26 |  | Not started |  |
| 68 | D – FDS | FDS-P22 | Transport Vendor / Vehicle Form | Pop-up of FDS-26 |  | Not started |  |
| 69 | D – FDS | FDS-P23 | Tour / Activity Form | Pop-up of FDS-26 |  | Not started |  |
| 70 | D – FDS | FDS-27 | Loyalty Programme Settings | Main screen | `front-desk-setup/fds-27-loyalty-programme-settings.html` | Not started |  |
| 71 | D – FDS | FDS-27a | Loyalty Tiers & Benefits | Sub-screen of FDS-27 |  | Not started |  |
| 72 | D – FDS | FDS-P24 | Loyalty Tier Form | Pop-up of FDS-27 |  | Not started |  |
| 73 | D – FDS | FDS-28 | Online Check-in Settings | Main screen | `front-desk-setup/fds-28-online-check-in-settings.html` | Not started |  |
| 74 | D – FDS | FDS-29 | Finance Posting Mapping | Main screen | `front-desk-setup/fds-29-finance-posting-mapping.html` | Not started |  |
| 75 | D – FDS | FDS-29a | Account Mapping Grid | Sub-screen of FDS-29 |  | Not started |  |
| 76 | D – FDS | FDS-P25 | Account Mapping Form | Pop-up of FDS-29 |  | Not started |  |
| 77 | D – FDS | FDS-X01 | Door lock interface | Process (static effect) |  | Not started |  |
| 78 | D – FDS | FDS-X02 | ID scanner interface | Process (static effect) |  | Not started |  |
| 79 | D – FDS | FDS-X03 | Card terminal interface | Process (static effect) |  | Not started |  |
| 80 | D – FDS | FDS-X04 | Printer service | Process (static effect) |  | Not started |  |
| 81 | D – FDS | FDS-X05 | Night audit scheduler | Process (static effect) |  | Not started |  |
| 82 | D – FDS | FDS-X06 | Report distribution scheduler | Process (static effect) |  | Not started |  |
| 83 | D – FDS | FDS-X07 | Setup audit logger | Process (static effect) |  | Not started |  |
| 84 | D – FDS | FDS-X08 | Setup validation | Process (static effect) |  | Not started |  |
| 85 | Stage 3A | FD-01 | Front Desk Home | Main screen | `front-desk/fd-01-front-desk-home.html` | Not started |  |
| 86 | Stage 3A | FD-02 | Arrivals | Main screen | `front-desk/fd-02-arrivals.html` | Not started |  |
| 87 | Stage 3A | FD-02-1 | Expected arrivals tab | Sub-screen of FD-02 |  | Not started |  |
| 88 | Stage 3A | FD-02-2 | Queue tab | Sub-screen of FD-02 |  | Not started |  |
| 89 | Stage 3A | FD-02-3 | Arrived today tab | Sub-screen of FD-02 |  | Not started |  |
| 90 | Stage 3A | FD-P39 | Add to Queue | Pop-up of FD-02 |  | Not started |  |
| 91 | Stage 3A | FD-P49 | Pre-registration / Print Registration Cards | Pop-up of FD-02 |  | Not started |  |
| 92 | Stage 3A | FD-03 | Check-in | Main screen | `front-desk/fd-03-check-in.html` | Not started |  |
| 93 | Stage 3A | FD-03-1 | Step 1 – Guest details | Sub-screen of FD-03 |  | Not started |  |
| 94 | Stage 3A | FD-03-2 | Step 2 – ID & documents | Sub-screen of FD-03 |  | Not started |  |
| 95 | Stage 3A | FD-03-3 | Step 3 – Form III details | Sub-screen of FD-03 |  | Not started |  |
| 96 | Stage 3A | FD-03-4 | Step 4 – Room & rate | Sub-screen of FD-03 |  | Not started |  |
| 97 | Stage 3A | FD-03-5 | Step 5 – Deposit / pre-authorisation | Sub-screen of FD-03 |  | Not started |  |
| 98 | Stage 3A | FD-03-6 | Step 6 – Registration card & signature | Sub-screen of FD-03 |  | Not started |  |
| 99 | Stage 3A | FD-03-7 | Step 7 – Key card & finish | Sub-screen of FD-03 |  | Not started |  |
| 100 | Stage 3A | FD-P01 | ID Scan / Upload | Pop-up of FD-03 |  | Not started |  |
| 101 | Stage 3A | FD-P02 | Guest Photo Capture | Pop-up of FD-03 |  | Not started |  |
| 102 | Stage 3A | FD-P03 | Signature Capture | Pop-up of FD-03 |  | Not started |  |
| 103 | Stage 3A | FD-P04 | Key Card Encode / Re-issue | Pop-up of FD-03 |  | Not started |  |
| 104 | Stage 3A | FD-P05 | Card Pre-authorisation | Pop-up of FD-03 |  | Not started |  |
| 105 | Stage 3A | FD-P06 | Dirty Room Override | Pop-up of FD-03 |  | Not started |  |
| 106 | Stage 3A | FD-P07 | Early Check-in Charge | Pop-up of FD-03 |  | Not started |  |
| 107 | Stage 3A | FD-P08 | Add Sharer / Accompanying Guest | Pop-up of FD-03 |  | Not started |  |
| 108 | Stage 3A | FD-O01 | Registration card | Output of FD-03 |  | Not started |  |
| 109 | Stage 3A | FD-04 | Walk-in Check-in | Main screen | `front-desk/fd-04-walk-in-check-in.html` | Not started |  |
| 110 | Stage 3A | FD-04-1 | Walk-in – Availability & rate | Sub-screen of FD-04 |  | Not started |  |
| 111 | Stage 3A | FD-04-2 | Walk-in – Guest & booking details | Sub-screen of FD-04 |  | Not started |  |
| 112 | Stage 3A | FD-05 | Group Check-in | Main screen | `front-desk/fd-05-group-check-in.html` | Not started |  |
| 113 | Stage 3A | FD-05-1 | Group member list | Sub-screen of FD-05 |  | Not started |  |
| 114 | Stage 3A | FD-05-2 | Room allocation review | Sub-screen of FD-05 |  | Not started |  |
| 115 | Stage 3A | FD-29 | Online Check-in Arrivals | Main screen | `front-desk/fd-29-online-check-in-arrivals.html` | Not started |  |
| 116 | Stage 3A | FD-29-1 | Pre-checked-in list | Sub-screen of FD-29 |  | Not started |  |
| 117 | Stage 3A | FD-P50 | Online Check-in Verification | Pop-up of FD-29 |  | Not started |  |
| 118 | Stage 3A | FD-06 | Room Board | Main screen | `front-desk/fd-06-room-board.html` | Not started |  |
| 119 | Stage 3A | FD-06-1 | Room detail panel | Sub-screen of FD-06 |  | Not started |  |
| 120 | Stage 3A | FD-06-2 | Registration board (timeline) | Sub-screen of FD-06 |  | Not started |  |
| 121 | Stage 3A | FD-P33 | Room Status Change | Pop-up of FD-06 |  | Not started |  |
| 122 | Stage 3A | FD-32 | House Status (Live) | Main screen | `front-desk/fd-32-house-status-live.html` | Not started |  |
| 123 | Stage 3B | FD-07 | In-house Guests | Main screen | `front-desk/fd-07-in-house-guests.html` | Not started |  |
| 124 | Stage 3B | FD-07-1 | In-house guest panel | Sub-screen of FD-07 |  | Not started |  |
| 125 | Stage 3B | FD-P34 | Cancel Check-in | Pop-up of FD-07 |  | Not started |  |
| 126 | Stage 3B | FD-P36 | Rate Change During Stay | Pop-up of FD-07 |  | Not started |  |
| 127 | Stage 3B | FD-08 | Guest Folio | Main screen | `front-desk/fd-08-guest-folio.html` | Not started |  |
| 128 | Stage 3B | FD-08-1 | Charges (by bill window) | Sub-screen of FD-08 |  | Not started |  |
| 129 | Stage 3B | FD-08-2 | Payments | Sub-screen of FD-08 |  | Not started |  |
| 130 | Stage 3B | FD-08-3 | Routing | Sub-screen of FD-08 |  | Not started |  |
| 131 | Stage 3B | FD-08-4 | Invoices | Sub-screen of FD-08 |  | Not started |  |
| 132 | Stage 3B | FD-08-5 | Folio history | Sub-screen of FD-08 |  | Not started |  |
| 133 | Stage 3B | FD-08-6 | Fixed charges | Sub-screen of FD-08 |  | Not started |  |
| 134 | Stage 3B | FD-P09 | Post Charge | Pop-up of FD-08 |  | Not started |  |
| 135 | Stage 3B | FD-P10 | Allowance | Pop-up of FD-08 |  | Not started |  |
| 136 | Stage 3B | FD-P11 | Void Posting | Pop-up of FD-08 |  | Not started |  |
| 137 | Stage 3B | FD-P12 | Transfer Posting | Pop-up of FD-08 |  | Not started |  |
| 138 | Stage 3B | FD-P13 | Split / Route Charges | Pop-up of FD-08 |  | Not started |  |
| 139 | Stage 3B | FD-P14 | Payment Entry | Pop-up of FD-08 |  | Not started |  |
| 140 | Stage 3B | FD-P15 | Refund | Pop-up of FD-08 |  | Not started |  |
| 141 | Stage 3B | FD-P37 | Fixed Charge Entry | Pop-up of FD-08 |  | Not started |  |
| 142 | Stage 3B | FD-P38 | Print / Email Bill Options | Pop-up of FD-08 |  | Not started |  |
| 143 | Stage 3B | FD-O02 | Guest bill (folio) – interim / final | Output of FD-08 |  | Not started |  |
| 144 | Stage 3B | FD-O05 | Payment receipt | Output of FD-08 |  | Not started |  |
| 145 | Stage 3B | FD-09 | Room Move | Main screen | `front-desk/fd-09-room-move.html` | Not started |  |
| 146 | Stage 3B | FD-P17 | Room Move Confirm | Pop-up of FD-09 |  | Not started |  |
| 147 | Stage 3B | FD-10 | Extend / Shorten Stay | Main screen | `front-desk/fd-10-extend-shorten-stay.html` | Not started |  |
| 148 | Stage 3B | FD-P19 | Early Departure | Pop-up of FD-10 |  | Not started |  |
| 149 | Stage 3B | FD-13 | Paid-outs | Main screen | `front-desk/fd-13-paid-outs.html` | Not started |  |
| 150 | Stage 3B | FD-P23 | Paid-out Entry | Pop-up of FD-13 |  | Not started |  |
| 151 | Stage 3B | FD-O06 | Paid-out voucher | Output of FD-13 |  | Not started |  |
| 152 | Stage 3B | FD-11 | Requests & Complaints | Main screen | `front-desk/fd-11-requests-complaints.html` | Not started |  |
| 153 | Stage 3B | FD-11-1 | Request detail & timeline | Sub-screen of FD-11 |  | Not started |  |
| 154 | Stage 3B | FD-P20 | Request / Complaint Entry | Pop-up of FD-11 |  | Not started |  |
| 155 | Stage 3B | FD-12 | Messages & Wake-up Calls | Main screen | `front-desk/fd-12-messages-wake-up-calls.html` | Not started |  |
| 156 | Stage 3B | FD-12-1 | Messages tab | Sub-screen of FD-12 |  | Not started |  |
| 157 | Stage 3B | FD-12-2 | Wake-up schedule tab | Sub-screen of FD-12 |  | Not started |  |
| 158 | Stage 3B | FD-P21 | Message Entry | Pop-up of FD-12 |  | Not started |  |
| 159 | Stage 3B | FD-P22 | Wake-up Call Entry | Pop-up of FD-12 |  | Not started |  |
| 160 | Stage 3B | FD-O09 | Message slip / wake-up list | Output of FD-12 |  | Not started |  |
| 161 | Stage 3B | FD-28 | Traces | Main screen | `front-desk/fd-28-traces.html` | Not started |  |
| 162 | Stage 3B | FD-28-1 | Due today tab | Sub-screen of FD-28 |  | Not started |  |
| 163 | Stage 3B | FD-28-2 | By department tab | Sub-screen of FD-28 |  | Not started |  |
| 164 | Stage 3B | FD-P47 | Trace Entry | Pop-up of FD-28 |  | Not started |  |
| 165 | Stage 3B | FD-30 | Concierge & Services | Main screen | `front-desk/fd-30-concierge-services.html` | Not started |  |
| 166 | Stage 3B | FD-30-1 | Services schedule tab | Sub-screen of FD-30 |  | Not started |  |
| 167 | Stage 3B | FD-30-2 | Transport tab | Sub-screen of FD-30 |  | Not started |  |
| 168 | Stage 3B | FD-30-3 | Tours & activities tab | Sub-screen of FD-30 |  | Not started |  |
| 169 | Stage 3B | FD-30-4 | Concierge log tab | Sub-screen of FD-30 |  | Not started |  |
| 170 | Stage 3B | FD-P51 | Transport / Tour Booking | Pop-up of FD-30 |  | Not started |  |
| 171 | Stage 3B | FD-O15 | Transport / tour booking slip | Output of FD-30 |  | Not started |  |
| 172 | Stage 3B | FD-31 | Loyalty Desk | Main screen | `front-desk/fd-31-loyalty-desk.html` | Not started |  |
| 173 | Stage 3B | FD-31-1 | Member lookup | Sub-screen of FD-31 |  | Not started |  |
| 174 | Stage 3B | FD-31-2 | Loyalty log | Sub-screen of FD-31 |  | Not started |  |
| 175 | Stage 3B | FD-P52 | Loyalty Enrolment | Pop-up of FD-31 |  | Not started |  |
| 176 | Stage 3B | FD-38 | Guest Communication | Main screen | `front-desk/fd-38-guest-communication.html` | Not started |  |
| 177 | Stage 3B | FD-38-1 | Message log | Sub-screen of FD-38 |  | Not started |  |
| 178 | Stage 3B | FD-P56 | Send Guest Message | Pop-up of FD-38 |  | Not started |  |
| 179 | Stage 3C | FD-14 | Departures | Main screen | `front-desk/fd-14-departures.html` | Not started |  |
| 180 | Stage 3C | FD-14-1 | Due out tab | Sub-screen of FD-14 |  | Not started |  |
| 181 | Stage 3C | FD-14-2 | Checked out today tab | Sub-screen of FD-14 |  | Not started |  |
| 182 | Stage 3C | FD-14-3 | Express / bulk check-out tab | Sub-screen of FD-14 |  | Not started |  |
| 183 | Stage 3C | FD-P18 | Late Check-out Request | Pop-up of FD-14 |  | Not started |  |
| 184 | Stage 3C | FD-P30 | Express Check-out Confirm | Pop-up of FD-14 |  | Not started |  |
| 185 | Stage 3C | FD-P35 | Reinstate Check-out | Pop-up of FD-14 |  | Not started |  |
| 186 | Stage 3C | FD-15 | Check-out & Settlement | Main screen | `front-desk/fd-15-check-out-settlement.html` | Not started |  |
| 187 | Stage 3C | FD-15-1 | Step 1 – Bill review | Sub-screen of FD-15 |  | Not started |  |
| 188 | Stage 3C | FD-15-2 | Step 2 – Settlement | Sub-screen of FD-15 |  | Not started |  |
| 189 | Stage 3C | FD-15-3 | Step 3 – Invoice & key return | Sub-screen of FD-15 |  | Not started |  |
| 190 | Stage 3C | FD-15-4 | Step 4 – Feedback & thank-you | Sub-screen of FD-15 |  | Not started |  |
| 191 | Stage 3C | FD-P28 | Company Bill Transfer | Pop-up of FD-15 |  | Not started |  |
| 192 | Stage 3C | FD-P29 | Send Invoice | Pop-up of FD-15 |  | Not started |  |
| 193 | Stage 3C | FD-O03 | GST tax invoice (B2B / B2C) | Output of FD-15 |  | Not started |  |
| 194 | Stage 3C | FD-16 | Invoices & Credit Notes | Main screen | `front-desk/fd-16-invoices-credit-notes.html` | Not started |  |
| 195 | Stage 3C | FD-16-1 | Invoices tab | Sub-screen of FD-16 |  | Not started |  |
| 196 | Stage 3C | FD-16-2 | Credit notes tab | Sub-screen of FD-16 |  | Not started |  |
| 197 | Stage 3C | FD-16-3 | E-invoice (IRN) status tab | Sub-screen of FD-16 |  | Not started |  |
| 198 | Stage 3C | FD-P16 | Re-open Settled Bill | Pop-up of FD-16 |  | Not started |  |
| 199 | Stage 3C | FD-P27 | Credit Note | Pop-up of FD-16 |  | Not started |  |
| 200 | Stage 3C | FD-P59 | Cancel IRN | Pop-up of FD-16 |  | Not started |  |
| 201 | Stage 3C | FD-O04 | Credit note | Output of FD-16 |  | Not started |  |
| 202 | Stage 3C | FD-17 | Company Billing (City Ledger Transfer) | Main screen | `front-desk/fd-17-company-billing-city-ledger-transfer.html` | Not started |  |
| 203 | Stage 3C | FD-17-1 | Pending transfers tab | Sub-screen of FD-17 |  | Not started |  |
| 204 | Stage 3C | FD-17-2 | Transferred bills tab | Sub-screen of FD-17 |  | Not started |  |
| 205 | Stage 3C | FD-34 | Folio History & Tracking | Main screen | `front-desk/fd-34-folio-history-tracking.html` | Not started |  |
| 206 | Stage 3C | FD-34-1 | Closed folios tab | Sub-screen of FD-34 |  | Not started |  |
| 207 | Stage 3C | FD-34-2 | Folio tracking tab | Sub-screen of FD-34 |  | Not started |  |
| 208 | Stage 3C | FD-35 | Advance Deposit Ledger | Main screen | `front-desk/fd-35-advance-deposit-ledger.html` | Not started |  |
| 209 | Stage 3C | FD-35-1 | Deposits held tab | Sub-screen of FD-35 |  | Not started |  |
| 210 | Stage 3C | FD-35-2 | Applied / refunded tab | Sub-screen of FD-35 |  | Not started |  |
| 211 | Stage 3C | FD-P57 | Advance Deposit Receipt | Pop-up of FD-35 |  | Not started |  |
| 212 | Stage 3C | FD-O16 | Advance receipt (with GST on advance) | Output of FD-35 |  | Not started |  |
| 213 | Stage 3C | FD-R21 | Advance deposit ledger | Output of FD-35 |  | Not started |  |
| 214 | Stage 3C | FD-33 | Paymaster (House Accounts) | Main screen | `front-desk/fd-33-paymaster-house-accounts.html` | Not started |  |
| 215 | Stage 3C | FD-33-1 | Paymaster list | Sub-screen of FD-33 |  | Not started |  |
| 216 | Stage 3C | FD-P53 | Paymaster Open / Close | Pop-up of FD-33 |  | Not started |  |
| 217 | Stage 3D | FD-18 | Cashier Shift | Main screen | `front-desk/fd-18-cashier-shift.html` | Not started |  |
| 218 | Stage 3D | FD-18-1 | Open shift | Sub-screen of FD-18 |  | Not started |  |
| 219 | Stage 3D | FD-18-2 | Shift activity | Sub-screen of FD-18 |  | Not started |  |
| 220 | Stage 3D | FD-18-3 | Close shift | Sub-screen of FD-18 |  | Not started |  |
| 221 | Stage 3D | FD-18-4 | Shift report | Sub-screen of FD-18 |  | Not started |  |
| 222 | Stage 3D | FD-P24 | Cash Count | Pop-up of FD-18 |  | Not started |  |
| 223 | Stage 3D | FD-P25 | Cash Difference Reason | Pop-up of FD-18 |  | Not started |  |
| 224 | Stage 3D | FD-R05 | Cashier shift report | Output of FD-18 |  | Not started |  |
| 225 | Stage 3D | FD-36 | Front Desk Cash Book | Main screen | `front-desk/fd-36-front-desk-cash-book.html` | Not started |  |
| 226 | Stage 3D | FD-36-1 | Day cash book | Sub-screen of FD-36 |  | Not started |  |
| 227 | Stage 3D | FD-P58 | Cash Handover to Finance | Pop-up of FD-36 |  | Not started |  |
| 228 | Stage 3D | FD-O17 | Cash handover slip | Output of FD-36 |  | Not started |  |
| 229 | Stage 3D | FD-R22 | Front desk cash book | Output of FD-36 |  | Not started |  |
| 230 | Stage 3D | FD-19 | Foreign Exchange | Main screen | `front-desk/fd-19-foreign-exchange.html` | Not started |  |
| 231 | Stage 3D | FD-P26 | Foreign Exchange Entry | Pop-up of FD-19 |  | Not started |  |
| 232 | Stage 3D | FD-O07 | Encashment certificate | Output of FD-19 |  | Not started |  |
| 233 | Stage 3D | FD-20 | Form C / Form III Register | Main screen | `front-desk/fd-20-form-c-form-iii-register.html` | Not started |  |
| 234 | Stage 3D | FD-20-1 | Arrival reports due tab | Sub-screen of FD-20 |  | Not started |  |
| 235 | Stage 3D | FD-20-2 | Departure reports due tab | Sub-screen of FD-20 |  | Not started |  |
| 236 | Stage 3D | FD-20-3 | Submitted tab | Sub-screen of FD-20 |  | Not started |  |
| 237 | Stage 3D | FD-P32 | Form III Arrival Submitted | Pop-up of FD-20 |  | Not started |  |
| 238 | Stage 3D | FD-P48 | Form III Departure Submitted | Pop-up of FD-20 |  | Not started |  |
| 239 | Stage 3D | FD-O08 | Form III data sheet | Output of FD-20 |  | Not started |  |
| 240 | Stage 3D | FD-21 | Night Audit Console | Main screen | `front-desk/fd-21-night-audit-console.html` | Not started |  |
| 241 | Stage 3D | FD-21-1 | Step – Start | Sub-screen of FD-21 |  | Not started |  |
| 242 | Stage 3D | FD-21-2 | Step – Checkout | Sub-screen of FD-21 |  | Not started |  |
| 243 | Stage 3D | FD-21-3 | Step – Room status | Sub-screen of FD-21 |  | Not started |  |
| 244 | Stage 3D | FD-21-4 | Step – Expected arrivals | Sub-screen of FD-21 |  | Not started |  |
| 245 | Stage 3D | FD-21-5 | Step – Over-booking | Sub-screen of FD-21 |  | Not started |  |
| 246 | Stage 3D | FD-21-6 | Step – Pending bills | Sub-screen of FD-21 |  | Not started |  |
| 247 | Stage 3D | FD-21-7 | Step – Pending banquet bookings | Sub-screen of FD-21 |  | Not started |  |
| 248 | Stage 3D | FD-21-8 | Step – Open paymasters | Sub-screen of FD-21 |  | Not started |  |
| 249 | Stage 3D | FD-21-9 | Step – Cashiers & card batch | Sub-screen of FD-21 |  | Not started |  |
| 250 | Stage 3D | FD-21-10 | Step – Pre-audit & process | Sub-screen of FD-21 |  | Not started |  |
| 251 | Stage 3D | FD-21-11 | Step – Finish & reports | Sub-screen of FD-21 |  | Not started |  |
| 252 | Stage 3D | FD-21-12 | Audit history | Sub-screen of FD-21 |  | Not started |  |
| 253 | Stage 3D | FD-P31 | Night Audit Blocker Detail | Pop-up of FD-21 |  | Not started |  |
| 254 | Stage 3D | FD-P54 | Night Audit Process Countdown | Pop-up of FD-21 |  | Not started |  |
| 255 | Stage 3D | FD-P55 | Walk Guest (Relocation) | Pop-up of FD-21 |  | Not started |  |
| 256 | Stage 3D | FD-R12 | Flash report (occupancy, ADR, RevPAR, revenue) | Output of FD-21 |  | Not started |  |
| 257 | Stage 3D | FD-R13 | Night audit report pack | Output of FD-21 |  | Not started |  |
| 258 | Stage 3D | FD-R18 | Rate variance / rate check | Output of FD-21 |  | Not started |  |
| 259 | Stage 3D | FD-37 | Account Posting | Main screen | `front-desk/fd-37-account-posting.html` | Not started |  |
| 260 | Stage 3D | FD-37-1 | Posting preview | Sub-screen of FD-37 |  | Not started |  |
| 261 | Stage 3D | FD-37-2 | Error list | Sub-screen of FD-37 |  | Not started |  |
| 262 | Stage 3D | FD-37-3 | Posting history | Sub-screen of FD-37 |  | Not started |  |
| 263 | Stage 3D | FD-R25 | Account posting summary | Output of FD-37 |  | Not started |  |
| 264 | Stage 3D | FD-22 | Front Desk Reports | Main screen | `front-desk/fd-22-front-desk-reports.html` | Not started |  |
| 265 | Stage 3D | FD-22-1 | Report viewer | Sub-screen of FD-22 |  | Not started |  |
| 266 | Stage 3D | FD-R01 | Arrivals / in-house / departures lists | Output of FD-22 |  | Not started |  |
| 267 | Stage 3D | FD-R02 | Room status report | Output of FD-22 |  | Not started |  |
| 268 | Stage 3D | FD-R03 | VIP & special requests / expected arrivals | Output of FD-22 |  | Not started |  |
| 269 | Stage 3D | FD-R04 | Form III pending (arrival and departure) | Output of FD-22 |  | Not started |  |
| 270 | Stage 3D | FD-R06 | Payments by mode | Output of FD-22 |  | Not started |  |
| 271 | Stage 3D | FD-R07 | Allowances, voids & re-opens (with approver) | Output of FD-22 |  | Not started |  |
| 272 | Stage 3D | FD-R08 | Paid-outs | Output of FD-22 |  | Not started |  |
| 273 | Stage 3D | FD-R09 | High balance / guest ledger | Output of FD-22 |  | Not started |  |
| 274 | Stage 3D | FD-R10 | Company bills (city ledger transfers) | Output of FD-22 |  | Not started |  |
| 275 | Stage 3D | FD-R11 | No-show & cancellation (front desk) | Output of FD-22 |  | Not started |  |
| 276 | Stage 3D | FD-R14 | Lost & found register | Output of FD-22 |  | Not started |  |
| 277 | Stage 3D | FD-R15 | Visitor register | Output of FD-22 |  | Not started |  |
| 278 | Stage 3D | FD-R16 | Log book / handover report | Output of FD-22 |  | Not started |  |
| 279 | Stage 3D | FD-R17 | Police / guest register (all guests) | Output of FD-22 |  | Not started |  |
| 280 | Stage 3D | FD-R19 | Complimentary & house use rooms | Output of FD-22 |  | Not started |  |
| 281 | Stage 3D | FD-R20 | Credit transaction register | Output of FD-22 |  | Not started |  |
| 282 | Stage 3D | FD-R23 | Concierge & transport report | Output of FD-22 |  | Not started |  |
| 283 | Stage 3D | FD-R24 | Loyalty enrolments & stays | Output of FD-22 |  | Not started |  |
| 284 | Stage 3D | FD-R26 | Room move & upgrade report | Output of FD-22 |  | Not started |  |
| 285 | Stage 3D | FD-R27 | Requests & complaints with SLA | Output of FD-22 |  | Not started |  |
| 286 | Stage 3D | FD-R28 | Occupancy performance (by date / room type) | Output of FD-22 |  | Not started |  |
| 287 | Stage 3E | FD-23 | Lost & Found | Main screen | `front-desk/fd-23-lost-found.html` | Not started |  |
| 288 | Stage 3E | FD-23-1 | Found items tab | Sub-screen of FD-23 |  | Not started |  |
| 289 | Stage 3E | FD-23-2 | Reported lost tab | Sub-screen of FD-23 |  | Not started |  |
| 290 | Stage 3E | FD-23-3 | Closed tab | Sub-screen of FD-23 |  | Not started |  |
| 291 | Stage 3E | FD-P40 | Lost / Found Item Entry | Pop-up of FD-23 |  | Not started |  |
| 292 | Stage 3E | FD-P41 | Return / Ship / Dispose Item | Pop-up of FD-23 |  | Not started |  |
| 293 | Stage 3E | FD-O11 | Lost & found tag and claim slip | Output of FD-23 |  | Not started |  |
| 294 | Stage 3E | FD-24 | Left Luggage | Main screen | `front-desk/fd-24-left-luggage.html` | Not started |  |
| 295 | Stage 3E | FD-24-1 | In storage tab | Sub-screen of FD-24 |  | Not started |  |
| 296 | Stage 3E | FD-24-2 | Released tab | Sub-screen of FD-24 |  | Not started |  |
| 297 | Stage 3E | FD-P42 | Luggage Deposit | Pop-up of FD-24 |  | Not started |  |
| 298 | Stage 3E | FD-P43 | Luggage Release | Pop-up of FD-24 |  | Not started |  |
| 299 | Stage 3E | FD-O12 | Luggage tag and receipt | Output of FD-24 |  | Not started |  |
| 300 | Stage 3E | FD-25 | Safe Deposit Lockers | Main screen | `front-desk/fd-25-safe-deposit-lockers.html` | Not started |  |
| 301 | Stage 3E | FD-25-1 | Locker map | Sub-screen of FD-25 |  | Not started |  |
| 302 | Stage 3E | FD-25-2 | Access log | Sub-screen of FD-25 |  | Not started |  |
| 303 | Stage 3E | FD-P44 | Locker Issue / Access / Surrender | Pop-up of FD-25 |  | Not started |  |
| 304 | Stage 3E | FD-O13 | Locker agreement / receipt | Output of FD-25 |  | Not started |  |
| 305 | Stage 3E | FD-26 | Visitor Register | Main screen | `front-desk/fd-26-visitor-register.html` | Not started |  |
| 306 | Stage 3E | FD-26-1 | Visitors inside tab | Sub-screen of FD-26 |  | Not started |  |
| 307 | Stage 3E | FD-26-2 | Visitor history tab | Sub-screen of FD-26 |  | Not started |  |
| 308 | Stage 3E | FD-P45 | Visitor Entry / Exit | Pop-up of FD-26 |  | Not started |  |
| 309 | Stage 3E | FD-O14 | Visitor pass | Output of FD-26 |  | Not started |  |
| 310 | Stage 3E | FD-27 | Front Office Log Book | Main screen | `front-desk/fd-27-front-office-log-book.html` | Not started |  |
| 311 | Stage 3E | FD-27-1 | Open items tab | Sub-screen of FD-27 |  | Not started |  |
| 312 | Stage 3E | FD-27-2 | All entries tab | Sub-screen of FD-27 |  | Not started |  |
| 313 | Stage 3E | FD-P46 | Log Entry | Pop-up of FD-27 |  | Not started |  |
| 314 | Stage 3E | FD-O18 | Shift handover log print | Output of FD-27 |  | Not started |  |
| 315 | E – FD | FD-O10 | Welcome / thank-you / feedback messages | Output / report |  | Not started |  |
| 316 | E – FD | FD-X01 | Room status sync | Process (static effect) |  | Not started |  |
| 317 | E – FD | FD-X02 | Charge posting & tax engine | Process (static effect) |  | Not started |  |
| 318 | E – FD | FD-X03 | GST invoice generator | Process (static effect) |  | Not started |  |
| 319 | E – FD | FD-X04 | Credit limit & high-balance monitor | Process (static effect) |  | Not started |  |
| 320 | E – FD | FD-X05 | Form III 24-hour arrival reminder | Process (static effect) |  | Not started |  |
| 321 | E – FD | FD-X06 | Request escalation timer | Process (static effect) |  | Not started |  |
| 322 | E – FD | FD-X07 | Wake-up reminder | Process (static effect) |  | Not started |  |
| 323 | E – FD | FD-X08 | Guest message sender | Process (static effect) |  | Not started |  |
| 324 | E – FD | FD-X09 | Department notifier | Process (static effect) |  | Not started |  |
| 325 | E – FD | FD-X10 | Night audit room & tax posting | Process (static effect) |  | Not started |  |
| 326 | E – FD | FD-X11 | Business date roll | Process (static effect) |  | Not started |  |
| 327 | E – FD | FD-X12 | Morning report sender | Process (static effect) |  | Not started |  |
| 328 | E – FD | FD-X13 | Reservation status update | Process (static effect) |  | Not started |  |
| 329 | E – FD | FD-X14 | Audit logger | Process (static effect) |  | Not started |  |
| 330 | E – FD | FD-X15 | Form III departure reminder | Process (static effect) |  | Not started |  |
| 331 | E – FD | FD-X16 | Lost & found retention monitor | Process (static effect) |  | Not started |  |
| 332 | E – FD | FD-X17 | Trace & log due alerts | Process (static effect) |  | Not started |  |
| 333 | E – FD | FD-X18 | Queue room-ready notifier | Process (static effect) |  | Not started |  |
| 334 | E – FD | FD-X19 | Online check-in receiver | Process (static effect) |  | Not started |  |
| 335 | E – FD | FD-X20 | Loyalty sync | Process (static effect) |  | Not started |  |
| 336 | E – FD | FD-X21 | Account posting export | Process (static effect) |  | Not started |  |
| 337 | E – FD | FD-X22 | E-invoice (IRP) connector | Process (static effect) |  | Not started |  |
| 338 | E – FD | FD-X23 | Open-shift guard | Process (static effect) |  | Not started |  |
| 339 | F – CM | CM-03 | Address Book | Main screen | `common/cm-03-address-book.html` | Not started |  |
| 340 | F – CM | CM-P10 | Contact Detail | Pop-up of CM-03 |  | Not started |  |
| 341 | F – CM | CM-04 | Help & Support | Main screen | `common/cm-04-help-support.html` | Not started |  |
| 342 | F – CM | CM-P11 | Raise Support Ticket | Pop-up of CM-04 |  | Not started |  |
| 343 | F – CM | CM-P13 | Remote Access Request | Pop-up of CM-04 |  | Not started |  |
| 344 | F – CM | CM-05 | My Profile | Main screen | `common/cm-05-my-profile.html` | Not started |  |
| 345 | F – CM | CM-P12 | Change Password | Pop-up of CM-05 |  | Not started |  |
| 346 | F – CM | CM-06 | Home Launcher | Main screen | `common/cm-06-home-launcher.html` | Not started |  |

Add sections at the end: **Open links**, **Pending workflows**, **Decisions**, **Design issues**.
