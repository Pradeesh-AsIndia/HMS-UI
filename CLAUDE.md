# CLAUDE.md – Aviv PMS project rules

> **New session or new account? Read `docs/HANDOFF.md` first** – it says where the build stands, how to run and verify, and what to do next.
>
> Rules persist across sessions. Progress lives in `docs/BUILD_TRACKER.md`; full instructions in `docs/BUILD_INSTRUCTIONS.md` (Parts A, C–G). If context is cleared: re-read this file, the instructions and the tracker, then continue from the first item that is not `Done`.

Hotel Property Management System for **The Aviv Kochi** (Bristow Road, Willingdon Island, Kochi 682 003, Kerala; GSTIN 32AACCE1226H1Z9; 92 rooms).
**Current phase: Reservation Setup (RSS) and Reservation (RS) only**, plus the shared **Common (CM)** screens (login, search, pop-ups).
Front Desk (FD) and Front Desk Setup (FDS) come in a later phase – **do not build them now**. Where a reservation screen links to a Front Desk screen (e.g. "Check in", room board), show a muted "Front Desk – coming in the next phase" placeholder. Keep the folder and page structure ready so those modules can be added later without refactoring.

### ⚠ Front Desk build (user decision 2026-10-26) – HTML + CSS only, follow `docs/FD_BUILD_INSTRUCTIONS.md` and `docs/FD_BUILD_TRACKER.md`
The "Front Desk – do not build now" rule above is **replaced**: the user has asked for **Front Desk Setup (FDS, 29 screens), Front Desk (FD, 38 screens) and 4 common screens (CM-03 … CM-06)**, built one screen at a time, **HTML + CSS only (no JavaScript)**, verified, with progress recorded after every screen.
**New session or new account → read `docs/FD_HANDOFF.md` first**, then `docs/DESIGN_RULES_FROM_FEEDBACK.md`, `docs/FD_BUILD_TRACKER.md` (continue from the first row that is not `Done`) and `docs/FD_BUILD_INSTRUCTIONS.md` (the brief, Parts A–J). The Front Desk specification text is in `docs/spec-text/` (plain-text extracts; search them for the screen code, e.g. `FD-08`). Pages are plain HTML files edited directly (see *Project layout* below) – the Python generators of the earlier phases were retired on 2026-10-28 and moved to `../live screens_ARCHIVE/`. After moving or renaming a screen run `python tools/check-links.py`.
The GM approval PDFs for Front Desk still name the hotel "The Fern Kochi, Series by Marriott" (Winter Green / Fern Classic, Bonvoy): the project keeps **The Aviv Kochi** (GDLX / PDLX / DLXS / PRMS, Aviv Club) and booking numbers `FK-xxxxx`; the rules, times, limits and numbering formats of those PDFs are used as they are.

### ⚠ Alignment / spacing round in progress (user request 2026-10-27) – read `docs/ALIGNMENT.md` first
When the user says "continue the work by reading alignment.md": open `docs/ALIGNMENT.md`, continue from the first row in its section 3 that is not `Done`, and update the row after every item.

### ⚠ Visual rework in progress (user request 2026-10-27) – read `docs/REWORK.md` first
The user asked for a premium look with no empty / blank space on every screen, and for broken screens (Room Board, Lockers, Loyalty Desk …) to be fixed. `docs/REWORK.md` has the audit, the reusable pattern (command card: KPI ribbon + tabs + one-row filters), the status of every screen and the next steps. Continue from there; keep it updated after every screen.

### Source documents (always check before building a screen)
- `docs/Screen_Inventory_and_Flows.pdf` – every screen, sub-screen, pop-up, background process and output with codes, screen flow, workflows and data flow. **This is the master list.**
- `docs/Reservation_Module_Functional_Specification.pdf` – detailed fields, validations, business rules BR-01…BR-31, data model.
- `docs/Reservation_Setup_GM_Approval.pdf` and `docs/Reservation_Module_GM_Approval.pdf` – the hotel's rules, limits and policies.
When a document and this file disagree, follow the document and tell me.

