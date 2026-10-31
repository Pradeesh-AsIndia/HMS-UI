# Lost & Found Module (LF) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `LF-01_Lost_and_Found_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `LF-02_Lost_and_Found_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `LF-03_Lost_and_Found_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Lost & Found Setup (LFS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Lost & Found Module** – 9 main screens, 3 sub-screens (tabs / steps / panels), 7 pop-up windows, and static result states for 4 background processes and 9 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Lost & Found module, owned by housekeeping: the found-item register with photos and tags, storage with chain of custody, lost reports from guests, matching of lost reports to found items, claim verification, return in person or by courier, retention monitoring and disposal with approval, the valuables safe log, and reports.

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
4. Create **`docs/LF_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/LF_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Lost & Found Module build – HTML + CSS only, follow docs/LF_BUILD_INSTRUCTIONS.md and docs/LF_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/LF_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: FoundItem, Custody / LostReport / Claim / Disposal / SafeLog – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/LF_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `lost-and-found/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="LF-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="lf-p01" data-code="LF-P01">`, opened by `href="#lf-p01"` (or from another page `page.html#lf-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Dashboard | LF-01 | Items in store, matches, due for disposal |
| Found Items | LF-02 | Register; LF-03 detail |
| Lost Reports | LF-04 | Guest lost reports |
| Matching | LF-05 | Suggested matches |
| Storage | LF-06 | Locations and moves |
| Disposal | LF-07 | Items past retention |
| Safe Log | LF-08 | Valuables safe access |
| Reports | LF-09 | Report library |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Front Desk (FD) | FD-23 Lost & Found, FD-P40 entry, FD-P41 return / ship / dispose, FD-X16 retention monitor, FD-O11 tag, FD-R14 register use the same records. |
| Housekeeping Mobile App (HM) | HM-P05 found item from rooms and areas. |
| Front Desk Setup (FDS) | FDS-24 links to LFS for categories and locations. |
| Guest Communication | Messages to the guest (email / WhatsApp). |
| Reservation / Front Desk | Guest and stay details to identify the owner. |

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

##### LF-01 – Lost & Found Dashboard
- **File:** `lost-and-found/lf-01-lost-and-found-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Lost & Found › Dashboard
- **Purpose:** Position of lost and found today.
- **Used by:** Executive Housekeeper, Housekeeping Desk, Front Desk (view)
- **Opened from:** Menu: Dashboard
- **Leads to:** LF-02, LF-04, LF-05, LF-07, LF-P01, LF-P02
- **Specification:** Functional Specification section 5 › LF-01 – build every line.

*Tiles*

| Item | What it shows / does |
|---|---|
| Found today | Items recorded today; valuables not yet in the safe (red) |
| In storage | Items by category and location |
| Open lost reports | Reports without a match |
| Suggested matches | Matches waiting for review |
| Ready to collect / to ship | Items with guests contacted |
| Due for disposal | Items past retention |
| Perishables | Items to discard within 24–72 h |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tile click | Opens LF-02, LF-04, LF-05 or LF-07 filtered | LF-02, LF-04, LF-05, LF-07 |
| Record found item | Opens LF-P01 Found Item Entry | LF-P01 |
| Record lost report | Opens LF-P02 Lost Report Entry | LF-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Found today; In storage; Open lost reports; Suggested matches; Ready to collect / to ship; Due for disposal; Perishables |
| Writes | Nothing (view only) |
| Sends to | LF-02, LF-04, LF-05, LF-07, LF-P01, LF-P02 |

➡ **Run the Screen Gate (A5) for LF-01. Record evidence. Mark Done. Only then start the next screen.**

##### LF-02 – Found Items Register
- **File:** `lost-and-found/lf-02-found-items-register.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Found Items
- **Purpose:** Every found item with status and location.
- **Used by:** Housekeeping Desk, Executive Housekeeper, Front Desk Agent
- **Opened from:** Menu: Found Items; LF-01
- **Leads to:** LF-P01, LF-03, LF-O01
- **Specification:** Functional Specification section 5 › LF-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date found | Date range | O | — | Last 30 days |
| Category | Multi-select | O | LFS categories | All |
| Status | Multi-select | O | Found – with finder, In storage, Matched, Guest contacted, Ready to collect, Returned, Shipped, Disposed, Handed to police | Open |
| Where found | Text | O | Room / area | — |

