# Housekeeping Mobile App (HM) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `HM-01_Housekeeping_Mobile_App_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `HM-02_Housekeeping_Mobile_App_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `HM-03_Housekeeping_Mobile_App_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Housekeeping Setup (HKS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Housekeeping Mobile App** – 15 main screens, 3 sub-screens (tabs / steps / panels), 7 pop-up windows, and static result states for 4 background processes and 1 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Housekeeping Mobile App: the phone screens used on the floors by room attendants, public area attendants, turndown attendants and floor supervisors. It is an installable web app (PWA) for Android and iOS that keeps working without Wi-Fi and sends its actions when the connection returns.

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
4. Create **`docs/HM_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/HM_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Housekeeping Mobile App build – HTML + CSS only, follow docs/HM_BUILD_INSTRUCTIONS.md and docs/HM_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/HM_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: DeviceSession, OfflineAction – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
- **Screenshots** at 1440×900, 1280×800 and 1024×768 and **390×844 (phone)** (Chrome window or headless: `chrome --headless=new --window-size=1440,900 --screenshot=shots/x.png URL`). Read them and fix every issue in the design checklist (Part H). Keep `shots/` out of the app.
- **Static checks** (reuse or extend the scripts in `tools/`; Python, Node or PowerShell; never linked from the app):
  1. every `href` / form `action` / `formaction` points to an existing file and every `#fragment` exists;
  2. no `<script`, `on…=` or `javascript:` in any page;
  3. every code in Part J appears as `data-code="CODE"` on its element (page `<body>`, tab, step, modal, print page);
  4. the sidebar and top bar markup is identical on every page except the active item;
  5. demo values match `docs/HM_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `housekeeping-mobile-app/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="HM-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="hm-p01" data-code="HM-P01">`, opened by `href="#hm-p01"` (or from another page `page.html#hm-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `housekeeping-mobile-app/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| My Rooms | HM-02 | Rooms in order; room task HM-03 |
| Requests | HM-05 | Requests for me |
| Occupancy Check | HM-04 | Room-by-room check |
| PA Tasks | HM-06 | Public area tasks (PA attendants) |
| Turndown | HM-12 | Evening list |
| Inspections | HM-07 | Supervisor only; HM-08 inspect |
| Team | HM-09 | Supervisor only |
| Room Lookup | HM-13 | Any room status |
| Alerts | HM-10 | Notifications |
| Me | HM-14 | Performance; HM-15 settings; HM-11 end shift |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| FD-X02 | HM-05 |
| HK-08 | HM-03 |
| HK-10 | HM-04 |
| HK-P07 | HM-08 |
| HK-P17 | HM-01 |
| HK-P18 | HM-09 |
| HK-X04 | HM-04 |
| HK-X05 | HM-08 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| Housekeeping (HK) | Task sheets, statuses, inspections, requests, PA tasks, turndown – the same records shown on the web. |
| Housekeeping Setup (HKS) | Cleaning steps (HKS-13), checklists (HKS-08), app settings (HKS-14). |
| Minibar (MB) | Minibar count posts consumption (MB-P01). |
| Laundry (LA) | Laundry pickup creates the guest laundry order (LA-P01). |
| Lost & Found (LF) | Found item entry creates the register line (LF-P01). |
| Engineering & Maintenance (MT) | Repair report creates a work order. |
| Linen & Amenities (LN) | Supplies used reduce pantry stock. |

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

##### HM-01 – Sign-in & Start Shift
- **File:** `housekeeping-mobile-app/hm-01-sign-in-and-start-shift.html`
- **Type:** Mobile  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Sign in on a registered phone, confirm the shift and the keys taken, and download the task list.
- **Used by:** All app users
- **Opened from:** —
- **Leads to:** HK-P17, HM-02
- **Specification:** Functional Specification section 5 › HM-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Employee no. / user | Text | M | — | Remembered on the device |
| PIN / password | Number / Password | M | 4–6 digit PIN or password; 5 wrong tries lock the user (unlock by supervisor) | — |
| Device | Display | A | Must be registered (HKS-14 device policy) | — |
| Shift | Display | A | From the duty roster (HK-07) | Today's shift |
| Keys taken | Multi-select / Scan | C | Required when key control is on; scans the key tag (HK-22) | — |
| Language | Dropdown | O | English, Malayalam, Hindi | From profile |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Start shift | Records shift start time, key issue (HK-P17 data), downloads the task list and opens HM-02 | HK-P17, HM-02 |
| Forgot PIN | Shows “Ask your supervisor to reset your PIN” | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Device; Shift |
| Writes | Shift start, key issue, device log |
| Sends to | HK-01 staff on duty, HK-22 |

