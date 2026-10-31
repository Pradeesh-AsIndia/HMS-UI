# Dashboards & Approvals Module (DA) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `DA-01_Dashboards_and_Approvals_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `DA-02_Dashboards_and_Approvals_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `DA-03_Dashboards_and_Approvals_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - The three documents of **Dashboards & Approvals Setup (DAS)** – its settings (build that prompt first)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **Dashboards & Approvals Module** – 9 main screens, 0 sub-screens (tabs / steps / panels), 0 pop-up windows, and static result states for 5 background processes and 5 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The Dashboards & Approvals module: the GM's and department heads' live dashboards, the single approvals inbox for every module (rates, discounts, refunds, allowances, write-offs, purchase requisitions and orders, payments, out-of-order rooms, overbooking, setup changes), approval decisions on web and mobile with delegation and escalation, exception alerts, KPI targets and scorecards, and the daily management briefing.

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
4. Create **`docs/DA_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/DA_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “Dashboards & Approvals Module build – HTML + CSS only, follow docs/DA_BUILD_INSTRUCTIONS.md and docs/DA_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/DA_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: ApprovalRequest / ApprovalStep / Delegation / Alert / KPITarget – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/DA_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `dashboards-and-approvals/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="DA-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="da-p01" data-code="DA-P01">`, opened by `href="#da-p01"` (or from another page `page.html#da-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B5. Mobile screens.** Screens marked *Mobile* are built mobile-first at 360–430 px wide: single column, bottom navigation bar, large touch targets (min 44×44 px), sticky primary action at the bottom, big readable text, no hover-only actions, swipe actions shown as visible buttons. They must still look correct on a tablet. Put them in `dashboards-and-approvals/mobile/` and link them from a “Phone view” entry in the module menu so the client can demo them in Chrome device mode.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| My Dashboard | DA-01 | Role dashboard |
| GM Dashboard | DA-02 | Whole-hotel view |
| Approvals | DA-03 | Inbox; DA-04 detail |
| Alerts | DA-05 | Exceptions |
| Scorecards | DA-06 | KPI targets vs actual |
| Delegation | DA-07 | Delegate approvals |
| Briefing | DA-08 | Daily briefing |
| Reports | DA-09 | Approval reports |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All modules | Send approval requests (RS-20, FD allowances / refunds, PR-04, FN-06, HK-P10 OOO, RV-06 rates, BQ discounts, LA claims, MB reversals, setup changes) and alert events. |
| Analytics & Reports (AN) | Drill-down reports behind widgets. |
| MIS & Budgeting (MS) | Budgets for KPI targets. |
| Owner App (OW) | Mobile dashboard and approvals for the owner. |
| Dashboards & Approvals Setup (DAS) | Widgets, KPI targets, alert rules, escalation, delegation. |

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

