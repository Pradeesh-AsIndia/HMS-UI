# BQS build tracker – Banquets & Events Setup (HTML + CSS only)

> Brief: `docs/BQS_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/bqs_*.txt` · Demo: `docs/BQS_DEMO_DATA.md`.

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| BQS-01 | Venues & Set-ups | Main screen | banquets-and-events-setup/bqs-01-venues-and-set-ups/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): 6 venues (Foyer Inactive) × 7 set-up capacities, combinable Periyar / Meenachil + combined row (BR-01), buffers, floor plans; Add venue → #added (Rooftop Terrace); Save. |
| BQS-02 | Sessions & Rental Rates | Main screen | banquets-and-events-setup/bqs-02-sessions-and-rental-rates/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): 5 sessions with times, rental grid venue × session per day type (radio tabs weekday / weekend × 1.2 / muhurtham × 1.5), season, waived-above, rate versions Draft / Pending / Active / Expired with Submit / Approve / Send back after-states; Save. |
| BQS-03 | Menus & Packages | Main screen | banquets-and-events-setup/bqs-03-menus-and-packages/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): 12 packages with price, validity, min pax and version status; detail panels (#pk-N) with choice rules and dish lists; Submit / Approve after-states; Add package → Draft row. |
| BQS-04 | Extras & Vendor Charges | Main screen | banquets-and-events-setup/bqs-04-extras-and-vendor-charges/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): 13 extras with rate, unit, in-house / vendor radio and outside vendor fee; Add → #added. |
| BQS-05 | Policies | Main screen | banquets-and-events-setup/bqs-05-policies/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): payment schedule 25/50/25, definite requires, option 7 d, guarantee 72 h, over-set 5 %, bill on higher, cancellation slabs, music 22:00; Save → Pending approval banner (BR-02). |
| BQS-06 | Templates | Main screen | banquets-and-events-setup/bqs-06-templates/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): proposal and contract templates with placeholders, 7 BEO sections and recipients; Add BEO section → #added (Laundry). |
| BQS-07 | Codes & Numbering | Main screen | banquets-and-events-setup/bqs-07-codes-and-numbering/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): 9 event types, 5 lost reasons, numbering EVT / BEO / PRP / CON / BQI, charge codes BNQ-F/B/R/X/V under FDS-08 BNQ with SAC and 18 % GST; Add event type → #added. |
| BQS-X01 | Setup validation | Background process | System notes on BQS-01/02/03/05 + Save toasts | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): static equivalent – capacities, prices and dishes, policies totals checked on save. |
| BQS-X02 | Setup audit logger | Background process | Save footers and toasts on every screen | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): static equivalent – old and new values written on every change. |
| BQS-O01 | Banquet kit | Output | banquets-and-events-setup/bqs-o01-banquet-kit/ | Done | 2026-11-01 checked in Chrome (headless 1280 + 2000 tall): A4 sales kit: venues and capacities, weekday rental, active packages with choices, extras, policy summary. |

## Open links

- Banquets & Events (BQ, prompt 19) uses these settings; KT-06 already shows BEO-2026-0412 / 0418 / 0421.
- Recipes for dishes – Cost Control Setup (CCS, prompt 24).

## Workflow runs (Part F)

- 2026-11-01 F1: `python tools/flow-check.py docs/checks/bqs-flows.txt` → PASS.

## Pending workflows

- None.

## Decisions

- 2026-11-01 Files follow the project layout (folder per screen `bqs-NN-name/index.html`) instead of the brief's `.html` names; the banquet kit is `bqs-o01-banquet-kit/`.
- 2026-11-01 No setup home in the spec: the sidebar item **Banquets Setup** opens BQS-01 and a section strip on every BQS page links the 7 screens and the kit.
- 2026-11-01 Hall names Periyar Hall and Meenachil Hall are kept from the earlier modules; Vembanad Boardroom, Poolside Lawn and the Foyer are added (GM document: names to confirm). Banquet Manager is Anjali Varma (new).
- 2026-11-01 Charge codes BNQ-F / B / R / X / V post under the existing FDS-08 code BNQ (SAC 996334, 18 %).

## Design issues

None open.
