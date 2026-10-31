# Property Administration Module (AD) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `AD-01_Property_Administration_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `AD-02_Property_Administration_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `AD-03_Property_Administration_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Property Administration Module** – 9 main screens, 0 sub-screens (tabs / steps / panels), 1 pop-up windows, and static result states for 4 background processes and 5 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Property Administration module of Super Admin: properties (hotels) and their legal and contact details, property-level parameters (business date, time zone, currency, financial year, languages), modules enabled per property (licence), common masters shared by all modules (countries, states, cities, ID types, titles, nationalities, currencies, languages, salutations, reason code library), number series registry, document and message template library with branding, print and paper settings, the setup go-live checklist across modules, and data import tools for go-live.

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
4. Create **`docs/AD_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/AD_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Property Administration Module build – HTML + CSS only, follow docs/AD_BUILD_INSTRUCTIONS.md and docs/AD_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/AD_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: Property / Parameter / ModuleLicence / MasterList / NumberSeries / Template / ImportLog – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/AD_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `property-administration/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="AD-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="ad-p01" data-code="AD-P01">`, opened by `href="#ad-p01"` (or from another page `page.html#ad-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Properties | AD-01 | Properties; AD-02 property form |
| Parameters | AD-03 | Property parameters |
| Modules | AD-04 | Modules and licence |
| Common Masters | AD-05 | Shared lists |
| Number Series | AD-06 | Series registry |
| Templates | AD-07 | Template library |
| Go-live | AD-08 | Go-live checklist |
| Data Import | AD-09 | Import centre |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All modules | Use property parameters, common masters, number series and templates. |
| Reservation Setup (RSS-01 Hotel Details) | Hotel details now stored here; RSS-01 shows and edits them for the property. |
| Owner App & Multi-property (OW / OWS) | Properties grouped for portfolio views. |
| Guest Communication | Templates used for messages. |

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

##### AD-01 – Properties
- **File:** `property-administration/ad-01-properties.html`
- **Type:** List  ·  **In sidebar:** Yes – Property Administration › Properties
- **Purpose:** Hotels on this system.
- **Used by:** Super Administrator
- **Opened from:** Menu: Properties
- **Leads to:** AD-02
- **Specification:** Functional Specification section 5 › AD-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Property code / name / city / status / modules / go-live date | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New property | Opens AD-02 Property Form | AD-02 |
| Edit | Opens AD-02 | AD-02 |
| Deactivate | Stops new transactions (data kept) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Property code / name / city / status / modules / go-live date |
| Writes | Nothing (view only) |
| Sends to | AD-02 |

➡ **Run the Screen Gate (A5) for AD-01. Record evidence. Mark Done. Only then start the next screen.**

##### AD-02 – Property Form
- **File:** `property-administration/ad-02-property-form.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Details of a property.
- **Used by:** Super Administrator, Property Administrator
- **Opened from:** AD-01
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-02 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Property code / name / brand | Text | M | e.g. FKO, The Fern Kochi, Series by Marriott | — |
| Legal entity name / PAN / CIN | Text | M | — | — |
| GSTIN / state code | Text | M | 32AACCE1226H1Z9, 32 Kerala | — |
| Address / PIN / geo-location | Text | M | Bristow Road, Willingdon Island, Kochi 682 003 | — |
| Phones / emails / website | Text | M | +91 484 353 1000 | — |
| Star category / licences | Text / File | O | Tourism classification, FSSAI, liquor, fire, trade licence (validity tracked) | — |
| Logos / photos | File | M | For documents and apps | — |
| Number of rooms | Display | A | From RSS-04 | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; GM approval for legal / tax fields | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Number of rooms |
| Writes | Saves: Property code / name / brand; Legal entity name / PAN / CIN; GSTIN / state code; Address / PIN / geo-location; Phones / emails / website; Star category / licences; Logos / photos |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-02. Record evidence. Mark Done. Only then start the next screen.**

##### AD-03 – Property Parameters
- **File:** `property-administration/ad-03-property-parameters.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – Property Administration › Parameters
- **Purpose:** Time, money and format settings of a property.
- **Used by:** Property Administrator, GM
- **Opened from:** Menu: Parameters
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Time zone | Dropdown | M | — | Asia/Kolkata |
| Base currency | Dropdown | M | — | INR (₹) |
| Financial year | Dropdown | M | — | April–March |
| Business date | Display | A | Current business date (changed only by night audit) | — |
| Night audit window | Time range | M | — | 23:30–02:00 |
| Date / number format | Dropdown | M | — | DD-MM-YYYY; Indian grouping (1,00,000) |
| Languages for documents | Multi-select | M | — | English |
| Units | Dropdown | M | — | Metric |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves with approval | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Business date |
| Writes | Saves: Time zone; Base currency; Financial year; Night audit window; Date / number format; Languages for documents; Units |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-03. Record evidence. Mark Done. Only then start the next screen.**