### ⚠ Build mode (user decision 2026-10-22) – remaining screens are HTML + CSS ONLY
Everything already built (JavaScript) is left as it is. **Every screen not yet built is written with HTML and CSS only – no JavaScript at all** (no page script, no mock service, no localStorage, no scenarios or unit tests for it). Read **`docs/STATIC_SCREENS.md`** for the native tab / pop-up / switch patterns (its page-building recipe is superseded by *Project layout* below). Wherever this file or the build brief asks for JS, services, `verify.html` scenarios, `tests.html` tests or `API_CONTRACT.md` rows for a **new** screen, that part is waived; the design rules, screen codes, file names and "every sub-screen / pop-up / output exists" rule still apply.

### Scope – FRONTEND ONLY, PLAIN HTML / CSS / JAVASCRIPT (JavaScript only for the screens already built)
We are building **only the frontend UI**, using **only HTML, CSS and JavaScript**. There is **no backend, no server code and no database**. Every screen works on realistic **mock data** through a mock service layer in the browser, so the full app can be used, demonstrated and approved. A backend team will later connect a real API using the contract we produce (`docs/API_CONTRACT.md`).

**Never add:** frameworks or libraries (React, Vue, Angular, jQuery, Bootstrap, Tailwind, chart or date libraries), npm / package.json, bundlers or build steps, TypeScript files, CDN links, server code or databases. If something seems to need a library, write a small plain-JS version. If something needs a backend (payments, messages, channel sync, scheduled processes), **simulate it** in the mock layer and record what the backend must provide in `docs/API_CONTRACT.md`.

### Tech stack (do not change without asking)
- **HTML5** – one page per main screen (multi-page app), semantic elements, native `<dialog>` for pop-ups, native form validation plus our own messages.
- **CSS3** – custom properties (design tokens), grid, flexbox, `:has()`, container queries, nesting, `color-mix()`, `backdrop-filter`; BEM-style class names; separate `print.css`.
- **JavaScript (ES2022+, ES modules)** – `<script type="module">`, no globals, `// @ts-check` + **JSDoc** types in every file so VS Code catches mistakes; Web Components where a reusable widget benefits from it.
- **Mock data:** `js/core/store.js` saves collections in **localStorage** (one versioned key), seeded from `js/data/seed.js`; reset from the Developer panel.
- **Service layer:** `js/services/` – one module per area (`reservations.js`, `setup.js`, `guests.js`, `payments.js`, `channels.js`, `approvals.js`, `reports.js`) with a `mock/` implementation (Promises, 150–400 ms simulated delay, realistic errors). `DATA_MODE = "mock"` in `js/config.js` now; `"http"` later for the real API – pages must not change when switching.
- **Fonts and icons:** Fraunces and Inter `.woff2` files in `assets/fonts/` (downloaded once from Google Fonts; no external links at runtime); line icons in `assets/icons/sprite.svg`.
- **Testing:** `/dev-tools/tests/` – a tiny in-browser test runner we write ourselves (`test()`, `expect()`), plus page walkthrough checks.

### How to run
- VS Code **Live Server** ("Go Live") → http://localhost:5500.
- Pages must be opened through the server (not by double-clicking), because ES modules need http.
- `/dev-tools/dev-panel/` (Admin only): reset demo data, change business date, switch role, trigger simulated events.
- `/dev-tools/tests/`: run all tests. `/dev-tools/verify/`: screen verification harness. `/dev-tools/design-gallery/`: component gallery.

### Aviv Luxe – design rules (premium, modern, luxe, friendly)
The software must feel like a five-star product: calm, elegant, fast and pleasant to use all day.
- **Palette (CSS variables, light + dark themes):**
  - Forest Green `#1F3D33` (brand primary), Deep Ink `#0E1A2B` (sidebar, dark surfaces), Champagne Gold `#C8A96A` (accents, focus rings, highlights – use sparingly), Ivory `#F7F4EE` (light background), Pearl `#FFFFFF` (cards), Stone `#6B7280` (secondary text), Mist `#E7E3DA` (borders).
  - Status colours always paired with an icon and label (never colour alone): Ready/Clean `#2F855A`, Dirty `#C05621`, Occupied `#2B6CB0`, Out of order `#718096`, Tentative `#B7791F`, Cancelled `#C53030`, VIP gold.
