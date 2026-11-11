# Build log

## 2026-10-22 – Stage 00 (project setup)
Built: project skeleton, `CLAUDE.md`, `docs/BUILD_INSTRUCTIONS.md`, `docs/BUILD_TRACKER.md` (278 items), Zeno Luxe tokens/base/layout/components/print CSS,
Fraunces + Inter fonts (`assets/fonts/`), core modules (dom, format, events, store, prefs, router, auth/permissions stubs, processes registry),
mock service layer (`system`), welcome page, `tests.html` + runner, `verify.html` + harness + registry (278 codes), `dev.html`.
Verified: tests 34/34, verify.html SYS-00 10/10, console clean, light/dark, 1024px (evidence in the tracker). Stage 00 Done.
Left: Stage 01 (design system, component library, app shell, design.html).

## 2026-10-22 – Stage 01 (Zeno Luxe design system and app shell)
Built: 40+ components in `js/components/` (button, fields incl. currency / phone / stepper, combobox + multi-select, date / range / time pickers, tabs, stepper, accordion,
dialog + drawer, toast with Undo, popover, tooltip, menu, status pill, avatar, KPI tile, key-value, timeline, breadcrumb, page header, form section, empty / error / skeleton,
DataTable with sort / filter / columns / saved views / selection / paging / CSV, calendar grid with drag-select, SVG bar / line / donut / sparkline charts),
the shell (`js/core/shell.js`: sidebar, glass top bar, notifications panel, help drawer, shortcuts overlay, command palette), screen registry (50 screens, generated from the screen cards),
shortcut registry, fuzzy search, `design.html` gallery, `coming-next.html` placeholder, notifications mock service, a11y audit (`js/verify/a11y.js`) added to every screen check.
Tests: 120 in `tests.html` (pure logic, component behaviour with keyboard, accessibility audit of design.html and placeholder pages in both themes, colour contrast of the tokens).
Left: Stage 02 (data model, mock database, full Zeno Kochi seed).

## 2026-10-22 – Stage 02 (data model, mock database, Zeno Kochi demo data)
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

## 2026-10-27 – Zeno One: new design system replaces all old CSS (FDS, FD, RSS, RS, CM-03…06)

