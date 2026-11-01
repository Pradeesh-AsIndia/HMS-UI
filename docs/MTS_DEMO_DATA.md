# MTS demo data – Engineering Setup (2026-11-01)

Chief Engineer **Rajeev Krishnan**, GM Vikram Nair, Duty Manager Rahul Varma, Executive Housekeeper Sunita Rao, administrator Rahul Menon. Business date Thu 22 Oct 2026. Source: `../live screens_ARCHIVE/mts-builders-2026-11-01/`.

## Trades and problem codes

| Code | Trade | Problem | Priority | Guest-facing | Status |
|---|---|---|---|---|---|
| EL-01 | Electrical | Light fused | Normal | Yes | Active |
| EL-02 | Electrical | Socket loose | Normal | Yes | Active |
| EL-03 | Electrical | Switch broken | Normal | Yes | Active |
| EL-04 | Electrical | No power in room | Emergency | Yes | Active |
| EL-05 | Electrical | Door lock battery | High | Yes | Active |
| EL-06 | Electrical | Safe not opening | High | Yes | Active |
| PL-01 | Plumbing | Tap leaking | Normal | Yes | Active |
| PL-02 | Plumbing | WC flush not working | High | Yes | Active |
| PL-03 | Plumbing | No hot water | High | Yes | Active |
| PL-04 | Plumbing | Drain blocked | High | Yes | Active |
| PL-05 | Plumbing | Low water pressure | Normal | Yes | Active |
| PL-06 | Plumbing | Water leak / flooding | Emergency | Yes | Active |
| AC-01 | HVAC | AC not cooling | High | Yes | Active |
| AC-02 | HVAC | AC noisy | Normal | Yes | Active |
| AC-03 | HVAC | AC water leaking | High | Yes | Active |
| AC-04 | HVAC | Kitchen exhaust weak | Normal | No | Active |
| CP-01 | Carpentry | Curtain track broken | Normal | Yes | Active |
| CP-02 | Carpentry | Door not closing | High | Yes | Active |
| CP-03 | Carpentry | Drawer / wardrobe hinge | Low | Yes | Active |
| CP-04 | Carpentry | Furniture broken | Normal | Yes | Active |
| CV-01 | Civil / painting | Seepage | Normal | Yes | Active |
| CV-02 | Civil / painting | Paint peeling | Low | Yes | Active |
| CV-03 | Civil / painting | Tile or grout damaged | Low | Yes | Active |
| IT-01 | IT / TV / Wi-Fi | TV no signal | High | Yes | Active |
| IT-02 | IT / TV / Wi-Fi | Remote not working | Normal | Yes | Active |
| IT-03 | IT / TV / Wi-Fi | Wi-Fi not working | High | Yes | Active |
| IT-04 | IT / TV / Wi-Fi | Fax machine fault | Low | No | Inactive |
| KE-01 | Kitchen equipment | Cold room temperature high | Emergency | No | Active |
| KE-02 | Kitchen equipment | Dishwasher not working | High | No | Active |
| LE-01 | Laundry equipment | Washer not draining | High | No | Active |
| LT-01 | Lifts | Lift stuck | Emergency | Yes | Active |
| LT-02 | Lifts | Lift noisy / jerky | Normal | Yes | Active |
| FS-01 | Fire & safety | Fire alarm sounding | Emergency | Yes | Active |
| FS-02 | Fire & safety | Smoke detector beeping | High | Yes | Active |
| PC-01 | Pest control | Insects seen | Normal | Yes | Active |
| PC-02 | Pest control | Rodent sign | High | Yes | Active |

## SLA

| Priority | Response (min) | Completion (h) |
|---|---|---|
| Emergency | 15 | 2 |
| High | 30 | 4 |
| Normal | 120 | 24 |
| Low | 1440 | 168 |

Escalation: Level 1 Shift Engineer at 80 %; Level 2 Chief Engineer at 100 %; Level 3 Duty Manager at 150 %. Pause: guest asked to wait, DND. Auto-verify 24 h.