➡ **Run the Screen Gate (A5) for HM-01. Record evidence. Mark Done. Only then start the next screen.**

##### HM-02 – My Rooms
- **File:** `housekeeping-mobile-app/hm-02-my-rooms.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › My Rooms  ·  **Mobile-first**
- **Purpose:** The attendant's rooms for the shift in the order to clean, with live changes from the supervisor.
- **Used by:** Room Attendant, Floor Supervisor (own list when cleaning)
- **Opened from:** Menu: My Rooms; HM-01, HM-03
- **Leads to:** HM-03, HM-P01, HM-P05
- **Layout:** Card list; filter chips (All, To do, Done, DND); progress bar of rooms and credits on top; pull to refresh.
- **Specification:** Functional Specification section 5 › HM-02 – build every line.

*Room card*

| Item | What it shows / does |
|---|---|
| Room / type / floor | Room number big, room type, floor |
| Task | Departure, Stayover, Touch-up, Arrival check, Deep clean; credits |
| Flags | Rush (red), Arrival today with ETA, VIP level, DND, Service later time, Linen change due, Extra bed / cot, Green choice |
| Status | Not started, In progress, Paused, Done, Failed – rework, Inspected |
| Instructions | Room instructions and preferences (e.g. feather-free pillows), supervisor message |

*Header*

| Item | What it shows / does |
|---|---|
| Progress | Rooms done / total; credits done / planned |
| Message | Message from the supervisor (HK-P06) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap room card | Opens HM-03 Room Task | HM-03 |
| Swipe › DND | Opens HM-P01 Pause / DND / Refused with DND selected | HM-P01 |
| Report found item | Opens HM-P05 Found Item | HM-P05 |
| Request extra room | Tells the supervisor the attendant can take more rooms | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Task sheet and lines (HK-06) |
| Writes | — |
| Sends to | HM-03 |

➡ **Run the Screen Gate (A5) for HM-02. Record evidence. Mark Done. Only then start the next screen.**

##### HM-03 – Room Task
- **File:** `housekeeping-mobile-app/hm-03-room-task.html` (+ one page per linked tab / step)
- **Type:** Mobile  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Clean one room: start, follow the steps, record supplies and extras, finish.
- **Used by:** Room Attendant
- **Opened from:** HM-02, HM-10
- **Leads to:** HM-P01, HM-P03, HM-P04, HM-P05, HM-P02, HM-P06, HK-08, HM-02, HM-03-1, HM-03-2, HM-03-3
- **Layout:** Room header with status and timer; tabs: Steps, Supplies, Room info; big Start / Finish button at the bottom; row of extra buttons (Minibar, Laundry, Found item, Repair, DND).
- **Specification:** Functional Specification section 5 › HM-03 – build every line.

*Header*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room / task / credits | Display | A | — | From task |
| Timer | Display | A | Counts up from Start; turns amber at the standard minutes and red at +50% | — |
| Status | Display | A | — | Not started |
| Start by QR / NFC scan | Scan | C | Required when HKS-14 setting is on | — |

*Steps tab (HM-03-1)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Step | Checkbox | C | Cleaning steps for the task type from HKS-13; mandatory steps must be ticked before Finish | — |
| Photo | Photo | C | When the step asks for one | — |

*Supplies tab (HM-03-2)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item / quantity used | Number | O | Linen and amenity items from HKS-09 standard; pre-filled with the standard quantity | Standard |

*Room info tab (HM-03-3)*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room info | Display | A | Arrival / departure, pax, VIP, preferences, extra bed, room condition, open work orders | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Start | Status In progress; room status Under cleaning; timer starts (blocked if another room is In progress) | stays on screen (show after-state) |
| Pause / DND / Refused | Opens HM-P01 Pause / DND / Refused | HM-P01 |
| Minibar | Opens HM-P03 Minibar Count | HM-P03 |
| Laundry | Opens HM-P04 Laundry Pickup | HM-P04 |
| Found item | Opens HM-P05 Found Item | HM-P05 |
| Repair | Opens HM-P02 Report Issue | HM-P02 |
| Supplies used | Opens HM-P06 Linen & Amenities Used | HM-P06 |
| Finish | Checks mandatory steps; status Done; room status Vacant Clean / Occupied Clean; room goes to the inspection queue (HK-08); returns to HM-02 | HK-08, HM-02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HM-03-1 | Steps tab | Tab | Cleaning steps checklist |
| HM-03-2 | Supplies tab | Tab | Linen and amenities used |
| HM-03-3 | Room info tab | Tab | Guest and room details for the attendant |
| HM-P01 | Pause / DND / Refused | Pop-up | Record why the room cannot be done now |
| HM-P02 | Report Issue | Pop-up | Report a repair with photo |
| HM-P03 | Minibar Count | Pop-up | Record minibar consumption |
| HM-P04 | Laundry Pickup | Pop-up | Record guest laundry collected |
| HM-P05 | Found Item | Pop-up | Record a found item |
| HM-P06 | Linen & Amenities Used | Pop-up | Record supplies used |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Task, room, steps (HKS-13), standards (HKS-09) |
| Writes | Task status and times, step ticks, supplies, room status |
| Sends to | HK-02, HK-08, MB, LA, LF, MT, LN |

**Pop-up HM-P01 – Pause / DND / Refused** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`; also opened from HM-02). Record why a room cannot be cleaned now.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reason | Radio | M | DND sign, Guest in room – come later, Service later at time, Refused service, Green choice card, Guest sleeping | — |
| Service later time | Time | C | For Service later | — |
| Refused reason | Dropdown | C | HKS-11 refused reasons | — |
| Photo of DND sign | Photo | O | Evidence (setting) | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Task Paused / Refused / Skipped; flag shown on HK-02 and HK-12; reminder set for the next try | HK-02, HK-12 |
| Cancel | Back to HM-03 | HM-03 |

