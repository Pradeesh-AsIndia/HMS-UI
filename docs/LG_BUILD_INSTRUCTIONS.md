# User & Access Management Module (LG) – Build Instructions for Claude Code (HTML + CSS only, front-end prototype)

> **How to use:** open the existing hotel PMS project folder in VS Code (the one that already has the Reservation, Reservation Setup, Front Desk Setup and Front Desk screens), start Claude Code, attach this file and say **“Follow this file exactly, from Part A.”**
> Put these documents in `docs/` first (they are the source of truth for every field, rule and flow):
> - `LG-01_User_and_Access_Management_Module_Functional_Specification.pdf` – fields, displayed information, buttons, rules, workflows, data model
> - `LG-02_User_and_Access_Management_Module_Screen_Inventory_and_Flows.pdf` – screen flow, action flow per screen, workflows, data flow
> - `LG-03_User_and_Access_Management_Module_GM_Approval.pdf` – the hotel's approved rules, limits and wording (use its approved values in demo data)
> - Earlier project documents already in `docs/` (Reservation and Front Desk specifications, screen inventory, walkthrough, build trackers)

**What you build:** the **User & Access Management Module** – 11 main screens, 0 sub-screens (tabs / steps / panels), 2 pop-up windows, and static result states for 5 background processes and 7 outputs and reports. Front-end only: **HTML and CSS, no JavaScript, no backend.**

**What the module does:** The User & Access Management module of Super Admin: user accounts for staff, managers, owners, auditors, vendors' support staff and integrations; roles and the permission matrix across all modules; property and department scope; approval and discount limits per role (central view of every module's limits); password and login policy with OTP / two-factor and mobile PIN; device registration; active sessions and forced log-out; user activity and login history; and periodic access reviews.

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
4. Create **`docs/LG_BUILD_TRACKER.md`** from Part J (one row per code, status `Not started`) with sections *Open links*, *Pending workflows*, *Decisions*, *Design issues*. If the session ends, re-read it plus `CLAUDE.md` and the feedback rules, and continue from the first item that is not `Done`.
5. Save this file as `docs/LG_BUILD_INSTRUCTIONS.md` and add one line to `CLAUDE.md`: “User & Access Management Module build – HTML + CSS only, follow docs/LG_BUILD_INSTRUCTIONS.md and docs/LG_BUILD_TRACKER.md”.
6. Ask the user to start VS Code **Live Server** and check Chrome control (`/chrome`). If it is not connected, tell the user once how to connect it and use the headless checks in A4 meanwhile.

### A2. Demo data – one consistent story
Without JavaScript, data flow is shown by the **same records appearing consistently on every screen**. Before building, write **`docs/LG_DEMO_DATA.md`** using the hotel, room types, rooms, guests, staff, business date and amounts already used by the existing screens (reuse them; add new ones only where needed). It must define with exact values:
- Records of every main data entity of this module: User / Role / Permission / LimitValue / Device / Session / AccessReview – enough rows to fill every list (at least 8–12 rows per list, covering **every status** of each lifecycle in specification section 4).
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
  5. demo values match `docs/LG_DEMO_DATA.md`;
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

**B1. Files.** One page per main screen in `user-and-access-management/` named `<code>-<name>.html` (see each card). Each tab or step that is linked from elsewhere is its own page sharing the same header (looks like one screen with tabs). `<body data-code="LG-01">`; every tab / step / modal / print page carries its own `data-code`. Reuse the existing CSS; add only `css/pages/<code>.css` when needed, built from existing tokens.

**B2. Navigation and actions.** Navigation = `<a class="btn …" href="…">`. Actions = `<form action="next.html#done" method="get">` + `<button type="submit">`. Use native validation (`required`, `pattern`, `min`, `max`, `maxlength`, `type=email|tel|date|time|number`) and style errors with `:user-invalid`, with the rule as help text under the field. The success toast on the destination is an element `id="done"` (or a specific id) shown with `:target`. Two different outcomes = two submit buttons with `formaction`. Row click = the main cell is an `<a>`; row action buttons are separate links.

