# Build log

## 2026-10-22 – Stage 00 (project setup)
Built: project skeleton, `CLAUDE.md`, `docs/BUILD_INSTRUCTIONS.md`, `docs/BUILD_TRACKER.md` (278 items), Aviv Luxe tokens/base/layout/components/print CSS,
Fraunces + Inter fonts (`assets/fonts/`), core modules (dom, format, events, store, prefs, router, auth/permissions stubs, processes registry),
mock service layer (`system`), welcome page, `tests.html` + runner, `verify.html` + harness + registry (278 codes), `dev.html`.
Verified: tests 34/34, verify.html SYS-00 10/10, console clean, light/dark, 1024px (evidence in the tracker). Stage 00 Done.
Left: Stage 01 (design system, component library, app shell, design.html).

## 2026-10-22 – Stage 01 (Aviv Luxe design system and app shell)
Built: 40+ components in `js/components/` (button, fields incl. currency / phone / stepper, combobox + multi-select, date / range / time pickers, tabs, stepper, accordion,
dialog + drawer, toast with Undo, popover, tooltip, menu, status pill, avatar, KPI tile, key-value, timeline, breadcrumb, page header, form section, empty / error / skeleton,
DataTable with sort / filter / columns / saved views / selection / paging / CSV, calendar grid with drag-select, SVG bar / line / donut / sparkline charts),
the shell (`js/core/shell.js`: sidebar, glass top bar, notifications panel, help drawer, shortcuts overlay, command palette), screen registry (50 screens, generated from the screen cards),
shortcut registry, fuzzy search, `design.html` gallery, `coming-next.html` placeholder, notifications mock service, a11y audit (`js/verify/a11y.js`) added to every screen check.
Tests: 120 in `tests.html` (pure logic, component behaviour with keyboard, accessibility audit of design.html and placeholder pages in both themes, colour contrast of the tokens).
Left: Stage 02 (data model, mock database, full Aviv Kochi seed).

## 2026-10-22 – Stage 02 (data model, mock database, Aviv Kochi demo data)
Built: 70 collection schemas + generated types, validators and field rules, schema engine, GST / rate / pricing / inventory engines, integrity checker, seeded random generator,
layered seed (`js/data/seed/`: masters, people, guests, bookings, extras) with 245 bookings, store upgrades (version 3 migrate, counts, read-only access, rebuild around a date),
developer panel data tools (counts, *Check data*, rebuild), notification badge counts from real data, `docs/DATA_MODEL.md`.
Tests: 185 in `tests.html` (all hand-checked tax and rate examples, integrity of three different business dates, store and migration behaviour).
Left: Stage 03 (login, roles and permissions, approvals engine, audit service, notifications, common screens).

## 2026-10-22 – Stage 03 (common module) closed
Built earlier and now recorded: sign-in, roles and permissions, write path with audit, approvals engine, notifications, global search CM-02, pop-ups CM-P03 … CM-P09, processes CM-X01 … CM-X03, backup, idle timeout. Tracker rows marked Done with evidence; API contract rows added.
Tests: 257. Left: nothing for Stage 03.

## 2026-10-22 – Build mode change: remaining screens HTML + CSS only
Decision by the user: no more JavaScript for unbuilt screens. Added `docs/STATIC_SCREENS.md` (recipe), `css/static.css` (sidebar `<details>`, radio tabs, `:target` pop-ups / side panels, switches, tables), `docs/tools/stamp-static-pages.mjs` (wraps `docs/static-src/<code>.body.html` in the shared static shell and re-links all pages), `STATIC` list in `js/core/screens.js`. Built RSS-02 Hotel Details as the first static page. Updated CLAUDE.md, HANDOFF.md and the tracker Decisions.
Left: RSS-03 onward, all static.

## 2026-10-22 – Static: RSS-03 … RSS-06
Built (HTML + CSS only): RSS-03 Room Types (+03a), RSS-04 Rooms (+04a, P01, P02, P03, O02), RSS-05 Meal Plans (+P04), RSS-06 Taxes (+06a, P25). Stamper now supports `{{icon:…}}` / `{{pill:…}}` / `{{x}}` shorthands. Left: RSS-07 onward.