**Pop-up HM-P02 – Report Issue** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`; also opened from HM-06, HM-08, HM-13). Report a repair need with photo.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Location | Display / Scan | M | Current room or area QR | Current room |
| Category | Icon grid | M | Electrical, Plumbing, AC, TV / Wi-Fi, Furniture, Door / lock, Pest, Other | — |
| What is wrong | Dropdown + Voice / Text | M | Problem codes; voice note allowed | — |
| Photo | Photo | O | Up to 3 | — |
| Urgent | Toggle | O | — | Off |
| Can the room be used? | Radio | M | Yes, No | Yes |

| Button | What happens | Goes to |
|---|---|---|
| Send | Creates the work order in Engineering (MT-03); room flagged on HK-02; if “No”, the supervisor is asked to set OOO / OOS (HK-P10) | MT-03, HK-02, HK-P10 |
| Cancel | Back without sending | closes / returns to the page with after-state |

**Pop-up HM-P03 – Minibar Count** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`). Record what the guest took from the minibar.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Items | Grid | A | Items of the room's minibar layout (MBS) with par quantity and pictures | MBS |
| Quantity consumed | Stepper | O | 0 to par | 0 |
| Expired item swapped | Stepper | O | Separate from consumption; not charged | 0 |
| Nothing consumed | Button | — | Records a zero check | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Sends consumption to MB-P01 data; posts to the folio after the grace period (MB-X01); replenishment line created | MB-P01, MB-X01 |
| Cancel | Back without saving | closes / returns to the page with after-state |