**B3. Pop-ups, menus, tabs, accordions.** Pop-ups (`-Pnn` codes) are `:target` modals inside the page: `<section class="modal" id="lg-p01" data-code="LG-P01">`, opened by `href="#lg-p01"` (or from another page `page.html#lg-p01`), closed with `href="#"`. Pop-ups used on several pages keep one canonical copy in `partials/modals/<code>.html`, stamped into each page by the `tools/` script. Dropdown menus: the Popover API (`popovertarget`). Local tabs: radio + `:has()` / `:checked`; linked tabs and steps: separate pages. Collapsible sections: `<details><summary>`. Conditional fields: `:has()` on the controlling radio / select / checkbox.

**B4. Lists, boards, calendars.** Filters are GET forms to the same page showing the filtered demo state. Boards, calendars and grids use CSS grid; tiles and cells are links. Status = colour + icon + label from the design system. Print outputs are separate print-ready pages with `@media print`; the Print button links to them.

**B6. Things that need a backend or JavaScript – show the static equivalent.** Calculations (totals, tax, credits, variances, scores, countdowns): show correct pre-computed demo values marked as calculated. Devices (scanner, camera, signature, card machine, biometric, QR / NFC): show the pop-up with a captured sample and a “Captured” state. Live updates, timers, escalations, notifications, messages sent, background processes (Part G): show the resulting state (badges, alerts, logs, toasts, “after” pages) from the demo story. Drag and drop: show “Move to…” / “Assign to…” buttons or a select on each item that submit to the after-state page, plus a visible drag handle for the look. Permissions: show the main role's view; disabled buttons carry a visible reason (“Needs Executive Housekeeper approval”) and lead to the approval request.

## Part C – Navigation and connection to the existing app

**C1. Sidebar.** Add one sidebar group for this module containing **only the entry screens** below (everything else opens from buttons, rows and links). Keep the sidebar identical on every page (stamp it with the existing `tools/` shell script).

| Menu item | Screen | Also reachable inside it |
|---|---|---|
| Super Admin Home | LG-01 | All admin areas |
| Users | LG-02 | Users; LG-03 user form |
| Roles | LG-04 | Roles; LG-05 permission matrix |
| Limits | LG-06 | Limits by role |
| Login Policy | LG-07 | Passwords, OTP, SSO |
| Devices | LG-08 | Registered devices |
| Sessions | LG-09 | Active sessions |
| Access Review | LG-10 | Reviews and conflicts |
| Activity | LG-11 | Login and activity history |

**C2. Top bar.** Keep the existing top bar (global search, + New, notifications, help, user menu). Add the module's most common create action to **+ New** where the specification lists one.

**C3. Links to other modules.** These screens of other modules are linked from (or link into) this module. If the other module is already built, connect the real page (and add the reverse button there if the specification lists it). If not built yet, link to a “Coming next” page with the code and name and list it under *Open links*:

| Other module's screen | Connected to these screens here |
|---|---|
| AD-01 | LG-01 |
| AD-08 | LG-01 |
| DA-03 | LG-03 |
| IN-01 | LG-01 |
| SY-01 | LG-01 |

**C4. Related modules (data shared)**

| Module | What is shared |
|---|---|
| All modules | Read roles, permissions, limits and scope on every action. |
| HR & Payroll (HR) | Joiners create user requests; exits deactivate users (HR-X06). |
| Dashboards & Approvals (DA) | Approval limits used for routing. |
| System & Audit (SY) | Stores login and activity logs. |
| Earlier documents | RS-22 (Users, roles), FDS-22 (Front Desk roles and limits) now link to LG. |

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

##### LG-01 – Super Admin Home
- **File:** `user-and-access-management/lg-01-super-admin-home.html`
- **Type:** Hub  ·  **In sidebar:** Yes – User & Access Management › Super Admin Home
- **Purpose:** Entry to all administration: users and access, properties, integrations, system and audit.
- **Used by:** Super Administrator, User Administrator
- **Opened from:** Menu: Super Admin Home
- **Leads to:** LG-02, AD-01, IN-01, SY-01, AD-08
- **Specification:** Functional Specification section 5 › LG-01 – build every line.