*Columns*

| Item | What it shows / does |
|---|---|
| Item no. | LF-YYYY-nnnn (tag) |
| Photo | Thumbnail |
| Category / description |  |
| Where / when found / finder |  |
| Guest (if linked) | Guest of the room at the time, reservation |
| Location | Storage location / safe |
| Retention until | Date from category |
| Status |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New item | Opens LF-P01 Found Item Entry | LF-P01 |
| Open | Opens LF-03 Item Detail | LF-03 |
| Print tags | Prints LF-O01 tags | LF-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LF-P01 | Found Item Entry | Pop-up | Record a found item |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item no.; Photo; Category / description; Where / when found / finder; Guest (if linked); Location; Retention until; Status |
| Writes | Nothing (view only) |
| Sends to | LF-P01, LF-03, LF-O01 |

**Pop-up LF-P01 – Found Item Entry** (build as a `:target` modal inside `lost-and-found/lf-02-found-items-register.html`; also opened from LF-01). Record a found item (same as FD-P40 and HM-P05).

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item no. | Auto | A | LF-YYYY-nnnn | Generated |
| Date-time found | Date-time | M | Not in the future | Now |
| Where found | Radio + Lookup | M | Room (with room number), Public area, F&B outlet, Banquet, Vehicle, Other | — |
| Linked stay | Display | A | Guest in the room at that time or last checked-out guest (suggested) | Calculated |
| Category | Dropdown | M | Electronics, Mobile phone, Jewellery, Watch, Cash, Cards / documents, Passport / ID, Clothing, Bag / luggage, Spectacles, Medicines, Toys, Perishable food / drink, Other | — |
| Value class | Display | A | Valuable / General / Perishable from category; can be raised to Valuable | From category |
| Description | Text area | M | Brand, colour, size, marks; for cash: amount by denomination counted with witness | — |
| Photos | Photo | M | At least one; valuables front and back | — |
| Found by | Lookup | M | Staff | Current user |
| Received by (custodian) | Lookup | M | Housekeeping desk / security | — |
| Witness (cash / jewellery) | Lookup | C | Required for cash and jewellery | — |
| Storage location | Dropdown | M | From LFS; valuables only to the safe | By category |
| Tag no. | Scan / Auto | M | Printed tag attached | Item no. |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the item; prints tag LF-O01; valuables alert the Executive Housekeeper and security; if a matching lost report exists, LF-X01 suggests a match | LF-O01, LF-X01 |
| Cancel | Closes without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LF-02. Record evidence. Mark Done. Only then start the next screen.**

##### LF-03 – Item Detail
- **File:** `lost-and-found/lf-03-item-detail.html` (+ one page per linked tab / step)
- **Type:** View  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** One item with photos, chain of custody, linked guest, contacts and the outcome.
- **Used by:** Housekeeping Desk, Executive Housekeeper, Front Desk Agent
- **Opened from:** LF-02
- **Leads to:** LF-P06, LF-P05, LF-P03, LF-P04, LF-O01, LF-03-1, LF-03-2, LF-03-3
- **Specification:** Functional Specification section 5 › LF-03 – build every line.

*Header*

| Item | What it shows / does |
|---|---|
| Item | Item no., category, description, photos, value class, status |
| Found | Where, when, by whom |
| Storage | Current location, retention until |
| Linked guest | Guest and reservation (if identified) |

*Tabs*

| Item | What it shows / does |
|---|---|
| Custody (LF-03-1) | Every handover and move: from, to, time, signatures |
| Contacts (LF-03-2) | Messages and calls to the guest with outcome |
| Claim (LF-03-3) | Verification and release details |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Contact guest | Opens LF-P06 Contact Guest | LF-P06 |
| Move | Opens LF-P05 Move Item | LF-P05 |
| Release / ship | Opens LF-P03 Claim & Release | LF-P03 |
| Dispose | Opens LF-P04 Disposal Request | LF-P04 |
| Print tag | Prints LF-O01 | LF-O01 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LF-03-1 | Custody tab | Tab | Chain of custody |
| LF-03-2 | Contacts tab | Tab | Messages and calls |
| LF-03-3 | Claim tab | Tab | Release details |
| LF-P03 | Claim & Release | Pop-up | Verify the owner and release or ship |
| LF-P05 | Move Item | Pop-up | Move to another location |
| LF-P06 | Contact Guest | Pop-up | Message or call the guest |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item; Found; Storage; Linked guest; Custody (LF-03-1); Contacts (LF-03-2); Claim (LF-03-3) |
| Writes | Nothing (view only) |
| Sends to | LF-P06, LF-P05, LF-P03, LF-P04, LF-O01, LF-03-1, LF-03-2, LF-03-3 |