**Pop-up HM-P04 – Laundry Pickup** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`). Record a guest laundry bag collected from the room.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Bag tag no. | Scan / Text | M | Pre-printed tag barcode | — |
| Laundry list filled by guest | Radio | M | Yes (photo the list), No (items counted by attendant) | Yes |
| Photo of list / bag | Photo | M | — | — |
| Pieces | Number | M | Count of pieces | — |
| Service | Radio | M | Regular, Express, Pressing only, Dry clean | Regular |
| Special instructions | Text | O | — | — |

| Button | What happens | Goes to |
|---|---|---|
| Send | Creates the guest laundry order in Laundry (LA-P01 data) with status Picked up | LA-P01 |
| Cancel | Back without saving | closes / returns to the page with after-state |

**Pop-up HM-P05 – Found Item** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`; also opened from HM-02, HM-06, HM-13). Record an item left behind.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Where found | Display / Lookup | M | Room or area | Current room |
| Category | Icon grid | M | LFS categories (electronics, documents, jewellery, cash, clothing, perishable, other) | — |
| Description | Text / Voice | M | Colour, brand, marks | — |
| Photo | Photo | M | At least one | — |
| Valuable | Toggle | A | From category; valuables must be handed to the supervisor at once | From category |
| Tag no. | Scan | O | Pre-printed LF tag | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Creates the found item in Lost & Found (status Found – with finder); supervisor alerted for valuables | closes / returns to the page with after-state |
| Cancel | Back without saving | closes / returns to the page with after-state |

**Pop-up HM-P06 – Linen & Amenities Used** (build as a `:target` modal inside `housekeeping-mobile-app/hm-03-room-task.html`). Record linen changed and amenities placed.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Item lines | Stepper | O | Items of the room standard with standard quantity pre-filled | Standard |
| Damaged / stained linen | Stepper | O | Pieces sent for rewash or discard check | 0 |

| Button | What happens | Goes to |
|---|---|---|
| Save | Saves supplies on the task; pantry stock reduced in Linen & Amenities (LN) | closes / returns to the page with after-state |
| Cancel | Back without saving | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HM-03. Record evidence. Mark Done. Only then start the next screen.**

##### HM-04 – Occupancy Check
- **File:** `housekeeping-mobile-app/hm-04-occupancy-check.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › Occupancy Check  ·  **Mobile-first**
- **Purpose:** Room-by-room check of what is really in the room, used to find discrepancies with the front desk.
- **Used by:** Room Attendant, Floor Supervisor
- **Opened from:** Menu: Occupancy Check
- **Leads to:** HK-X04, HK-10
- **Specification:** Functional Specification section 5 › HM-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Check time | Display | A | Check times from HKS-14 (e.g. 11:00, 17:00) | — |
| Room | Display | A | Rooms of the attendant's section in order | — |
| Found | Radio | M | Vacant, Occupied – guest seen, Occupied – luggage only, Occupied – no luggage (scanty), DND (not checked) | — |
| Persons seen | Number | O | — | — |
| Note | Text | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Submit check | Sends the results; HK-X04 Discrepancy detector creates differences in HK-10 | HK-X04, HK-10 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Check time; Room |
| Writes | HK occupancy check |
| Sends to | HK-10 |

➡ **Run the Screen Gate (A5) for HM-04. Record evidence. Mark Done. Only then start the next screen.**

##### HM-05 – Requests
- **File:** `housekeeping-mobile-app/hm-05-requests.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › Requests  ·  **Mobile-first**
- **Purpose:** Housekeeping requests assigned to me or open in my section; accept and deliver.
- **Used by:** Room Attendant, Houseman, Floor Supervisor
- **Opened from:** Menu: Requests; HM-10
- **Leads to:** FD-X02
- **Specification:** Functional Specification section 5 › HM-05 – build every line.

*Request card*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room / item / quantity | Display | A | — | — |
| Due in | Display | A | Minutes left; red when overdue | — |
| Status | Display | A | Open, Assigned, In progress, Delivered | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Accept | Assigns the request to me; status In progress | stays on screen (show after-state) |
| Delivered | Status Delivered with time; chargeable items post to the folio (FD-X02) | FD-X02 |
| Cannot deliver | Returns it to the supervisor with reason (out of stock, guest not in room) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room / item / quantity; Due in; Status |
| Writes | Request status |
| Sends to | HK-17, FD-11 |

➡ **Run the Screen Gate (A5) for HM-05. Record evidence. Mark Done. Only then start the next screen.**

