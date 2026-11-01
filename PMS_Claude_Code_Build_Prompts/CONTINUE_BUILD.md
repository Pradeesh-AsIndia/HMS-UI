# CONTINUE_BUILD – where the build stands and how to carry on (any Claude account)

**Say to Claude Code on any account:** "Continue the build by reading `PMS_Claude_Code_Build_Prompts/CONTINUE_BUILD.md`."

> **Status line (updated after every screen):**
> <!--STATUS-->2026-11-01 · Prompt 18 BQS **finished** (10 / 10 Done, F1 PASS). NOW: prompt 19 BQ Banquets & Events – brief already in docs/BQ_BUILD_INSTRUCTIONS.md, spec text in docs/spec-text/bq_*.txt; tracker + demo data; module kit pattern ../live screens_ARCHIVE/kt-builders-2026-11-01/ (kt_lib.py, add_group_kt.py – Banquets group after Kitchen). Settings in docs/BQS_DEMO_DATA.md (venues, rates, packages, policies, numbering next EVT-2026-0158 / BEO-2026-0422). BEOs already on KT-06: BEO-2026-0418 Infosys leadership conference 22 Oct Periyar Hall 120 (tea 10:30, lunch 13:00 Conference full day, tea 15:30), BEO-2026-0421 Kurian family dinner 19:30 Meenachil 45 (Non-veg Gold), BEO-2026-0412 wedding reception 21 Oct Periyar 300 (Non-veg Platinum); replace coming-next #BQ-05 (KT-06 links) with the real BEO pages. Repo: github.com/Pradeesh-AsIndia/HMS-UI (branch main). Finished: 01 HKS, 02 HK, 04 LAS, 05 LA, 06 MBS, 07 MB, 08 LNS, 09 LN, 10 LFS, 11 LF, 12 MTS, 13 MT, 14 RTS, 15 RT, 16 KTS, 17 KT, 18 BQS · Skipped: 03 HM<!--/STATUS-->