**Pop-up LF-P03 – Claim & Release** (build as a `:target` modal inside `lost-and-found/lf-03-item-detail.html`). Verify the owner and release the item in person, to a third party, or by courier.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Claimant | Text / Lookup | M | Guest profile or name | Linked guest |
| Verification | Checklist | M | Description matches (colour, brand, contents); ID checked (type and last 4 digits); stay verified; for valuables both description and ID | — |
| Release method | Radio | M | In person, Third party (authorisation letter + ID), Courier | In person |
| Authorisation letter | File | C | For third party | — |
| Courier details | Text | C | Address, courier name, AWB no., charges, paid by (guest payment link / folio / prepaid label) | — |
| Packing photos | Photo | C | For courier, before sealing | — |
| Signature | Signature | C | For in-person / third party | — |
| Approval | Display | A | Valuables need Executive Housekeeper approval | — |

| Button | What happens | Goes to |
|---|---|---|
| Release | Status Returned / Shipped; claim slip LF-O02 printed / emailed; custody closed | LF-O02 |
| Send payment link | Sends the courier charge link (payment gateway) before shipping | closes / returns to the page with after-state |
| Cancel | Closes without change | closes / returns to the page with after-state |

**Pop-up LF-P05 – Move Item** (build as a `:target` modal inside `lost-and-found/lf-03-item-detail.html`; also opened from LF-06). Move an item to another location.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| To location | Dropdown | M | LFS locations | — |
| Reason | Dropdown | M | Storage, To front desk for collection (48 h hold), Back to store, To safe | — |
| Signature | Signature | M | Person receiving | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Adds a custody line | closes / returns to the page with after-state |

**Pop-up LF-P06 – Contact Guest** (build as a `:target` modal inside `lost-and-found/lf-03-item-detail.html`; also opened from LF-05). Tell the guest an item was found.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Channel | Radio | M | Email, WhatsApp, SMS, Phone call | Email |
| Template | Dropdown | C | LFS templates (item found, ready to collect, courier options) | Item found |
| Outcome (call) | Dropdown | C | Reached, No answer, Wrong number, Will collect, Wants courier, Not mine | — |

| Button | What happens | Goes to |
|---|---|---|
| Send / Save | Sends the message or logs the call; status Guest contacted | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LF-03. Record evidence. Mark Done. Only then start the next screen.**

##### LF-04 – Lost Reports
- **File:** `lost-and-found/lf-04-lost-reports.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Lost Reports
- **Purpose:** Items guests say they lost, by phone, email or at the desk.
- **Used by:** Front Desk Agent, Housekeeping Desk
- **Opened from:** Menu: Lost Reports; LF-01
- **Leads to:** LF-P02, LF-05
- **Specification:** Functional Specification section 5 › LF-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Report no. / date | Display | A | LR-YYYY-nnnn | — |
| Guest / contact | Display | A | — | — |
| Item / where lost / when | Display | A | — | — |
| Status | Display | A | Open, Matched, Returned, Not found, Closed | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New report | Opens LF-P02 Lost Report Entry | LF-P02 |
| Find matches | Opens LF-05 Matching for the report | LF-05 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LF-P02 | Lost Report Entry | Pop-up | Record a guest's lost report |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Report no. / date; Guest / contact; Item / where lost / when; Status |
| Writes | Nothing (view only) |
| Sends to | LF-P02, LF-05 |

**Pop-up LF-P02 – Lost Report Entry** (build as a `:target` modal inside `lost-and-found/lf-04-lost-reports.html`; also opened from LF-01). Record a guest's lost report.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Guest | Lookup / Text | M | Guest profile or name and contact | — |
| Stay | Lookup | O | Reservation | — |
| Item category / description | Dropdown / Text | M | — | — |
| Where / when lost | Text / Date | O | — | — |
| Contact preference | Radio | M | Email, WhatsApp, Phone | Email |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves; LF-X01 searches found items and shows suggestions | LF-X01 |

➡ **Run the Screen Gate (A5) for LF-04. Record evidence. Mark Done. Only then start the next screen.**

##### LF-05 – Matching
- **File:** `lost-and-found/lf-05-matching.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Matching
- **Purpose:** Suggested matches between lost reports and found items.
- **Used by:** Housekeeping Desk, Front Desk Agent
- **Opened from:** Menu: Matching; LF-01, LF-04
- **Leads to:** LF-P06
- **Specification:** Functional Specification section 5 › LF-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Lost report | Display | A | — | — |
| Suggested items | Display | A | Score by category, date, room / area, colour and brand words | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Confirm match | Links report and item; status Matched; opens LF-P06 Contact Guest | LF-P06 |
| Not a match | Hides the suggestion | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Lost report; Suggested items |
| Writes | Nothing (view only) |
| Sends to | LF-P06 |