- User: "completely change the CSS, no old CSS; restructure, redesign, resize everything". New files: `css/zeno/zeno.css` (fonts, tokens, shell, page header, buttons, fields, choices, pills, cards, settings layout, toolbars, tabs and wizard steps, tables, KPI, banners, toasts, pop-ups and sheets, record variants, paper, print), `css/zeno/fd.css`, `fds.css`, `reservation.css`, `setup.css`, `print.css`.
- Stamper (`docs/tools/stamp-static-pages.mjs`): pages listed in `docs/tools/zeno-pages.txt` load only the new stack (plus the generated mechanics file `css/pages/<file>.css`). The old files (tokens/base/layout/components/static/fd/premium/luxe) are no longer loaded by these 187 pages; they stay on disk for RSS-01 and CM-02 (JavaScript pages).
- Room Board (FD-06) restructured in `g_fd_d.py`: status summary cards that filter, floor / type segmented controls, legend in a pop-out, new compact room tiles with badges in the tile head.
- Font: Inter for everything (tabular figures only on number cells). Verified: screenshots of every FDS, FD, CM, RSS and RS page; in the browser the room-board filters, drawers, sheets, record variants (RS-07 #FK-10013), radio tabs and success toasts work; console clean; `check.py` 142 pages / 0 failures.

## 2026-10-27 (later) – Compact page tops, per-screen stat designs, new quick-filter views

- User review (20 screenshots): list screens stacked 4–5 tall bands (title, filters, tabs, KPI tiles, action bars) before the data. Fixes in `css/zeno/`:
  - Filter controls 34 px, dropdowns size to their text (`field-sizing: content`), search 260 px; stamper puts linked tabs and the filter strip in one control row (`.page-ctl`).
  - Tab panels' own "count + button" line sits beside the tab list; bulk bars and banners slimmer; Arrivals filter deck reduced to two lines; Front Desk Home greeting with one action row; Night Audit header compact (FD-21 all steps).
- Stat cards: the shared stat design was removed (`zeno.css` keeps only a neutral base). Each screen has its own design in `css/zeno/screens/<file>.css`: FD-01, 13, 14, 16, 16-3, 17, 18-2, 19, 20, 23, 24, 25, 26, 32, 33, 35, 36, 37, FDS-29, RS-01, RS-09, RS-10, RS-13, RS-23, CM-04, CM-06 (cash equation, deposit flow, locker capacity bar, cash-up receipt, compliance badges, status tiles, …).
- Clickable quick-filter chips (FD-07, FD-11, FD-18-2, CM-03) redesigned as a "views" bar: plain label + count, chosen view tinted and underlined (page filter rules unchanged – `--primary` re-pointed).
- Verified: screenshots of every page top; FD-07 #f-dot filter shows 8 guests with the chosen view highlighted; console clean; `check.py` 142 pages / 0 failures.

- 2026-10-27 FD-31 Loyalty Desk: "Find a member" redesigned – one compact search bar (Member no. / Mobile / Email switch, search text, programme, Search), "Enrol a guest" moved to the card head, list header "In house or arriving today · 22 members". Generator `g_fd_j.py` (fd31), styles `css/zeno/screens/fd-31-loyalty-desk.css`. check.py: 0 failures.
- 2026-10-27 FD-25 Safe Deposit Lockers: warning banner + 4 stat boxes merged into one summary card – "15 of 20 lockers free", proportional capacity bar, key with counts and notes (replaces the separate map legend), L-07 open-locker warning as a slim amber row with "Surrender L-07". Generator `g_fd_r.py` (fd25), styles `css/zeno/screens/fd-25-safe-deposit-lockers.css`. check.py: 0 failures.

## 2026-10-27 – Header search icon + inline Filter tab (all list screens)
- 61 pages (FD, FDS, CM-03/04, RS-03/06/16/17/18/19/21, RSS-03/04/07/08/10/16/19/20/21/25): the screen search is a header icon that widens to the left; filters sit behind a Filter button that opens a slim inline filter tab under the title. HTML + CSS only. Details in `docs/REWORK.md` section E.
- Also fixed: RSS-08 rate grid styles, RS-17 / RS-06 / RS-21 half-empty rows. `check.py`: 142 pages · failures 0 · open links 0.
- Generators no longer overwrite the Reservation / Setup page CSS.


## 2026-10-27 – Alignment round, session 3
- FDS-29a account mapping grid redesigned (item + code, type tag, account code + name, Dr/Cr tag, mapping pill, Map now); FD-21 night audit stepper redesigned as a slim summary line + eleven tiles (about a third shorter); banner + action button + table spacing rule; button-only table cells keep one line with an even gap (RS-02, RS-03, RSS-07, FD-28, FD-20); CM-03 icon actions side by side. HTML + CSS only; generators `g_fds_h.py`, `g_fd_p.py`; styles `css/zeno/fds.css`, `fd.css`, `zeno.css`. `check.py`: 142 pages · failures 0 · open links 0. Spacing audit re-run on all pages; the remaining hits are divided strips, a sticky footer and pill groups (intended).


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
| "More actions" menu showed as plain links | The dropdown menu style was only on HK-02; moved to the shared housekeeping CSS | `css/zeno/housekeeping.css` (HK-03) |
| Sorting on every table list | Click a column title to sort (again = reverse). No script: the tool turns a list table into a CSS grid whose rows take the column rank as `order`; while sorted, the rows-per-page pager steps aside so all rows are sorted. 1,500+ tables on 200+ pages | `tools/add-table-sort.py` (re-run after editing a table: `--refresh`), end of `css/zeno/zeno.css` |
| Arrivals: detailed list (3rd image), compact rows, filter + search | FD-02 rebuilt as a one-line-per-booking list (36 px rows): booking no., guest, room type, room no. + readiness, arrival, departure, nights, ETA, adults, child, rate plan, meal, guest class, agent / corporate, status, payment; optional columns room tariff, advance received, payment mode, mobile, travel details, contact person, caller information, guest preferences, special instructions. Filter: arrival from / to, ETA from / to, room allocation, agent / corporate, guest class, room type, special instructions, payment due, foreign guests – all working (CSS `:has`), live row count. 42 arrivals of the next 30 days | `front-desk/fd-02-arrivals/`, `.arl` in `css/zeno/zeno.css` |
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

## 2026-11-02 – Phone and tablet layout (user request) – laptop view unchanged
* Every module and screen now works on phones (≤ 760 px) and tablets (≤ 1024 px); the laptop view (≥ 1025 px) is pixel-identical to before. Details and how to keep new screens responsive: `docs/RESPONSIVE.md`.
* New `css/zeno/responsive.css` (all rules inside max-width media queries), linked on all 572 pages after the screen CSS by the new `tools/add-responsive.py` (idempotent).
* Menu: on tablet and phone the sidebar is a slide-in menu – ☰ button in the top bar, full labels, ✕ and tap-outside to close; HTML + CSS only (checkbox switch). JavaScript pages: same menu from `js/core/shell.js` (starts closed below 1025 px; the open state is not saved as a preference).
* Phone: compact top bar (menu, date, New, bell, user), pop-ups across the screen, page splits in one column, figure strips / tiles / KPI ribbons two per row, filter fields two per row, setup-home hero stacked, step bars scroll, wide tables / tape charts / printable outputs scroll inside their own box, compact sticky save bar.
* Checks: headless Chrome over all 573 pages at 390, 768 and 1024 px – no page scrolls sideways; laptop screenshots (42 screens × 1440 / 1280 / 1100 px) identical before and after.

## 2026-11-02 – Prompt 20 PRS Purchase Setup (HTML + CSS only) – 8 / 8 Done
* PRS-01 Vendor Master: 24 vendors (Laundry and Engineering vendors kept with their codes; food, liquor, amenities, printing added), views by status and MSME, approval callout for the Financial Controller, Approve / Hold / Blacklist / Release with reasons and row after-states, sortable columns. PRS-P01 vendor sheet (new + one per vendor) with GSTIN / PAN / Udyam / IFSC patterns, RCM flag, categories, bank, documents, PRS-X01 check line.
* PRS-02 categories as cards with vendor counts; PRS-03 approval matrix (PR / PO / rate contract / vendor tabs, GM limits, delegation, test, GM approval after-state); PRS-04 purchase rules with a worked example; PRS-05 payment terms, PO clauses, RFQ / PO templates, numbering.
* Sidebar: "Purchase Setup" in the Setup group of all pages + `js/core/nav.js`; shared `css/zeno/purchase.css`; responsive.css setup-section rule now includes PRS.
* Fixed: LAS-07 and LAS-09 showed their "added just now" row all the time (sortable grid rows ignored the hidden rule).
* Checks: links 0 broken, anchors 0 bad, flows 10 / 10 PASS, device audit 390 / 768 / 1024 / 1280 px clean. Docs: `docs/PRS_*.md`.
* Left: Purchase module (PR, prompt 21) next.

## 2026-11-02 – Design round: tab rail, report cards, match board, KPI cards (user request)
* Quick-view tabs `.hv` (41 pages) and floor / queue tabs `.pq-tabs` are now one chip rail in `css/zeno/housekeeping.css`: pills with a count bubble, picked chip Forest Green with a gold count. Per-screen CSS only sets the picked chip (`background`, `--hv-b-bg`, `--hv-b-ink`). A long rail can be split into labelled rows (`.hv__g[data-l]`, used on ST-06).
* Report library cards (`.rl-list` / `.rl`) moved from seven module stylesheets into `housekeeping.css`: 3 per row (container query, 2 / 1 narrower), a lone last card becomes a full-width row. BQ-09 and FD-22 grids fill their last row the same way.
* Standalone figure strip `ul.hkh__k.loc-k` (LF-06, LF-08, MT-06, MT-11, KT-08, RT-06) is now a row of KPI cards across the full width.
* ST-07 count header compact (4 fields in one row + two slim notes). LA-09 employee strip aligned (scan field, identity bar with role chips). LA-04 board: stage-coloured lanes, cleaner cards. LN-03 all-floors issue list as tiles with a stock bar. LN-04 / LN-05 / LN-08: hero + item chips. LN-10: request tickets, department-tinted stock tiles, entitlement chips. LF-05 matching: match board (report left, suggestions right, score rings, reason chips). LF-06: two balanced location columns.

## 2026-11-02 – "Add" panels fit their fields
- One shared rule at the end of `css/zeno/zeno.css` for `.la-add__f` / `.prs-add__f` (about 40 screens: RTS, BQS, MTS, KTS, LAS, LNS, LFS, MBS, CCS, PRS, STS, …): the fields flow in as many columns as fit (min 200 px) instead of a fixed two, so short forms fill one row; text areas, `.field--wide` and fieldsets take a full row; paddings tightened. Phone width stays one column. No page files changed.

## 2026-11-02 – "Add" panels: columns follow the fields (replaces the entry above)
- `css/zeno/zeno.css` (end): every add panel grid (`.la-add__f` / `.prs-add__f`, 46 screens) now has `la-cols la-cols--N` (N = number of plain fields, set per form in the HTML). The grid has 60 tracks and the fields of each row share them evenly, e.g. 7 fields = 4 + 3, 13 = 5 + 4 + 4, so no row is half empty; fewer columns inside narrower windows (container queries, 1000 / 760 / 460 px).
- In the HTML of those 46 pages the fields were put in order: plain fields, then switches (level with the inputs), then text areas, tables and option groups (full row). Option tiles fill the row; the inset of the option group was removed.
- RTS-02: second row re-shares the width while the licence field is hidden (page CSS).

## 2026-11-02 – Design round 2: spacing, view rail, kitchen cards, figure tiles (user request)
* **Spacing** – `css/zeno/zeno.css` (end): blocks directly under the page (`.cc-kpis`, banners, `.prs-form`, `.hk-sys`, `.dd-chips`, `.variants`, `.paper-bar`, notes under Add panels) always keep the 20 px page rhythm, even where a module sheet set `margin: 0`. A scan of all 878 pages found no touching blocks afterwards (CCS, FNS, ACS, CC-03, FD-18, STS, LAS-07, LNS-04, LFS-04, MBS-05, FN-06).
* **View rail** (`.hv`, `.pq-tabs`, 57 pages) – now one segmented rail like the tab bar: soft track, the picked segment is white with a gold underline and a Forest Green count. The picked state of every page now only says "this one is picked" (`--hv-on-*` tokens, 174 rules updated).
* **Kitchen cards** – KT-02 / KT-03 tickets and KT-06 function cards: equal width and height (`grid-auto-rows: 1fr`), accent bar on top, timer / status as a chip, buttons pinned to the bottom edge in an even two-column grid (KT-03: first action full width). RT-01 status cards equal height as well.
* **Figure tiles** – `.cc-kpi` (28 pages) and the stand-alone `.hkh__k.loc-k` strip (LF, MT, KT, RT): gold tick, large figure, label and muted line, soft glow, hover lift; ok / warn / bad tint the tick and figure.

## 2026-11-03 – Design round (user request)

| Area | Change |
|---|---|
| BQ-03 Venue Diary | Rebuilt: four week cards (events, % of sessions in use), a "week at a glance" map (venue × day, four session squares) and one day board per day (sessions left to right, free slots link to a new event). Week and day are chosen with radio buttons – no script. |
| BQ-07 Event-day Sheet | Event banner, function as big choices, checklist as tiles, extras, incidents; closing steps (actual pax, sign-off, Close function) in a column that stays in view. |
| PR-01 / ST-01 dashboards | New `css/zeno/dashboard.css` (`.dsh`): green hero with the day's headline, five figure cards, 12-column board of cards. |
| PR-09 Service Billing | Summary strip and one card per service PO with a four-step track; certificate form in the open card. |
| `css/zeno/refresh.css` (linked on every page before responsive.css) | Form fields (`.s-grid2/3/4`) flow by content instead of a fixed number per row; tab strips and quick-view rails (`.hv`, `.stabs`, `.pq-tabs`) run the full width with a green picked tab; document totals (`.pq-tot`) as a band; table rows with inputs get room; "Add" panels open from a button in the page header (46 pages: `.add-sw` + `.add-panel`, was `details.prs-add / la-add`). |
| Figure cards | `.cc-kpi` (costcontrol.css) redesigned: coloured edge, label first, large figure. |
| CC-08 Menu Engineering | Four classes as a 2 × 2 matrix with item chips. |
| Filters | Inline filter / report-parameter forms (`cv-filter`, `dd-date`, `pq-rep`; RS-09, RS-24) moved behind the **Filter** button in the page header (37 pages). |
| Figure cards, second pass | The big separate figure cards (`.cc-kpi`, `.hkh__k.loc-k`) became one slim strip: a cell per figure divided by hairlines, a coloured status dot, 24 px figure, note clamped to two lines (costcontrol.css, housekeeping.css). |
| Figure tiles, third pass | `.cc-kpi` and `.hkh__k.loc-k` are now flat white tiles with a thin border (no shading, no strip): small label with a status dot, 26 px figure, quiet note. |
| Filters completed | ~200 list and report screens now have a full Filter panel: From / To dates (backward for registers and reports, forward for events, PM jobs and plans), "As on" for ageing and stock snapshots, plus the dimensions of the screen (outlet, venue, department, status …). 146 panels added, 51 extended. |
| CC-04 Monthly F&B Cost | Months table now lists every month of 2024 – 2026 with Year and Month as separate sortable columns (calendar order); Filter has Year (all years), Month (all 12 months) and Status and filters the table with CSS. The ten report screens that had a short month list (CC-09, CC-R02, CC-R07, PR-R05, ST-R01, FN-R02/R03/R05/R06/R08) now have a Year select and a Month select with all twelve months. |

## 2026-11-03 – Theme Studio and horizontal menu (user request)

| Area | Change |
|---|---|
| Theme Studio | Glass tab on the right edge of every screen (conic orb in the current colours, "THEME") opens a floating studio: menu layout, 12 colour themes, custom brand and accent colour (square + hue slider + hex + eyedropper + 24 quick colours), generated shades with contrast ratio, navigation style (Deep / Brand / Light), corner roundness, Reset, Surprise me. Alt + T, and "Theme & layout" in the user menu. Saved per device (`zenopms.theme`). |
| Whole-product theming | ~75 stylesheets: hard-coded navy / gold / forest hex and rgb copies now go through `--deep`, `--gold`, `--forest`, `--em-*`, `--br-*` and `*-rgb` variables **with the old value as fallback** (default look unchanged – pixel-compared on 14 screens). |
| Horizontal menu | Fixed bar with eight category tabs and mega-panels built from the page's own sidebar (≥ 1025 px), gold sliding indicator, "Jump to…" finder (Ctrl + /), keyboard use. In this mode `--topbar-h` covers both bars. |
| Files | `js/theme/theme-boot.js`, `js/theme/theme-studio.js`, `css/zeno/theme.css`, `tools/add-theme.py`, `tools/theme-audit.mjs`, `docs/THEME.md`; the three tags were added to 885 pages. |
| Exception | The Theme Studio is the one script on otherwise HTML + CSS-only screens (a picker and a saved choice need it). |

| Setup screens | The top bar of every setup screen (RSS, FDS, HKS, LAS, MBS, LNS, LFS, MTS, RTS, KTS, BQS, PRS, STS, CCS, FNS, ACS; 188 pages) no longer shows the search box, the New button and the cashier-shift chip; property, business date, notifications, help and user stay. One rule at the end of `css/zeno/zeno.css`, keyed on `body[data-screen]`. All other screens are unchanged. |
| Light surfaces | New Studio setting "Banners & dark panels" (`data-surf`): hero banners, summary cards, booking-summary ticket, totals bands and the night-audit stepper turn light with the chosen theme colour (about 30 dark blocks found by scanning all 879 pages; `theme.css` section 6). The Light / White menu switches it on automatically. |
| Setup home cards | The amber warning callout inside the step cards of the setup homes (HKS, LAS, MBS, LNS, LFS, MTS, RTS; 23 cards) is gone; the card keeps the **Warning** pill, which now carries the text as a tooltip. The detail is shown inside the screen (e.g. HKS-03). |
| Banners (`.fd-banner`, `.s-note`) | Calmer on all ~118 screens that use them: no tone-coloured left bar, wash gradient, glow or filled icon tile; a flat card with a hairline tone border, a soft round icon, text top-aligned. PRS-01 vendor approval list is now one tidy list with the Approve button on each row (`zeno.css` end, `prs-01-vendor-master.css`). |


## 2026-11-03 – Category tree, item Type and Unit (user request)

Minibar item form: the old **Unit** (Bottle / Can / Pack / Bar) is now **Type**, and a new **Unit** field takes a quantity plus a measuring unit (500 ml, 52 g, 5 litre …). Category › Sub-category › Sub-sub-category added wherever items are defined. The master lists live in Stores Setup and are customisable there; other screens read them.

| Area | Change |
|---|---|
| STS-02 Categories | Three levels: A Categories (overview + **Add category**), B Sub-categories & GL mapping (new sub-category **Coca-Cola range** COK), C **Sub-sub-categories** (47 seeded, e.g. Coca-Cola range › Zero Sugar / Diet Coke / Black / Original; **Add sub-sub-category**). Sub-sub-categories use the GL accounts of their sub-category. |
| STS-03 Units | New section B **Item types** (Bottle, Can, Pack, Bar, Cup, Sachet, Tin, Box, Roll, Kit, Tray, Piece, Pair, Bag, Set; **Add item type**). Units of measure (g, kg, ml, litre, m, nos, dozen …) stay customisable in A (**Add unit**); Weight / Volume / Length / Count units are the ones offered next to a size. Conversions → C, Pack sizes → D. |
| STS-01 Items | Every item form: Sub-sub-category, Item type, Content per item + Content unit; table shows `Category › Sub-sub-category` and `Type · size`; filter Sub-sub-category. The datalists `dl-sub`, `dl-units` that every form referenced but the page never defined now exist (typing suggestions work), plus `dl-subsub`, `dl-types`, `dl-measure`. |
| MBS-02 Minibar items | Form (MBS-P01, 16 forms): Category, Sub-category, Sub-sub-category, **Type**, **Unit** (quantity + unit), pre-filled from the store item. List: new Category column, `MI-01 · Bottle · 500 ml`. MI-13 noodles cup is now type Cup. |
| MBS-06, MB-O03 | "Unit" column → **Type**, new **Unit** column with the size. |
| MB-05, MB-06, MB-R01 | Flat Category filter (Soft drinks / Snacks / Alcohol / Chocolate) → Category, Sub-category, Sub-sub-category filters. |
| LNS-03 Amenities | "Unit / pack size" split into Type, Unit (quantity + unit) and Pack size; Category / Sub-category / Sub-sub-category from the Stores tree. |
| LNS-02 Linen | Sub-category and Sub-sub-category (type or pick) under the existing linen Category (Bed, Bath …). |
| RTS-03 Menu | Sub-sub-category (type or pick) on every menu item and as a chip in the list. |
| ST-06 Stock on hand | Item line shows the full path; Sub-category and Sub-sub-category filters. |
| Left as they are | Unit columns in PR-08, PR-R03, PR-O01, STS-05, ST-02, ST-08 are stock / purchase units from STS-03; BQS-04 and LAS-06 "Unit" are pricing bases (per event, per piece); vendor, lost & found, asset and log-book categories are different lists. |
| Setup-home heroes | Each module keeps its own hero artwork (FDS slab with big figure, HKS mint band with pill figures, LFS dotted slab with tick ring, LAS waves and half-circle gauge, MBS bottle and round badges, LNS graph paper, MTS blueprint hexagon, RTS checker and ticket tiles); **only the colours** now come from the theme through `--hx-*` variables in `setup-home.css` (dark and light). FDS, HKS and LFS were restored from a browser cache, LAS, MBS, LNS, MTS and RTS were rebuilt from screenshots (close, not byte-identical). |
| Flaws fixed | RSS-01 hero: picked "Show" chip was white on white and a white strip split hero and footer (`.sh__hero > * + * { margin-top: 0 }`); FD-12 / 28 / 30 / 31 picked tab text was white on white (`refresh.css`); LA-03 picked-tab count chip unreadable; the quantity + unit row of the item forms (MBS-02, LNS-03) now wraps instead of stacking at odd widths, and 97 stray `None` strings in MBS-02 options are gone. Checked with `node tools/theme-audit.mjs contrast …` (all pages, default and light mode). |
| Hero colours checked | `tools/theme-audit.mjs heroes`: all nine setup-home heroes × 12 presets × light / dark banners, lowest text contrast ≥ 4.5 : 1 (light-mode small text and kicker darkened to get there); extreme custom colours checked too. |

## 2026-11-03 – Owner App & Multi-property Setup (OWS) and Module (OW)
- **OWS-01 … 05 + X01** in `owner-app-and-multi-property-setup/` (sidebar item "Owner App Setup", section strip). **OW-01 … 09, X01 … X04, O01, R01 … R05** in `owner-app-and-multi-property/` (sidebar group "Owner App", Management category of the horizontal menu).
- New shared stylesheet `css/zeno/owner.css`; `.ow-hero` / `.ow-route` added to the light-banner list of `css/zeno/theme.css`.
- Demo story: 5-hotel Zeno group (`docs/OWS_DEMO_DATA.md`, `docs/OW_DEMO_DATA.md`); Kochi figures equal AN-03, MS-05, RV-02, FN-01 / FN-09, BQ-04, DA-03.
- MSS / MS trackers converted to the 6-column layout (build progress now counts them – 40 → 42 prompts).
- Checks: links 0 broken, anchors 0 bad, flows OWS 12 / 12 and OW 17 / 17, overflow audit 360 – 2560 px 0 problems, theme audits 0 problems.
- Left: prompts 44 LG, 45 AD, 46 IN, 47 SY.

## 2026-11-03 – User & Access Management (LG)
- LG-01 … 11, P01, P02, X01 … X05, O01, O02, R01 … R05 in `user-and-access-management/` (LG-03 a page per user, LG-05 a page per role); `css/zeno/access.css`.
- Horizontal menu: the new group sits in the Tools tab renamed **Admin**; Food & Beverage → **F&B**; bar breakpoints 1270 / 1510 / 1685 px (9 tabs fit 1025 – 1950 px); `tools/theme-audit.mjs` studio expects 9 tabs.
- Reverse links: RSS-24, FDS-22 banners; HKS-04 'Create login' → LG-03. Coming-next anchors AD-01, AD-08, IN-01, SY-01.
- OWS names that clashed with HR staff renamed (Harish Shenoy, Mathew Kurian, admin Rohit Das).
- Checks: links 0 broken, anchors 0 bad, flows 19 / 19, overflow 360 – 2560 px 0, theme audits 0.

## 2026-11-03 – Super Admin modules finished, phone round, code audit

- **Prompts 45 AD, 46 IN, 47 SY built** (property administration, integrations, system & audit) – trackers `docs/AD_ / IN_ / SY_BUILD_TRACKER.md`; LG-01 links relinked; sidebar groups in the Admin tab.
- **Phone round (54 items of the user's sheet)** – all in phone media queries; laptop unchanged. Tables → cards on 1,503 pages (`tools/add-mobile-cards.py`), one header grid for every screen, tab tiles, step dots, filter boxes, document headers, heroes, room board chips, guest profile, lockers, opening float, RS-20 deadlines and cards, HK-03 room badge, setup-home hero. Phone audit 1,704 pages at 390 px: see `docs/checks/phone-audit.json`.
- **Code audit** – `tools/code-audit.py`: every CSS / JS / Python file now opens with a comment saying what it is for (60 added), 3 empty CSS rules removed, 282 very long selector lines split one selector per line. No Python page builders are left in the project (the kits live in `../live screens_ARCHIVE/`); the 13 small tools in `tools/` are all in use (`tools/README.md`).
- **Documents vs project** – `tools/doc-coverage.py`: all 1,556 codes of every build tracker (screens, tabs, pop-ups, outputs, reports, background processes) exist in the pages.


## 2026-11-04 – Phone round 2 (user: header, icon-only buttons, stacked text, alignment on every screen)

Phones only (≤ 760 px). All new CSS is at the end of `css/zeno/responsive.css` ("Phone round 2026-11-04" and the blocks after it), every rule inside `@media (max-width: 760px)` – the laptop and tablet views are not touched. Markup additions are classes / attributes that have no style outside the phone query.

- **Page header** – breadcrumb is one "‹ Parent" link; titles smaller; **Filter = funnel icon only** (the dot still shows when a filter is set); secondary buttons whose icon says it all (download, upload, print, refresh, edit, view, history, delete) are 42 px icon squares and share the line of the search / filter icons (`tools/add-header-icons.py` marks them `ph-ic` / `ph-icons`, 586 buttons on 456 pages). Extra buttons beside the filter (Reassign selected …) get a line of their own; a lone Filter button no longer leaves a blank gap; the Theme tab is a small orb that covers nothing.
- **Long titles** – `tools/add-title-split.py` splits "Statement of Account – Kerala Tourism …", "Ledger 4203 · F&B – …", "Purchase Requisition PR-2026-00404" into a short name and a quiet detail line (546 pages); same words on the laptop.
- **Property Groups (OWS-01) type / parent type** and every other matrix card – cells that hold a field, a list or a number take two places (or the whole row) instead of a quarter of the row, so no word is stacked letter by letter (`tools/add-mobile-cards.py` now marks `data-w` / `data-w2`, dashes-only cells are left out of cards).
- **Other fixes** – icon-left dashboard tiles (Lost & Found, Linen, Minibar, Engineering) stacked icon-on-top; setup section links as even tiles; report rows (RS-21, BQ-09) as cards; figure tiles show their whole value; pop-up header with "← Back" on its own line; label / value rows in pop-ups stacked; task sheet (HK-06) header and task lines; QR labels, layout chart, signature lines, room chips, device frame of MT-14, system dashboard; short pager (1 … current … last); inline filter rows of reports as a 2-column grid; save bar buttons share the width.
- **New tools** – `tools/phone-flaws.mjs` (finds stacked / narrow / broken words, clipped text, off-screen boxes, cut fields, overlaps – on every page, with every `<details>` open and the first eight pop-ups of each page), `tools/phone-shots.mjs` + `tools/montage.py` (phone screenshots as contact sheets), `tools/phone-pick.py` / `tools/phone-pick-modals.py` (choose pages / pop-ups), `tools/flaw-summary.py` (groups the findings).


## 2026-11-04 – Phone round 3 (user's screenshot list: blank space in headers, fields, cards, pop-ups)

Phone only (≤ 760 px), see `docs/RESPONSIVE.md` "Phone round 3". New tools: `tools/add-field-pack.py` (data-fw on every `.field`), `tools/add-phone-labels.py` (ph-x spans in pop-up footers), `tools/add-phone-dropdowns.py` (popover dropdown for chip rails). `add-mobile-cards.py` no longer counts sr-only labels as long values. Also classes `pb-back` on back links (paper bars and header actions), "Approve and activate" -> "Approve" on a phone.

## 2026-11-04 – Change round (reservation, hotel setup)

Full list, rules and gotchas: `docs/CHANGE_ROUND_2026-11-04.md`. Patch scripts: `docs/change-round-2026-11-04-scripts/`.

| Change | Where |
|---|---|
| "Open · Counter" removed from the top bar; "+ New" removed on Reservation Setup | every page; `setup/` |
| Welcome page without figures; start-page option; sign-in lands on the welcome page | CM-06, RSS-02, CM-01 |
| Rate grid and Channel manager in hotel setup | RSS-02 tab "Rates & distribution" |
| New screens Room Allocation, Expected Arrivals, Pick-up Performance | RS-25, RS-26, RS-27 |
| New reports: availability chart, agent detail, out of order, out of service, occupancy; cancellation and no-show rebuilt | RS-21 (RS-R23 … R27, R10, R11) |
| Company code from the name, seasonal rate grid, upload, extra discount, "Visible on" | RS-19 |
| Contract rates at booking, rate for each night, 5-room limit and convert to group, no-room over-booking flow | RS-05 |
| Export pop-up with filters | RS-06, RS-25/26/27, RSS-04, RSS-08, FD-16, FD-37, 11 FDS pages |
| Optional over-booking and waitlist, approval route, group and extension rules | RSS-11, RSS-14, RS-16 |
| Group rates by category, occupancy and meal plan; meal plan per day; price per room; group confirmation with day-wise rates | RS-14 |
| In-house bookings can be extended or changed; each extra night takes the rate loaded for that date, with discount or own price | RS-08 (50 bookings), button on RS-07 |
| Confirmation documents list each night and the total room rate | RS-11 (121 documents on 114 bookings) |

## 2026-11-04 - accent bars removed (user)

Coloured bars on the left, top, right and bottom edges of cards, banners, tiles, toasts and list rows are gone (44 stylesheets; CSS only, no page changed). Where the bar was the only colour cue, a 1 px tinted outline or tinted background replaces it (MT work orders and chips, KTS timers, FD-01 key). Kept: tab underlines, timelines with dots, table total lines, printed-document header rules, sidebar active marker, RS-04 Today column. Rule 0 in docs/DESIGN_RULES_FROM_FEEDBACK.md. Checked by a computed-style audit on 36 screens at laptop width.

## 2026-11-04 – Design round from the user's 11 screenshots
Phone cards centred with a compact footer; headers on one line; RS-04 chart cards; RS-25 Room No. column (laptop and phone); option groups on one row; tabs as separate tiles on every screen (laptop and phone); FD-23 tab gap; IN-03 Show button; decorative background grids removed (HK next-screen art, HK-02, HKS-16, and the FDS-01, MTS-01, LNS-01, LFS-01, MBS-01, RTS-01 heroes). See `docs/RESPONSIVE.md` "Phone round 4" and `docs/change-round-2026-11-04-scripts/patch_design_round4.py`.

## 2026-11-04 – Home launcher scene (user)

CM-06 now has no content: the welcome banner, the module tiles and the help box are off the page, and one full-page illustration takes their place (the hotel at blue hour on the Kochi backwaters, windows lighting up floor by floor, Chinese fishing nets dipping, a houseboat, palms). HTML + CSS only, theme colours only, class prefix `zsc-` (`.hs` is taken in `fd.css`). The sidebar and top bar stay, and every module opens from the menu. The help box stays in the HTML with `display: none` for the screen code; the Change property pop-up, which only the banner opened, was removed (the top bar has its own).

## 2026-11-04 – Home Launcher Setup and five more designs (user)

CM-06: the top-bar search and + New are gone (this page only; the other pages keep them); the default scene is unchanged. New screen **CM-07 Home Launcher Setup** (`common/cm-07-home-launcher-setup/`, Setup menu, first item): choose Default, or Customise with one of five designs (The Grand Lobby, Infinity Pool at Sunset, Architect's Blueprint, Tropical Papercut, Hotel Cutaway) or an uploaded wallpaper (fit, position, darken), with a live preview. Designs are standalone pages in `common/cm-06-home-launcher/scenes/`, shown in a frame by `home-launcher.js`; they use the theme colours. Builder: `../live screens_ARCHIVE/home-scenes-2026-11-04/build_scenes.py`.

JavaScript exception to the HTML + CSS rule: upload and saving cannot work without a script. The choice and the reduced picture are in localStorage (`zenopms.home`, `zenopms.home.wallpaper`), so **per browser, not per hotel or user, until the backend stores them**. Backend needs: save the choice and the wallpaper per property.

## 2026-11-04 – Live server cache rules (user)

The live site (Hostinger, `pms.ascendingsoftware.com`) sometimes showed CM-06 with black, unsized shapes: `cm-06-home-launcher.css` was not applied. The files on the server match the project. Hostinger caches CSS and JS for 7 days but not the HTML, so a browser can pair new pages with old styles. New `live screens/.htaccess` makes browsers re-check HTML, CSS, JS and SVG files (`Cache-Control: no-cache`). It must be part of every upload; it has not yet been checked on the server. One test round also had dropped connections (9 of 65 requests), source unknown; `.htaccess` does not fix that.

## 2026-11-04 – Pop-up styles for script-built pages (user)

RSS-01 showed the account menu, + New menu and command palette as plain browser buttons and lists: their CSS rules were lost when the old stylesheets were retired. Added to `css/zeno/legacy.css` (loaded only by RSS-01, CM-01, CM-02, Coming next, the root page and some dev tools): popover, menu, palette, tooltip, drawer, notifications, help, shortcuts, toasts, kbd, top bar search, input with icon, empty state; the bell badge is back on the bell. All colours are theme variables. Checked on RSS-01 at laptop size and the account menu at phone size. Toasts, tooltips and the shortcuts dialog were not opened. About 100 other script-component classes (tables, calendars, charts and so on) still have no CSS; the pages checked do not show them, so dev tools may still look plain.

## 2026-11-04 – Top bar buttons removed (user)

RSS-01: no Command palette button and no + New (`js/core/shell.js`, this screen only; Ctrl+K still opens the palette). CM-07: no search and no + New (button and its pop-up removed from the page). RSS-02 to RSS-26 keep their search and + New. Upload package for the live server: `live screens/zeno-update-2026-11-04.zip` (legacy.css, shell.js, CM-07 index.html).

## 2026-11-04 – Caste surnames on the sign-in page (CM-01)

The seed already had the new names, but the demo accounts list reads the demo database saved in the browser, so browsers that had opened the app before the rename kept showing Nair, Pillai, Menon, Varma. `SCHEMA_VERSION` is now 4 and `js/core/store.js` `migrate()` renames names and name-based emails in saved data, keeping everything else. Test added in `js/test/core.test.js`. Still open: the test "has every main screen" in `js/test/ui-logic.test.js` expects 51 screens and the registry has 54.

## 2026-11-04 – RSS-01 made static; unstyled-component audit

**RSS-01 Setup Home is now HTML + CSS.** It was the last working screen built by script: a 961-byte page that fetched 72 JavaScript files and parsed 1.7 MB of demo data before showing anything, so sidebar and top bar vanished and came back. It now has the same shell as RSS-02 and the design of FDS-01 (`setup-home.css`); 2 scripts (theme only). Data was captured from the mock service; change dates moved 13 days back to end before the demo business date 22 Oct 2026; internal record ids replaced by readable names; live sign-in rows left out. RSS-O01 and RSS-O06 are sections of the page. The old script is in `../live screens_ARCHIVE/rss-01-javascript-2026-11-04/`; RSS-01 removed from the scenarios in `js/verify/built.js`.

**Classes with no CSS.** `js/components/` wrote classes that had no rule (table toolbar, sort buttons, tabs, switch, stepper, list box, calendar, charts, skeleton …), so browser-default buttons showed. Rules added to `css/zeno/legacy.css` (linked only by script-built pages), including `--chart-1…6` and print output.

**Static pages.** `.hr-bar` on AN-05 / AN-06 measured 0 px (sheet not linked); raw check boxes on FNS-04 and AC-05 now use the `.sw` switch. `css/zeno/refresh.css` ends with copies of such rules at zero specificity (`:where`), so a screen's own rule always wins.

**Checks kept:** `python tools/class-audit.py` (classes without a rule, per page's linked sheets) and `node tools/control-audit.mjs http://127.0.0.1:5501 8` (controls with the browser's default look). Reported `dd-btn` on 3 HKS pages is a phone-only control, hidden at laptop size. Many other classes in the class audit are filter hooks and need no style.

**Still script-built:** CM-01 login, CM-02 search, Coming Next, root redirect, dev-tools.

## 2026-11-05 Dead-end audit
Audit of all setup fields against the screens that use them, options with no setup source, duplicated settings, stale links, unreachable pop-ups, dead buttons. Register and fixes: `docs/flow-audit/DEAD_ENDS.md`. Scripts: `docs/flow-audit/scripts/`. Tools: `tools/flow-*.py`.

## 2026-11-05 Click round
Every in-page control checked in a real browser after the user found Add contact (RSS-02) dead. 20 new pop-up forms on RSS-02, RSS-12, RSS-15, RSS-18, RS-05, RS-10, RS-14, RS-15, RS-18, RS-19 and RS-25; 277 links that opened only Done now open them; small dead links fixed on BQ-02, MT-O02, RT-03, RS-04 and STS-05. Register and what was left: `docs/flow-audit/DEAD_ENDS.md` section 10.

Second pass the same day: every form that only reloaded its page now ends on a message and keeps the tab (2,166 buttons); filter and report panels and file actions have their own messages; STS-05 lists its 29 items; RS-05 ids are unique; site map links resolved. See section 10 of the register.

## 2026-11-05 Design fault round
User's screenshots: clipped text, buttons touching tables, form panels too close to the top, half-empty KPI strips and step bars, Discount split in two rows, card outlines cut off, lone fields with empty space beside them, no way to add a currency. Audited every page with every tab, add panel and pop-up open; fixed at the shared rule, in `css/zeno/refresh.css` sections 6 and 7.

- **Toolbars:** explanation and button on one row, 14 px above the list. **Add panels:** 20 px above the first field. **Step bars, KPI strips, tab strips:** use the full width. **Long values:** end in "…".
- **Forms:** fields share the row by content in pop-ups and `la-cols` forms too (laptop, ≥ 1025 px). 56 form grids that directly followed each other were merged. A `la-cols` form without a count (AC-09, KTS-01, KTS-02, LAS-09) crushed its fields; fixed.
- **Screens:** RS-05 side column cut its cards' outlines; RS-05 Discount now one row; RS-02 availability table carried the avatar class `rs02-av` (28 px box); RS-02, RS-10, RS-16 repeated header buttons; RT-05, HK-23, ST-01 overflowed their cards; printed sheets grow with a wide table.
- **Add options:** 85 new "Add …" buttons and pop-ups on setup lists that had none, including Add currency on RSS-23 and FDS-14; `docs/flow-audit/scripts/fix_list_add_rows.py` (fields come from the list's own columns; idempotent). Logs, prints and fixed grids (one row per room type, role and so on) were left without one on purpose.

**Checks kept:** `node tools/fast-serve.mjs 5533`, then `node tools/design-audit.mjs http://127.0.0.1:5533 1440x900 8 out.json` and `node tools/add-option-scan.mjs http://127.0.0.1:5533 out.json setup`. The audit reports some false positives by design (designed gaps of 6 px, sticky footers, one-sentence notes).

## 2026-11-11 – Tab bars: picked tab built differently from the others (user screenshot)
- **Fault:** FD-12, FD-28, FD-30 and FD-31 still carried an older underline-tab style (`fd.css`, a card around tabs + panels) next to the newer separate-tile tabs (`refresh.css`). The picked tab had no fill and a gold underline bar while the other tab was a white tile that lifted on hover, so the bar looked broken.
- **Fix:** removed the FD-12/28/30/31 underline rules from `css/zeno/fd.css` and the matching ink-colour override from `css/zeno/refresh.css`; these four screens now use the same tiles as every other screen (picked tab filled in the brand colour).
- **Check (new):** `node tools/tab-audit.mjs http://127.0.0.1:5533 1440x900 6 out.json [pathPrefix]` compares the tabs of every bar (height, top line, fill, underline bar, corner radius). All 1,709 pages clean after the fix. Run it after adding any new tab style. In Git Bash set `MSYS_NO_PATHCONV=1` before passing a path prefix such as `/front-desk/`.

## 2026-11-11 – One line on laptops (user screenshots)
- **Option chips:** a group of 2–8 chips (`.fd-multi`) stays on one row while each chip keeps ≥ 112 px (`css/zeno/choices.css`, ≥ 1025 px). LA-06 Type gets the roomier share of its header row.
- **File picker** (e.g. LN-05 Photo) shares the row with its neighbours instead of taking a row of its own (`css/zeno/refresh.css`, forms and pop-ups).
- **Row buttons** (`.mr-acts`, `.vn-acts`, `.gl-acts`, `.sk-acts`, `.bq-acts`, `.ch-acts`, `.ms-acts`, or loose `.btn`s in a cell) sit side by side; HK-23 has its own override.
- **Check (new):** `node tools/oneline-audit.mjs http://127.0.0.1:5533 1440x900 6 out.json [prefix]` lists chip groups and cell buttons that wrap. Left on purpose: groups in boxes too narrow for one line (HKS-17, IN-02, LA-03), 8-chip groups in a 789 px box (TXS-04, FDS-28) and the DA-05 Assign pop-up.

## 2026-11-11 – Change round (user): group enquiries, pick-up today, shift handover, room calendar, partner reference, tax-inclusive price, GRC, report dates
Read `docs/CHANGE_ROUND_2026-11-11.md` (table of every change, checks, open points). New screens: Shift Handover **RS-28 / FD-39 / RT-12 / HK-24 / MT-15** (`css/zeno/handover.css`); sidebar item added to 1,708 pages. Changed: RS-01, RS-02, RS-03, RS-04 chart, RS-05, RS-06, RS-07, RS-11, RS-14 new group, RS-17, RS-23, FD-02, RSS-14, DAS-01, FD-22 and ~100 report pages (From / To + Download, `.rpb` in `refresh.css`). Scripts: `docs/change-round-2026-11-11-scripts/`. `tools/check-anchors.py` now ignores `?query`.
