# HKS flow index

> Part F of the brief. The click paths below were checked automatically by `python tools/hks/docs_gen.py` (links exist from page to page) and by hand in the browser pane (form → after-state). Data at each step comes from `docs/HKS_DEMO_DATA.md`.

## F1 – Setting up housekeeping before go-live

Screen path: RSS-03/04 → FDS-02/03 → HKS-02 → HKS-03 → HKS-04 → HKS-05 → HKS-10 → HKS-08 → HKS-13 → HKS-09 → HKS-06 → HKS-07 → HKS-11 → HKS-12 → HKS-14 → HKS-17 → HKS-01

1. Sidebar › Setup › Housekeeping Setup opens HKS-01 (7 of 12 areas complete, 5 go-live checks, 2 passed).
2. From HKS-01 open each card in the order shown (numbers 1–12; secondary links open HKS-15, HKS-13, HKS-12, HKS-16). RSS-03 / RSS-04 and FDS-02 / FDS-03 are linked from HKS-02 (Room status codes → FDS-02) and the section / floor pickers.
3. HKS-02 status rules → HKS-15 guest service (header link on HKS-15 returns to HKS-02) → HKS-03 sections (rooms 515, 516, 517 listed under *Rooms not in a section*) → HKS-04 staff and shifts (Rani V and Jincy Mathew without login) → HKS-05 credits (Premium Suite empty; *Copy room type* fills it) → HKS-10 allocation → HKS-08 checklists (Premium Suite × DEP missing) → HKS-13 cleaning steps → HKS-09 standards → HKS-06 deep cleaning → HKS-07 public areas → HKS-11 codes → HKS-12 keys → HKS-14 mobile (Save, then *Test on a device*) → HKS-17 alerts.
4. Back on HKS-01, *Run validation* (HKS-X01) shows the Go-live readiness list with a link to each open problem; *Settings audit* opens HKS-O01.

Automatic check – every screen is reachable from HKS-01 and links back to it:

| Screen | Reachable from HKS-01 | Links back to HKS-01 |
|---|---|---|
| HKS-02 `/housekeeping-setup/hks-02-housekeeping-status-rules/` | yes | yes |
| HKS-03 `/housekeeping-setup/hks-03-sections/` | yes | yes |
| HKS-04 `/housekeeping-setup/hks-04-housekeeping-staff-and-shifts/` | yes | yes |
| HKS-05 `/housekeeping-setup/hks-05-task-types-and-credits/` | yes | yes |
| HKS-10 `/housekeeping-setup/hks-10-allocation-rules/` | yes | yes |
| HKS-08 `/housekeeping-setup/hks-08-inspection-checklists-and-rules/` | yes | yes |
| HKS-13 `/housekeeping-setup/hks-13-attendant-cleaning-steps/` | yes | yes |
| HKS-09 `/housekeeping-setup/hks-09-room-standards-vip-amenities-and-turndown/` | yes | yes |
| HKS-06 `/housekeeping-setup/hks-06-deep-cleaning-rotation/` | yes | yes |
| HKS-07 `/housekeeping-setup/hks-07-public-areas-and-schedules/` | yes | yes |
| HKS-11 `/housekeeping-setup/hks-11-housekeeping-codes/` | yes | yes |
| HKS-12 `/housekeeping-setup/hks-12-key-register/` | yes | yes |
| HKS-14 `/housekeeping-setup/hks-14-mobile-app-settings/` | yes | yes |
| HKS-17 `/housekeeping-setup/hks-17-housekeeping-alerts-and-escalation/` | yes | yes |
| HKS-15 `/housekeeping-setup/hks-15-guest-service-settings/` | yes | yes |
| HKS-16 `/housekeeping-setup/hks-16-floor-plans/` | yes | yes |

## F2 – Changing a setting that needs approval

Screen path: HKS-05 / HKS-08 / HKS-15 → DA-03 → HKS-X02

1. Edit credits (HKS-05), a pass mark or rule (HKS-08, HKS-P08 / P10), DND rules (HKS-15) or status rules (HKS-02) and press Save.
2. The page returns with `#pending`: a *Pending approval* banner and a toast naming the approver (Meera Pillai, or Vikram Nair for guest service / VIP) and linking to the approvals screen (RS-20 until DA-03 is built).
3. Until approved, the old value stays in use (said in the banner). HKS-08 shows the example already pending: VIP check pass mark 85 % → 90 %; HKS-09 shows VIP3 *Wine / juice* pending GM approval.
4. Every step is in the audit log: HKS-O01 section 3 and the toast line *Logged in the settings audit (HKS-X02)*.

| Check | Result |
|---|---|
| HKS-05 Save matrix → #pending banner + toast + approvals | ok |
| HKS-08 pending pass-mark banner + approvals (DA-03) | ok |
| HKS-15 Save → #pending banner + approvals | ok |
| HKS-02 Save → #pending banner + approvals | ok |
| Audit trail shown in HKS-O01 | ok |

## F3 – New checklist version

Screen path: HKS-08 → HKS-P08 → HKS-P09

1. On HKS-08 (Checklists) press *New version* (header or items panel), choose *Standard room departure v2* → toast *New version created* (Draft v3).
2. Draft v3 (25 items) is in the list; *Items* opens its items panel where *Add item* / *Edit* open HKS-P09; *Edit* opens HKS-P08.
3. *Activate* in HKS-P08 → toast: v3 Active from the next business date, v2 Retired. Retired v1 shows how history is kept.

| Check | Result |
|---|---|
| HKS-08 → New version pop-up (#hks-newver) → #versioned toast | ok |
| Draft v3 listed with Edit → HKS-P08 (#hks-p08-c6) and Activate (#activated) | ok |
| Items of the draft (#items-c6) → Add item (HKS-P09) | ok |
| Retired v1 stays listed (history kept) | ok |