➡ **Run the Screen Gate (A5) for LF-05. Record evidence. Mark Done. Only then start the next screen.**

##### LF-06 – Storage & Locations
- **File:** `lost-and-found/lf-06-storage-and-locations.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Storage
- **Purpose:** Items by storage location (bins by month, valuables safe, perishables shelf).
- **Used by:** Housekeeping Desk, Executive Housekeeper
- **Opened from:** Menu: Storage
- **Leads to:** LF-P05
- **Specification:** Functional Specification section 5 › LF-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Location | Display | A | Bin / shelf / safe | — |
| Items | Display | A | Count and list | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Move | Opens LF-P05 Move Item | LF-P05 |
| Audit location | Prints the location list for a quarterly audit | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Location; Items |
| Writes | Nothing (view only) |
| Sends to | LF-P05 |

➡ **Run the Screen Gate (A5) for LF-06. Record evidence. Mark Done. Only then start the next screen.**

##### LF-07 – Disposal
- **File:** `lost-and-found/lf-07-disposal.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Disposal
- **Purpose:** Items past retention and their disposal.
- **Used by:** Executive Housekeeper, Security, Duty Manager / GM
- **Opened from:** Menu: Disposal; LF-01
- **Leads to:** LF-P04
- **Specification:** Functional Specification section 5 › LF-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / category / retention ended | Display | A | — | — |
| Proposed method | Display | A | From category: Donate, Destroy, Hand to police, Give to finder (where policy allows), Return to stock (hotel property) | — |
| Status | Display | A | Due, Pending approval, Approved, Disposed | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Request disposal | Opens LF-P04 Disposal Request | LF-P04 |
| Approve | Approves (Executive Housekeeper; valuables also GM) | stays on screen (show after-state) |
| Record disposal | Records date, method, witness, receipt (charity / police) | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LF-P04 | Disposal Request | Pop-up | Request disposal of items |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Item / category / retention ended; Proposed method; Status |
| Writes | Nothing (view only) |
| Sends to | LF-P04 |

**Pop-up LF-P04 – Disposal Request** (build as a `:target` modal inside `lost-and-found/lf-07-disposal.html`; also opened from LF-03). Request disposal of items past retention.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Items | Multi-select | M | Items past retention | — |
| Method | Dropdown | M | Donate, Destroy, Hand to police, Give to finder, Return to hotel stock | From category |
| Recipient | Text | C | Charity / police station name | — |
| Witness | Lookup | M | Security / manager | — |

| Button | What happens | Goes to |
|---|---|---|
| Submit | Sends for approval | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LF-07. Record evidence. Mark Done. Only then start the next screen.**