## Technicians

| Emp | Name | Designation | Trades | Shift | Rate ₹/h | Login | Status |
|---|---|---|---|---|---|---|---|
| EMP-3001 | Rajeev Krishnan | Chief Engineer | All trades | G | 650 | Yes · phone 31 | Active |
| EMP-3002 | Manoj Varghese | Shift Engineer | Electrical, HVAC | M | 420 | Yes · phone 32 | Active |
| EMP-3003 | Sajan Thomas | Shift Engineer | Electrical, Plumbing | E | 420 | Yes · phone 33 | Active |
| EMP-3004 | Faisal K | Shift Engineer | Electrical, Fire & safety | N | 400 | Yes · phone 34 | Active |
| EMP-3005 | Vinod P | Electrician | Electrical, IT / TV / Wi-Fi | M | 280 | Yes · phone 35 | Active |
| EMP-3006 | Shibu M | Electrician | Electrical, Lifts | E | 280 | Yes · phone 36 | Active |
| EMP-3007 | Babu Raj | Plumber | Plumbing | M | 260 | Yes · phone 37 | Active |
| EMP-3008 | Renjith R | HVAC technician | HVAC, Kitchen equipment | M | 300 | Yes · phone 38 | Active |
| EMP-3009 | Sooraj S | HVAC technician | HVAC, Laundry equipment | E | 300 | Yes · phone 39 | Active |
| EMP-3010 | Jose Antony | Carpenter | Carpentry, Civil / painting | G | 250 | Yes · phone 40 | Active |
| EMP-3011 | Suresh K | Multi-skill technician | Civil / painting, Laundry equipment, Carpentry | G | 260 | Yes · phone 41 | Active |
| EMP-3012 | Nikhil Das | IT / TV technician | IT / TV / Wi-Fi | G | 320 | none | Active |
| EMP-3013 | Shaji V | Plumber | Plumbing | E | 260 | Removed 30 Sep | Inactive |

## Locations

| Code | Location | Type | Floor | Status |
|---|---|---|---|---|
| LOC-001 | Lobby | Public | G | Active |
| LOC-002 | Front desk | Public | G | Active |
| LOC-003 | Travancore Restaurant | Public | G | Active |
| LOC-004 | Cochin Trade Bar | Public | G | Active |
| LOC-005 | Seafood Grill (pool side) | Public | G | Active |
| LOC-006 | Periyar hall | Public | 1 | Active |
| LOC-007 | Meenachil hall | Public | 1 | Active |
| LOC-008 | Pool deck | Public | G | Active |
| LOC-009 | Gym / fitness centre | Public | 1 | Active |
| LOC-010 | Ayurvedic Centre | Public | 1 | Active |
| LOC-011 | Car park | Public | B-1 | Active |
| LOC-012 | Business centre | Public | G | Inactive |
| LOC-013 | Main kitchen | Back of house | G | Active |
| LOC-014 | Laundry | Back of house | B-1 | Active |
| LOC-015 | Linen room | Back of house | B-1 | Active |
| LOC-016 | Main store | Back of house | B-1 | Active |
| LOC-017 | Staff cafeteria | Back of house | B-1 | Active |
| LOC-018 | Locker rooms | Back of house | B-1 | Active |
| LOC-019 | DG room | Plant | G | Active |
| LOC-020 | HT yard and LT panel room | Plant | G | Active |
| LOC-021 | Pump room | Plant | B-1 | Active |
| LOC-022 | STP | Plant | B-1 | Active |
| LOC-023 | WTP and softener | Plant | B-1 | Active |
| LOC-024 | Fire pump room | Plant | B-1 | Active |
| LOC-025 | Heat pump room | Plant | Terrace | Active |
| LOC-026 | Terrace – VRV yard and water tanks | Plant | Terrace | Active |
| LOC-027 | Lift machine room | Plant | Terrace | Active |
| LOC-028 | Security and fire control room | Back of house | G | Active |

