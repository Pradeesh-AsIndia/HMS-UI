"""Redundancy: one screen owns each setting. Other copies become read-only with a link to the owner; shared lists get a banner."""
from kit import *

log = {}


def lock(page, label, owner_code, owner_url, what=""):
    """make the control after <label ...>label</label> read-only and say where it is set"""
    s = rd(page)
    hint = f'<span class="field__hint" data-flow="owner">Set in {what or owner_code}. <a href="{owner_url}" data-leads-to="{owner_code}">Change it there</a></span>'
    n = 0
    out, pos = [], 0
    for m in re.finditer(rf'<label class="field__label"[^>]*>\s*{label}(?:\s*<span[^>]*>[^<]*</span>)?\s*</label>\s*', s):
        rest = s[m.end():m.end() + 2500]
        if 'data-flow="owner"' in rest[:1500] and rest.find('data-flow="owner"') < rest.find("</div>"):
            continue
        ci = re.match(r"<input\b[^>]*>", rest)
        if ci:
            tag = ci.group(0)
            new = tag[:-1] + " readonly>" if "readonly" not in tag else tag
            new = re.sub(r"\srequired", "", new)
            out.append(s[pos:m.end()] + new + hint)
            pos = m.end() + ci.end()
            n += 1
            continue
        cs = re.match(r'(<div class="field__wrap[^"]*">\s*)<select\b([^>]*)>', rest)
        if cs:
            e = rest.find("</div>", cs.end()) + 6
            head = rest[:e]
            head = head.replace("<select" + cs.group(2) + ">", "<select" + re.sub(r"\srequired", "", cs.group(2)) + " disabled>", 1)
            out.append(s[pos:m.end()] + head + hint)
            pos = m.end() + e
            n += 1
    if n:
        wr(page, "".join(out) + s[pos:])
    log[page.split("/")[1][:10] + ":" + label[:18]] = n


def lock_check(page, label, owner_code, owner_url):
    s = rd(page)
    s2, n = re.subn(rf'(<label class="check"[^>]*>\s*<input class="check__input" type="checkbox")([^>]*>\s*<span class="check__box"></span>\s*{label})', r"\1 disabled\2", s)
    if n and "disabled disabled" not in s2:
        wr(page, s2)
    log[page.split("/")[1][:10] + ":" + label[:18]] = n


def banner(page, key, html_):
    s = rd(page)
    if has(s, key):
        return
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    s = s[:k] + f'<p class="s-note" data-flow="{key}">{html_}</p>' + s[k:]
    wr(page, s)
    log[key] = 1


RSS02 = ("RSS-02", "/setup/rss-02-hotel-details/")
RSS14 = ("RSS-14", "/setup/rss-14-reservation-parameters/")
RSS06 = ("RSS-06", "/setup/rss-06-taxes/")
AD03 = ("AD-03", "/property-administration/ad-03-property-parameters/")
TXS01 = ("TXS-01", "/tax-setup/txs-01-gst-registrations/")
P14 = "setup/rss-14-reservation-parameters/index.html"
P02 = "setup/rss-02-hotel-details/index.html"
F04 = "front-desk-setup/fds-04-check-in-check-out-rules/index.html"
F21 = "front-desk-setup/fds-21-house-information/index.html"
F11 = "front-desk-setup/fds-11-invoice-credit-note-settings/index.html"

# check-in / check-out: owner RSS-02
for p, a, b in ((P14, "Check-in time", "Check-out time"), (F04, "Standard check-in time", "Standard check-out time"), (F21, "Check-in time", "Check-out time")):
    lock(p, a, *RSS02, "Hotel Details (RSS-02)")
    lock(p, b, *RSS02, "Hotel Details (RSS-02)")