##### LF-08 – Valuables Safe Log
- **File:** `lost-and-found/lf-08-valuables-safe-log.html`
- **Type:** List  ·  **In sidebar:** Yes – Lost & Found › Safe Log
- **Purpose:** Every opening of the lost & found valuables safe.
- **Used by:** Security, Executive Housekeeper
- **Opened from:** Menu: Safe Log
- **Leads to:** LF-P07
- **Specification:** Functional Specification section 5 › LF-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Date-time / opened by / witness / purpose / items in or out | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New entry | Opens LF-P07 Safe Access Entry | LF-P07 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LF-P07 | Safe Access Entry | Pop-up | Record an opening of the safe |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Date-time / opened by / witness / purpose / items in or out |
| Writes | Nothing (view only) |
| Sends to | LF-P07 |

**Pop-up LF-P07 – Safe Access Entry** (build as a `:target` modal inside `lost-and-found/lf-08-valuables-safe-log.html`). Record an opening of the safe.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Opened by / witness | Lookup | M | Two different people | — |
| Purpose | Dropdown | M | Store item, Release item, Audit, Disposal | — |
| Items | Multi-select | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Records the entry | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LF-08. Record evidence. Mark Done. Only then start the next screen.**

##### LF-09 – Lost & Found Reports
- **File:** `lost-and-found/lf-09-lost-and-found-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Lost & Found › Reports
- **Purpose:** All reports.
- **Used by:** Executive Housekeeper, Security, GM
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LF-09 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | LF-R01 to LF-R05 |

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

➡ **Run the Screen Gate (A5) for LF-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Found item to return** – screen path: HM-P05 / LF-P01 → LF-03 → LF-P07 → LF-P06 → LF-P03
1. The finder records the item on the phone with a photo (HM-P05) or at the desk (FD-P40 / LF-P01).
2. The item is handed to the housekeeping desk at once; valuables go to the safe with a witness and safe log entry.
3. LF-X03 links the guest who stayed in the room; LF-X01 checks open lost reports.
4. The guest is contacted within 24 hours (LF-P06).
5. The owner is verified and the item released in person, to an authorised third party, or by courier after the courier charge is paid (LF-P03).

**F2. Guest reports a lost item** – screen path: LF-P02 → LF-05 → LF-P06 → LF-P03
1. The guest calls or emails; the desk records a lost report (LF-P02).
2. Suggested matches appear (LF-05); a confirmed match moves to guest contact and release.
3. If nothing is found, the report is closed as Not found after the LFS period and the guest is told.

**F3. Retention and disposal** – screen path: LF-X02 → LF-07 → LF-P04 → LF-O03
1. At night audit LF-X02 marks items past retention as Due for disposal; perishables are discarded after 24–72 hours.
2. The desk requests disposal (LF-P04) with method and witness; the Executive Housekeeper (and GM for valuables) approves.
3. Disposal is recorded with receipt; passports and IDs are handed to the police or the issuing authority.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Found item*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Found – with finder | Recorded on the phone; not yet received | Finder | In storage |
| In storage | Tagged and stored | Custodian | Matched, Guest contacted, Due for disposal |
| Matched | Linked to a lost report | Desk | Guest contacted |
| Guest contacted | Guest informed | Desk | Ready to collect, To ship |
| Ready to collect | At front desk (48 h hold) | Desk | Returned, In storage |
| Returned / Shipped | Released to owner | Desk | — |
| Due for disposal | Retention ended | LF-X02 | Disposed, Handed to police |
| Disposed / Handed to police | Closed | Executive Housekeeper | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| LF-X01 | Matching engine | Found item or lost report saved | Suggests matches by category, dates, location and keywords |
| LF-X02 | Retention monitor | Night audit (same as FD-X16) | Marks items due for disposal; perishables after 24–72 h; alerts custodian |
| LF-X03 | Guest identifier | Item found in a room | Links the guest who stayed in the room at that time or the last departure |
| LF-X04 | Message sender | Contact guest | Sends the LFS template by email / WhatsApp / SMS |

Build each output / report as a print-ready page in `lost-and-found/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| LF-O01 | Item tag | Item no., date, category, location, barcode | Label |
| LF-O02 | Claim / release slip | Item, claimant, verification, signature | Print / PDF |
| LF-O03 | Disposal certificate | Items, method, witness, recipient | PDF |
| LF-O04 | Guest message | Found / ready / shipped | Email / WhatsApp |
| LF-R01 | Lost & found register | All items with status | Period · PDF / Excel |
| LF-R02 | Returned and shipped | Items returned, method, time to return | Period |
| LF-R03 | Disposal register | Items disposed, method, witness | Period |
| LF-R04 | Lost reports and match rate | Reports, matched %, not found | Period |
| LF-R05 | Safe access log | Openings and purpose | Period |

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