## Assets

| No. | Name | Category | Location | Warranty to | AMC | Critical | Status |
|---|---|---|---|---|---|---|---|
| AS-ENG-001 | DG set 1 | DG set | DG room | 11 Mar 2021 | AMC-2026-02 | Yes | Active |
| AS-ENG-002 | DG set 2 | DG set | DG room | 11 Mar 2021 | AMC-2026-02 | Yes | Active |
| AS-ENG-003 | Transformer | Transformer | HT yard and LT panel room | 1 Jan 2024 | – | Yes | Active |
| AS-ENG-004 | Main LT panel | Panel | HT yard and LT panel room | 1 Jan 2021 | – | Yes | Active |
| AS-ENG-005 | UPS – front office and IT | UPS | Security and fire control room | 30 Sep 2026 | – | Yes | Expired |
| AS-ENG-006 | VRV outdoor bank A (floors 1–3) | Chiller / VRV outdoor | Terrace – VRV yard and water tanks | 14 Feb 2024 | AMC-2025-07 | Yes | Active |
| AS-ENG-007 | VRV outdoor bank B (floors 4–5) | Chiller / VRV outdoor | Terrace – VRV yard and water tanks | 14 Feb 2024 | AMC-2025-07 | Yes | Active |
| AS-ENG-008 | AHU – lobby | AHU / FCU | Lobby | 14 Feb 2021 | AMC-2025-07 | Yes | Active |
| AS-ENG-009 | Split AC – Ayurvedic Centre | Split AC | Ayurvedic Centre | 9 Jun 2027 | – | No | Active |
| AS-ENG-010 | Domestic transfer pump 1 | Pump | Pump room | 19 Jan 2021 | – | Yes | Active |
| AS-ENG-011 | Heat pump water heater | Boiler / heat pump | Heat pump room | 4 Mar 2022 | – | Yes | Active |
| AS-ENG-012 | Lift 1 (guest) | Lift | Lift machine room | 28 Feb 2021 | AMC-2026-01 | Yes | Active |
| AS-ENG-013 | Lift 2 (guest) | Lift | Lift machine room | 28 Feb 2021 | AMC-2026-01 | Yes | Active |
| AS-ENG-014 | Lift 3 (service) | Lift | Lift machine room | 28 Feb 2021 | AMC-2026-01 | Yes | Active |
| AS-ENG-015 | Fire pump set (main + jockey) | Fire pump / sprinkler | Fire pump room | 9 Feb 2021 | AMC-2026-03 | Yes | Active |
| AS-ENG-016 | Fire alarm panel | Fire alarm panel | Security and fire control room | 9 Feb 2021 | AMC-2026-03 | Yes | Active |
| AS-ENG-017 | STP | STP | STP | 31 Jan 2020 | AMC-2026-05 | Yes | Active |
| AS-ENG-018 | WTP and softener | WTP | WTP and softener | 31 Jan 2020 | AMC-2026-05 | No | Active |
| AS-ENG-019 | Cold room – kitchen | Cold room | Main kitchen | 19 Feb 2021 | AMC-2026-06 | Yes | Active |
| AS-ENG-020 | Combi oven | Kitchen equipment | Main kitchen | 17 Aug 2025 | AMC-2026-06 | No | Active |
| AS-LDY-001 | WE-01 washer extractor 25 kg | Laundry machine | Laundry | 28 Feb 2021 | – | No | Active |
| AS-LDY-004 | TD-01 tumble dryer 35 kg | Laundry machine | Laundry | 28 Feb 2021 | – | No | Active |
| AS-ENG-021 | Guest room TVs (92) | TV | Guest rooms | 28 Feb 2022 | – | No | Active |
| AS-ENG-022 | Guest room door locks (92) | Door lock | Guest rooms | 28 Feb 2021 | – | No | Active |
| AS-ENG-023 | Guest room safes (92) | Safe | Guest rooms | 28 Feb 2021 | – | No | Active |
| AS-ENG-024 | DG set 3 (old) | DG set | DG room | 4 May 2014 | – | No | Inactive |

