# PR flow index

Click paths checked by `python tools/flow-check.py docs/checks/pr-flows.txt` (19 / 19 PASS, 2026-11-02).

## F1 Requisition to purchase order

1. **PR-03** New PR (or + New → Purchase Requisition) → Submit → **PR-02** `#added` PR-2026-00418, toast names the HOD.
2. **PR-04** Financial Controller opens PR-2026-00417 → Approve `#ok-00417` / Approve with change `#chg-00417` / Reject or send back `#rj-00417` → `#rjd-00417` / `#sb-00417`.
3. **PR-02** tick approved PRs → Send RFQ → **PR-05** RFQ-2026-00096, quote grid, lowest landed cost ₹64,333.60 (Bharat Electricals) → Select and create PO → **PR-07** PO-2026-00312 (Draft).
4. **PR-07** Submit `#submitted` → approvals (PR-04) → Send to vendor → **PR-O02** `#sent`; Amend `#pr-p02` → `#amended`; Short-close `#pr-p07c` → `#closed`.
5. **PR-06** list, Reminder `#rem-…`; **PR-10** follows the chain to GRN (ST-03) and bill (FN) – placeholders.

## F2 Service purchase

1. **PR-07** PO-2026-00303 (Daikin, ODU-3) → **PR-09** `#cert-00303` Certify → service receipt SR-2026-0042 → bill in FN (placeholder).

## F3 Contracts and status

**PR-08** New contract `#added` (RC-2026-014), Compare market `#cmp-012`, Renew `#ren-…`; **PR-10** open any document.

## F4 Reports

**PR-11** → Run → **PR-R01 … R07**, Export `#exported`.