| Item | What it shows / does |
|---|---|
| Cards | Users & Access (LG), Property Administration (AD), Integrations (IN), System & Audit (SY) with health indicators: users locked, failed logins today, integrations down, backups, licence |
| Setup status | Go-live checklist across modules (setup homes: RSS, FDS, HKS…) |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Open card | Opens LG-02, AD-01, IN-01 or SY-01 | LG-02, AD-01, IN-01, SY-01 |
| Go-live checklist | Opens AD-08 Go-live Checklist | AD-08 |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Cards; Setup status |
| Writes | Nothing (view only) |
| Sends to | LG-02, AD-01, IN-01, SY-01, AD-08 |

➡ **Run the Screen Gate (A5) for LG-01. Record evidence. Mark Done. Only then start the next screen.**

##### LG-02 – Users
- **File:** `user-and-access-management/lg-02-users.html`
- **Type:** List  ·  **In sidebar:** Yes – User & Access Management › Users
- **Purpose:** All user accounts.
- **Used by:** Super Administrator, User Administrator
- **Opened from:** Menu: Users; LG-01
- **Leads to:** LG-03, LG-P01
- **Specification:** Functional Specification section 5 › LG-02 – build every line.

*Filters*

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Status | Multi-select | O | Active, Locked, Inactive, Pending activation | Active |
| Role / property / department | Multi-select | O | — | — |

*Columns*

| Item | What it shows / does |
|---|---|
| User ID / name / employee no. |  |
| Roles / properties |  |
| Last login / MFA status |  |
| Status |  |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New user | Opens LG-03 User Form | LG-03 |
| Edit | Opens LG-03 | LG-03 |
| Unlock / reset password / reset PIN | Opens LG-P01 Reset Credentials | LG-P01 |
| Deactivate | Ends access immediately; sessions killed | stays on screen (show after-state) |
| Bulk import | Imports users from Excel / HR | stays on screen (show after-state) |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LG-P01 | Reset Credentials | Pop-up | Reset password, PIN or OTP device |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: User ID / name / employee no.; Roles / properties; Last login / MFA status; Status |
| Writes | Nothing (view only) |
| Sends to | LG-03, LG-P01 |

**Pop-up LG-P01 – Reset Credentials** (build as a `:target` modal inside `user-and-access-management/lg-02-users.html`). Reset a user's password, PIN or OTP device.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| What | Radio | M | Password (temporary, must change), Mobile PIN, OTP device / authenticator, Unlock only | Password |
| Reason | Dropdown | M | Forgotten, Locked, New device, Security concern | — |
| Verification | Checkbox | M | Identity checked (in person / call-back) | — |

| Button | What happens | Goes to |
|---|---|---|
| Reset | Sends reset via email / SMS; logged | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LG-02. Record evidence. Mark Done. Only then start the next screen.**

##### LG-03 – User Form
- **File:** `user-and-access-management/lg-03-user-form.html`
- **Type:** Form  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Create or edit a user.
- **Used by:** User Administrator
- **Opened from:** LG-02
- **Leads to:** DA-03, LG-P02
- **Specification:** Functional Specification section 5 › LG-03 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| User ID | Text | M | Unique; employee no. or email | — |
| Display name | Text | M | — | From HR |
| Employee | Lookup | C | Required for staff (links HR; exit deactivates) | — |
| Type | Radio | M | Staff, Owner, Auditor, Vendor support, Service (API) | Staff |
| Email / mobile | Email / Phone | M | For OTP and notifications | From HR |
| Properties | Multi-select | M | Properties the user can open | Home property |
| Default property / department | Dropdown | M | — | — |
| Roles | Multi-select | M | One or more roles; conflicts warned (LG-10 rules) | — |
| Language / time zone | Dropdown | O | — | English / Asia/Kolkata |
| Valid from / to | Date | O | For temporary staff, auditors, vendor support | — |
| Login methods | Checkbox list | M | Password + OTP, Authenticator app, Mobile PIN (apps), SSO | Password + OTP |
| Status | Display | A | — | Pending activation |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; sends activation link / temporary password; high-risk roles need GM approval (DA-03) | DA-03 |
| Send activation | Resends link | stays on screen (show after-state) |
| Effective permissions | Opens LG-P02 Effective Permissions | LG-P02 |

