# LF build tracker – Lost & Found Module (HTML + CSS only)

> Brief: `docs/LF_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/lf_*.txt` · Demo story: `docs/LF_DEMO_DATA.md` · Settings: `docs/LFS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LF-01 | Lost & Found Dashboard | Main screen | lost-and-found/lf-01-lost-and-found-dashboard/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): navy hero (greeting, Record found item → LF-P01, Record lost report → LF-P02, Matching, Disposal), red alert for the iPhone not yet in the safe, 7 tiles (found today 4, in storage 17, open reports 3, matches 2, ready / to ship 1 · 2, due 4, perishables 1) each opening its filtered list, storage by category, today’s activity, System note LF-X01…X04. |
| LF-02 | Found Items Register | Main screen | lost-and-found/lf-02-found-items-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 25 items with photo tile, item no. (tag), category + value class, where / when / finder, linked guest, location + retention until, status (all 10 statuses); views Open 18 / Found today / Valuables / Contacted & ready / Due / Perishables / Closed / All; header search + filter (date range, category, status, where found); New item → LF-P01 → #added (LF-2026-0113 row + toast + tag link); Print tags → LF-O01; fits at 1280 px. |
| LF-P01 | Found Item Entry | Pop-up | lost-and-found/lf-02-found-items-register/#lf-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): full-screen form – item no. (auto), date-time (max now), where found radios with room number / area by :has(), linked stay (LF-X03), category (14), value class + raise to valuable, description, photos (required, camera), found by (current user), custodian, witness shown for cash / jewellery, storage location with BR-02 warning, tag no.; empty Save blocked; Save & print tag → #added. Also opened from LF-01, HK-03 and + New. |
| LF-03 | Item Detail | Main screen | lost-and-found/lf-03-item-detail/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one page per item (index = LF-2026-0107, lf-2026-NNNN.html for the 24 others): photo, status, value class, found / storage / linked guest / lost report facts, next-step callout, actions Print tag, Contact guest, Move, Dispose (disabled with the reason until retention ends), Release / ship; closed items show disabled actions with reasons. |
| LF-03-1 | Custody tab | Sub-screen | lost-and-found/lf-03-item-detail/#lf-03-1 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): chain of custody (finder → desk → location, safe log numbers, release / courier / police lines); moved after-state adds a line. |
| LF-03-2 | Contacts tab | Sub-screen | lost-and-found/lf-03-item-detail/#lf-03-2 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): messages and calls with outcome; #contacted after-state adds the WhatsApp line and opens the tab. |
| LF-03-3 | Claim tab | Sub-screen | lost-and-found/lf-03-item-detail/#lf-03-3 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): verification and release of returned / shipped items with slip link; ‘not claimed yet’ for open items; #released after-state shows the claim and LF-O02. |
| LF-P03 | Claim & Release | Pop-up | lost-and-found/lf-03-item-detail/#lf-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): claimant, approval (valuables: Executive Housekeeper), verification checklist + ID type + last 4, release method radios, authorisation letter (third party), courier details (address, partner of LFS-05, AWB, charge, paid by, packing photos) and signature by :has(); Release → #released (status Returned), Send payment link → #paylink (formnovalidate). |
| LF-P05 | Move Item | Pop-up | lost-and-found/lf-03-item-detail/#lf-p05 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): to location (LFS-03), reason, receiver signature captured; Save → #moved (custody line + status Ready to collect). Also opened from every item row of LF-06. |
| LF-P06 | Contact Guest | Pop-up | lost-and-found/lf-03-item-detail/#lf-p06 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): channel radios, template (email / WhatsApp / SMS) or call outcome by :has(), message preview → LF-O04; Send / save → #contacted (status Guest contacted). Matched variant #lf-p06-matched opened by Confirm match on LF-05 (checked in the browser pane: LR-2026-0028 → LF-2026-0107). |
| LF-04 | Lost Reports | Main screen | lost-and-found/lf-04-lost-reports/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 reports LR-2026-0019 … 0029 (FD-23 reports are 0028 / 0029) with guest / contact / preference, item / where / when, status Open / Matched / Returned / Not found / Closed with views; Find matches → LF-05#r-NNNN; New report → LF-P02 → #added (LR-2026-0030 with suggestion LF-2026-0105); help panel. |
| LF-P02 | Lost Report Entry | Pop-up | lost-and-found/lf-04-lost-reports/#lf-p02 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): guest (profile lookup or name), contact, stay, category, description, where / when lost, contact preference; empty Save blocked (checked in the browser pane); Save → #added + LF-X01 suggestion. Also opened from LF-01. |
| LF-05 | Matching | Main screen | lost-and-found/lf-05-matching/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): one card per open report with suggested items, score bar, reasons; Confirm match (form) → item #lf-p06-matched; Not a match → #nm-… hides the suggestion; LR-2026-0029 shows the designed ‘no match yet’ state; #r-0030 shows the new report’s match. |
| LF-06 | Storage & Locations | Main screen | lost-and-found/lf-06-storage-and-locations/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): figure strip (17 stored, 3 in the safe, 12 in bins, 4 past retention), one card per location (safe, perishables shelf, front desk hold, bins Oct / Sep / Aug / Jul) with items, retention and status; Move → LF-P05 of the item; Audit location → toast per location. |
| LF-07 | Disposal | Main screen | lost-and-found/lf-07-disposal/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 items with retention ended, proposed method / recipient, status Due / Pending approval / Approved / Disposed with views; Request disposal → LF-P04; Approve (valuables: EHK + GM) → #ap-NNNN; Record disposal (date, method, witness, receipt) → #recorded-0063; certificates → LF-O03; System note LF-X02. |
| LF-P04 | Disposal Request | Pop-up | lost-and-found/lf-07-disposal/#lf-p04 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): items past retention (checkboxes), method (LFS-04), recipient, witness; Submit → #requested (DR-2026-0013 row Pending approval). Opened from LF-03 Dispose of a due item. |
| LF-08 | Valuables Safe Log | Main screen | lost-and-found/lf-08-valuables-safe-log/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): alert for LF-2026-0111 not yet in the safe, figures, 10 openings SL-2026-0041 … 0050 with opened by / witness / purpose / items in or out; New entry → LF-P07 → #added (SL-2026-0051 stores the iPhone, alert hidden). |
| LF-P07 | Safe Access Entry | Pop-up | lost-and-found/lf-08-valuables-safe-log/#lf-p07 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): opened by, witness (warning by :has() when the same person is chosen), purpose, items; Save → #added. |
| LF-09 | Lost & Found Reports | Main screen | lost-and-found/lf-09-lost-and-found-reports/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): report library – LF-R01 … R05 with Run, PDF / Excel, Schedule. |
| LF-X01 | Matching engine | Background process | LF-05 suggestions, LF-04 notes, LF-P02 / LF-P01 toasts + System notes | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – scores and reasons shown, suggestion after a new report (#added). |
| LF-X02 | Retention monitor | Background process | LF-07 Due rows + System note, LF-01 tile and activity, retention dates on LF-02 / LF-06 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – night audit 02:10 marked 2 items due; perishables countdown. |
| LF-X03 | Guest identifier | Background process | Linked guest on LF-02 / LF-03, Linked stay in LF-P01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – guest of the room at that time (in house) or last departure (stay dates). |
| LF-X04 | Message sender | Background process | LF-P06 + Contacts tab + LF-O04 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – the template text of LFS-06 filled for the item; contact line after sending. |
| LF-O01 | Item tag | Output / report | lost-and-found/lf-o01-item-tag/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 50 × 25 mm tags with QR, number, category, found, location, keep until and barcode; one tag per #tNNNN (26 incl. LF-2026-0113), today’s tags by default; Print → #printed. |
| LF-O02 | Claim / release slip | Output / report | lost-and-found/lf-o02-claim-release-slip/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): slip per item (#cNNNN) – item, found, claimant, verification, release, approval, signatures; released items by default. |
| LF-O03 | Disposal certificate | Output / report | lost-and-found/lf-o03-disposal-certificate/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): DR-2026-0007 … 0010 (#cNNNN) – items, method, recipient + receipt, witness, approvers, signatures. |
| LF-O04 | Guest message | Output / report | lost-and-found/lf-o04-guest-message/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): found (WhatsApp, LF-2026-0107), ready (email, LF-2026-0099), shipped (email, LF-2026-0104) by default; one message per open item (#mNNNN) from the LFS-06 templates. |
| LF-R01 | Lost & found register | Output / report | lost-and-found/lf-r01-lost-and-found-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): A4 – 25 items with status, summary open / closed / valuables; Export, Schedule. |
| LF-R02 | Returned and shipped | Output / report | lost-and-found/lf-r02-returned-and-shipped/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 4 released items, method, days to return (average calculated). |
| LF-R03 | Disposal register | Output / report | lost-and-found/lf-r03-disposal-register/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 3 disposals with method, recipient, approval / receipt, witness. |
| LF-R04 | Lost reports and match rate | Output / report | lost-and-found/lf-r04-lost-reports-and-match-rate/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 7 reports, matched or returned 29 %, open 3, not found 1. |
| LF-R05 | Safe access log | Output / report | lost-and-found/lf-r05-safe-access-log/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 10 openings by purpose – same entries as LF-08. |

## Open links

- **Housekeeping Mobile App (HM-P05)** – skipped by the user (prompt 03); phone entries are shown as ‘Recorded on the phone’ / status Found – with finder.
- **Analytics & Reports (AN-P02 schedule)** – placeholder `/housekeeping-setup/coming-next/#AN-P02`, as for the other modules.
- **Payment gateway** (courier payment link) – Super Admin integrations; shown as a sent link / paid amount.

