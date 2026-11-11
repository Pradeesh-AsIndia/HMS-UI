import re, sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

def sw(label, on=True):
    return f'<label class="sw"><input type="checkbox" role="switch"{" checked" if on else ""}><span class="sw__track"></span>{label}</label>'
def fld(label, ctl, hint="", fw=' data-fw="s"'):
    return f'<div class="field"{fw}><label class="field__label">{label}</label>{ctl}{f"<span class=field__hint>{hint}</span>" if hint else ""}</div>'
def select(opts):
    o = "".join(f"<option{' selected' if i == 0 else ''}>{x}</option>" for i, x in enumerate(opts))
    return f'<div class="field__wrap"><select class="field__input field__input--select">{o}</select></div>'
def num(v):
    return f'<div class="field__wrap"><input class="field__input num" type="number" value="{v}"></div>'

# ------------------------------------------------------------------ RSS-11
p11 = ROOT / "setup/rss-11-inventory-and-overbooking/index.html"
t = p11.read_text(encoding="utf-8")
if "RSS-11-ob" not in t:
    card = (
        '<section class="card rss-ob" data-code="RSS-11-ob"><div class="rss-ob__h"><h2 class="s-card-title">Over-booking and waitlist</h2>'
        '<span class="pill pill--ready">' + ic("check-circle", 13) + 'On for this hotel</span></div>'
        '<p class="field__hint">Optional. Many hotels never over-book – switch it off and the waitlist disappears: when no room is free the booking screen only offers other dates or room types.</p>'
        '<div class="rss-ob__sw">' + sw("Allow over-booking (taking a booking when no room is free)") + sw("Allow waitlist bookings (RS-16)") + sw("Move a waitlist booking up automatically when a room becomes free", False) + '</div>'
        '<div class="form-section__grid">'
        + fld("Most rooms that may be over-booked per night", num(3), "Per room type · 3 % of 48 Garden Deluxe rooms is 1; this is the hotel's own cap")
        + fld("Waitlist booking is kept for (hours)", num(48), "Then it is cancelled and the guest is told")
        + fld("The reservation person confirms", select(["Yes – before anything goes for approval", "No"]), "The agent must tick that they want the over-booking")
        + '</div><h3 class="rss-ob__sub">Approval route for an over-booking</h3>'
        '<ol class="rss-ob__route"><li><b>Reservation person</b><span>Confirms the over-booking on the booking screen</span></li>'
        '<li><b>Sales Manager</b><span>First approver</span></li><li><b>Front Office Manager</b><span>If the Sales Manager is away or the limit is above his/her level</span></li>'
        '<li><b>General Manager</b><span>Above the Front Office Manager’s limit or when more than 2 rooms are over-booked on a night</span></li></ol>'
        '<p class="field__hint">The names and limits of the approvers are kept in <a href="/setup/rss-25-approval-limits/" data-leads-to="RSS-25">Approval Limits</a>. A request waits in <a href="/reservation/rs-20-approvals/" data-leads-to="RS-20">Approvals</a>; overdue requests move up to the next approver.</p>'
        '<div class="s-actions s-actions--start"><button class="btn btn--primary" type="button">Save over-booking settings</button></div></section>\n          ')
    marker = '<h2 class="s-card-title" style="margin-bottom:8px">Tonight (Thu 22 Oct)</h2>'
    assert marker in t
    t = t.replace(marker, card + marker, 1)
    p11.write_text(t, encoding="utf-8", newline="")
    css = ROOT / "setup/rss-11-inventory-and-overbooking/rss-11-inventory-and-overbooking.css"
    c = css.read_text(encoding="utf-8") if css.exists() else ""
    css.write_text(c + """

/* ── 2026-11-04: optional over-booking and waitlist ── */
.rss-ob { margin-bottom: 16px; }
.rss-ob__h { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.rss-ob__sw { display: grid; gap: 10px; margin: 12px 0 16px; }
.rss-ob__sub { margin: 18px 0 8px; font-family: var(--font-display); font-size: 16px; font-weight: 500; }
.rss-ob__route { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; margin: 0 0 12px; padding: 0; list-style: none; counter-reset: rt; }
.rss-ob__route li { position: relative; display: grid; gap: 2px; padding: 10px 12px 10px 42px; border-radius: 12px; box-shadow: inset 0 0 0 1px var(--line); counter-increment: rt; font-size: 13px; }
.rss-ob__route li::before { content: counter(rt); position: absolute; left: 12px; top: 10px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--br-600); color: #fff; font-size: 12px; font-weight: 700; }
.rss-ob__route span { color: var(--ink-3); font-size: 12.5px; line-height: 1.4; }
""", encoding="utf-8", newline="")
    print("RSS-11 patched")

# ------------------------------------------------------------------ RSS-14
p14 = ROOT / "setup/rss-14-reservation-parameters/index.html"
t = p14.read_text(encoding="utf-8")
if "RSS-14-limits" not in t:
    def sec(title, inner):
        return f'<fieldset class="form-section"><legend class="form-section__title">{title}</legend><div class="form-section__grid">{inner}</div></fieldset>'
    cards = (
        '<section class="card" data-code="RSS-14-limits">'
        + sec("Rooms in one booking and group bookings",
              fld("Most rooms in one individual booking", num(5), "More rooms are made as a group reservation (RS-14)", ' data-fw="x"')
              + f'<div class="field">{sw("Turn the booking into a group when a 6th room is added")}</div>'
              + f'<div class="field">{sw("Group rates: enter a price for every room, for single, double and triple, with every meal plan")}</div>'
              + f'<div class="field">{sw("Group stays may use a different meal plan on each day")}</div>'
              + fld("Group rates are entered by", select(["Reservation Manager and Sales Manager", "Any reservation user", "Sales Manager only"])))
        + sec("Room allocation before arrival",
              f'<div class="field">{sw("Allow rooms to be allocated before the guest arrives (RS-25)")}</div>'
              + fld("Allocate up to (days before arrival)", num(7), "", ' data-fw="x"')
              + f'<div class="field">{sw("Allow a room that is still dirty")}</div>'
              + f'<div class="field">{sw("Keep rooms of one booking on the same floor when possible")}</div>'
              + f'<div class="field">{sw("Give a repeat guest their last room when it is free")}</div>'
              + fld("An allocated room stays changeable until", select(["Check-in", "The day before arrival", "The morning of arrival"])))
        + sec("Extending or changing an in-house booking",
              f'<div class="field">{sw("In-house and checked-in bookings may be extended or modified")}</div>'
              + fld("Rate for the extra nights", select(["The rate loaded for each of those dates", "The same rate as the booked nights", "Ask the user each time"]), "Default: each extra night takes the rate loaded for that date (season, rate plan, meal plan)", "")
              + fld("Discount the user may give on an extension (%)", num(5), "Above this goes for approval (RS-20)", ' data-fw="x"')
              + f'<div class="field">{sw("Show the day-by-day rate and the total when a stay is extended")}</div>'
              + f'<div class="field">{sw("Block the extension when no room of the type is free (no over-booking)", False)}</div>')
        + '</section>\n          ')
    marker = '<section class="card" data-code="RSS-14-decisions">'
    assert marker in t
    t = t.replace(marker, cards + marker, 1)
    p14.write_text(t, encoding="utf-8", newline="")
    print("RSS-14 patched")