*Sub-screens and pop-ups:*

| Code | Name | Type | Purpose |
|---|---|---|---|
| LG-P02 | Effective Permissions | Pop-up | What the user can do across modules |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Status |
| Writes | Saves: User ID; Display name; Employee; Type; Email / mobile; Properties; Default property / department; Roles… |
| Sends to | DA-03, LG-P02 |

**Pop-up LG-P02 – Effective Permissions** (build as a `:target` modal inside `user-and-access-management/lg-03-user-form.html`). Combined permissions from all roles of the user.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Matrix | Display | A | Module × screen × action with source role | — |
| Limits | Display | A | Discount, refund, approval limits | — |

| Button | What happens | Goes to |
|---|---|---|
| Export | PDF / Excel | closes / returns to the page with after-state |

➡ **Run the Screen Gate (A5) for LG-03. Record evidence. Mark Done. Only then start the next screen.**

##### LG-04 – Roles
- **File:** `user-and-access-management/lg-04-roles.html`
- **Type:** List  ·  **In sidebar:** Yes – User & Access Management › Roles
- **Purpose:** Roles and their users.
- **Used by:** Super Administrator
- **Opened from:** Menu: Roles
- **Leads to:** LG-05
- **Specification:** Functional Specification section 5 › LG-04 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Role / description / template / users count / high-risk flag / last changed | Display | A | Templates: Reservation Agent, Front Desk Agent, Cashier, Night Auditor, FO Manager, Room Attendant, Floor Supervisor, Executive Housekeeper, Steward, Captain, Outlet Cashier, F&B Manager, Chef, Stores Keeper, Purchase, Accountant, FC, HR, Chief Engineer, Technician, Revenue Manager, Sales, GM, Owner, Auditor, Super Admin | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| New role | Copy from a template, then open LG-05 | LG-05 |
| Edit permissions | Opens LG-05 Permission Matrix | LG-05 |
| Users in role | Lists users | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Role / description / template / users count / high-risk flag / last changed |
| Writes | Nothing (view only) |
| Sends to | LG-05 |

➡ **Run the Screen Gate (A5) for LG-04. Record evidence. Mark Done. Only then start the next screen.**

##### LG-05 – Permission Matrix
- **File:** `user-and-access-management/lg-05-permission-matrix.html`
- **Type:** Grid  ·  **In sidebar:** No – opened only from buttons / rows / links
- **Purpose:** Module × screen × action permissions for a role.
- **Used by:** Super Administrator (edit), GM (approve high-risk)
- **Opened from:** LG-04
- **Leads to:** —
- **Layout:** Tree of modules and screens on the left; action columns; scope dropdown per row; search; changed cells highlighted until saved.
- **Specification:** Functional Specification section 5 › LG-05 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Module / screen | Display | A | All screen codes (RS, RSS, FD, FDS, HK… SY) | — |
| Actions | Checkbox | O | View, Create, Edit, Delete / Void, Approve, Export, Print | — |
| Scope | Dropdown | C | Own records, Department, Property, All properties | Property |
| Field masks | Multi-select | O | Hide guest contact, ID documents, card data, salary, bank details | — |
| High-risk | Display | A | Actions marked high-risk (void, refund, rate override, export guest data, change permissions) | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; high-risk changes need GM approval; change history kept | stays on screen (show after-state) |
| Compare | Compares with another role | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Module / screen; High-risk |
| Writes | Saves: Actions; Scope; Field masks |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-05. Record evidence. Mark Done. Only then start the next screen.**

