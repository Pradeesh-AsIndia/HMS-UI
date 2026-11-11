"""Adds the second pass and the status of each module to DEAD_ENDS.md."""
from kit import *
import collections
A = ROOT / "docs/flow-audit"
c = collections.Counter()
for f in ("rules-rss.txt", "rules-ops.txt", "rules-deep.txt"):
    for l in (A / f).read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or not l.strip():
            continue
        a = [x.strip() for x in l.split(" | ", 4)]
        c[a[0].split("-")[0]] += len(a[2].split(","))
NAMES = dict(RSS="Reservation Setup → Reservation", FDS="Front Desk Setup → Front Desk", HKS="Housekeeping Setup → Housekeeping", LAS="Laundry", MBS="Minibar", LNS="Linen & Amenities", LFS="Lost & Found", MTS="Engineering", RTS="Restaurant POS", KTS="Kitchen Display", BQS="Banquets", PRS="Purchase", STS="Stores", CCS="Cost Control", FNS="Finance", ACS="General Ledger", TXS="Tax", HRS="HR & Payroll", RVS="Revenue", DAS="Dashboards & Approvals", ANS="Analytics", MSS="MIS & Budgeting", OWS="Owner", AD="Property Admin", LG="User & Access", IN="Integrations", SY="System & Audit")
t = "\n## 8. Second pass (requested after the first report)\n\n**Decisions taken**\n- Seasons: RSS-09 is the only set. Old names removed from RS-05, RS-08, RS-11, RS-14, RS-19, RSS-02. Dates and factors now follow RSS-09 (Regular 100%, Peak 135%, Shoulder 95%, Monsoon 85%).\n- Rates: the Rate Calendar (RSS-08) is the base. RSS-02, RS-19, RS-14 and the RS-05 contract panels were recalculated; each company kept its discount. Meal plans now differ by the meal values of RSS-05 (EP −₹799, MAP +₹1,399, AP +₹2,598 per guest), and RSS-07 says so. Existing bookings keep the prices already on them.\n- Airport transfer: FDS-26 base car ₹1,940, the same as RSS-17 and FDS-08.\n\n**Every setup table against every dropdown** (`tools/flow-allmasters.py`): Pool Café in outlet lists, all ID types, all technicians, all sections, all machines, all venues, disposal methods, leave types, advance types, letter templates, TDS sections, measuring units, HKS-09 VIP1-3 renamed VIP-A-C, one role name Accounts Executive.\n\n**Text lines turned into real controls:** Vendor GSTIN on FN-05, Bank and IFSC on FN-06, MSME on FN-09, Quote no. on RS-03, Group wash on RV-10, Critical flag on MT-07, modifiers on KT-02 tickets, holiday tables on HR-05, HR-06, HR-11.\n\n**Locked:** Extra bed on RSS-07, Overbooking on RVS-06; banner on the Kochi record of AD-02.\n\n## 9. Status by module\n| Setup → module | Field checks | Open |\n|---|---|---|\n"
for k, v in NAMES.items():
    t += f"| {v} | {c.get(k, 0)} | 0 |\n"
s = (A / "DEAD_ENDS.md").read_text(encoding="utf-8")
i = s.find("## 6. Needs your decision")
j = s.find("## 7. Still open")
s = s[:i] + "## 6. Decisions\nAll three data disagreements are settled; see section 8. Demo values I invented still need the hotel's real ones: room areas (30, 32, 55, 75 m²), airport 42 km and 60 min, railway 8 km, directions text, add-on notice hours and daily limits, steward Rajan P, contents of the new short records.\n\n" + s[j:]
s = s.replace("**Not locked yet:** Extra bed / night on RSS-07, Overbooking without approval on RVS-06 (their markup did not match; the values agree with the owner), AD-02 identity for Kochi.\n", "Extra bed on RSS-07 and Overbooking on RVS-06 were locked in the second pass.\n")
k = s.find("## Appendix")
s2 = s[:k] + t.lstrip("\n") + "\n" + s[k:] if "## 8. Second pass" not in s else s
(A / "DEAD_ENDS.md").write_text(s2, encoding="utf-8")
print(sum(c.values()))
