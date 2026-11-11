#!/usr/bin/env python3
"""Enquiries -> group booking (RS-02 / RS-03). One-shot, guarded."""
import re, sys
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")

# ---------------------------------------------------------------- RS-03
p3 = ROOT / "reservation/rs-03-enquiry-list/index.html"
t = p3.read_text(encoding="utf-8")
if "RS-03-convert" in t:
    print("RS-03 already patched"); sys.exit()

rows = list(re.finditer(r'<tr class="(eq-cr-\d+ eq-ci-\d+)" style="[^"]*">(.*?)</tr>', t, re.S))
print("rows", len(rows))
group_ids = []
modals = []
out = t
for m in reversed(rows):
    body = m.group(2)
    eid = re.search(r'<strong>(EQ-[\d-]+)</strong>', body).group(1)
    stay = re.search(r'data-label="Stay" data-w2>([^<]*)<br><span class="field__hint">(\d+) × (\w+) · (\d+) guests?', body)
    rooms = int(stay.group(2)); typ = stay.group(3); guests = int(stay.group(4))
    guest = re.search(r'data-label="Guest and source" data-w2>([^<]*)<', body).group(1)
    dates = stay.group(1)
    is_grp = rooms >= 3 or guests >= 8
    cls = m.group(1) + (" eq-grp" if is_grp else " eq-ind")
    newbody = body
    if is_grp:
        group_ids.append(eid)
        newbody = newbody.replace('<span class="field__hint">Created', '<span class="eq-gtag">Group</span> <span class="field__hint">Created', 1)
    # convert button -> pop-up chooser
    newbody = re.sub(r'<a class="btn" href="/reservation/rs-05-new-reservation/#%s" data-leads-to="RS-05">Convert</a>' % eid,
                     '<a class="btn" href="#cv-%s" data-opens="RS-03-convert">Convert</a>' % eid, newbody)
    new_row = '<tr class="%s" style="%s">%s</tr>' % (cls, re.search(r'style="([^"]*)"', m.group(0)).group(1), newbody)
    out = out[:m.start()] + new_row + out[m.end():]
    rec = ("A group booking is better" if is_grp or rooms > 5 else "A single reservation fits (up to 5 rooms)")
    modals.append(f'''<div class="modal modal--sm" id="cv-{eid}" data-code="RS-03-convert" role="dialog" aria-modal="true" aria-labelledby="cv-{eid}-t"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="cv-{eid}-t">Convert {eid}</h2><p class="modal__desc">{guest} · {dates} · {rooms} × {typ} · {guests} guest{"s" if guests != 1 else ""}</p></div><a class="modal__close" href="#main" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div><div class="modal__body"><div class="eq-cv"><a class="eq-cv__o{" is-rec" if not (is_grp or rooms > 5) else ""}" href="/reservation/rs-05-new-reservation/#{eid}" data-leads-to="RS-05"><span class="eq-cv__ic"><svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#bed"/></svg></span><span class="eq-cv__t"><b>Single reservation</b><small>Up to 5 rooms · one guest name · opens New Reservation with the enquiry filled in</small></span></a><a class="eq-cv__o{" is-rec" if (is_grp or rooms > 5) else ""}" href="/reservation/rs-14-group-reservation/new-group.html#{eid}" data-leads-to="RS-14b"><span class="eq-cv__ic"><svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#users"/></svg></span><span class="eq-cv__t"><b>Group booking</b><small>More than 5 rooms, delegates or events · room block, rate for each room, meal plan for each day, rooming list</small></span></a></div><p class="field__hint">{rec} for this enquiry. The quote, notes and contact move across; the enquiry is marked Converted.</p></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a></div></div></div>''')

# filter: enquiry type (after the Stage filter)
stage_pat = '<label class="hf-f ">\n                        <span class="hf-f__l">Stage</span>'
assert stage_pat in out
type_filter = '''<label class="hf-f ">
                        <span class="hf-f__l"><svg class="icon" width="12" height="12" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#users"/></svg>Enquiry type</span>
                        <select class="hf-f__c" name="eqty">
                          <option value="all" selected>All types</option>
                          <option value="ind">Individual</option>
                          <option value="grp">Group enquiries</option>
                        </select>
                        <svg class="icon hf-f__chev" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>
                      </label>
                      '''