##### LG-06 – Limits by Role
- **File:** `user-and-access-management/lg-06-limits-by-role.html`
- **Type:** Grid  ·  **In sidebar:** Yes – User & Access Management › Limits
- **Purpose:** All money and approval limits in one view.
- **Used by:** Super Administrator, FC, GM
- **Opened from:** Menu: Limits
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-06 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Limit | Display | A | Discount %, rate override %, complimentary, allowance, refund, void, write-off, PR / PO approval, payment approval, overbooking, OOO nights, banquet discount, laundry claim, minibar reversal | — |
| Role × value | Grid | M | Values (edited here or in the owning setup; one source of truth) | — |
| Defined in | Display | A | Owning setup screen | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves with approval | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Limit; Defined in |
| Writes | Saves: Role × value |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-06. Record evidence. Mark Done. Only then start the next screen.**

##### LG-07 – Login Policy
- **File:** `user-and-access-management/lg-07-login-policy.html`
- **Type:** Setup form  ·  **In sidebar:** Yes – User & Access Management › Login Policy
- **Purpose:** Password, two-factor, lockout and session rules.
- **Used by:** Super Administrator
- **Opened from:** Menu: Login Policy
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-07 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Password rules | Grid | M | Minimum 10 characters, mix of types, no reuse of last 5, expiry 90 days (or none with MFA) | — |
| Two-factor | Dropdown | M | Required for all, Required for managers and remote access, Optional | Managers + remote |
| Lockout | Number | M | Wrong attempts before lock; unlock time | 5 / 15 min |
| Session timeout | Number (minutes) | M | Idle timeout; POS and KDS exempt (device sessions) | 20 |
| Login hours | Grid | O | Roles allowed only during shift hours | — |
| Network restriction | List | O | Office IPs for finance / admin roles | — |
| SSO | Dropdown | O | None, Google Workspace, Microsoft Entra ID | None |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; applies at next login | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Password rules; Two-factor; Lockout; Session timeout; Login hours; Network restriction; SSO |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-07. Record evidence. Mark Done. Only then start the next screen.**

##### LG-08 – Devices
- **File:** `user-and-access-management/lg-08-devices.html`
- **Type:** List  ·  **In sidebar:** Yes – User & Access Management › Devices
- **Purpose:** Registered phones, tablets, POS terminals and KDS screens.
- **Used by:** Super Administrator
- **Opened from:** Menu: Devices
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-08 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Device ID / type / name / location / assigned user or station / app version / last seen / status | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Approve device | Approves a pending registration | stays on screen (show after-state) |
| Block / wipe app data | Blocks a lost device and clears the app's data at next connection | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Device ID / type / name / location / assigned user or station / app version / last seen / status |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-08. Record evidence. Mark Done. Only then start the next screen.**

##### LG-09 – Active Sessions
- **File:** `user-and-access-management/lg-09-active-sessions.html`
- **Type:** List  ·  **In sidebar:** Yes – User & Access Management › Sessions
- **Purpose:** Who is signed in now.
- **Used by:** Super Administrator
- **Opened from:** Menu: Sessions
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-09 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| User / property / device / IP / login time / last action | Display | A | — | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Force log-out | Ends the session (reason logged) | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: User / property / device / IP / login time / last action |
| Writes | Nothing (view only) |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-09. Record evidence. Mark Done. Only then start the next screen.**

##### LG-10 – Access Review
- **File:** `user-and-access-management/lg-10-access-review.html`
- **Type:** Form  ·  **In sidebar:** Yes – User & Access Management › Access Review
- **Purpose:** Periodic review of users and permissions; segregation-of-duties conflicts.
- **Used by:** Access Reviewer, GM
- **Opened from:** Menu: Access Review
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-10 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Review period | Dropdown | M | Quarterly | — |
| Users list | Grid | M | User, roles, last login, inactive days, conflicts; decision (keep, change, remove) | — |
| Conflict rules | Display | A | e.g. same user can create vendor and approve payment; post charges and void without approval; edit rates and approve rate overrides | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Complete review | Applies removals; signs off; report kept | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | Shows: Conflict rules |
| Writes | Saves: Review period; Users list |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-10. Record evidence. Mark Done. Only then start the next screen.**