##### HM-06 – PA Tasks
- **File:** `housekeeping-mobile-app/hm-06-pa-tasks.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › PA Tasks  ·  **Mobile-first**
- **Purpose:** Public area tasks of the shift; scan the area QR to open and complete a task.
- **Used by:** Public Area Attendant
- **Opened from:** Menu: PA Tasks
- **Leads to:** HM-P02, HM-P05
- **Specification:** Functional Specification section 5 › HM-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Task card | Display | A | Area, task, due time, status (Due, Done, Late) | — |
| Area QR scan | Scan | C | Required when set for the area | — |
| Checklist | Checkbox | O | Area checklist (HKS-08 PA) | — |
| Photo | Photo | C | When the area requires a photo | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Scan area | Opens the due task of that area | stays on screen (show after-state) |
| Done | Records completion time, photo and checklist | stays on screen (show after-state) |
| Report issue | Opens HM-P02 Report Issue for the area | HM-P02 |
| Found item | Opens HM-P05 Found Item for the area | HM-P05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Task card |
| Writes | PA task completion |
| Sends to | HK-15 |

➡ **Run the Screen Gate (A5) for HM-06. Record evidence. Mark Done. Only then start the next screen.**

##### HM-07 – Inspection Queue (Supervisor)
- **File:** `housekeeping-mobile-app/hm-07-inspection-queue-supervisor.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › Inspections  ·  **Mobile-first**
- **Purpose:** Rooms finished and waiting for my inspection, arrivals first.
- **Used by:** Floor Supervisor
- **Opened from:** Menu: Inspections
- **Leads to:** HM-08
- **Specification:** Functional Specification section 5 › HM-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room card | Display | A | Room, attendant, finished at, minutes waiting, arrival / VIP / queue flags, inspection type | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Inspect | Opens HM-08 Inspect Room | HM-08 |
| Release without inspection | Sets Inspected with reason (permission) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room card |
| Writes | Nothing (view only) |
| Sends to | HM-08 |

➡ **Run the Screen Gate (A5) for HM-07. Record evidence. Mark Done. Only then start the next screen.**

##### HM-08 – Inspect Room
- **File:** `housekeeping-mobile-app/hm-08-inspect-room.html`
- **Type:** Mobile  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** The inspection checklist on the phone; same rules and data as HK-09.
- **Used by:** Floor Supervisor
- **Opened from:** HM-07, HM-10
- **Leads to:** HK-X05, HK-P07, HM-P02
- **Specification:** Functional Specification section 5 › HM-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Checklist items | Pass / Fail / N.A. | M | From HKS-08; photo required on critical fail | — |
| Score / result | Display | A | Calculated as in HK-09 | — |
| Comment | Text / Voice | O | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Release | Room Vacant Inspected; front desk alerted if a guest is waiting (HK-X05) | HK-X05 |
| Send back | Rework to the attendant with failed items and photos (HK-P07 data) | HK-P07 |
| Report issue | Opens HM-P02 Report Issue | HM-P02 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Score / result |
| Writes | Inspection |
| Sends to | HK-09 records, FD |

➡ **Run the Screen Gate (A5) for HM-08. Record evidence. Mark Done. Only then start the next screen.**