## 1. What to read, in this order
1. `CLAUDE.md` (project rules) and `docs/DESIGN_RULES_FROM_FEEDBACK.md` (the user's design rules – they win over the prompts).
2. This file, then `PMS_Claude_Code_Build_Prompts/BUILD_PROGRESS.md` (checkbox list of every prompt and every screen code).
3. The prompt being built (see the status line) – it is also saved in `docs/` as `<CODE>_BUILD_INSTRUCTIONS.md` – and its tracker `docs/<CODE>_BUILD_TRACKER.md`. Continue from the first tracker row that is not `Done`.
4. For Housekeeping: `docs/HKS_HANDOFF.md` §6, `docs/HK_DEMO_DATA.md`, spec text `docs/spec-text/hk_*.txt`.

## 2. Order of the prompts
`00_README_Build_Order.md` – a setup before its module, then the numbers 01 → 47 (Housekeeping, Department, Management, Super Admin). The functional specifications / inventories / GM approvals of each module are the PDFs under `docs/03 - Housekeeping/`, `docs/04 - Department/`, `docs/05 - Management/`, `docs/06 - Super_Admin/`, `docs/07 - Finance/`; extract the text into `docs/spec-text/<code>_*.txt` before starting a module (as done for HK).

## 3. How each screen is built (summary – details in the prompt Part A/B and the HKS handoff)
* HTML + CSS only, no `<script>`. One folder per screen: `<module>/<code>-<name>/index.html` + `<code>-<name>.css`. Shared module CSS in `css/aviv/<module>.css`.
* Unbuilt HK screens already exist as stubs (marker `<!-- hk-coming-stub -->`): replace the stub section inside `<main>` – keep the shell (sidebar, top bar, breadcrumb) exactly as it is.
* For a new module: copy the shell of a built page, add the module's sidebar group to every page, create the tracker from the prompt's Part J and the stubs.
* Premium look: navy hero / command cards (rule 24), callouts (25), `dt--hug` tables (26), room status colours `hk--<code>` (29).
* After each screen: `python tools/check-links.py` (0 broken) · `python tools/check-housekeeping.py` (0 problems) · screenshot at 1440 and read it · mark the tracker row `Done` with evidence · **`python tools/build-progress.py`** (ticks the checkboxes) · update the status line above.

## 3b. Optional helper scripts (2026-10-29)
HK-02 onwards were written with small Python helpers that splice hand-designed HTML into the stub pages (the stub shell is kept byte-for-byte). They are archived in `../live screens_ARCHIVE/hk-builders-2026-10-29/` (`hkpage.py` = helpers: `fill()` for a stub page, `new_page()` for outputs, `modal()`, `sel()`, `radios()`, `toast()`…; `build_hkNN.py` + `hkNN.css` per screen; `stubs/` = the original stub pages; `hk_board.py`/`hk_data.py`/`sheets.py` = the room / task data). To reuse: copy the folder to a scratch place, set `PROJ` in `hkpage.py`, run `python build_hkNN.py`. **Never run a builder over a page that was edited by hand afterwards** – the HTML in the project is the source of truth.
Patterns used: one modal per pop-up opened per record by a hidden `:target` marker inside it (`#p01-NNN`, `.modal:has(.pm:target)`), per-record content shown by generated CSS rules; toasts shown by `body:has(.pm[id^=…]:target)`; views as radio inputs; tabs as `:target` or radios.

## 4. If the usage limit is close
Mark the half-done screen `Building` in its tracker with what is missing, update the status line above, run `python tools/build-progress.py`, stop.

## 5. Session log
| Date | What was done |
|---|---|
| 2026-10-29 | Verified HKS complete. Added `tools/build-progress.py` → `BUILD_PROGRESS.md` + `/dev-tools/build-progress/`. Started HK-02. |
| 2026-10-29 | **Prompt 04 LAS finished** (18 / 18 Done, 0 broken links). Prompt 03 HM skipped by the user (marked SKIPPED in BUILD_PROGRESS via `SKIPPED` in tools/build-progress.py). |
| 2026-10-31 | Project put under git (repo Pradeesh-AsIndia/HMS-UI). LA-08 verified and fixed (challan column widths, LA-P06 select per challan, Save button); built LA-09 Uniform Exchange, LA-10 Machines & Run Log (with HK-P08 copy and the #started-07 after-state from LA-07), LA-11 Laundry Reports + LA-R01…R09; LA-X01…X05 recorded as static equivalents. 34 / 40 LA rows Done; only the six outputs LA-O01…O06 remain. |
| 2026-10-31 | Built outputs LA-O01 bill, O02 tags, O03 vendor challan (2 copies), O04 delivery slip, O05 linen exchange slip, O06 guest message – every anchor the screens link to exists; LA tracker 40 / 40 Done. Final gate (workflows + final documents) still to do. |
| 2026-11-01 | **Prompt 18 BQS finished** – BQS-01 venues, 02 sessions and rental (day-type tabs, rate versions), 03 packages, 04 extras, 05 policies (GM approval), 06 templates, 07 codes and numbering, O01 banquet kit; sidebar item Banquets Setup + section strip. Kit `../live screens_ARCHIVE/bqs-builders-2026-11-01/`. |
| 2026-11-01 | **Prompt 17 KT finished** – KT-01 sign-in, 02 station tickets (tap / bump / 86 KT-P01), 03 expo, 04 all-day, 05 availability, 06 banquet production, 07 recall, 08 performance, O01, R01–R03; Kitchen sidebar group; RT-03 links open KT-02. Kit `../live screens_ARCHIVE/kt-builders-2026-11-01/`. |
| 2026-11-01 | **Prompt 16 KTS finished** – KTS-01 stations, 02 routing (KTS-X01 check), 03 timers; sidebar item Kitchen Display Setup. Kit `../live screens_ARCHIVE/kts-builders-2026-11-01/`. |
| 2026-11-01 | **Prompt 15 RT finished** – 10 screens (RT-03 per open check, RT-05 per bill), 7 pop-ups, 4 outputs, 10 reports, X01–X06; Restaurant sidebar group + “+ New → Room Service Order”; KT-02 placeholder. Kit `../live screens_ARCHIVE/rt-builders-2026-11-01/`. |
| 2026-11-01 | **Prompt 14 RTS finished** – 10 screens, RTS-P01 (per item), P03 import, X01–X03, O01 printed menu per outlet; sidebar item Restaurant POS Setup. Kit `../live screens_ARCHIVE/rts-builders-2026-11-01/` (imports the MTS helpers from build_mts.py). |
| 2026-11-01 | **Prompt 13 MT finished** – 14 screens (MT-03 = 23 work order pages, MT-08 = 26 asset pages with :target tabs), 7 pop-ups, 3 outputs, 9 reports, X01–X07 static equivalents; Engineering sidebar group + “+ New → Work Order”; ST-04 placeholder. Kit `../live screens_ARCHIVE/mt-builders-2026-11-01/` (mt_lib.py on LA-02, build_mt1 / 1b / 2 / 3). |
| 2026-11-01 | **Prompt 12 MTS finished** – 12 screens, MTS-P01 (per code), P02 (per asset), P03 import, X01 / X02, O01 QR labels, O02 PM plan; sidebar item Engineering Setup; HK-P08 trades and problem codes from MTS-02. Kit `../live screens_ARCHIVE/mts-builders-2026-11-01/`. |
| 2026-11-01 | **Prompt 11 LF finished** – 9 screens (LF-03 = one page per item, 25 pages, :target tabs), 7 pop-ups, 4 outputs, 5 reports; Lost & Found sidebar group + “+ New → Found Item” on every page; FD-23 / FD-22 / FD-O11 renumbered into one register (LF-2026-0101…, LR-2026-0028/0029) with a banner to LF; HK-03 found-item links → LF-P01. Kit `../live screens_ARCHIVE/lf-builders-2026-11-01/` (build_lf1–3 import each other – build_lf1 re-runs when imported). |
| 2026-11-01 | **Prompt 10 LFS finished** – 6 screens, LFS-P01 / P02 (one sheet per record), X01, O01 retention policy sheet; sidebar item Lost & Found Setup (Setup group, nav.js); FDS-24 banner → LFS. Kit `../live screens_ARCHIVE/lfs-builders-2026-11-01/` (nav_lfs.py wraps add_setup_nav.py; shots.sh = headless screenshots with --virtual-time-budget so the page fade-in has finished). |
| 2026-11-01 | **Prompt 09 LN finished** – 11 screens, 5 pop-ups, 3 outputs, 7 reports; Linen sidebar group; HK-23 / LA-06 / LA-08 / LA-09 linked; PR-02 and ST-P01 placeholders. Kit `../live screens_ARCHIVE/ln-builders-2026-11-01/`. |
| 2026-10-31 | **Prompt 08 LNS finished** – 7 screens, LNS-P01, X01–X03, O01; sidebar item Linen Setup; fds.css title-rail now for every setup module. Gotcha: Git Bash turns a `/path` argument into `C:/Program Files/Git/path` – pass URLs inside scripts, not as shell arguments. |
| 2026-10-31 | **Prompt 07 MB finished** – 9 screens, 4 tabs, 6 pop-ups, 3 outputs, 7 reports; Minibar sidebar group on every page; HK-03 / FD-14 / FD-08 linked into the module (real minibar data on HK-03). Builder kit `../live screens_ARCHIVE/mb-builders-2026-10-31/` (write scripts with the Write tool – Git Bash heredocs mangle backslashes). |
| 2026-10-31 | **Prompt 06 MBS finished** – 7 screens, MBS-P01, X01–X03, O01–O02; Minibar Setup in the Setup sidebar of every page; new `css/aviv/minibar.css`, icon `minibar`; title-rail settings now for every setup module (fds.css); `tools/check-links.py` finds module folders by itself, new `tools/check-anchors.py`. Builder kit: `../live screens_ARCHIVE/mbs-builders-2026-10-31/`. |
| 2026-10-31 | **Prompt 05 LA finished** – final gate: new tools `tools/nav-map.py` (navigation map of a module) and `tools/flow-check.py` (workflow click paths from `docs/checks/<code>-flows.txt`); fixed 4 dangling anchors and 2 stale placeholder links; FD-11 Laundry order button. |
| 2026-10-29 | **Prompt 02 HK finished**: HK-02 … HK-23 with all pop-ups, outputs HK-O01…O07, reports HK-R01…R13, background processes (System notes). 80 / 80 rows Done; check-links 0 broken; check-housekeeping 0 problems. Final documents: `docs/HK_NAVIGATION_MAP.md`, `docs/HK_FLOW_INDEX.md`, `docs/HK_FINAL_VERIFICATION.md`. Shared HK patterns added to `css/aviv/housekeeping.css` (.hkh, .hv, .pm, .pr, .hk-sys). |

## 6. Next: prompt 05 LA – Laundry Module (03 HM was skipped by the user on 2026-10-29)
1. Copy `PMS_Claude_Code_Build_Prompts/1_Housekeeping/05_LA_Laundry_Module_Build_Prompt.md` to `docs/LA_BUILD_INSTRUCTIONS.md`; create `docs/LA_BUILD_TRACKER.md` from its Part J (folders `laundry/la-NN-name/`); extract the PDFs in `docs/03 - Housekeeping/Laundry/PRAD-12 …/` with `pdftotext -layout` into `docs/spec-text/la_*.txt`.
2. Use the LAS records (`docs/LAS_DEMO_DATA.md`: services, prices PV-2026-01, LND / DRY, vendors V-1021 / V-1034, machines, programmes, locations, LDY-/LCH- numbers) and the HK story (rooms, guests, attendants; HK-03 links laundry pickup to `coming-next/#LA-P01` – relink to the real LA-P01 when built, and LAS-10 "Preview bill" to LA-O01).
3. Add a **Laundry** sidebar group (like the Housekeeping group) to every page and `js/core/nav.js`; page shells can be made with `lpage.py` (archive folder) using the HKS-02 template and `nav=`.
4. Then 06 MBS → 07 MB → … in the order of `00_README_Build_Order.md`.