##### DA-01 – My Dashboard
- **File:** `dashboards-and-approvals/da-01-my-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Dashboards & Approvals › My Dashboard
- **Purpose:** Dashboard for the signed-in user's role, with widgets chosen in DAS.
- **Used by:** All managers
- **Opened from:** Menu: My Dashboard
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-01 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Widgets | Display | A | KPI tiles, charts, lists per role (e.g. Executive Housekeeper: rooms ready, inspection score; Chief Engineer: open work orders, SLA; F&B: covers, average check, food cost) | DAS-02 |
| Date / period | Dropdown | O | Today, MTD, YTD, custom | Today |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Click widget | Opens the module screen or AN report behind it | stays on screen (show after-state) |
| Personalise | Re-order / hide widgets (within role) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Widgets |
| Writes | Saves: Date / period |
| Sends to | — |

➡ **Run the Screen Gate (A5) for DA-01. Record evidence. Mark Done. Only then start the next screen.**

##### DA-02 – GM Dashboard
- **File:** `dashboards-and-approvals/da-02-gm-dashboard.html`
- **Type:** Dashboard  ·  **In sidebar:** Yes – Dashboards & Approvals › GM Dashboard
- **Purpose:** Whole-hotel live view for the GM.
- **Used by:** GM, Resident Manager, Owner (view)
- **Opened from:** Menu: GM Dashboard
- **Leads to:** DA-03, DA-05
- **Specification:** Functional Specification section 5 › DA-02 – build every line.

*Rooms*

| Item | What it shows / does |
|---|---|
| Today | Occupancy, arrivals / departures, in-house, rooms ready, OOO, VIPs, ADR, RevPAR |
| Forward | OTB next 7 / 30 days vs budget and last year |

*Revenue*

| Item | What it shows / does |
|---|---|
| Yesterday / MTD | Rooms, F&B, banquets, other; vs budget and LY |

*Money*

| Item | What it shows / does |
|---|---|
| Collections today / MTD | By mode |
| Outstanding | City ledger over 60 days, high guest balances |
| Cash position | Bank and cash balances |

*Operations*

| Item | What it shows / does |
|---|---|
| Guest requests and complaints | Open, overdue |
| Housekeeping | Rooms clean / inspected, DND over limit |
| Engineering | Open work orders by priority, rooms OOO |
| F&B | Covers, average check, food cost % MTD |

*People*

| Item | What it shows / does |
|---|---|
| Staff present / absent | By department |

*Guest satisfaction*

| Item | What it shows / does |
|---|---|
| Reviews and feedback | Average score, new reviews (from guest communication / review sources) |

*Approvals and alerts*

| Item | What it shows / does |
|---|---|
| Pending approvals | Count by module |
| Alerts | Latest exceptions |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Click tile | Drill-down to the module or report | stays on screen (show after-state) |
| Approvals | Opens DA-03 Approvals Inbox | DA-03 |
| Alerts | Opens DA-05 Alerts | DA-05 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Today; Forward; Yesterday / MTD; Collections today / MTD; Outstanding; Cash position; Guest requests and complaints; Housekeeping… |
| Writes | Nothing (view only) |
| Sends to | DA-03, DA-05 |

➡ **Run the Screen Gate (A5) for DA-02. Record evidence. Mark Done. Only then start the next screen.**

##### DA-03 – Approvals Inbox
- **File:** `dashboards-and-approvals/da-03-approvals-inbox.html`
- **Type:** List (Mobile)  ·  **In sidebar:** Yes – Dashboards & Approvals › Approvals  ·  **Mobile-first**
- **Purpose:** Every request waiting for my decision, from all modules.
- **Used by:** All approvers
- **Opened from:** Menu: Approvals; DA-02
- **Leads to:** DA-04
- **Specification:** Functional Specification section 5 › DA-03 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Module / type | Multi-select | O | Rate / discount, Refund / allowance / write-off, Purchase (PR / PO), Payment, OOO / overbooking, Setup change, HR (advance, payroll), Banquet, Other | All |
| Status | Dropdown | O | Waiting for me, Escalated to me, Delegated to me, Decided by me | Waiting for me |

*Request card*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Request | Display | A | Module, type, title (e.g. “Refund ₹12,000 – Res. RES-2026-000145”), requester, amount, reason, age, due by (escalation time) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open | Opens DA-04 Approval Detail | DA-04 |
| Quick approve / reject | One tap on mobile for items marked quick-approvable in DAS | stays on screen (show after-state) |
| Bulk approve | Approve several similar items (permission) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Request |
| Writes | Nothing (view only) |
| Sends to | DA-04 |

➡ **Run the Screen Gate (A5) for DA-03. Record evidence. Mark Done. Only then start the next screen.**

##### DA-04 – Approval Detail
- **File:** `dashboards-and-approvals/da-04-approval-detail.html`
- **Type:** Form (Mobile)  ·  **In sidebar:** No – opened only from buttons / rows / links  ·  **Mobile-first**
- **Purpose:** Full details of one request and the decision.
- **Used by:** Approvers
- **Opened from:** DA-03
- **Leads to:** DA-X01
- **Specification:** Functional Specification section 5 › DA-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Request summary | Display | A | Module, document link, requester, reason, amount, limit exceeded, policy rule triggered | — |
| Context | Display | A | Module-specific: e.g. for a rate override – guest, stay, original rate, new rate, history; for a PO – lines, quotes, budget | — |
| Attachments | Display | A | — | — |
| History | Display | A | Earlier levels and comments | — |
| Decision | Radio | M | Approve, Approve with change (where allowed: reduce amount / quantity), Reject, Send back, Ask question | — |
| Comment | Text | C | Required for reject / send back / change | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Submit decision | Records decision; routes to next level or back to the module (DA-X01); requester notified | DA-X01 |
| Open document | Opens the source screen in its module | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Request summary; Context; Attachments; History |
| Writes | Saves: Decision; Comment |
| Sends to | DA-X01 |

➡ **Run the Screen Gate (A5) for DA-04. Record evidence. Mark Done. Only then start the next screen.**

##### DA-05 – Alerts
- **File:** `dashboards-and-approvals/da-05-alerts.html`
- **Type:** List  ·  **In sidebar:** Yes – Dashboards & Approvals › Alerts
- **Purpose:** Exception alerts from all modules, with acknowledge and follow-up.
- **Used by:** GM, managers
- **Opened from:** Menu: Alerts; DA-02
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alert | Display | A | Time, module, severity (info, warning, critical), text (e.g. “Parity breach on OTA X for 12–14 Nov”, “Cash difference ₹2,300 at FO shift 2”, “VIP room not ready 1 hour before ETA”) | — |
| Status | Display | A | New, Acknowledged, Resolved | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Acknowledge | Marks seen | stays on screen (show after-state) |
| Assign follow-up | Assigns to a person with due time | stays on screen (show after-state) |
| Open source | Opens the module screen | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Alert; Status |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for DA-05. Record evidence. Mark Done. Only then start the next screen.**

##### DA-06 – KPI Scorecards
- **File:** `dashboards-and-approvals/da-06-kpi-scorecards.html`
- **Type:** Report  ·  **In sidebar:** Yes – Dashboards & Approvals › Scorecards
- **Purpose:** Monthly KPI targets against actuals for each department.
- **Used by:** GM, HODs
- **Opened from:** Menu: Scorecards
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department / month | Filters | M | — | Current month |
| KPIs | Display | A | e.g. Rooms: occupancy, ADR, RevPAR, guest score; HK: rooms per attendant, inspection score; Engineering: SLA met %, PM compliance; F&B: food cost %, average check; Finance: debtor days; HR: attrition, overtime hours | — |
| Target / actual / variance / trend | Display | A | Targets from DAS-03 | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Comment | HOD adds explanation for misses | stays on screen (show after-state) |
| Export | PDF / Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: KPIs; Target / actual / variance / trend |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for DA-06. Record evidence. Mark Done. Only then start the next screen.**

##### DA-07 – Delegation
- **File:** `dashboards-and-approvals/da-07-delegation.html`
- **Type:** Form  ·  **In sidebar:** Yes – Dashboards & Approvals › Delegation
- **Purpose:** Delegate my approvals while I am away.
- **Used by:** Approvers
- **Opened from:** Menu: Delegation
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Delegate to | Lookup | M | User with equal or higher role (DAS rules) | — |
| From / to | Date-time | M | — | — |
| Scope | Multi-select | M | All, or selected modules / types | All |
| Notify requesters | Toggle | O | — | On |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Activates delegation; requests route to the delegate during the period | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Delegate to; From / to; Scope; Notify requesters |
| Sends to | — |

➡ **Run the Screen Gate (A5) for DA-07. Record evidence. Mark Done. Only then start the next screen.**

##### DA-08 – Daily Management Briefing
- **File:** `dashboards-and-approvals/da-08-daily-management-briefing.html`
- **Type:** Report  ·  **In sidebar:** Yes – Dashboards & Approvals › Briefing
- **Purpose:** The morning briefing sent to management.
- **Used by:** GM, management team
- **Opened from:** Menu: Briefing
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Content | Display | A | Yesterday's KPIs, today's arrivals / VIPs / groups / events, OOO rooms, open complaints, approvals pending, alerts, weather (optional) | — |
| Recipients / time | Display | A | From DAS-04 | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Send now | Sends the briefing | stays on screen (show after-state) |
| Preview | Shows it | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Content; Recipients / time |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for DA-08. Record evidence. Mark Done. Only then start the next screen.**

##### DA-09 – Approval Reports
- **File:** `dashboards-and-approvals/da-09-approval-reports.html`
- **Type:** Report library  ·  **In sidebar:** Yes – Dashboards & Approvals › Reports
- **Purpose:** Approval analysis.
- **Used by:** GM, Financial Controller, Internal audit
- **Opened from:** Menu: Reports
- **Leads to:** —
- **Specification:** Functional Specification section 5 › DA-09 – build every line.

| Item | What it shows / does |
|---|---|
| Reports | DA-R01 to DA-R04 |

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

➡ **Run the Screen Gate (A5) for DA-09. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. Approval request from any module** – screen path: Module → DA-X01 → DA-03 → DA-04 → DA-X02 → Module
1. A user action exceeds a limit in a module (e.g. a refund above the cashier's limit); the module sends a request with context to DA-X01.
2. DA-X01 finds the approver for the first level (applying delegation) and puts the item in the inbox; the approver gets a push notification.
3. The approver opens DA-04 on web or phone and decides; multi-level requests move to the next level.
4. If not answered in time, DA-X02 escalates to the next level or the duty manager.
5. The final decision returns to the module, which completes or cancels the action; everything is logged.

**F2. Morning management routine** – screen path: DA-X05 → DA-02 → DA-05 → DA-03 → DA-06
1. At the set time DA-X05 sends the briefing (DA-O01).
2. The GM opens DA-02, reviews alerts (DA-05) and clears approvals (DA-03).
3. Department heads review their dashboards (DA-01) and comment on scorecard misses monthly (DA-06).

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*Approval request*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Waiting | In an approver's inbox | DA-X01 | Approved (level), Rejected, Sent back, Escalated |
| Escalated | Time limit passed; moved up | DA-X02 | Approved, Rejected |
| Sent back | Returned to requester for change | Approver | Waiting (resubmitted), Cancelled |
| Approved | Final level approved | Approver | — |
| Rejected | Declined | Approver | — |
| Cancelled | Withdrawn | Requester | — |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| DA-X01 | Approval router | Request from any module | Finds approvers from the module's rule (value / type / department), applies delegation, creates inbox items, routes level by level, returns the decision to the module |
| DA-X02 | Escalation timer | Every 5 minutes | Escalates unanswered requests to the next level / duty manager after the set time |
| DA-X03 | Alert engine | Module events | Evaluates DAS alert rules; creates alerts and notifications |
| DA-X04 | Dashboard aggregator | Every 5 minutes / on event | Refreshes widget figures |
| DA-X05 | Briefing sender | Daily time | Builds and sends the management briefing |

Build each output / report as a print-ready page in `dashboards-and-approvals/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| DA-O01 | Management briefing | Daily summary | Email / WhatsApp / PDF |
| DA-R01 | Approval register | All requests with decisions, approvers, times | Period, module |
| DA-R02 | Approval turnaround | Average time per level and approver | Period |
| DA-R03 | Overrides and exceptions | Discounts, refunds, write-offs, comps by approver | Period |
| DA-R04 | Alerts summary | Alerts by type and resolution time | Period |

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