Critical without PM (BR-01): AS-ENG-004, AS-ENG-005, AS-ENG-011.

## PM schedules

| Code | Schedule | Assets | Frequency | Window | Done by |
|---|---|---|---|---|---|
| PM-01 | DG weekly run | AS-ENG-001, AS-ENG-002 | Weekly | ±1 | In-house |
| PM-02 | DG monthly service | AS-ENG-001, AS-ENG-002 | Monthly | ±3 | AMC contractor |
| PM-03 | DG oil change | AS-ENG-001, AS-ENG-002 | Every N run-hours (250) | ±0 | AMC contractor |
| PM-04 | AHU filter clean | AS-ENG-008, AHU / FCU (category) | Monthly | ±3 | In-house |
| PM-05 | VRV quarterly service | AS-ENG-006, AS-ENG-007 | Quarterly | ±7 | AMC contractor |
| PM-06 | Lift monthly (AMC) | AS-ENG-012, AS-ENG-013, AS-ENG-014 | Monthly | ±3 | AMC contractor |
| PM-07 | Fire extinguisher check | Fire & safety – 64 extinguishers | Monthly | ±3 | In-house |
| PM-08 | Water tank cleaning | Terrace – VRV yard and water tanks, Sumps | Half-yearly | ±7 | AMC contractor |
| PM-09 | Pump check | AS-ENG-010 | Weekly | ±1 | In-house |
| PM-10 | Fire pump weekly run | AS-ENG-015 | Weekly | ±1 | In-house |
| PM-11 | Fire alarm panel test | AS-ENG-016 | Quarterly | ±7 | AMC contractor |
| PM-12 | Transformer yearly check | AS-ENG-003 | Yearly | ±15 | In-house |
| PM-13 | STP daily log | AS-ENG-017 | Daily | ±0 | AMC contractor |
| PM-14 | Cold room monthly | AS-ENG-019 | Monthly | ±3 | AMC contractor |
| PM-15 | Washer extractor monthly | AS-LDY-001, AS-LDY-004 | Monthly | ±3 | In-house |

Guest room PM: every 90 days, 2 hours, 19 checks.

## Meters

| Code | Meter | Unit | MF | Threshold | Tariff | Status |
|---|---|---|---|---|---|---|
| MTR-01 | KSEB main HT | kVAh | 200 | 20 % | ₹8.90 | Active |
| MTR-02 | Sub-meter – kitchen | kWh | 1 | 20 % | – | Active |
| MTR-03 | Sub-meter – laundry | kWh | 1 | 20 % | – | Active |
| MTR-04 | Sub-meter – rooms block (floors 1–3) | kWh | 1 | 15 % | – | Active |
| MTR-05 | Sub-meter – rooms block (floors 4–5) | kWh | 1 | 15 % | – | Active |
| MTR-06 | Sub-meter – HVAC plant | kWh | 40 | 20 % | – | Active |
| MTR-07 | DG 1 kWh | kWh | 1 | 25 % | ₹28.50 | Active |
| MTR-08 | DG 1 run hours | hours | 1 | 25 % | – | Active |
| MTR-09 | DG 2 kWh | kWh | 1 | 25 % | ₹28.50 | Active |
| MTR-10 | DG 2 run hours | hours | 1 | 25 % | – | Active |
| MTR-11 | Water inlet (KWA) | kL | 1 | 20 % | ₹60.00 | Active |
| MTR-12 | Borewell | kL | 1 | 20 % | – | Active |
| MTR-13 | LPG bank | kg | 1 | 20 % | ₹105.00 | Active |
| MTR-14 | Diesel tank | litres | 1 | 30 % | ₹94.50 | Active |
| MTR-15 | DG 3 run hours (old) | hours | 1 | 25 % | – | Inactive |