1. **`docs/LF_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/LF_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/LF_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/LF_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Lost & Found Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/LF_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LF-01 | Lost & Found Dashboard | Main screen | lost-and-found/lf-01-lost-and-found-dashboard.html | Not started |  |
| LF-02 | Found Items Register | Main screen | lost-and-found/lf-02-found-items-register.html | Not started |  |
| LF-P01 | Found Item Entry | Pop-up | lost-and-found/lf-02-found-items-register.html#lf-p01 | Not started |  |
| LF-03 | Item Detail | Main screen | lost-and-found/lf-03-item-detail.html | Not started |  |
| LF-03-1 | Custody tab | Sub-screen | lost-and-found/lf-03-item-detail.html#lf-03-1 | Not started |  |
| LF-03-2 | Contacts tab | Sub-screen | lost-and-found/lf-03-item-detail.html#lf-03-2 | Not started |  |
| LF-03-3 | Claim tab | Sub-screen | lost-and-found/lf-03-item-detail.html#lf-03-3 | Not started |  |
| LF-P03 | Claim & Release | Pop-up | lost-and-found/lf-03-item-detail.html#lf-p03 | Not started |  |
| LF-P05 | Move Item | Pop-up | lost-and-found/lf-03-item-detail.html#lf-p05 | Not started |  |
| LF-P06 | Contact Guest | Pop-up | lost-and-found/lf-03-item-detail.html#lf-p06 | Not started |  |
| LF-04 | Lost Reports | Main screen | lost-and-found/lf-04-lost-reports.html | Not started |  |
| LF-P02 | Lost Report Entry | Pop-up | lost-and-found/lf-04-lost-reports.html#lf-p02 | Not started |  |
| LF-05 | Matching | Main screen | lost-and-found/lf-05-matching.html | Not started |  |
| LF-06 | Storage & Locations | Main screen | lost-and-found/lf-06-storage-and-locations.html | Not started |  |
| LF-07 | Disposal | Main screen | lost-and-found/lf-07-disposal.html | Not started |  |
| LF-P04 | Disposal Request | Pop-up | lost-and-found/lf-07-disposal.html#lf-p04 | Not started |  |
| LF-08 | Valuables Safe Log | Main screen | lost-and-found/lf-08-valuables-safe-log.html | Not started |  |
| LF-P07 | Safe Access Entry | Pop-up | lost-and-found/lf-08-valuables-safe-log.html#lf-p07 | Not started |  |
| LF-09 | Lost & Found Reports | Main screen | lost-and-found/lf-09-lost-and-found-reports.html | Not started |  |
| LF-X01 | Matching engine | Background process |  | Not started |  |
| LF-X02 | Retention monitor | Background process |  | Not started |  |
| LF-X03 | Guest identifier | Background process |  | Not started |  |
| LF-X04 | Message sender | Background process |  | Not started |  |
| LF-O01 | Item tag | Output / report | lost-and-found/print/lf-o01-item-tag.html | Not started |  |
| LF-O02 | Claim / release slip | Output / report | lost-and-found/print/lf-o02-claim-release-slip.html | Not started |  |
| LF-O03 | Disposal certificate | Output / report | lost-and-found/print/lf-o03-disposal-certificate.html | Not started |  |
| LF-O04 | Guest message | Output / report | lost-and-found/print/lf-o04-guest-message.html | Not started |  |
| LF-R01 | Lost & found register | Output / report | lost-and-found/print/lf-r01-lost-and-found-register.html | Not started |  |
| LF-R02 | Returned and shipped | Output / report | lost-and-found/print/lf-r02-returned-and-shipped.html | Not started |  |
| LF-R03 | Disposal register | Output / report | lost-and-found/print/lf-r03-disposal-register.html | Not started |  |
| LF-R04 | Lost reports and match rate | Output / report | lost-and-found/print/lf-r04-lost-reports-and-match-rate.html | Not started |  |
| LF-R05 | Safe access log | Output / report | lost-and-found/print/lf-r05-safe-access-log.html | Not started |  |
