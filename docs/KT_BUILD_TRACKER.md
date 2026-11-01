# KT build tracker – Kitchen Display (HTML + CSS only)

> Brief: `docs/KT_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/kt_*.txt` · Demo: `docs/KT_DEMO_DATA.md`.

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| KT-01 | KDS Sign-in & Station | Main screen | kitchen-display/kt-01-kds-sign-in-and-station/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): station select (KTS-01 stations, default Hot kitchen), Open station → KT-02, Open expo → KT-03; not in the sidebar. |
| KT-02 | Station Display | Main screen | kitchen-display/kt-02-station-display/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): 3 hot-kitchen tickets coloured by time (KOT 049 amber Re-fire with coconut allergy, 053 VIP Modified with struck-through cancel, 052 Held until 10:10); tap item → next status; Bump → ticket gone + toast; 86 item → KT-P01. |
| KT-03 | Expo / Pass Display | Main screen | kitchen-display/kt-03-expo-pass-display/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): check 4609, IRD 4614 (all ready → Ready – call room service), IRD 4613; Served / Re-fire after-states. |
| KT-04 | All-day Count | Main screen | kitchen-display/kt-04-all-day-count/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): item totals waiting / cooking, views by station. |
| KT-05 | Item Availability | Main screen | kitchen-display/kt-05-item-availability/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): 2 × Not available (86), 2 × Limited count; Change → KT-P01. |
| KT-06 | Banquet Production List | Main screen | kitchen-display/kt-06-banquet-production-list/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): 5 functions from BEOs (Planned / In preparation / Dispatched), quantities, allergens; Mark dispatched after-state; Print → KT-O01. |
| KT-07 | Recall | Main screen | kitchen-display/kt-07-recall/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): 6 bumped tickets (Served) in the 2-hour window; Recall after-state. |
| KT-08 | Kitchen Performance | Main screen | kitchen-display/kt-08-kitchen-performance/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): filters, figures, ticket times by station vs targets of KTS-03, report links, Export. |
| KT-P01 | Item availability | Pop-up | KT-02 / KT-05 #kt-p01 | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): item, status radios, count only for Limited (:has), until; Save → #avail-saved toast. |
| KT-X01 | Ticket receiver | Background process | KT-02 System note + flags | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): static equivalent – tickets split per station, Modified / Cancelled lines. |
| KT-X02 | Timer and colour | Background process | KT-02 / KT-03 ticket colours | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): static equivalent – green / amber / red by KTS-03 thresholds. |
| KT-X03 | Printer fallback | Background process | KT-02 System note | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): static equivalent – KP-01 backup printer. |
| KT-X04 | Ready notifier | Background process | KT-03 Ready toast | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): static equivalent – steward / room service told (RT-06 Ready for delivery). |
| KT-O01 | Production sheet | Output | kitchen-display/kt-o01-production-sheet/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): print sheet per function (#p0 … #p4) or all. |
| KT-R01 | Kitchen ticket times | Report | kitchen-display/kt-r01-kitchen-ticket-times/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): by station, same figures as KT-08. |
| KT-R02 | Re-fires and cancellations | Report | kitchen-display/kt-r02-re-fires-and-cancellations/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): KOT 049 re-fire, 053 cancel after start, 044 void. |
| KT-R03 | 86 log | Report | kitchen-display/kt-r03-86-log/ | Done | 2026-11-01 checked in Chrome (headless 1280 + browser pane): same items as KT-05. |

## Open links

- KT-06 BEO numbers → `/housekeeping-setup/coming-next/#BQ-05` (Banquets, prompt 19).
- RT-03 "Kitchen display" links now open KT-02 (the KT-02 placeholder became BQ-05).

## Workflow runs (Part F)

- 2026-11-01 F1: `python tools/flow-check.py docs/checks/kt-flows.txt` → PASS.

## Pending workflows

- None inside KT; banquet BEOs come from Banquets (BQ).

## Decisions

- 2026-11-01 Tickets are the KOTs of the Restaurant POS: KOT HOT-261022-0NN = check 46NN − 4560 (check 4609 → 049).
- 2026-11-01 The station screen shows the Hot kitchen; other stations appear on the expo with their item status.
- 2026-11-01 Held (scheduled room-service order) shown as an extra item state before New; the brief's lifecycle is otherwise kept.

## Design issues

None open.
