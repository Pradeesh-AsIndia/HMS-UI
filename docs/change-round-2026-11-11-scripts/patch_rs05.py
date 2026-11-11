#!/usr/bin/env python3
"""RS-05 New Reservation: partner reference no., tax-inclusive price option, 'from the room calendar' banner. One-shot."""
import re, sys
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")
P = ROOT / "reservation/rs-05-new-reservation/index.html"
t = P.read_text(encoding="utf-8")
if "rb-taxmode" in t:
    print("already patched"); sys.exit()

# 1 ---- partner reference number
old = '''<div class="field"> <label class="field__label" for="ext-id">External reservation ID</label> <input class="field__input" id="ext-id" name="externalId" placeholder="Channel bookings only"> <span class="field__hint">The same ID cannot be saved twice for one channel</span> </div>'''
pat = re.compile(r'<div class="field">\s*<label class="field__label" for="ext-id">External reservation ID</label>\s*<input class="field__input" id="ext-id" name="externalId" placeholder="Channel bookings only">\s*<span class="field__hint">The same ID cannot be saved twice for one channel</span>\s*</div>')
new_ref = ('<div class="field"><label class="field__label" for="ext-id">Partner reference no. (OTA confirmation no.)</label>'
           '<input class="field__input" id="ext-id" name="externalId" placeholder="e.g. 4418207731 from Booking.com" autocomplete="off">'
           '<span class="field__hint">Booking.com, Agoda, MakeMyTrip, Expedia … Filled in automatically from the channel manager; type it for a booking taken from an extranet. Printed on the confirmation and the invoice. The same number cannot be saved twice for one channel.</span></div>')
t, n1 = pat.subn(new_ref, t)
print("partner reference fields:", n1)

# 2 ---- tax-inclusive price option, before each rate-override grid
grid = re.compile(r'<div class="s-grid3">(\s*<div class="field">\s*<label class="field__label" for="f\d+">Custom price \(₹ per night\)</label>)')
cnt = [0]
def mode_block(m):
    cnt[0] += 1
    k = cnt[0]
    return f'''<div class="rb-taxmode" data-code="RS-05-taxmode">
<div class="field field--wide"><span class="field__label">Price you type below is</span>
<div class="row rb-taxmode__r"><label class="check check--radio"><input class="check__input" type="radio" name="priceMode{k}" value="excl" checked><span class="check__box"></span>Before GST – tax is added on top</label><label class="check check--radio"><input class="check__input" type="radio" name="priceMode{k}" value="incl"><span class="check__box"></span>Tax inclusive – GST is worked out backwards</label></div>
<span class="field__hint">Some hotels agree a rate that already includes GST (for example ₹5,000 net to the guest). Choose "Tax inclusive" and the system finds the room charge and the GST from that figure, so the bill always ends at exactly the amount agreed. The slab (5 % up to ₹7,500, 18 % above) comes from the Taxes setup.</span></div>
<div class="rb-taxmode__x rb-taxmode__x--incl" aria-live="polite"><table class="dt__table dt--hug rb-taxmode__t" data-nosort data-mc><caption class="sr-only">Worked example of a tax-inclusive price</caption><thead><tr><th scope="col">You agree (per night)</th><th scope="col" class="dt__th--right">Room charge</th><th scope="col" class="dt__th--right">CGST</th><th scope="col" class="dt__th--right">SGST</th><th scope="col">Slab</th></tr></thead><tbody>
<tr><td class="dt__td num" data-label="You agree">₹5,000.00</td><td class="dt__td dt__td--right num" data-label="Room charge">₹4,761.90</td><td class="dt__td dt__td--right num" data-label="CGST">₹119.05</td><td class="dt__td dt__td--right num" data-label="SGST">₹119.05</td><td class="dt__td" data-label="Slab">5 %</td></tr>
<tr><td class="dt__td num" data-label="You agree">₹7,875.00</td><td class="dt__td dt__td--right num" data-label="Room charge">₹7,500.00</td><td class="dt__td dt__td--right num" data-label="CGST">₹187.50</td><td class="dt__td dt__td--right num" data-label="SGST">₹187.50</td><td class="dt__td" data-label="Slab">5 %</td></tr>
<tr><td class="dt__td num" data-label="You agree">₹9,440.00</td><td class="dt__td dt__td--right num" data-label="Room charge">₹8,000.00</td><td class="dt__td dt__td--right num" data-label="CGST">₹720.00</td><td class="dt__td dt__td--right num" data-label="SGST">₹720.00</td><td class="dt__td" data-label="Slab">18 %</td></tr>
</tbody></table>
<span class="field__hint">Examples of the reverse calculation (room charge = price ÷ 1.05 or ÷ 1.18, then CGST and SGST in equal halves, rounded to the paisa). Prices between ₹7,875 and ₹8,850 fall between the two slabs: the system uses 18 % and marks the booking "check the tax slab" for the Front Office Manager. Extra bed, meals and add-ons keep their own GST.</span></div>
<div class="rb-taxmode__x rb-taxmode__x--excl"><span class="field__hint">GST is added on top of the price: ₹5,000 before GST becomes ₹5,250.00 with 5 % GST (₹125.00 CGST + ₹125.00 SGST).</span></div>
</div>
<div class="s-grid3">{m.group(1)}'''
t = grid.sub(mode_block, t)
print("tax mode blocks:", cnt[0])

# 3 ---- banner when the booking starts from the room calendar
anchor = '<div class="variants">'
assert anchor in t
banner = ('<aside class="rs05-cal" id="from-calendar" data-code="RS-05-from-calendar" aria-label="Started from the room calendar">'
          '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#calendar-range"/></svg>'
          '<span><b>Started from the Room Calendar.</b> The room, its category and the arrival date you clicked come with you; the room is assigned to the guest when you save. '
          'Change the nights, guests and rate below.</span>'
          '<a class="btn" href="/reservation/rs-17-room-calendar-tape-chart/" data-leads-to="RS-17">Back to the calendar</a></aside>')
t = t.replace(anchor, banner + anchor, 1)
P.write_text(t, encoding="utf-8", newline="")

C = ROOT / "reservation/rs-05-new-reservation/rs-05-new-reservation.css"
c = C.read_text(encoding="utf-8")
c += '''

/* 2026-11-11 · tax-inclusive price option, banner for bookings started from the room calendar */
.rb-taxmode { display: grid; gap: 10px; margin: 0 0 12px; padding: 12px 14px; border-radius: 14px; background: var(--sunken, #f6f4ee); }
.rb-taxmode__r { gap: 18px; flex-wrap: wrap; }
.rb-taxmode__x { display: none; }
.rb-taxmode:has(input[value="incl"]:checked) .rb-taxmode__x--incl { display: grid; gap: 8px; }
.rb-taxmode:has(input[value="excl"]:checked) .rb-taxmode__x--excl { display: block; }
.rb-taxmode__t th, .rb-taxmode__t td { padding: 6px 12px; }
.rs05-cal { display: none; align-items: center; gap: 12px; margin: 0 0 14px; padding: 12px 16px; border-radius: 14px; background: var(--br-50); box-shadow: 0 0 0 1px var(--br-300); color: var(--ink); }
.rs05-cal:target { display: flex; }
.rs05-cal > span { flex: 1 1 auto; min-width: 0; }
.rs05-cal > svg { flex: none; color: var(--em-600); }
@media (max-width: 760px) {
  .rs05-cal { flex-wrap: wrap; }
  .rs05-cal .btn { flex: 1 1 100%; justify-content: center; }
}
'''
C.write_text(c, encoding="utf-8", newline="")
print("RS-05 patched")