## Workflow runs (Part F)

- 2026-11-01 F1, F2, F3: `python tools/flow-check.py docs/checks/lf-flows.txt` → PASS (9 click paths). Confirm match → Contact guest → #contacted and empty LF-P02 / LF-P01 submits clicked in the browser pane.

## Pending workflows

- F1 step 1 on the phone (HM-P05) – the mobile app was skipped by the user.

## Decisions

- 2026-11-01 **One register for Front Desk and Lost & Found:** FD-23 items LF-2026-0001 … 0013 were renumbered to LF-2026-0101 … 0113 (FD-22, FD-23, FD-O11, FD demo data) so that items 0001 … 0100 can be the ones found January–September 2026 (older items past retention appear in LF-07); FD-23’s lost reports LF-2026-0011 / 0012 became **LR-2026-0028 / 0029** (lost reports have their own LR numbers, LFS-06). Next numbers LF-2026-0113 and LR-2026-0030 everywhere.
- 2026-11-01 FD-23 keeps its own front-desk view (value class as ‘category’, ‘Housekeeping store’ = the monthly bins, ‘Front office safe’ = the valuables safe) and gets a banner to LF-02 / LF-04 / LF-05; it lists the items handled at the desk this month, the full register is LF-02.
- 2026-11-01 FD-23 closed row LF-2026-0101 says ‘discarded after 3 days’; Lost & Found Setup keeps perishables 24 hours, so LF shows it destroyed on 4 Oct (DR-2026-0007) – FD-23 text left as it was built.
- 2026-11-01 LF-03 is one HTML page per item inside `lost-and-found/lf-03-item-detail/` (index = LF-2026-0107); the tabs LF-03-1 … 3 are `:target` panels in each page; pop-ups P03 / P05 / P06 are on every open item page; closed items show the actions disabled with the reason.
- 2026-11-01 LF-02 columns ‘Photo’ + ‘Item no.’ share one cell and ‘Location’ + ‘Retention until’ share one cell so the register fits at 1280 px without horizontal scroll; every listed item is still shown.
- 2026-11-01 Multi-select filters of LF-02 (category, status) are single selects in the header filter (HTML + CSS only); the quick views cover the common combinations.
- 2026-11-01 Photos, signatures and tag scans are devices: shown as category photo tiles with a photo count, a captured signature pad and the tag number (static equivalents).
- 2026-11-01 Outputs and reports live in their own folders `lost-and-found/lf-oNN-…/` and `lf-rNN-…/` (project layout of 2026-10-28) instead of `lost-and-found/print/`.
- 2026-11-01 Sidebar: group **Lost & Found** (LF-01, 02, 04, 05, 06, 07, 08, 09) after Linen on every page and in `js/core/nav.js`; **+ New → Found Item** added to the top-bar menu of every page; HK-03 ‘found item’ links now open LF-P01 (coming-next placeholder removed).

## Design issues

None open.