##### LG-11 – Login & Activity History
- **File:** `user-and-access-management/lg-11-login-and-activity-history.html`
- **Type:** Report  ·  **In sidebar:** Yes – User & Access Management › Activity
- **Purpose:** Logins, failures and user actions.
- **Used by:** Super Administrator, Access Reviewer
- **Opened from:** Menu: Activity
- **Leads to:** —
- **Specification:** Functional Specification section 5 › LG-11 – build every line.

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Report | Dropdown | M | Login history, Failed logins, Permission changes, User activity (from SY audit log) | Login history |
| Filters | Mixed | O | User, period, property, module | — |

*Buttons and options (action flow) – each must go exactly here:*

| Button / option | What happens | Goes to |
|---|---|---|
| Export | PDF / Excel | stays on screen (show after-state) |

*Data flow of this screen (check in the Screen Gate):*

|  |  |
|---|---|
| Reads | — |
| Writes | Saves: Report |
| Sends to | — |

➡ **Run the Screen Gate (A5) for LG-11. Record evidence. Mark Done. Only then start the next screen.**

## Part F – Workflows to click end to end

After the screens of a workflow are built, click it from the first step to the last in Chrome, using only links and buttons, and check that the data shown at each step matches the demo story. Record each run in the tracker.

**F1. New user** – screen path: HR-04 → LG-X03 → LG-03 → DA-03 → LG-08
1. HR completes joining; LG-X03 creates a user request with employee, department and suggested role.
2. The User Administrator creates the user (LG-03), assigns properties and roles; conflicts are warned; high-risk roles go to the GM for approval.
3. The user receives an activation link, sets a password, registers OTP and (for mobile apps) the device.

**F2. Exit and access removal** – screen path: HR-04 → LG-X03 → LG-09
1. When HR records an exit, LG-X03 deactivates the user at the last working time; sessions are ended and devices unassigned.
2. Shared keys and cards are handled in their modules (HK-22, FD key cards).

**F3. Quarterly access review** – screen path: LG-10 → LG-O02
1. The reviewer opens LG-10; dormant users, conflicts and high-risk permissions are listed.
2. Each user is kept, changed or removed; the GM signs off; the report is stored for audit.

**Status lifecycles to show** (every status must appear on some row of the demo data, with its colour + icon + label, and each transition must be reachable by the button that causes it):

*User account*

| Status | Meaning | Set by | Can move to |
|---|---|---|---|
| Pending activation | Created; link sent | Admin | Active |
| Active | Can log in | User activation | Locked, Inactive |
| Locked | Too many failures / dormant | System | Active (unlock) |
| Inactive | Deactivated (exit, end date) | Admin / HR sync | Active (reactivate with approval) |

## Part G – Background processes and outputs (static equivalents)

Show the **result** of each process where users would see it (badge, alert, list row, log line, toast, after-state page). Add a small “System” note (`<details>`) on the screen explaining what runs automatically.

| Code | Process | Runs when | What the user must see |
|---|---|---|---|
| LG-X01 | Authorisation service | Every request | Checks role permissions, scope, field masks and limits for every screen and action in every module |
| LG-X02 | Login and MFA service | Login | Password / OTP / PIN / SSO; lockout; device check |
| LG-X03 | HR sync | Employee join / exit / transfer | Creates requests for new users; deactivates on exit; updates department |
| LG-X04 | Dormant account check | Daily | Locks users inactive for 60 days (setting) |
| LG-X05 | Conflict checker | Role assignment | Warns on segregation-of-duties conflicts |

Build each output / report as a print-ready page in `user-and-access-management/print/` (`@media print`, A4, hotel header from the existing templates) or as a report screen with filters, totals and an Export / Print link, filled with demo data that matches the lists.

| Code | Name | Content | Format / filters |
|---|---|---|---|
| LG-O01 | User access report | Users with roles and effective permissions | PDF / Excel |
| LG-O02 | Access review sign-off | Review results | PDF |
| LG-R01 | Users and roles | — | Date |
| LG-R02 | Login history and failures | — | Period |
| LG-R03 | Permission change history | — | Period |
| LG-R04 | Dormant and temporary accounts | — | Date |
| LG-R05 | Segregation-of-duties conflicts | — | Date |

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