1. **`docs/DA_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/DA_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/DA_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/DA_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The Dashboards & Approvals Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/DA_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| DA-01 | My Dashboard | Main screen | dashboards-and-approvals/da-01-my-dashboard.html | Not started |  |
| DA-02 | GM Dashboard | Main screen | dashboards-and-approvals/da-02-gm-dashboard.html | Not started |  |
| DA-03 | Approvals Inbox | Main screen | dashboards-and-approvals/da-03-approvals-inbox.html | Not started |  |
| DA-04 | Approval Detail | Main screen | dashboards-and-approvals/da-04-approval-detail.html | Not started |  |
| DA-05 | Alerts | Main screen | dashboards-and-approvals/da-05-alerts.html | Not started |  |
| DA-06 | KPI Scorecards | Main screen | dashboards-and-approvals/da-06-kpi-scorecards.html | Not started |  |
| DA-07 | Delegation | Main screen | dashboards-and-approvals/da-07-delegation.html | Not started |  |
| DA-08 | Daily Management Briefing | Main screen | dashboards-and-approvals/da-08-daily-management-briefing.html | Not started |  |
| DA-09 | Approval Reports | Main screen | dashboards-and-approvals/da-09-approval-reports.html | Not started |  |
| DA-X01 | Approval router | Background process |  | Not started |  |
| DA-X02 | Escalation timer | Background process |  | Not started |  |
| DA-X03 | Alert engine | Background process |  | Not started |  |
| DA-X04 | Dashboard aggregator | Background process |  | Not started |  |
| DA-X05 | Briefing sender | Background process |  | Not started |  |
| DA-O01 | Management briefing | Output / report | dashboards-and-approvals/print/da-o01-management-briefing.html | Not started |  |
| DA-R01 | Approval register | Output / report | dashboards-and-approvals/print/da-r01-approval-register.html | Not started |  |
| DA-R02 | Approval turnaround | Output / report | dashboards-and-approvals/print/da-r02-approval-turnaround.html | Not started |  |
| DA-R03 | Overrides and exceptions | Output / report | dashboards-and-approvals/print/da-r03-overrides-and-exceptions.html | Not started |  |
| DA-R04 | Alerts summary | Output / report | dashboards-and-approvals/print/da-r04-alerts-summary.html | Not started |  |