## 2026-10-22 – Static: RSS-07 … RSS-11
Built (HTML + CSS only): RSS-07 Rate Plans (+07a–e tabs, P05), RSS-08 Rate Calendar (+P06, P07, P08, O03, O04), RSS-09 Seasons (+P09), RSS-10 Restrictions (+P10), RSS-11 Inventory (+P11). Left: RSS-12 onward.

## 2026-10-22 – Static: RSS-12 … RSS-26 (Stage 04 complete)
Built (HTML + CSS only): RSS-12 (+12a), RSS-13 (+13a), RSS-14, RSS-15 (3 tabs, P12), RSS-16 (P13), RSS-17 (+17a, P14), RSS-18 (4 tabs, P15), RSS-19 (P16), RSS-20 (P17), RSS-21 (+21a, P18), RSS-22 (P19), RSS-23 (2 tabs, P20, P21), RSS-24 (+24a, 24b matrix, P22, O05), RSS-25 (P23), RSS-26 (P24), shared RSS-P26. Processes RSS-X01…X08 marked Deferred – needs backend. A throw-away script checked that every internal link resolves and every RSS code has a data-code marker (only RSS-O01 / O06 live on the JS RSS-01 page). Left: Stage 05 onward (RS screens).

## 2026-10-22 – Stage 04 started: RSS-01 Setup Home (with RSS-O01, RSS-O06)
Built: `js/domain/setup-checks.js` (checklist rules), `js/services/mock/setup.js` (`getSetupStatus`, `listSetupChanges`), `setup/rss-01-setup-home-checklist/` + `js/pages/rss-01-setup-home.js` + `css/pages/rss-01-setup-home.css`, scenario `js/verify/scenarios/RSS-01.js`, 15 tests in `js/test/stage04.test.js`.
Tests: 272. Screen codes done: RSS-01, RSS-O01, RSS-O06. Left: RSS-02 … RSS-26 and RSS-X01 … X08; light / compact / 1024 px / keyboard checks of RSS-01.


## 2026-10-22 – Static: Stages 05–10 (all Reservation screens)
Built (HTML + CSS only, `reservation/`): RS-01 Dashboard, RS-02 Enquiry Entry (+02a, 02b, O01), RS-03 Enquiry List (+03a), RS-04 Availability & Rate Search (stay + calendar views, O13), RS-05 New Reservation (sections A–G, summary, pop-ups 05a–05h), RS-06 Search / List (+06a), RS-07 Details (10 tabs, 07a–c, O14), RS-08 Modify (+changes panel, 08a), RS-09 Room Assignment (+09a–c), RS-10 Payments (+10a–e, O08, O09), RS-11 Confirmation & Voucher (O02–O07 plus Stage 10 outputs O10, O11), RS-12 Cancellation (+12a), RS-13 No-show & Reinstate, RS-14 Group (7 tabs, 14a), RS-15 Rooming List (+15a), RS-16 Waitlist (+16a, 16b, O12), RS-17 Room Calendar (tape chart with hover cards, 17a), RS-18 Guest Profile (9 tabs, 18a, 18b), RS-19 Company / Agent (7 tabs, 19a), RS-20 Approvals (3 tabs, detail drawer, 20a), RS-21 Reports (22 report previews RS-R01 … R22 as expandable cards + viewer, 21a), RS-23 Channel Queue (4 tabs, detail panel, 23a–c).
Also: static tabs now support up to 10 tabs; `<select>` fields get a chevron; `js/test/stage01.test.js` and `js/verify/scenarios/RSS-01.js` updated because RS-05 / RS-07 / RSS-02 are no longer placeholders. Checks: `tests.html` 272 / 272, `verify.html?all=1` all pass, a script found no broken internal link and every RS and RSS code present as a `data-code`.
Tracker: no `Not started` rows left; processes RS-X01 … X20 are `Deferred – needs backend`.