1. **`docs/LG_NAVIGATION_MAP.md`** – for every page: every link, button, row link, tab, step, menu item, pop-up trigger and form submit with *Element · Label · Type · Goes to (file and code) · Result shown*.
2. Add the module's screens to the existing **`site-map.html`** (create it if missing): every screen and pop-up with code, link and click path from the sidebar.
3. **`docs/LG_FLOW_INDEX.md`** – every workflow in Part F with numbered click paths and the data that must appear at each step.
4. **`docs/LG_FINAL_VERIFICATION.md`** – counts built / verified by type, workflows passed, checks passed, decisions, static equivalents, open links to modules not yet built.

**Final gate – the only point where you may say the module is complete**
- [ ] Every code in `docs/LG_BUILD_TRACKER.md` is `Done` with evidence; no open design issues; open links only to modules not yet built (listed).
- [ ] Static checks pass for every page; no JavaScript anywhere.
- [ ] Every workflow in Part F clicked end to end with consistent data.
- [ ] Line-by-line re-read of the Functional Specification: every field, displayed item, option and rule implemented or its static equivalent recorded.
- [ ] Usability standards (Part D) and design checklist (Part H) pass on every page.
Then tell the user: “The User & Access Management Module is built, connected and verified”, with the counts and where the navigation map is.

## Part J – Tracker list (create `docs/LG_BUILD_TRACKER.md` from this)

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LG-01 | Super Admin Home | Main screen | user-and-access-management/lg-01-super-admin-home.html | Not started |  |
| LG-02 | Users | Main screen | user-and-access-management/lg-02-users.html | Not started |  |
| LG-P01 | Reset Credentials | Pop-up | user-and-access-management/lg-02-users.html#lg-p01 | Not started |  |
| LG-03 | User Form | Main screen | user-and-access-management/lg-03-user-form.html | Not started |  |
| LG-P02 | Effective Permissions | Pop-up | user-and-access-management/lg-03-user-form.html#lg-p02 | Not started |  |
| LG-04 | Roles | Main screen | user-and-access-management/lg-04-roles.html | Not started |  |
| LG-05 | Permission Matrix | Main screen | user-and-access-management/lg-05-permission-matrix.html | Not started |  |
| LG-06 | Limits by Role | Main screen | user-and-access-management/lg-06-limits-by-role.html | Not started |  |
| LG-07 | Login Policy | Main screen | user-and-access-management/lg-07-login-policy.html | Not started |  |
| LG-08 | Devices | Main screen | user-and-access-management/lg-08-devices.html | Not started |  |
| LG-09 | Active Sessions | Main screen | user-and-access-management/lg-09-active-sessions.html | Not started |  |
| LG-10 | Access Review | Main screen | user-and-access-management/lg-10-access-review.html | Not started |  |
| LG-11 | Login & Activity History | Main screen | user-and-access-management/lg-11-login-and-activity-history.html | Not started |  |
| LG-X01 | Authorisation service | Background process |  | Not started |  |
| LG-X02 | Login and MFA service | Background process |  | Not started |  |
| LG-X03 | HR sync | Background process |  | Not started |  |
| LG-X04 | Dormant account check | Background process |  | Not started |  |
| LG-X05 | Conflict checker | Background process |  | Not started |  |
| LG-O01 | User access report | Output / report | user-and-access-management/print/lg-o01-user-access-report.html | Not started |  |
| LG-O02 | Access review sign-off | Output / report | user-and-access-management/print/lg-o02-access-review-sign-off.html | Not started |  |
| LG-R01 | Users and roles | Output / report | user-and-access-management/print/lg-r01-users-and-roles.html | Not started |  |
| LG-R02 | Login history and failures | Output / report | user-and-access-management/print/lg-r02-login-history-and-failures.html | Not started |  |
| LG-R03 | Permission change history | Output / report | user-and-access-management/print/lg-r03-permission-change-history.html | Not started |  |
| LG-R04 | Dormant and temporary accounts | Output / report | user-and-access-management/print/lg-r04-dormant-and-temporary-accounts.html | Not started |  |
| LG-R05 | Segregation-of-duties conflicts | Output / report | user-and-access-management/print/lg-r05-segregation-of-duties-conflicts.html | Not started |  |