- **Typography:** headings in **Fraunces Variable** (elegant serif), UI and numbers in **Inter Variable** with tabular figures for money and dates. Base 14px, scale 12/14/16/20/24/32/40.
- **Shape and depth:** 8px spacing grid; radius 12px cards, 10px inputs, 999px pills; soft layered shadows; subtle glass effect only on the top bar and command palette; thin 1px Mist borders.
- **Motion:** 150–250ms ease-out; page fade-slide 8px; list items stagger 20ms; hover lift 2px; skeleton shimmer while loading; respect `prefers-reduced-motion`.
- **Layout:** collapsible left sidebar (icons + labels, module groups), glass top bar (property, business date, global search, notifications, user), breadcrumb, page title in Fraunces with a one-line description, primary action top-right in Forest Green with gold focus ring.
- **Density:** Comfortable (default) and Compact mode (for busy reservation desks) – user setting.
- **Friendly by default:** smart defaults, inline validation with plain-language messages, autosave drafts on long forms, undo toasts for reversible actions, confirmation only for destructive actions, empty states with an illustration + one clear next step, helpful tooltips, keyboard shortcuts (shown in tooltips), command palette **Ctrl/⌘ + K** for every screen and action.
- **Delight, not noise:** small celebratory moments (e.g. soft gold check animation after a confirmed booking or a finished group block), personalised greeting on dashboards ("Good morning, Anita – 18 arrivals today").
- **Accessibility:** WCAG 2.2 AA contrast, full keyboard use, visible focus, aria labels, 44px touch targets on tablet.
- **Responsive:** desktop first (1280px+), still usable at 1024px.
- Every screen shows its **screen code** small in the help panel (e.g. `RS-05`), and the file name uses it (e.g. `reservation/rs-05-new-reservation/`).