##### AD-04 – Modules & Licence
- **File:** `property-administration/ad-04-modules-and-licence.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Property Administration › Modules
- **Purpose:** Modules enabled for the property and licence status.
- **Used by:** Super Administrator
- **Opened from:** Menu: Modules
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Module | Display | A | RS, FD, HK, HM, LA, MB, LN, LF, MT, RT, KT, BQ, PR, ST, CC, FN, AC, TX, HR, RV, DA, AN, MS, OW, Channel Manager, Booking Engine, Guest Communication | — |
| Enabled | Toggle | M | Disabling hides menus; data kept | — |
| Licence / users / valid until | Display | A | From SY licence | — |
| Go-live date | Date | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Module; Licence / users / valid until |
| Writes | Saves: Enabled; Go-live date |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-04. Record evidence. Mark Done. Only then start the next screen.**

##### AD-05 – Common Masters
- **File:** `property-administration/ad-05-common-masters.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Property Administration › Common Masters
- **Purpose:** Lists shared by all modules.
- **Used by:** Property Administrator
- **Opened from:** Menu: Common Masters
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| List | Tabs | M | Countries (ISO), States (with GST state codes), Cities / PIN codes, Nationalities, ID types (Aadhaar, passport, voter ID, driving licence, PAN), Titles, Languages, Currencies, Reason code library | — |
| Entries | Grid | M | Code, name, active, sort | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Add / edit / deactivate | Maintains entries (in-use entries cannot be deleted) | stays on screen (show after-state) |
| Import | Updates from standard lists | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Entries |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-05. Record evidence. Mark Done. Only then start the next screen.**

##### AD-06 – Number Series Registry
- **File:** `property-administration/ad-06-number-series-registry.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Property Administration › Number Series
- **Purpose:** All document number series of all modules in one view.
- **Used by:** Property Administrator, FC
- **Opened from:** Menu: Number Series
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Series | Display / Edit | M | Module, document, prefix, financial-year reset, next number, padding (e.g. RES-2026-000001, INV/26-27/00001, PO-2026-00001) | — |
| Owner setup | Display | A | Link to module setup | — |
| Gaps check | Display | A | Missing numbers (should be none for tax documents) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit | Changes prefix / reset rule (before first use or at year start only) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Series; Owner setup; Gaps check |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-06. Record evidence. Mark Done. Only then start the next screen.**

##### AD-07 – Template Library
- **File:** `property-administration/ad-07-template-library.html`
- **Type:** Setup list  ·  **In sidebar:** Yes – Property Administration › Templates
- **Purpose:** All document and message templates with branding and versions.
- **Used by:** Property Administrator, Front Office Manager, Marketing
- **Opened from:** Menu: Templates
- **Leads to:** AD-P01
- **Specification:** Functional Specification section 5 › AD-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Template | Display | A | Module, type (PDF, email, WhatsApp, SMS), name, language, version, status | — |
| Editor | Rich text / HTML | M | Placeholders ({guest_name}, {arrival}, {hotel_name}…), header / footer, logo, terms | — |
| WhatsApp templates | Text | C | Must match approved templates of the WhatsApp Business provider | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Edit / new version | Opens AD-P01 Template Editor | AD-P01 |
| Preview / test send | Renders with sample data; sends a test | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| AD-P01 | Template Editor | Pop-up | Edit a template with preview |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Template |
| Writes | Saves: Editor; WhatsApp templates |
| Sends to | AD-P01 |

**Pop-up AD-P01 – Template Editor** (build as a `:target` modal inside `property-administration/ad-07-template-library.html`). Edit a template with live preview.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Content | Editor | M | — | — |
| Placeholders | List | A | Available fields for the template type | — |
| Activate from | Date-time | O | — | Now |

| Button | What happens | Goes to |
|---|---|---|
| Save draft / activate | Versioned; old versions kept | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for AD-07. Record evidence. Mark Done. Only then start the next screen.**

##### AD-08 – Go-live Checklist
- **File:** `property-administration/ad-08-go-live-checklist.html`
- **Type:** Wizard  ·  **In sidebar:** Yes – Property Administration › Go-live
- **Purpose:** Readiness of every module's setup, data imports and tests before go-live.
- **Used by:** Super Administrator, GM, project team
- **Opened from:** Menu: Go-live
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Module rows | Display | A | Setup home status (complete / warnings / missing) from RSS-01, FDS-01, HKS-01, LAS-01, MBS-01, LNS-01, LFS-01, MTS-01, RTS-01, BQS, PRS, STS, CCS, FNS, ACS, TXS, HRS, RVS, DAS, ANS, MSS, OWS | — |
| Data imports | Display | A | Rooms, guests, companies, future reservations, items, vendors, employees, opening balances – with counts and status | — |
| Tests | Checklist | M | Test booking to check-out, night audit, POS order to room, payment gateway, door lock, e-invoice, WhatsApp, printers | — |
| Sign-off | Signature | M | GM and project lead | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open module setup | Opens the module's setup home | stays on screen (show after-state) |
| Sign off | Records go-live approval | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Module rows; Data imports |
| Writes | Saves: Tests; Sign-off |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-08. Record evidence. Mark Done. Only then start the next screen.**

##### AD-09 – Data Import Centre
- **File:** `property-administration/ad-09-data-import-centre.html`
- **Type:** List / Wizard  ·  **In sidebar:** Yes – Property Administration › Data Import
- **Purpose:** Import data with templates, validation and logs.
- **Used by:** Property Administrator
- **Opened from:** Menu: Data Import
- **Leads to:** —
- **Specification:** Functional Specification section 5 › AD-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Import type | Dropdown | M | Rooms, guest profiles, companies / agents, future reservations, room blocks, items, vendors, employees, opening balances, assets | — |
| Template | Download | — | — | — |
| File | File | M | .xlsx / .csv | — |
| Mode | Radio | M | Validate only, Import | Validate only |
| Result | Display | A | Rows OK, errors by row and column, duplicates | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Validate | Checks the file | stays on screen (show after-state) |
| Import | Imports valid rows; log kept; rollback within 24 hours (if no transactions since) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Result |
| Writes | Saves: Import type; File; Mode |
| Sends to | — |

➡ **Run the Screen Gate (A5) for AD-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Setting up a new property** – screen path: AD-02 → AD-03 → AD-04 → AD-05 → AD-06 → AD-07 → module setups → AD-09 → AD-08
1. The Super Administrator creates the property (AD-02) and parameters (AD-03); modules are enabled (AD-04).
2. Common masters and number series are checked (AD-05, AD-06); templates branded (AD-07).
3. Each module's setup is completed; data are imported (AD-09).
4. The go-live checklist (AD-08) shows all green; tests are signed off; the property becomes Live.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Property*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Setup | Being configured | Super Admin | Live |
| Live | In operation | Go-live sign-off | Inactive |
| Inactive | Closed / sold; data kept read-only | Super Admin | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| AD-X01 | Parameter publisher | On save | Pushes parameters and masters to all modules and apps |
| AD-X02 | Licence / document expiry monitor | Daily | Reminds before property licences expire |
| AD-X03 | Number series guard | Every document | Gives the next number atomically; reports gaps |
| AD-X04 | Import engine | Import | Validates and loads data in batches; logs |

Build each output / report as a print-ready page in `property-administration/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| AD-O01 | Property profile | Property details | PDF |
| AD-O02 | Go-live sign-off | Checklist results and signatures | PDF |
| AD-R01 | Template versions | — | Date |
| AD-R02 | Number series and gaps | — | Year |
| AD-R03 | Import logs | — | Period |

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

