"""Reverse dead ends: a list on an operating screen with no setup behind it. Each setup module gets a card
'Lists used on other screens' that holds those lists, so every option has its master."""
from kit import *

L = {
    "setup/rss-20-reason-codes/index.html": [
        ("Reason for a change", "Guest asked to change, Change of plans, Correction, Hotel initiated", "RS-08"),
        ("Reason for an extension", "Guest asked to stay longer, Change of travel plans, Flight cancelled or delayed, Medical or personal reason, Hotel initiated", "RS-08"),
        ("Void a payment", "Entered by mistake, Wrong amount, Duplicate", "RS-10"),
        ("Close a waitlist entry", "Guest no longer needs it, Booked with us, Booked elsewhere, No response", "RS-16"),
        ("Swap or un-allocate a room", "Guest request, Preference, Keep a group together, Room problem, Guest asked for another room, Re-planning allocations, Other", "RS-25"),
        ("Cancel a meal service", "Guest will eat out, Booked by mistake, Other", "RS-24"),
        ("Over-booking", "Re-accommodate guest, Likely cancellations / no-shows, Repeat or VIP guest, Corporate or group commitment, Other", "RS-05"),
        ("Blacklist", "Payment dispute, Property damage, Behaviour", "RS-18"),
        ("Out of order and out of service", "Repair, Renovation, Deep cleaning, Pest control, Painting, Water leakage, Electrical, Show room, Management hold", "HK-11, RSS-04, RS-21"),
    ],
    "setup/rss-14-reservation-parameters/index.html": [
        ("Guarantee types", "None, Advance payment, Card, Company guarantee, Travel agent guarantee, OTA prepaid", "RS-05, RS-10"),
        ("Request progress", "Requested, Acknowledged by the department, Done, Could not be done", "RS-05"),
        ("How the guest agreed / consent source", "Booking form, Website, At check-in, Phone call, Signed form, Online / app, Other", "RS-05, RS-18"),
        ("Group types", "Wedding / family, Corporate, Conference, Tour group, Sports / event team, Other", "RS-05, RS-14"),
        ("Group block types and member cancellation", "Deducting, Non-deducting · room goes back to the group block, Room goes to general sale", "RS-14"),
        ("Group payment responsibility", "Master bill: rooms and tax, Master bill: everything, Each guest pays their own", "RS-14"),
        ("Enquiry hold", "Do not hold, Hold 24 hours, Hold 48 hours, Hold 72 hours", "RS-02"),
        ("No-show: remaining nights", "Apply the policy, Keep all remaining nights, Release all remaining nights", "RS-13"),
        ("Rooming list import", "Add new members only, Update matching members, Replace unpicked rows", "RS-15"),
    ],
    "setup/rss-15-sources-segments-and-channels/index.html": [
        ("Rate groups", "Corporate, Travel agents, RSO Delhi NCR, ONLINE PORTALS – OTA, Government", "RS-19, RS-21"),
        ("Sales persons", "Suraj Narayan and the sales team (from Users, LG-02)", "RS-19, RS-21"),
    ],
    "front-desk-setup/fds-19-front-desk-reason-codes/index.html": [
        ("Cancel an invoice or IRN", "Data entry mistake, Order cancelled, Duplicate, Wrong recipient", "FD-16"),
        ("Refund mode", "Original mode, Cash, Bank transfer", "FD-08"),
        ("Sharer relationship", "Spouse, Colleague, Child, Parent, Friend, Other", "FD-03, FD-07"),
        ("Late or special instructions", "With any instruction, None", "FD-02"),
    ],
    "front-desk-setup/fds-18-wake-up-call-message-settings/index.html": [
        ("Message templates at the desk", "Pre-arrival, Wi-Fi details, Invoice with folio detail, Thank-you with invoice", "FD-15, FD-16, FD-38"),
    ],
    "housekeeping-setup/hks-11-housekeeping-codes/index.html": [
        ("Change of room status", "Power / water failure, Failed spot check, Guest used the room again, Wrong status entered, Front desk request", "HK-02"),
        ("Move rooms between attendants", "Attendant absent, Workload balance, Guest refused service, Room taken out of order, Moved to evening shift, Attendant overloaded", "HK-02, HK-06, HK-13"),
        ("Attendance on the day", "Did not report, Emergency leave, Sent home", "HK-07"),
        ("Release without inspection", "Trusted senior attendant, Spot check already done today", "HK-08"),
        ("Inspection problems", "Light not working, Tap dripping, Drawer broken, Wi-Fi weak, Chair broken, Bed squeaks, Wall stain, Tile cracked", "HK-09"),
        ("Discrepancy action", "FO status corrected, HK status corrected, Charge posted for extra person, Security informed, Reported to manager", "HK-10"),
        ("Close out of order early", "Work postponed, Work done without closing the room, Entered by mistake", "HK-11"),
        ("Service flags", "Make-up room, Turndown required, Rush, Double lock, Do not disturb", "HK-02, HK-12"),
        ("Clear a service flag", "Guest removed the sign, Guest asked for service, Guest checked out, Set by mistake", "HK-12"),
        ("Source of a flag", "Guest call, Door sign, Attendant", "HK-12"),
        ("Staff agencies", "Cochin Hospitality Staffing, Cross-trained – Laundry, Cross-trained – F&amp;B", "HK-07"),
    ],
    "laundry-setup/las-10-numbering-prints-and-alerts/index.html": [
        ("Order source", "Guest call, Laundry counter, Bag at door, Attendant", "LA-03"),
        ("Garment condition", "Missing button, Colour run risk, Delicate, Shrink risk, Stain", "LA-03"),
        ("Cancel an order", "Guest took the bag back, Guest asked to cancel, Duplicate order, Wrong room", "LA-03"),
        ("Rewash", "Stain remaining, Wrinkled, Colour run", "LA-04"),
        ("Write off", "Guest left before delivery – no charge, Amount too small to chase", "LA-05"),
        ("Machine problem", "Will not start, Door / lock fault, Leaking water, Noise or vibration, Error code on the panel", "LA-10"),
    ],
    "minibar-setup/mbs-06-stock-levels-expiry-and-count/index.html": [
        ("Stock locations", "Minibar store, Cart A, Cart B", "MB-05, MB-06, MB-08"),
        ("Stock movement", "Breakage, Spoilt, Expired, Theft suspected", "MB-05"),
        ("Count variance", "Breakage not recorded, Consumption not counted, Expired not written off, Theft suspected", "MB-08"),
        ("Lock a minibar", "Credit / no deposit, Minor guests, Religious / dietary", "MB-02"),
        ("Dispute or write off", "Item expired / damaged, Below recovery limit, Guest unreachable", "MB-03"),
    ],
    "linen-and-amenities-setup/lns-06-discard-reasons-and-count-settings/index.html": [
        ("Count variance", "Theft suspected, Unrecorded discard, Count error", "LN-06"),
    ],
    "lost-and-found-setup/lfs-06-templates-and-numbering/index.html": [
        ("Move an item", "To front desk for collection (48 hours), Back to store, To safe", "LF-03"),
        ("Call outcome", "Wrong number, Will collect, Wants courier", "LF-03"),
        ("Safe log purpose", "Keep, Release item, Audit", "LF-08"),
        ("Found area", "Guest room, Public area, Airport car, Restaurant", "LF-02"),
    ],
    "engineering-setup/mts-02-categories-and-problem-codes/index.html": [
        ("Hold reason", "Waiting parts, Guest in room, DND, Guest asked to wait", "MT-03"),
        ("Root cause", "Wear and tear, Misuse, Installation, Unknown", "MT-03, MT-14"),
        ("Asset condition", "Good, Fair, Poor", "MT-07"),
        ("Asset categories", "Generators, Pumps, HVAC, Lifts, Electrical", "MT-R05"),
        ("Shift log category", "Power cut, DG run, Water, Fire panel, Other", "MT-12"),
        ("Compliance authority", "Fire department, Lift inspector, Electrical inspector, Pollution Control Board", "MT-11, MT-R09"),
        ("Meter type", "Electricity, Water, Gas, Diesel", "MT-09, MT-R06"),
        ("Verified by", "Requester, Shift Engineer, Chief Engineer", "MT-03"),
    ],
    "restaurant-pos-setup/rts-08-discounts-and-complimentary/index.html": [
        ("Cancel an item", "Wrong order, Kitchen delay, Quality complaint, Out of stock", "RT-03"),
        ("Void or re-open a bill", "Wrong mode, Wrong room, Guest dispute, Discount missed, Guest left before eating, Duplicate check, Wrong outlet, Test bill", "RT-05"),
    ],
    "kitchen-display-setup/kts-03-timers-and-rules/index.html": [
        ("Item not available until", "End of meal period, End of day, Further notice", "KT-02, KT-05"),
    ],
    "banquets-and-events-setup/bqs-07-codes-and-numbering/index.html": [
        ("Event types", "Wedding, Conference, Get-together, Birthday, Corporate dinner, Other", "BQ-02, BQ-05"),
        ("Enquiry source", "Walk-in, Phone, Email, Website, Agent, Repeat client, Referral", "BQ-02"),
        ("Hold a venue", "Maintenance, Internal event, Hold for VIP", "BQ-03"),
        ("Cancel an event", "Client cancelled, Date changed (moved), Hotel cancelled", "BQ-05"),
        ("Credit a bill line", "Charged in error, Service not provided", "BQ-08"),
    ],
    "cost-control-setup/ccs-03-credit-types/index.html": [
        ("Recipe types", "Menu item, Sub-recipe, Banquet dish", "CC-02"),
        ("Wastage", "Spoilage, Dropped during service, Order mistake, Returned by guest, Past use-by date, Banquet cancelled at short notice", "CC-07"),
    ],
    "finance-setup/fns-05-limits-and-numbering/index.html": [
        ("Credit note reason", "Service not used, Billing error, Settlement of dispute", "FN-03"),
        ("Debit note reason", "Rate difference, Quality claim, Short supply", "FN-05"),
    ],
    "general-ledger-setup/acs-04-vouchers-limits-and-periods/index.html": [
        ("Adjustment types", "Prepayment amortisation, Reclassification, Inter-department charge, Accrual", "AC-05"),
        ("Auto-posting sources", "Night audit, Outlets day close, Banquets day close, Stores, Payroll", "AC-02"),
    ],
    "tax-setup/txs-04-tax-rules/index.html": [
        ("ITC flag", "Eligible, Ineligible, Nil / not GST", "TX-03"),
        ("ITC mismatch action", "Follow up vendor, Defer ITC, Book missing bill, Ignore (not ours)", "TX-05"),
    ],
    "hr-and-payroll-setup/hrs-08-documents-templates-and-numbering/index.html": [
        ("Personal lists", "Marital status: Single, Married, Divorced, Widowed · Blood group: A+, A−, B+, B−, O+, O−, AB+, AB−", "HR-03"),
        ("Attendance correction", "Forgot punch, Device failure, On duty", "HR-06"),
        ("Self-service requests", "Attendance regularisation, Profile change (address, bank, mobile), Leave, Advance", "HR-11"),
    ],
    "stores-setup/sts-06-valuation-tolerances-and-close/index.html": [
        ("GRN rejection", "Short shelf life, Wrong item, Damaged, Quality", "ST-03"),
        ("Count variance", "Breakage, Spoilage, Theft suspected, Count error, Unit error", "ST-07"),
        ("Transfer and return types", "Transfer, Return from department, Return to vendor", "ST-05, ST-09"),
        ("Count scope", "Full count, Cycle count", "ST-07"),
    ],
    "purchase-setup/prs-04-purchase-rules/index.html": [
        ("Requisition types", "Stock, Non-stock / direct, Service, Capital", "PR-02"),
        ("Deliver to", "Main store, Kitchen store, Bar store, Liquor store (bonded), Engineering store", "PR-07"),
    ],
    "revenue-management-setup/rvs-07-kpis-and-alerts/index.html": [
        ("Stop-sell choices", "Open, OTA only, All channels", "RV-07"),
        ("Restriction patterns", "Minimum stay 2 on Saturdays in season, Minimum stay 3 for 24-12 – 01-01, Stop-sell OTA on group block dates, Clear all restrictions of the period", "RV-07"),
    ],
    "analytics-and-reports-setup/ans-05-data-sets-and-export-rules/index.html": [
        ("Saved report views", "My occupancy view, GM weekly view (shared)", "AN-02"),
    ],
}

n = 0
for p, rows in L.items():
    s = rd(p)
    if has(s, "lists-used"):
        continue
    body = "".join(f'<tr><td class="dt__td" data-label="List" data-w2 data-t>{a}</td><td class="dt__td" data-label="Values" data-w2>{b}</td><td class="dt__td" data-label="Used on" data-w2>{c}</td></tr>' for a, b, c in rows)
    B = f'<section class="card" data-flow="lists-used" style="margin-top:16px"><h2 class="s-card-title">Lists used on other screens</h2><p class="field__hint">The dropdowns on those screens read these lists. Add or remove a value here.</p><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Lists used on other screens</caption><thead><tr><th scope="col">List</th><th scope="col">Values</th><th scope="col">Used on</th></tr></thead><tbody>{body}</tbody></table></div></section>'
    if "</main>" not in s:
        print("no main", p)
        continue
    wr(p, s.replace("</main>", B + "</main>", 1))
    n += 1
print("cards", n)