# minimum age: owner RSS-02
lock(P14, "Minimum guest age", *RSS02, "Hotel Details (RSS-02)")
lock(F04, "Minimum age of primary guest", *RSS02, "Hotel Details (RSS-02)")
# time zone, currency, financial year: owner AD-03
lock(P02, "Time zone", *AD03, "Property Parameters (AD-03)")
lock(P14, "Property time zone", *AD03, "Property Parameters (AD-03)")
lock(F04, "Hotel time zone", *AD03, "Property Parameters (AD-03)")
lock(P02, "Base currency", *AD03, "Property Parameters (AD-03)")
lock(P14, "Base currency", *AD03, "Property Parameters (AD-03)")
lock(P02, "Financial year begins", *AD03, "Property Parameters (AD-03)")
# GST numbers: owner TXS-01
lock(F11, "Supplier GSTIN and state code", *TXS01, "GST Registrations (TXS-01)")
lock(F11, "Supplier legal name / trade name", *TXS01, "GST Registrations (TXS-01)")
# rounding and tax date: owner RSS-06
lock(P02, "Tax rounding", *RSS06, "Taxes (RSS-06)")
lock(P02, "Tax rate changes use the date of", *RSS06, "Taxes (RSS-06)")
lock(F11, "Rounding", *RSS06, "Taxes (RSS-06)")
# child age basis: owner RSS-14
lock("setup/rss-05-meal-plans/index.html", "Child age counted on", *RSS14, "Reservation Parameters (RSS-14)")
lock("setup/rss-07-rate-plans/index.html", "Child age counted on", *RSS14, "Reservation Parameters (RSS-14)")
# extra bed price: owner RSS-14
lock("setup/rss-07-rate-plans/index.html", "Extra bed / night", *RSS14, "Reservation Parameters (RSS-14)")
# one hold setting inside RSS-14 itself
lock(P14, r"Auto release after \(days\)", "RSS-14", "#main", "“Rooms are released automatically after” on this page")
lock(P14, r"Tentative hold duration \(hours\)", "RSS-14", "#main", "“Rooms are released automatically after” on this page")
lock(P14, r"Selling horizon \(days ahead\)", "RSS-14", "#main", "Booking horizon on this page")
lock(P14, "Business date moves at", *RSS02, "Night audit time, Hotel Details (RSS-02)")
# late arrival: owner RSS-14
lock("setup/rss-12-cancellation-and-no-show-policies/index.html", r"Late-arrival exception \(hours after the arrival time\)", *RSS14, "Late arrival hold, Reservation Parameters (RSS-14)")
# overbooking cap: owner RSS-11
lock("revenue-management-setup/rvs-06-forecast-and-overbooking/index.html", r"Overbooking without approval \(rooms?\)", "RSS-11", "/setup/rss-11-inventory-and-overbooking/", "Inventory &amp; Overbooking (RSS-11)")
# tick boxes repeated on RSS-11
for lab in ("Tentative with auto release", "Group blocks \\(deducting\\)", "Waitlist offers with a timed hold"):
    lock_check("setup/rss-11-inventory-and-overbooking/index.html", lab, *RSS14)