##### HM-09 – Team Progress (Supervisor)
- **File:** `housekeeping-mobile-app/hm-09-team-progress-supervisor.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – Housekeeping Mobile App › Team  ·  **Mobile-first**
- **Purpose:** Live progress of my attendants: rooms done, current room, time on room, late flags.
- **Used by:** Floor Supervisor
- **Opened from:** Menu: Team
- **Leads to:** HK-P18, HM-P07
- **Specification:** Functional Specification section 5 › HM-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Attendant row | Display | A | Name, rooms done / total, current room and minutes, late flag, DND count | — |
| Section totals | Display | A | Dirty, cleaning, clean, inspected | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap attendant | Shows the attendant's list; move a room to another attendant (HK-P18 data) | HK-P18 |
| Rush room | Sets Rush on a room | stays on screen (show after-state) |
| Change room status | Opens HM-P07 Change Status | HM-P07 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| HM-P07 | Change Status | Pop-up | Change the status of a room from the phone |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Attendant row; Section totals |
| Writes | Nothing (view only) |
| Sends to | HK-P18, HM-P07 |

**Pop-up HM-P07 – Change Status** (build as a `:target` modal inside `housekeeping-mobile-app/hm-09-team-progress-supervisor.html`). Change a room's status from the phone.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Lookup / Scan | M | — | — |
| New status | Radio | M | Allowed statuses (HK BR-03) | — |
| Reason | Dropdown | C | When moving backwards | — |

| Button | What happens | Goes to |
|---|---|---|
| Save | Same as HK-P01 Change Room Status | HK-P01 |
| Cancel | Closes without change | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for HM-09. Record evidence. Mark Done. Only then start the next screen.**

##### HM-10 – Alerts
- **File:** `housekeeping-mobile-app/hm-10-alerts.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › Alerts  ·  **Mobile-first**
- **Purpose:** Notifications for me: new rooms, rush, rework, requests, messages from the supervisor, escalations.
- **Used by:** All app users
- **Opened from:** Menu: Alerts
- **Leads to:** HM-03, HM-05, HM-08
- **Specification:** Functional Specification section 5 › HM-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alert | Display | A | Type, room, text, time, read / unread | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Tap alert | Opens the related screen (HM-03, HM-05, HM-08) | HM-03, HM-05, HM-08 |
| Mark all read | Marks all as read | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Alert |
| Writes | Nothing (view only) |
| Sends to | HM-03, HM-05, HM-08 |

➡ **Run the Screen Gate (A5) for HM-10. Record evidence. Mark Done. Only then start the next screen.**

##### HM-11 – End Shift
- **File:** `housekeeping-mobile-app/hm-11-end-shift.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – Housekeeping Mobile App › Me  ·  **Mobile-first**
- **Purpose:** Close the shift: summary of work, keys returned, rooms not done handed back, note for handover.
- **Used by:** All app users
- **Opened from:** Menu: Me; HM-14
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HM-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Summary | Display | A | Rooms done, credits, minutes, DND / refused rooms, requests delivered | — |
| Rooms not done | Display | A | Returned to the supervisor for the next shift | — |
| Keys returned | Scan | C | All keys taken must be returned (HK BR-16) | — |
| Handover note | Text | O | Goes to HK-19 Log Book | — |
| Waiting actions | Display | A | Must be zero (sync) before ending | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| End shift | Records shift end, key return and note; signs out | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Summary; Rooms not done; Waiting actions |
| Writes | Shift end, key return, log entry |
| Sends to | HK-22, HK-19 |

➡ **Run the Screen Gate (A5) for HM-11. Record evidence. Mark Done. Only then start the next screen.**

##### HM-12 – Turndown List
- **File:** `housekeeping-mobile-app/hm-12-turndown-list.html`
- **Type:** Mobile list  ·  **In sidebar:** Yes – Housekeeping Mobile App › Turndown  ·  **Mobile-first**
- **Purpose:** Evening turndown rooms with amenity and status.
- **Used by:** Turndown Attendant
- **Opened from:** Menu: Turndown
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HM-12 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room card | Display | A | Room, VIP, amenity, window, status | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Done | Marks the room turned down with time | stays on screen (show after-state) |
| DND / Refused | Records the reason | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Room card |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HM-12. Record evidence. Mark Done. Only then start the next screen.**

##### HM-13 – Room Lookup
- **File:** `housekeeping-mobile-app/hm-13-room-lookup.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – Housekeeping Mobile App › Room Lookup  ·  **Mobile-first**
- **Purpose:** Status of any room, by number or scan.
- **Used by:** All app users
- **Opened from:** Menu: Room Lookup
- **Leads to:** HM-P02, HM-P05
- **Specification:** Functional Specification section 5 › HM-13 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room | Text / Scan | M | — | — |
| Shows | Display | A | Status, attendant, flags, open work orders, room condition | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Report issue | Opens HM-P02 Report Issue | HM-P02 |
| Found item | Opens HM-P05 Found Item | HM-P05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Shows |
| Writes | Saves: Room |
| Sends to | HM-P02, HM-P05 |