out = out.replace(stage_pat, type_filter + stage_pat, 1)

# group enquiries quick-switch above the table
quick = '''<nav class="eq-tabs" aria-label="Enquiry type" data-code="RS-03-types"><label class="eq-tabs__t"><input type="radio" name="eqty-q" value="all" checked><span>All enquiries <b class="num">26</b></span></label><label class="eq-tabs__t"><input type="radio" name="eqty-q" value="ind"><span>Individual <b class="num">%d</b></span></label><label class="eq-tabs__t"><input type="radio" name="eqty-q" value="grp"><span>Group enquiries <b class="num">%d</b></span></label><a class="eq-tabs__go" href="/reservation/rs-14-group-reservation/" data-leads-to="RS-14">Open groups <svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-right"/></svg></a></nav>
            ''' % (len(rows) - len(group_ids), len(group_ids))
anchor = '<div class="pgw">\n            <div class="s-scroll s-scroll--tall">'
assert anchor in out
out = out.replace(anchor, '<div class="pgw">\n            ' + quick + '<div class="s-scroll s-scroll--tall">', 1)

# modals before the flow-done modal
fd = out.find('<div class="modal modal--sm" id="flow-done"')
assert fd > 0
out = out[:fd] + "\n".join(reversed(modals)) + "\n" + out[fd:]
p3.write_text(out, encoding="utf-8", newline="")
print("RS-03 patched; group:", group_ids)

css3 = ROOT / "reservation/rs-03-enquiry-list/rs-03-enquiry-list.css"
c = css3.read_text(encoding="utf-8")
c += '''
/* 2026-11-11 · enquiry type (individual / group) and the convert chooser */
main:has(select[name="eqty"] option[value="grp"]:checked) tbody > tr:not(.eq-grp),
main:has(input[name="eqty-q"][value="grp"]:checked) tbody > tr:not(.eq-grp) { display: none; }
main:has(select[name="eqty"] option[value="ind"]:checked) tbody > tr:not(.eq-ind),
main:has(input[name="eqty-q"][value="ind"]:checked) tbody > tr:not(.eq-ind) { display: none; }
.eq-gtag {
  display: inline-block;
  margin-right: 4px;
  padding: 1px 8px;
  border-radius: 999px;
  background: color-mix(in srgb, var(--gold, #c8a96a) 22%, var(--surface));
  color: var(--ink);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.02em;
}
.eq-tabs {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin: 0 0 12px;
}
.eq-tabs__t { position: relative; cursor: pointer; }
.eq-tabs__t input { position: absolute; opacity: 0; inset: 0; cursor: pointer; }
.eq-tabs__t span {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  border-radius: 999px;
  background: var(--surface);
  box-shadow: 0 0 0 1px var(--line);
  color: var(--ink-2, var(--ink));
  font-weight: 500;
}
.eq-tabs__t:has(input:checked) span {
  background: var(--em-600);
  color: #fff;
  box-shadow: none;
}
.eq-tabs__t:has(input:focus-visible) span { outline: 2px solid var(--gold, #c8a96a); outline-offset: 2px; }
.eq-tabs__go {
  margin-left: auto;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  color: var(--em-600);
  font-weight: 500;
}
.eq-cv { display: grid; gap: 10px; margin-bottom: 10px; }
.eq-cv__o {
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr);
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  border-radius: 14px;
  background: var(--surface);
  box-shadow: 0 0 0 1px var(--line);
  color: var(--ink);
  text-decoration: none;
}
.eq-cv__o:hover { box-shadow: 0 0 0 1px var(--em-600); }
.eq-cv__o.is-rec { box-shadow: 0 0 0 2px var(--em-600); background: var(--br-50); }
.eq-cv__ic {
  display: grid;
  place-items: center;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background: var(--br-50);
  color: var(--em-600);
}
.eq-cv__t { display: grid; gap: 2px; }
.eq-cv__t small { color: var(--ink-3); font-size: 12px; }
'''
css3.write_text(c, encoding="utf-8", newline="")