## Contracts

| Code | Contract | Vendor | Period | Value | Status |
|---|---|---|---|---|---|
| AMC-2026-01 | Lift AMC | Kone Elevator India · V-2011 | 1 Apr 2026 – 31 Mar 2027 | ₹3,60,000.00 | Active |
| AMC-2026-02 | DG AMC | Sree Gokulam Power Systems (Kirloskar) · V-2014 | 1 Jul 2026 – 30 Jun 2027 | ₹1,44,000.00 | Active |
| AMC-2025-07 | AC / VRV AMC | Daikin Airconditioning India · V-2020 | 1 Nov 2025 – 31 Oct 2026 | ₹3,12,000.00 | Active |
| AMC-2026-03 | Fire system AMC | Kerala Fire Protection Services · V-2022 | 1 Jan 2026 – 31 Dec 2026 | ₹96,000.00 | Active |
| AMC-2026-04 | Pest control | PCI Pest Control · V-2031 | 1 Apr 2026 – 31 Mar 2027 | ₹84,000.00 | Active |
| AMC-2026-05 | Water treatment (STP / WTP) | Aqua Enviro Solutions · V-2035 | 1 Apr 2026 – 31 Mar 2027 | ₹1,80,000.00 | Active |
| AMC-2026-06 | Kitchen equipment AMC | Hotel Kitchen Systems Kochi · V-2040 | 1 May 2026 – 30 Apr 2027 | ₹72,000.00 | Active |
| AMC-2025-04 | CCTV | SecureVision Kochi · V-2044 | 1 Aug 2025 – 31 Jul 2026 | ₹48,000.00 | Expired |
| AMC-2023-02 | EPABX | Coral Telecom dealer · V-1988 | 1 Apr 2023 – 31 Mar 2024 | ₹30,000.00 | Inactive |

## Compliance

| Code | Item | Authority | Frequency / validity | Reminders | Owner |
|---|---|---|---|---|---|
| CMP-01 | Fire NOC | Kerala Fire & Rescue Services | Yearly · valid to 31 Mar 2027 | 60, 30, 7 | Rajeev Krishnan |
| CMP-02 | Lift licence | Electrical Inspectorate, Kerala (lifts) | Yearly per lift · 3 lifts | 60, 30, 7 | Rajeev Krishnan |
| CMP-03 | Electrical installation inspection | Electrical Inspectorate, Kerala | Yearly | 60, 30, 7 | Rajeev Krishnan |
| CMP-04 | PCB consent to operate – air | Kerala State Pollution Control Board | 5 years · to 30 Jun 2028 | 90, 60, 30 | Rajeev Krishnan |
| CMP-05 | PCB consent to operate – water | Kerala State Pollution Control Board | 5 years · to 30 Jun 2028 | 90, 60, 30 | Rajeev Krishnan |
| CMP-06 | STP treated water analysis | NABL laboratory (KSPCB norms) | Monthly | 7 | Rajeev Krishnan |
| CMP-07 | Water potability test | NABL laboratory | Half-yearly | 30, 7 | Rajeev Krishnan |
| CMP-08 | Fire drill | Kerala Fire & Rescue Services (internal record) | Half-yearly | 30, 7 | Anil Das – Security |
| CMP-09 | Fire extinguisher refill | IS 2190 – fire AMC | Yearly | 60, 30, 7 | Rajeev Krishnan |
| CMP-10 | Legal metrology – scales and diesel meter | Legal Metrology Department, Kerala | Yearly · date to confirm | 60, 30, 7 | Rajeev Krishnan |
| CMP-11 | Pest control certificate | FSSAI (kitchen licence) | Monthly | 7 | Executive Chef |

Limits: contractor job ₹25,000.00, parts per job ₹10,000.00 (GM above).