## 2026-10-22 – Premium review pass (user feedback)
Tabs/steps now clearly highlighted (RS-05 became seven steps A–G, one panel at a time); page descriptions removed everywhere (stamper, JS `pageHeader`); slim top filter bars (RS-06 left filter column removed); single input border (components.css / layout.css); RS-01 header removed and its buttons moved into the greeting card; RS-09 redesigned; all RS and RSS pages regenerated from the demo seed with per-record forms and variants (guests, accounts, bookings, enquiries, groups, approvals, channel messages, rooms, rate plans …); flows from the PDF linked and checked by script; generators kept in `docs/tools/generators/`. `tests.html` 272/272, `verify.html?all=1` pass.
Note: figures on RS screens now come from the seed (for example FK-10037), not the earlier hand-written sample booking.

## 2026-10-22 – Second review pass
Owner details + latitude / longitude (RSS-02), floor number (RSS-04), RSS-03 tiles removed, RSS-12 redesigned, full-screen sheets instead of off-canvas panels and tabbed pop-ups, filters moved into the page header, fonts changed (Libre Baskerville + Manrope), spacing / table / checkbox polish, sidebar no longer needs scrolling, dashboard rebalanced, RS-17 rebuilt as a room board. tests 272/272, verify pass.

## 2026-10-22 – Third review pass
Shell-aware full-screen sheets, new heading font (Marcellus), styled dropdowns, filter strip in the page header, card layouts for short setup lists, Reports redesigned (tiles + per-report viewer), pretty-printed HTML and formatted CSS, per-page stylesheets. tests 272/272.

## 2026-10-26 – RS-05 New Reservation: auto release, auto-fetched rate, editable price / meal plan / extras (HTML + CSS only)
- **Option date → Auto release.** Status is now *Confirmed* or *Tentative (rooms blocked)*. For a tentative booking the **Auto release** block is active and preset to **72 hours** (`reservationParameters.defaultOptionDays = 3`); choices 24 / 48 / 72 / 96 hours or a custom date and time; the release date is shown and the Summary panel says the rooms are released automatically if not confirmed. For a confirmed booking the block is greyed ("not needed"). RS-07 label "Option date" → "Auto release".
- **Rate auto-fetched** from the seed Rate Calendar when the room category (or rate plan) changes – pure CSS (`:has()` on the selected option), every category × rate plan combination is written into the page.
- **Editable on the page** (Stay step *and* each room on Rooms & rates): room category, rate plan, meal plan (EP / CP / MAP / AP), custom price per night, discount (% or ₹) with reason, extra-bed price. **Extras step** is now an editable table (tick, price, quantity, date + a custom extra row); the pop-up RS-05f stays.
- Source: `docs/tools/generators/rs05_parts.py` (new) + `g2.py`. No JavaScript added. Limit: totals in the Summary panel stay sample figures – they cannot recalculate without JavaScript; the backend / later JS step must do that.

## 2026-10-26 – Revision 1.1 gap pass, design audit, hotelier-problem research
Full list in **`docs/HOTELIER_PROBLEMS_AND_CHANGES.md`**. Summary: fields and business rules from `05. PMS_Reservation_and_Setup_Revision_1_1.pdf` added to RS-01 … RS-23 and RSS-02 … RSS-26 (status dimensions, agreed terms, versions, guarantee status, payment allocation and reconciliation, group contract terms, waitlist priority and timed holds, no-show evidence, maintenance conflicts, channel health, consent, e-invoice, decision register D01–D10 and acceptance scenarios AT01–AT30 on RSS-14); RS-04 search bar redesigned; wide tables, filter bars, forms and previews fixed on ~15 pages; wording fixed site-wide; research-driven additions (quick booking, shift handover notes, no-show evidence, policy acceptance, DPDP privacy controls).
Tooling: `sh docs/tools/rebuild-static.sh` rebuilds all pages (generators → `postfix.py` wording → stamp → CSS format) and keeps the hand-edited RSS-02 body. New generator modules: `rs05_parts.py`, `rs05_extra.py`, `setup_extra.py`, `postfix.py`. No JavaScript added.