# shared lists: one master, the other screen says so
banner("setup/rss-06-taxes/index.html", "own-tax", 'Tax rates: room GST slabs are kept here and must match Tax Classes (<a href="/tax-setup/txs-02-tax-classes-and-rates/" data-leads-to="TXS-02">TXS-02</a>) and Tax Rules (<a href="/tax-setup/txs-04-tax-rules/" data-leads-to="TXS-04">TXS-04</a>), which also hold the other tax classes.')
banner("tax-setup/txs-04-tax-rules/index.html", "own-tax", 'Room slabs shown here are the same slabs as Taxes (<a href="/setup/rss-06-taxes/" data-leads-to="RSS-06">RSS-06</a>), which prices bookings. Change a slab in both on the same date until they are joined by the backend.')
banner("setup/rss-23-payment-modes-and-currencies/index.html", "own-pay", 'This is the master list of payment modes and currencies. Front Desk adds card machines and limits on <a href="/front-desk-setup/fds-12-payment-modes-cards-card-machines/" data-leads-to="FDS-12">FDS-12</a>; exchange rates for encashment are on <a href="/front-desk-setup/fds-14-foreign-exchange-settings/" data-leads-to="FDS-14">FDS-14</a>.')
banner("front-desk-setup/fds-12-payment-modes-cards-card-machines/index.html", "own-pay", 'Payment modes come from the master on <a href="/setup/rss-23-payment-modes-and-currencies/" data-leads-to="RSS-23">RSS-23</a>. Here you set how the Front Desk uses each mode, and the card machines.')
banner("front-desk-setup/fds-14-foreign-exchange-settings/index.html", "own-pay", 'Currencies come from the master on <a href="/setup/rss-23-payment-modes-and-currencies/" data-leads-to="RSS-23">RSS-23</a>. Buy and sell rates here are the ones used to encash foreign currency.')
banner("setup/rss-22-numbering-series/index.html", "own-num", 'All number series of the hotel are listed together on the Number Series Registry (<a href="/property-administration/ad-06-number-series-registry/" data-leads-to="AD-06">AD-06</a>). This screen owns the reservation series.')
banner("front-desk-setup/fds-11-invoice-credit-note-settings/index.html", "own-num", 'Invoice and receipt series are listed on the Number Series Registry (<a href="/property-administration/ad-06-number-series-registry/" data-leads-to="AD-06">AD-06</a>). GST numbers are kept on <a href="/tax-setup/txs-01-gst-registrations/" data-leads-to="TXS-01">TXS-01</a>.')
banner("setup/rss-21-message-and-document-templates/index.html", "own-tpl", 'Reservation templates. All templates of the hotel can be seen together in the Template Library (<a href="/property-administration/ad-07-template-library/" data-leads-to="AD-07">AD-07</a>).')
banner("setup/rss-24-users-and-roles/index.html", "own-usr", 'Users and roles are created once, in User &amp; Access Management (<a href="/user-and-access-management/lg-02-users/" data-leads-to="LG-02">LG-02</a>, <a href="/user-and-access-management/lg-04-roles/" data-leads-to="LG-04">LG-04</a>). This screen shows what they may do in Reservations.')
banner("setup/rss-25-approval-limits/index.html", "own-lim", 'Limits of all modules can be seen together on Limits by Role (<a href="/user-and-access-management/lg-06-limits-by-role/" data-leads-to="LG-06">LG-06</a>). Approval types and escalation of all modules are on <a href="/dashboards-and-approvals-setup/das-01-approval-types-and-escalation/" data-leads-to="DAS-01">DAS-01</a>.')
banner("setup/rss-26-pricing-rules-optional/index.html", "own-pri", 'Simple occupancy rules for hotels without a revenue manager. When Revenue Management is in use, the rules on <a href="/revenue-management-setup/rvs-05-pricing-rules/" data-leads-to="RVS-05">RVS-05</a> and the floors and ceilings on <a href="/revenue-management-setup/rvs-04-bar-floors-and-ceilings/" data-leads-to="RVS-04">RVS-04</a> take over.')
banner("revenue-management-setup/rvs-03-events-calendar/index.html", "own-evt", 'Events here explain demand and feed the forecast. Dates that change the price or the minimum stay are on Seasons &amp; Special Dates (<a href="/setup/rss-09-seasons-and-special-dates/" data-leads-to="RSS-09">RSS-09</a>).')
banner("setup/rss-02-hotel-details/index.html", "own-hotel", 'This screen owns the details of this hotel: name, address, contacts, check-in and check-out times. GST numbers are on <a href="/tax-setup/txs-01-gst-registrations/" data-leads-to="TXS-01">TXS-01</a>; time zone, currency and financial year on <a href="/property-administration/ad-03-property-parameters/" data-leads-to="AD-03">AD-03</a>.')
print(log)
