# KTS build tracker – Kitchen Display Setup (HTML + CSS only)

> Brief: `docs/KTS_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/kts_*.txt` · Demo: `docs/KTS_DEMO_DATA.md`.

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| KTS-01 | Stations & Screens | Main screen | kitchen-display-setup/kts-01-stations-and-screens/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 8 stations (Chinese / wok Inactive) with KDS screen, bump bar switch, backup printer (BR-02) and outlets served; Add → #added (Room-service pass); Save. |
| KTS-02 | Routing Rules | Main screen | kitchen-display-setup/kts-02-routing-rules/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 11 category rules + 7 item exceptions with station and expo switch; KTS-X01 result 34 of 35 routed (Cochin Sunset); Add rule → #added (all routed); Save. |
| KTS-03 | Timers & Rules | Main screen | kitchen-display-setup/kts-03-timers-and-rules/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): ticket colour preview (green / amber / red with KOTs 049 / 048 / 042 of the POS), amber 8, red 15, alert sous chef, targets 10 / 18 / 8 / 5, bump item, recall 2 h, expo required; Save. |
| KTS-X01 | Routing check | Background process | KTS-02 result banner + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – every active item routed to one station (BR-01), backup printers (BR-02). |

## Open links

- Kitchen Display (KT, prompt 17) uses these settings.

## Workflow runs (Part F)

- 2026-11-01 F1: `python tools/flow-check.py docs/checks/kts-flows.txt` → PASS.

## Pending workflows

- F1 step 3 test KOT from each outlet – Kitchen Display (KT).

## Decisions

- 2026-11-01 Stations follow the stations already used by RTS-03 / RTS-07 (hot kitchen, tandoor, cold kitchen / pastry, grill, bar, beverage counter) plus Expo; Chinese / wok (spec list) kept Inactive.
- 2026-11-01 There is no setup home in this module: the sidebar item **Kitchen Display Setup** opens KTS-01; KTS-02 / 03 are linked from it.

## Design issues

None open.