## 2026-10-26 – RS-09 Room Assignment redesigned (HTML + CSS only)
- New generator `docs/tools/generators/g3c.py` + `rs09.css` (RS-09 removed from `g3.py`, `run-all.sh` runs `g3c`). Overview with counters, auto-assign and tabs; one page per booking line with queue, guest card, suggested rooms (best pre-selected, any room selectable), filters, sticky summary bar; Assign → review sheet → result sheet; upgrade (RS-09b), swap (RS-09c), unassign, auto-assign (RS-09a, no room proposed twice).
- Fixed: Assign / Upgrade / Swap buttons did nothing; per-record pop-ups on variant pages fell back to the overview (`css/static.css`, benefits RS-07, 08, 10, 11, 12 …).
- Added: demo upgrade approval AP-0100 (`lib.py`, shown in RS-20 and on FK-10015); stamper skips re-indenting bodies above 1.5 MB; `docs/tools/verify-rs09.py`.
- Research, rules and flow audit: `docs/RS09_ROOM_ASSIGNMENT_REVIEW.md`. Checks: 3,100 in-page links and 146 links from other screens resolve, every booking page has one pre-selected room; click-through of assign, change room, filters, upgrade, swap, unassign, auto-assign, multi-room in the browser.

## 2026-10-26 – List header clean-up (user review of RS-06)
RS-06: Save view / Export moved to the title row, filter strip fits one row, bulk actions are a slim strip under the tabs (same 36–40 px controls). All list screens: filter strip always full width (stamper no longer makes the inline variant), same control heights, row buttons never stack, RS-17 / RS-21 stat pills became a divided stat card, status filters start with "All statuses", search-only strips let the search use the full width. Files: `css/static.css` (end), `lib.py` (`tabs(extra=)`), `g2.py`, `g6a.py`, `g6b.py`, `g7.py`, `stamp-static-pages.mjs`.

## 2026-10-26 – Filter fields and header restructure (user review: RS-17, RS-18, RS-21)
Filter strip no longer a card (no card-in-card); fields are white with a visible outline; form outlines darkened site-wide (`css/static.css`, end). RS-17 controls merged into one row (`g4_rs17.py`); RS-21 stat card + tab row with the search at the right (`g8.py`, `lib.tabs(extra_end)`). Text contrast of 40 pages scanned with a temporary script: no failures found; control outlines were the weak point and are fixed.


## 2026-10-27 – Premium redesign pass (Luxe v3) – FDS, FD, RSS, RS

- New `css/luxe.css`, loaded last on every page (stamper `docs/tools/stamp-static-pages.mjs` + the two JS pages RSS-01 and CM-02). CSS only: no field, content, link or behaviour changed.
- Settings forms (FDS, RSS) use a two-column settings layout: section title + description on the left, controls on the right; time / number / date inputs sized to their value.
- Calmer headers: "← back" link moved onto the breadcrumb line (stamper); a filter strip that is only a search box joins the title row.
- Compact, consistent tables (36 px header, 44 px rows, 30 px row buttons), pills, tabs, sticky section bar, sticky save bar.
- Heavy blocks made smaller: Arrivals filter deck (FD-02), folio action rail (FD-08 and every side rail), room-board tiles (FD-06), KPI tiles, setup cards.
- Kept the user's rules: 40 px filter controls, 30 px row buttons, fonts and palette unchanged.
- Checked: screenshots of all 36 FDS, 84 FD screen pages and 48 RS/RSS pages at 1440 px, samples at 1024 px; `python docs/tools/fd/check.py` → 142 pages, 0 failures.

## 2026-10-27 – Aviv One: new design system replaces all old CSS (FDS, FD, RSS, RS, CM-03…06)