### Coding conventions
- **Project layout (since 2026-10-28) – one folder per screen.** `common/`, `reservation/`, `setup/`, `front-desk/`, `front-desk-setup/` and `dev-tools/` hold one folder per screen, named `<code>-<name>` (e.g. `reservation/rs-05-new-reservation/`). The folder contains `index.html`, `<code>-<name>.css` (the screen's own styles) and, for screens with tabs or steps, one `<tab-name>.html` (+ `.css` if needed) per tab. Screen URL = folder URL (`/reservation/rs-05-new-reservation/`). Styles shared by all screens live in `css/aviv/`; a screen stylesheet is linked **after** them with a relative `href`. The pages are edited by hand – there is no generator. Scripts of the few JavaScript screens sit next to their page.
- Shared code: `js/core/`, `js/components/`, `js/domain/`, `js/services/`; registry of screens in `js/core/screens.js` and `js/core/screens-fd.js` (the `file` of each entry is the screen URL).
- Every page: `<body data-screen="CODE">`, loads the shared Aviv stylesheets from `css/aviv/`, its own screen CSS, and (JavaScript screens only) **one** module script. The sidebar, top bar, help drawer and command palette come from `js/core/shell.js` – never copy them into pages.
- Build DOM with the `h()` helper or `<template>` elements; set text with `textContent`, never put user data into `innerHTML` (prevents broken pages and XSS).
- **Pages never touch localStorage directly** – always `js/services/`. Business rules live in `js/domain/` functions and the mock services, never inside page scripts.
- Every write in a mock service: checks permission for the current mock user → validates with `js/domain/validators.js` → updates the mock database → writes the **audit log** (user, time, entity, old → new) → fires an event on `js/core/events.js` (used for notifications, dashboard counts, channel push).
- Inventory changes (book, modify, cancel, no-show, reinstate, assign room, group block, calendar move) must keep room-type inventory correct, and the mock service must reject a booking if the last room was already taken.
- Money: never floats; integer paise with helpers in `js/core/format.js` (display as ₹ with Indian digit grouping, e.g. ₹1,23,456). GST per room per night by slab from the Taxes setup (no hard-coded rates).
- All dates use the hotel **business date** (changed from the Developer panel), not the computer date; store dates as `YYYY-MM-DD` strings.
- Payment gateway, Central reservation system (CRS), OTA channel manager and WhatsApp/SMS/email are **simulated**; never store card numbers, even in mock data.
- For every new service function, add the matching endpoint to `docs/API_CONTRACT.md` (method, path, request, response, errors, permission).
- Add tests to `js/test/` (run at `/dev-tools/tests/`) for every calculator and mock service with business rules; keep the browser console free of errors and warnings.
- After finishing each prompt, update `docs/BUILD_LOG.md` with what was built, screen codes done, and anything left.

### Domain quick reference (The Aviv Kochi)
- Room types: Garden Deluxe Room (GDLX, 48, garden view), Pool Deluxe Room (PDLX, 40, pool view), Deluxe Suite (DLXS, 3), Premium Suite (PRMS, 1). Total 92 (to be confirmed by hotel).
- Meal plans: EP, CP (breakfast ₹799/person), MAP, AP. Extra bed ₹1,500/night. Children ≤11 free with existing beds (max 2). Airport transfer ₹1,940 one way.
- Check-in 15:00, check-out 12:00, minimum age 18. Pets not allowed.
- Add-ons / packages may reference outlets: Travancore Restaurant, Seafood Grill (Oct–Mar), Cochin Trade Bar, In-room Dining, Ayurvedic Centre. Halls (for groups): Periyar, Meenachil.
- Sources include Aviv mobile app, Aviv website, OTAs (Booking.com, Agoda, Expedia, MakeMyTrip/Goibibo, EaseMyTrip, Trip.com), walk-in, phone, email, WhatsApp, travel agents, companies.
- GST: room ≤ ₹7,500/night 5% (2.5% CGST + 2.5% SGST); above ₹7,500 18% (9% + 9%); IGST for other-state B2B. Configurable with effective dates.

### Verification files
- `docs/BUILD_TRACKER.md` – status and evidence for every code; *Open links*, *Pending workflows*, *Decisions*.
- `/dev-tools/verify/` + `js/verify/` – automated screen verification harness (see Part A4).
- `docs/FINAL_VERIFICATION.md` – written at the very end (Stage 12).

- Housekeeping Setup build (user 2026-10-28) – **new session or account: read `docs/HKS_HANDOFF.md` first**; HTML + CSS only, pages edited by hand (the Python builders were archived on 2026-10-28, see `docs/HK_CODE_AUDIT.md`; check with `python tools/check-housekeeping.py`), follow `docs/HKS_BUILD_INSTRUCTIONS.md` and `docs/HKS_BUILD_TRACKER.md` (spec text in `docs/spec-text/hks_*.txt`, demo story in `docs/HKS_DEMO_DATA.md`). The Housekeeping module (HK) follows with `docs/HK_BUILD_INSTRUCTIONS.md` after HKS.

- **Build of the 47 module prompts (user 2026-10-29)** – new session or account: read `PMS_Claude_Code_Build_Prompts/CONTINUE_BUILD.md` first (status line, order, how to build); progress checkboxes in `PMS_Claude_Code_Build_Prompts/BUILD_PROGRESS.md` (regenerate with `python tools/build-progress.py`). HKS, HK and LAS are complete; HM (mobile app) skipped by the user (2026-10-29).

- **Change round 2026-10-31 (user)** – see the table in `docs/BUILD_LOG.md` (section "2026-10-31"). Room-type codes are now **GDLX / PDLX / DLXS / PRMS** (4 characters, customisable in RSS-03); "Companies & Agents" is **Corporate** (RS-19); new screen **RS-24 Service View**; RS-04 is the **Availability Chart** (calendar only, opens in its own window). Every listing table is sortable by clicking a column title – after editing a table's rows run `python tools/add-table-sort.py <page> --refresh`; give a date grid `data-nosort`. Compact list pattern `.arl` (FD-02, FD-14, RS-09, RS-24) lives at the end of `css/aviv/aviv.css`; its filters are CSS `:has()` rules generated into the screen CSS.

- **Laundry Module build (user 2026-10-31)** – HTML + CSS only, follow `docs/LA_BUILD_INSTRUCTIONS.md` and `docs/LA_BUILD_TRACKER.md` (demo story `docs/LA_DEMO_DATA.md`, spec text `docs/spec-text/la_*.txt`). Pages in `laundry/la-NN-name/`, shared styles `css/aviv/laundry.css`; Laundry sidebar group on every page.

- **Minibar Setup build (user 2026-10-31)** – HTML + CSS only, follow `docs/MBS_BUILD_INSTRUCTIONS.md` and `docs/MBS_BUILD_TRACKER.md` (demo story `docs/MBS_DEMO_DATA.md`, spec text `docs/spec-text/mbs_*.txt`). Pages in `minibar-setup/mbs-NN-name/`, shared styles `css/aviv/minibar.css`; Minibar Setup item in the Setup sidebar group. Checks: `tools/check-links.py`, `tools/check-anchors.py <folder>`, `tools/flow-check.py docs/checks/<code>-flows.txt`, `tools/nav-map.py`.

- **Minibar Module build (user 2026-10-31)** – HTML + CSS only, follow `docs/MB_BUILD_INSTRUCTIONS.md` and `docs/MB_BUILD_TRACKER.md` (demo story `docs/MB_DEMO_DATA.md`, spec text `docs/spec-text/mb_*.txt`). Pages in `minibar/mb-NN-name/`, Minibar sidebar group on every page; styles `css/aviv/minibar.css` + `laundry.css` patterns.

- **Linen & Amenities Setup build (user 2026-10-31)** – HTML + CSS only, follow `docs/LNS_BUILD_INSTRUCTIONS.md` and `docs/LNS_BUILD_TRACKER.md` (demo `docs/LNS_DEMO_DATA.md`, spec `docs/spec-text/lns_*.txt`). Pages in `linen-and-amenities-setup/lns-NN-name/`; sidebar item "Linen Setup" in the Setup group. Item codes LN-101… follow HKS-09; uniform codes follow LA-09.

- **Linen & Amenities Module build (user 2026-11-01)** – HTML + CSS only, follow `docs/LN_BUILD_INSTRUCTIONS.md` and `docs/LN_BUILD_TRACKER.md` (demo `docs/LN_DEMO_DATA.md`, spec `docs/spec-text/ln_*.txt`). Pages in `linen-and-amenities/ln-NN-name/`; Linen sidebar group; styles `css/aviv/laundry.css` + `css/aviv/linen.css`.

- **Lost & Found Setup build (user 2026-11-01)** – HTML + CSS only, follow `docs/LFS_BUILD_INSTRUCTIONS.md` and `docs/LFS_BUILD_TRACKER.md` (demo `docs/LFS_DEMO_DATA.md`, spec `docs/spec-text/lfs_*.txt`). Pages in `lost-and-found-setup/lfs-NN-name/`; sidebar item "Lost & Found Setup" in the Setup group; FDS-24 links here for lost & found (luggage and lockers stay in FDS-24).

- **Lost & Found Module build (user 2026-11-01)** – HTML + CSS only, follow `docs/LF_BUILD_INSTRUCTIONS.md` and `docs/LF_BUILD_TRACKER.md` (demo `docs/LF_DEMO_DATA.md`, spec `docs/spec-text/lf_*.txt`). Pages in `lost-and-found/lf-NN-name/` (LF-03 = one page per item); Lost & Found sidebar group; styles `css/aviv/laundry.css` + `linen.css` + `lostfound.css`. FD-23 shares the register (items LF-2026-01xx, reports LR-2026-xxxx).

- **Engineering Setup build (user 2026-11-01)** – HTML + CSS only, follow `docs/MTS_BUILD_INSTRUCTIONS.md` and `docs/MTS_BUILD_TRACKER.md` (demo `docs/MTS_DEMO_DATA.md`, spec `docs/spec-text/mts_*.txt`). Pages in `engineering-setup/mts-NN-name/`; sidebar item "Engineering Setup" in the Setup group; HK-P08 uses its trades and problem codes.

- **Engineering & Maintenance build (user 2026-11-01)** – HTML + CSS only, follow `docs/MT_BUILD_INSTRUCTIONS.md` and `docs/MT_BUILD_TRACKER.md` (demo `docs/MT_DEMO_DATA.md`, spec `docs/spec-text/mt_*.txt`). Pages in `engineering-and-maintenance/mt-NN-name/` (MT-03 one page per work order, MT-08 one per asset); Engineering sidebar group; styles `laundry.css` + `linen.css` + `lostfound.css` + `engineering.css`. Work orders use the running numbers WO-nnnn of HK / LA.

- **Restaurant POS Setup build (user 2026-11-01)** – HTML + CSS only, follow `docs/RTS_BUILD_INSTRUCTIONS.md` and `docs/RTS_BUILD_TRACKER.md` (demo `docs/RTS_DEMO_DATA.md`, spec `docs/spec-text/rts_*.txt`). Pages in `restaurant-pos-setup/rts-NN-name/`; sidebar item "Restaurant POS Setup" in the Setup group; outlets and charge codes of FDS-08.

- **Restaurant POS build (user 2026-11-01)** – HTML + CSS only, follow `docs/RT_BUILD_INSTRUCTIONS.md` and `docs/RT_BUILD_TRACKER.md` (demo `docs/RT_DEMO_DATA.md`, spec `docs/spec-text/rt_*.txt`). Pages in `restaurant-pos/rt-NN-name/` (RT-03 one page per open check, RT-05 one per bill); Restaurant sidebar group; styles add `css/aviv/restaurant.css`. POS check numbers continue 4601 …; folio postings of FD-08 must match.

- **Kitchen Display Setup build (user 2026-11-01)** – HTML + CSS only, `docs/KTS_BUILD_INSTRUCTIONS.md` / `docs/KTS_BUILD_TRACKER.md`; pages in `kitchen-display-setup/kts-NN-name/`; sidebar item "Kitchen Display Setup" (opens KTS-01).

- **Kitchen Display Module build (user 2026-11-01)** – HTML + CSS only, follow `docs/KT_BUILD_INSTRUCTIONS.md` and `docs/KT_BUILD_TRACKER.md` (demo `docs/KT_DEMO_DATA.md`, spec `docs/spec-text/kt_*.txt`). Pages in `kitchen-display/kt-NN-name/`; Kitchen sidebar group; KOT HOT-261022-0NN = POS check 46NN − 4560.

- **Banquets & Events Setup build (user 2026-11-01)** – HTML + CSS only, `docs/BQS_BUILD_INSTRUCTIONS.md` / `docs/BQS_BUILD_TRACKER.md` (demo `docs/BQS_DEMO_DATA.md`); pages in `banquets-and-events-setup/bqs-NN-name/`; sidebar item "Banquets Setup" (opens BQS-01), section strip on every page; shared styles `css/aviv/banquets.css`.

- **Banquets & Events Module build (user 2026-11-02)** – HTML + CSS only, follow `docs/BQ_BUILD_INSTRUCTIONS.md` and `docs/BQ_BUILD_TRACKER.md` (demo `docs/BQ_DEMO_DATA.md`, spec `docs/spec-text/bq_*.txt`). Pages in `banquets-and-events/bq-NN-name/` (BQ-05 tabs as pages + `evt-NNNN.html` per event); Banquets sidebar group; BQ phone / tablet rules in `css/aviv/banquets.css` inside max-width queries.
