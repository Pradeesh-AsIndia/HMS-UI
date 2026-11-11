# STS flow index (2026-11-02)

| Step | Click path | Data at the step | State |
|---|---|---|---|
| F1.1 Categories with GL mapping | STS-02 *Add sub-category* → `#added` | Kitchen disposables & packaging (KDP) → 1311 / 5105 | Passed |
| F1.2 Units | STS-03 *Add unit* `#added`, *Add conversion* `#conv` | tray; 1 case = 12 bottle | Passed |
| F1.3 Items | STS-01 *Add item* → STS-P01 `#sts-p01` → *Save item* `#added`; *Import* `#sts-import` → `#imported`; edit sheet `#if-stprn006` → `#sv-stprn006`; *Deactivate* `#off-stfrp001`, *Activate* `#on-stlin127` | ST-GRO-041 added; 5 engineering items imported, 1 skipped; HSN fixed on ST-PRN-006 | Passed |
| F1.4 Stores | STS-04 *Add store* `#added` | BQT Banquet store, Anjali Varma | Passed |
| F1.5 Levels | STS-05 *Add level* `#added` | Main store · ST-GRO-041: reorder 40, min 25, max 120, lead 3 d | Passed |
| F1.6 Valuation and close | STS-06 *Save* `#saved`; link to Physical Verification (ST-07) | Weighted average · negative stock blocked · 0 % / 1 % · day 5 | Passed |