1. **`docs/AD_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/AD_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/AD_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/AD_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Property Administration Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/AD_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| AD-01 | Properties | Main screen | property-administration/ad-01-properties.html | Not started |  |
| AD-02 | Property Form | Main screen | property-administration/ad-02-property-form.html | Not started |  |
| AD-03 | Property Parameters | Main screen | property-administration/ad-03-property-parameters.html | Not started |  |
| AD-04 | Modules & Licence | Main screen | property-administration/ad-04-modules-and-licence.html | Not started |  |
| AD-05 | Common Masters | Main screen | property-administration/ad-05-common-masters.html | Not started |  |
| AD-06 | Number Series Registry | Main screen | property-administration/ad-06-number-series-registry.html | Not started |  |
| AD-07 | Template Library | Main screen | property-administration/ad-07-template-library.html | Not started |  |
| AD-P01 | Template Editor | Pop-up | property-administration/ad-07-template-library.html#ad-p01 | Not started |  |
| AD-08 | Go-live Checklist | Main screen | property-administration/ad-08-go-live-checklist.html | Not started |  |
| AD-09 | Data Import Centre | Main screen | property-administration/ad-09-data-import-centre.html | Not started |  |
| AD-X01 | Parameter publisher | Background process |  | Not started |  |
| AD-X02 | Licence / document expiry monitor | Background process |  | Not started |  |
| AD-X03 | Number series guard | Background process |  | Not started |  |
| AD-X04 | Import engine | Background process |  | Not started |  |
| AD-O01 | Property profile | Output / report | property-administration/print/ad-o01-property-profile.html | Not started |  |
| AD-O02 | Go-live sign-off | Output / report | property-administration/print/ad-o02-go-live-sign-off.html | Not started |  |
| AD-R01 | Template versions | Output / report | property-administration/print/ad-r01-template-versions.html | Not started |  |
| AD-R02 | Number series and gaps | Output / report | property-administration/print/ad-r02-number-series-and-gaps.html | Not started |  |
| AD-R03 | Import logs | Output / report | property-administration/print/ad-r03-import-logs.html | Not started |  |