➡ **Run the Screen Gate (A5) for HM-13. Record evidence. Mark Done. Only then start the next screen.**

##### HM-14 – My Performance
- **File:** `housekeeping-mobile-app/hm-14-my-performance.html`
- **Type:** Mobile  ·  **In sidebar:** Yes – Housekeeping Mobile App › Me  ·  **Mobile-first**
- **Purpose:** The attendant's own figures for the week and month.
- **Used by:** Room Attendant
- **Opened from:** Menu: Me
- **Leads to:** HM-15, HM-11
- **Specification:** Functional Specification section 5 › HM-14 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Figures | Display | A | Rooms, credits, average minutes, inspection score, rework count, requests on time | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Settings | Opens HM-15 Settings & Sync | HM-15 |
| End shift | Opens HM-11 End Shift | HM-11 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Figures |
| Writes | Nothing (view only) |
| Sends to | HM-15, HM-11 |

➡ **Run the Screen Gate (A5) for HM-14. Record evidence. Mark Done. Only then start the next screen.**

##### HM-15 – Settings & Sync
- **File:** `housekeeping-mobile-app/hm-15-settings-and-sync.html`
- **Type:** Mobile  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Language, sync status and help.
- **Used by:** All app users
- **Opened from:** HM-14
- **Leads to:** —
- **Specification:** Functional Specification section 5 › HM-15 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Language | Dropdown | M | English, Malayalam, Hindi | Profile |
| Sync status | Display | A | Last sync, actions waiting, settings version | — |
| Text size | Dropdown | O | Normal, Large | Normal |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Sync now | Sends waiting actions and downloads changes | stays on screen (show after-state) |
| Sign out | Signs out (blocked while a room is In progress) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Sync status |
| Writes | Saves: Language; Text size |
| Sends to | — |

➡ **Run the Screen Gate (A5) for HM-15. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Attendant's shift on the phone** – screen path: HM-01 → HM-02 → HM-03 → HM-P01…HM-P06 → HM-04 → HM-05 → HM-11
1. The attendant signs in on a registered phone, confirms the shift and scans the keys taken (HM-01).
2. My Rooms (HM-02) shows the published rooms in order; rush rooms jump to the top with a sound.
3. For each room: Start (HM-03), follow the steps, record minibar, laundry, found items, repairs and supplies, Finish.
4. DND or refused rooms are recorded (HM-P01) and retried at the reminder time.
5. Requests appear in HM-05; the attendant accepts and delivers them.
6. At the occupancy check time the attendant fills HM-04.
7. At the end of the shift HM-11 shows the summary; keys are returned and the shift is closed.

**F2. Supervisor inspection on the phone** – screen path: HM-07 → HM-08 → HK-X05 / HK-P07
1. Finished rooms appear in HM-07, arrivals and VIPs first.
2. The supervisor opens HM-08, marks each item and takes photos of failures.
3. Release makes the room Inspected and alerts the front desk if a guest is waiting; Send back returns it to the attendant.

**F3. Working offline** – screen path: HM-X01 → HK-02
1. When the phone loses Wi-Fi, the sync indicator turns amber and actions are stored on the phone (HM-X01).
2. The attendant continues normally; times are the real times of the actions.
3. When the connection returns, actions are sent in order; conflicts (e.g. supervisor changed the room meanwhile) are shown to the supervisor to settle.
4. If the phone stays offline longer than the HKS-14 limit, the supervisor is alerted.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Room task on the phone*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Not started | On my list | Publish | In progress, Paused |
| In progress | Started (timer running) | Attendant | Done, Paused |
| Paused | DND / guest in / later | Attendant | In progress, Refused service |
| Done | Finished; waiting for inspection | Attendant | Inspected, Failed – rework |
| Failed – rework | Sent back by supervisor | Supervisor | In progress |
| Inspected | Released | Supervisor | — |
| Refused service | Guest refused | Attendant | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| HM-X01 | Offline queue & sync | Every action; connection change | Stores actions with time and order on the phone; sends them when online; shows conflicts (e.g. room already set by someone else) to the supervisor |
| HM-X02 | Push notification service | New rooms, rush, rework, requests, alerts | Sends push to the right devices; falls back to SMS for rush when the phone is offline over 10 minutes (setting) |
| HM-X03 | Device registration | First sign-in on a new device | Registers device ID; admin approval when device policy is hotel devices only |
| HM-X04 | Settings download | Sign-in and every sync | Loads cleaning steps, checklists, item lists and language packs |