- User: "completely change the CSS, no old CSS; restructure, redesign, resize everything". New files: `css/aviv/aviv.css` (fonts, tokens, shell, page header, buttons, fields, choices, pills, cards, settings layout, toolbars, tabs and wizard steps, tables, KPI, banners, toasts, pop-ups and sheets, record variants, paper, print), `css/aviv/fd.css`, `fds.css`, `reservation.css`, `setup.css`, `print.css`.
- Stamper (`docs/tools/stamp-static-pages.mjs`): pages listed in `docs/tools/aviv-pages.txt` load only the new stack (plus the generated mechanics file `css/pages/<file>.css`). The old files (tokens/base/layout/components/static/fd/premium/luxe) are no longer loaded by these 187 pages; they stay on disk for RSS-01 and CM-02 (JavaScript pages).
- Room Board (FD-06) restructured in `g_fd_d.py`: status summary cards that filter, floor / type segmented controls, legend in a pop-out, new compact room tiles with badges in the tile head.
- Font: Inter for everything (tabular figures only on number cells). Verified: screenshots of every FDS, FD, CM, RSS and RS page; in the browser the room-board filters, drawers, sheets, record variants (RS-07 #FK-10013), radio tabs and success toasts work; console clean; `check.py` 142 pages / 0 failures.

## 2026-10-27 (later) – Compact page tops, per-screen stat designs, new quick-filter views

- User review (20 screenshots): list screens stacked 4–5 tall bands (title, filters, tabs, KPI tiles, action bars) before the data. Fixes in `css/aviv/`:
  - Filter controls 34 px, dropdowns size to their text (`field-sizing: content`), search 260 px; stamper puts linked tabs and the filter strip in one control row (`.page-ctl`).
  - Tab panels' own "count + button" line sits beside the tab list; bulk bars and banners slimmer; Arrivals filter deck reduced to two lines; Front Desk Home greeting with one action row; Night Audit header compact (FD-21 all steps).
- Stat cards: the shared stat design was removed (`aviv.css` keeps only a neutral base). Each screen has its own design in `css/aviv/screens/<file>.css`: FD-01, 13, 14, 16, 16-3, 17, 18-2, 19, 20, 23, 24, 25, 26, 32, 33, 35, 36, 37, FDS-29, RS-01, RS-09, RS-10, RS-13, RS-23, CM-04, CM-06 (cash equation, deposit flow, locker capacity bar, cash-up receipt, compliance badges, status tiles, …).
- Clickable quick-filter chips (FD-07, FD-11, FD-18-2, CM-03) redesigned as a "views" bar: plain label + count, chosen view tinted and underlined (page filter rules unchanged – `--primary` re-pointed).
- Verified: screenshots of every page top; FD-07 #f-dot filter shows 8 guests with the chosen view highlighted; console clean; `check.py` 142 pages / 0 failures.

- 2026-10-27 FD-31 Loyalty Desk: "Find a member" redesigned – one compact search bar (Member no. / Mobile / Email switch, search text, programme, Search), "Enrol a guest" moved to the card head, list header "In house or arriving today · 22 members". Generator `g_fd_j.py` (fd31), styles `css/aviv/screens/fd-31-loyalty-desk.css`. check.py: 0 failures.
- 2026-10-27 FD-25 Safe Deposit Lockers: warning banner + 4 stat boxes merged into one summary card – "15 of 20 lockers free", proportional capacity bar, key with counts and notes (replaces the separate map legend), L-07 open-locker warning as a slim amber row with "Surrender L-07". Generator `g_fd_r.py` (fd25), styles `css/aviv/screens/fd-25-safe-deposit-lockers.css`. check.py: 0 failures.

## 2026-10-27 – Header search icon + inline Filter tab (all list screens)
- 61 pages (FD, FDS, CM-03/04, RS-03/06/16/17/18/19/21, RSS-03/04/07/08/10/16/19/20/21/25): the screen search is a header icon that widens to the left; filters sit behind a Filter button that opens a slim inline filter tab under the title. HTML + CSS only. Details in `docs/REWORK.md` section E.
- Also fixed: RSS-08 rate grid styles, RS-17 / RS-06 / RS-21 half-empty rows. `check.py`: 142 pages · failures 0 · open links 0.
- Generators no longer overwrite the Reservation / Setup page CSS.


## 2026-10-27 – Alignment round, session 3
- FDS-29a account mapping grid redesigned (item + code, type tag, account code + name, Dr/Cr tag, mapping pill, Map now); FD-21 night audit stepper redesigned as a slim summary line + eleven tiles (about a third shorter); banner + action button + table spacing rule; button-only table cells keep one line with an even gap (RS-02, RS-03, RSS-07, FD-28, FD-20); CM-03 icon actions side by side. HTML + CSS only; generators `g_fds_h.py`, `g_fd_p.py`; styles `css/aviv/fds.css`, `fd.css`, `aviv.css`. `check.py`: 142 pages · failures 0 · open links 0. Spacing audit re-run on all pages; the remaining hits are divided strips, a sticky footer and pill groups (intended).


## 2026-10-29 – Housekeeping module (HK) complete
* Built HK-02 … HK-23 (room status board with tile / list / floor-plan views, room detail, allocation planner, task sheets, duty roster, inspection queue + mobile-first inspection, discrepancies, OOO / OOS, guest service, turndown, queue rooms, public-area timeline, deep cleaning, requests, staffing forecast, log book, productivity, report library, key control, VIP preparations), 18 pop-ups, 7 printable outputs and 13 reports – HTML + CSS only.
* Tracker `docs/HK_BUILD_TRACKER.md` 80 / 80 Done; `tools/check-links.py` 0 broken; `tools/check-housekeeping.py` 0 problems.
* New: `tools/build-progress.py` → `PMS_Claude_Code_Build_Prompts/BUILD_PROGRESS.md` (checkbox list of all 47 prompts and 1,027 screen codes) and `/dev-tools/build-progress/`; hand-over file `PMS_Claude_Code_Build_Prompts/CONTINUE_BUILD.md`.
* Next: prompt 03 HM (Housekeeping Mobile App).

## 2026-10-29 – Laundry Setup (LAS) complete; HM skipped
* User: the Housekeeping Mobile App (prompt 03) is not needed – skipped.
* Built LAS-01 … LAS-10, pop-ups LAS-P01…P03, outputs LAS-O01/O02 (HTML + CSS); tracker `docs/LAS_BUILD_TRACKER.md` 18 / 18 Done; demo story `docs/LAS_DEMO_DATA.md`. Next: prompt 05 LA.

## 2026-10-31 – User change round (11 requests + 4 reference screenshots) – HTML + CSS only
| Request | What was done | Where |
|---|---|---|
| "More actions" menu showed as plain links | The dropdown menu style was only on HK-02; moved to the shared housekeeping CSS | `css/aviv/housekeeping.css` (HK-03) |
| Sorting on every table list | Click a column title to sort (again = reverse). No script: the tool turns a list table into a CSS grid whose rows take the column rank as `order`; while sorted, the rows-per-page pager steps aside so all rows are sorted. 1,500+ tables on 200+ pages | `tools/add-table-sort.py` (re-run after editing a table: `--refresh`), end of `css/aviv/aviv.css` |
| Arrivals: detailed list (3rd image), compact rows, filter + search | FD-02 rebuilt as a one-line-per-booking list (36 px rows): booking no., guest, room type, room no. + readiness, arrival, departure, nights, ETA, adults, child, rate plan, meal, guest class, agent / corporate, status, payment; optional columns room tariff, advance received, payment mode, mobile, travel details, contact person, caller information, guest preferences, special instructions. Filter: arrival from / to, ETA from / to, room allocation, agent / corporate, guest class, room type, special instructions, payment due, foreign guests – all working (CSS `:has`), live row count. 42 arrivals of the next 30 days | `front-desk/fd-02-arrivals/`, `.arl` in `css/aviv/aviv.css` |
| Departures: date from / to, include bookings not checked in | FD-14 list = every departure of the next 30 days (89: 48 in house, 41 not checked in yet), departure from / to, stay status, room type, agent, balance, express filters | `front-desk/fd-14-departures/` |
| Room allocation window (2nd image) | RS-09 new first tab "Allocation list": filters (arrival, allocation, room type, nights, agent / corporate, guest class, search), columns incl. FO status, room tariff, repeat stays, guest class, guest preferences, last room no., allocation remarks; bulk bar Allocate · Un-allocate · Swap · Reservation · Guest profile · Advance · Reg. card · Check-in | `reservation/rs-09-room-assignment/` |
| Service View (4th image) | New screen **RS-24 Service View** (Reservations menu, after Room Calendar): breakfast / lunch / dinner covers per day for 14 days by status, click a number → bookings behind it + totals card; Edit / Cancel service, Service billing, Service report | `reservation/rs-24-service-view/` (registered in `js/core/screens.js`, `nav.js`, sidebar of every page) |
| Availability chart (5th image), calendar view only, own window, any month | RS-04 is now the Availability Chart: stay view removed; physical / OOO / salable / reserved / occupied / projected rooms + pax / available / OOS / expected arrivals + departures (rooms, pax) / free rooms per room type, overbooking-limit switch; next 30 days + every month Sep 2026 – Sep 2027; "Open in new window" | `reservation/rs-04-availability-and-rate-search/` (+ `availability-chart.html`) |
| Companies & Agents → Corporate, types, per-account rates and discounts | Renamed everywhere; account type dropdown (company, travel agent, government agency, PSU, airline, embassy, NGO, event organiser, institution, other) – the New account sheet shows the fields of the chosen type; each account: Rates & discounts tab (rate per room type, discounts on room / F&B / spa / laundry / transport, commission, allotment, blackout) | `reservation/rs-19-company-travel-agent-account/`, setup RSS-15 tab "Corporate account types" |
| Room type codes = 4 characters, customisable | GDR→GDLX, PDR→PDLX, DLS→DLXS, PRS→PRMS in every page, CSS, JS seed and test; RSS-03 code field exactly 4 characters | all; `setup/rss-03-room-types/` |
| Guest folio: every service; pay at the outlet | FD-08 new "Services" tab on all 51 folios: every service (room, F&B, spa, taxi, laundry, minibar, paid-outs …) with settlement – paid at the outlet (not in the balance) / on the folio / billed to company; Post charge has "Charge to the room / Paid now at the outlet" | `front-desk/fd-08-guest-folio/`, setup FDS-08 |
| Individual booking max 5 rooms | RS-05 note + link to group reservation; RSS-14 "Rooms per individual booking (max)" = 5; seed parameter 5 | `reservation/rs-05-new-reservation/`, `setup/rss-14-…` |
| Channel manager rate + OTA rates, automatic update | RSS-16: channel manager rate (master) and each OTA's rule, commission, rate per room type, auto-update switch, last push, "Update channel manager rate" (preview of what every channel gets); RS-23 new tab "Channel rates"; RS-05 rooms step shows the channel rates | `setup/rss-16-…`, `reservation/rs-23-…`, RS-05 |
| Enquiry list filter | RS-03: date based on enquiry created / check-in date, from / to (working) | `reservation/rs-03-enquiry-list/` |
| Report filtering; pickup report | RS-21: every report has period, from / to, date type, room type, source, segment, agent / corporate, status, group by, Excel / PDF; Pickup report rebuilt (by stay date with 1-day and 7-day pickup, by booking date with cancellations, by source, by room type) | `reservation/rs-21-reservation-reports/` |
| Night audit reports for any dates | FD-21 history: download panel – any range back to the first night audit, choice of reports and file type; FDS-20 "Report archive and downloads" | `front-desk/fd-21-night-audit-console/history.html`, FDS-20 |
| Setup | RSS-18 tab "Guest classes", RSS-15 tab "Corporate account types", RSS-05 "Meal service times and outlets" (Service View), FDS-08 "Paying at the outlet", FDS-20 archive, RSS-14 5 rooms, RSS-03 code, RSS-16 channel rates | setup screens |
| Design flaws fixed | HK-03 menu; account hero figures ran together ("2Bookings"); report summary figures ran together; guest name pushed down by its tier pill in lists; HK-05 row buttons off the card; FD-14 Check-out button clipped; RS-04 chart widening the page | as listed |

Checks: `python tools/check-links.py` 0 broken · `python tools/check-housekeeping.py` 0 problems · `/dev-tools/tests/` 271 / 271 pass · screenshots of every changed screen at 1440 px.
Limits (HTML + CSS only): free-text search boxes cannot filter without script (the dropdown, date and switch filters do work); "Download / Email / Save" buttons are for the backend to connect.