# ---------------------------------------------------------------- RS-02
p2 = ROOT / "reservation/rs-02-enquiry-entry/index.html"
t2 = p2.read_text(encoding="utf-8")
if "eq-grp-fields" in t2:
    print("RS-02 already patched"); sys.exit()
pat = re.compile(r'(<div class="field" data-fw="x">\s*<label class="field__label" for="f(\d+)">Rooms required</label>\s*<input class="field__input num" id="f\d+" type="number" value="(\d+)"><span class="field__hint">)How many rooms the guest wants(</span>\s*</div>)')
n = [0]
def rep(m):
    n[0] += 1
    k = n[0]
    grp = False
    typ_sel = ' selected' if grp else ''
    return (m.group(1) + 'More than 5 rooms are handled as a group booking' + m.group(4) + f'''
                    <div class="field" data-fw="s">
                      <label class="field__label" for="eqt{k}">Enquiry type</label>
                      <div class="field__wrap">
                        <select class="field__input field__input--select eq-type" id="eqt{k}" name="eqtype{k}">
                          <option value="ind" selected>Individual booking (1 – 5 rooms)</option>
                          <option value="grp">Group booking (6+ rooms, delegates, events)</option>
                        </select>
                        <svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>
                      </div>
                      <span class="field__hint">A group enquiry converts to a group booking (RS-14)</span>
                    </div>
                    <div class="eq-grp-fields">
                      <div class="field">
                        <label class="field__label" for="eqg{k}a">Group name</label>
                        <input class="field__input" id="eqg{k}a" placeholder="e.g. Cochin Marine Services – surveyors">
                      </div>
                      <div class="field" data-fw="s">
                        <label class="field__label" for="eqg{k}b">Purpose</label>
                        <div class="field__wrap">
                          <select class="field__input field__input--select" id="eqg{k}b">
                            <option>Conference / meeting</option><option>Wedding party</option><option>Tour group</option><option>Sports team</option><option>Corporate training</option><option>Other</option>
                          </select>
                          <svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>
                        </div>
                      </div>
                      <div class="field" data-fw="x">
                        <label class="field__label" for="eqg{k}c">Rooms in the block</label>
                        <input class="field__input num" id="eqg{k}c" type="number" value="10">
                      </div>
                      <div class="field" data-fw="s">
                        <label class="field__label" for="eqg{k}d">Rooming list due</label>
                        <input class="field__input" id="eqg{k}d" type="date">
                        <span class="field__hint">Cut-off date for names</span>
                      </div>
                    </div>''')
t2 = pat.sub(rep, t2)
print("RS-02 type fields:", n[0])
# convert to group button next to "Convert to booking"
cnt = [0]
def act(m):
    cnt[0] += 1
    return m.group(0) + f'<a class="btn" href="/reservation/rs-14-group-reservation/new-group.html#{m.group(1)}" data-leads-to="RS-14b">Convert to group</a>'
t2 = re.sub(r'<a class="btn btn--primary" href="/reservation/rs-05-new-reservation/#(EQ-[\d-]+)" data-leads-to="RS-05">Convert to booking</a>', act, t2)
print("RS-02 convert-to-group buttons:", cnt[0])
p2.write_text(t2, encoding="utf-8", newline="")
css2 = ROOT / "reservation/rs-02-enquiry-entry/rs-02-enquiry-entry.css"
c2 = css2.read_text(encoding="utf-8")
c2 += '''
/* 2026-11-11 · enquiry type: the group fields appear when "Group booking" is chosen */
.eq-grp-fields { display: none; }
.variant:has(select.eq-type option[value="grp"]:checked) .eq-grp-fields { display: contents; }
'''
css2.write_text(c2, encoding="utf-8", newline="")