Build each output / report as a print-ready page in `housekeeping-mobile-app/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| HM-O01 | Shift summary | Work done in the shift | On phone; copy to HK-19 |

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

1. **`docs/HM_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/HM_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/HM_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/HM_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Housekeeping Mobile App is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/HM_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| HM-01 | Sign-in & Start Shift | Main screen | housekeeping-mobile-app/hm-01-sign-in-and-start-shift.html | Not started |  |
| HM-02 | My Rooms | Main screen | housekeeping-mobile-app/hm-02-my-rooms.html | Not started |  |
| HM-03 | Room Task | Main screen | housekeeping-mobile-app/hm-03-room-task.html | Not started |  |
| HM-03-1 | Steps tab | Sub-screen | housekeeping-mobile-app/hm-03-room-task.html#hm-03-1 | Not started |  |
| HM-03-2 | Supplies tab | Sub-screen | housekeeping-mobile-app/hm-03-room-task.html#hm-03-2 | Not started |  |
| HM-03-3 | Room info tab | Sub-screen | housekeeping-mobile-app/hm-03-room-task.html#hm-03-3 | Not started |  |
| HM-P01 | Pause / DND / Refused | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p01 | Not started |  |
| HM-P02 | Report Issue | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p02 | Not started |  |
| HM-P03 | Minibar Count | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p03 | Not started |  |
| HM-P04 | Laundry Pickup | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p04 | Not started |  |
| HM-P05 | Found Item | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p05 | Not started |  |
| HM-P06 | Linen & Amenities Used | Pop-up | housekeeping-mobile-app/hm-03-room-task.html#hm-p06 | Not started |  |
| HM-04 | Occupancy Check | Main screen | housekeeping-mobile-app/hm-04-occupancy-check.html | Not started |  |
| HM-05 | Requests | Main screen | housekeeping-mobile-app/hm-05-requests.html | Not started |  |
| HM-06 | PA Tasks | Main screen | housekeeping-mobile-app/hm-06-pa-tasks.html | Not started |  |
| HM-07 | Inspection Queue (Supervisor) | Main screen | housekeeping-mobile-app/hm-07-inspection-queue-supervisor.html | Not started |  |
| HM-08 | Inspect Room | Main screen | housekeeping-mobile-app/hm-08-inspect-room.html | Not started |  |
| HM-09 | Team Progress (Supervisor) | Main screen | housekeeping-mobile-app/hm-09-team-progress-supervisor.html | Not started |  |
| HM-P07 | Change Status | Pop-up | housekeeping-mobile-app/hm-09-team-progress-supervisor.html#hm-p07 | Not started |  |
| HM-10 | Alerts | Main screen | housekeeping-mobile-app/hm-10-alerts.html | Not started |  |
| HM-11 | End Shift | Main screen | housekeeping-mobile-app/hm-11-end-shift.html | Not started |  |
| HM-12 | Turndown List | Main screen | housekeeping-mobile-app/hm-12-turndown-list.html | Not started |  |
| HM-13 | Room Lookup | Main screen | housekeeping-mobile-app/hm-13-room-lookup.html | Not started |  |
| HM-14 | My Performance | Main screen | housekeeping-mobile-app/hm-14-my-performance.html | Not started |  |
| HM-15 | Settings & Sync | Main screen | housekeeping-mobile-app/hm-15-settings-and-sync.html | Not started |  |
| HM-X01 | Offline queue & sync | Background process |  | Not started |  |
| HM-X02 | Push notification service | Background process |  | Not started |  |
| HM-X03 | Device registration | Background process |  | Not started |  |
| HM-X04 | Settings download | Background process |  | Not started |  |
| HM-O01 | Shift summary | Output / report | housekeeping-mobile-app/print/hm-o01-shift-summary.html | Not started |  |
