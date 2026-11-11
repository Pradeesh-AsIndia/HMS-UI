"""Click round 2026-11-05, part 3: the small leftovers. Idempotent.
BQ-02    four identical 'Mark as lost' header buttons pointed at the form body, which only shows through the row's
         own hook (#ml-N), so they did nothing. Each enquiry row already has a working 'Mark lost'; the copies go.
RSS-02   both 'Save changes' buttons reloaded the page and dropped the user on the first tab with no message.
MT-O02   asset AS-ENG-024 had a 'QR label' link but no label; added from the asset's own details.
RT-03 / RS-04  links to a place that does not exist now open the page they belong to (no demo record is invented).
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]


def edit(path, fn):
    p = ROOT / path
    t = p.read_text(encoding="utf-8")
    n = fn(t)
    if n != t:
        p.write_text(n, encoding="utf-8", newline="")
        print("changed", path)


edit("banquets-and-events/bq-02-enquiries/index.html", lambda t: re.sub(r'<a class="btn" href="#ml-f-\d" data-flow="opener">Mark as lost</a>', "", t))
edit("setup/rss-02-hotel-details/index.html", lambda t: t.replace('<button class="btn btn--primary" type="submit" form="rss02-form">Save changes</button>', '<a class="btn btn--primary" href="#flow-done">Save changes</a>').replace('<button class="btn btn--primary" type="submit">Save changes</button>', '<a class="btn btn--primary" href="#flow-done">Save changes</a>'))


def label(t):
    if 'id="q-as-eng-024"' in t:
        return t
    m = re.search(r'<div class="ql" id="q-as-eng-023">.*?</small></span></div>', t, re.S)
    b = m.group(0).replace("q-as-eng-023", "q-as-eng-024").replace("AS-ENG-023", "AS-ENG-024").replace("Guest room safes (92)", "DG set 3 (old)").replace("<small>Guest rooms</small>", "<small>DG room</small>")
    return t[: m.end()] + b + t[m.end() :]


edit("engineering-and-maintenance/mt-o02-asset-qr-label/index.html", label)
edit("restaurant-pos/rt-03-order-entry/check-4610.html", lambda t: t.replace('href="/restaurant-pos/rt-o01-kot-bot/#k4610"', 'href="/restaurant-pos/rt-o01-kot-bot/"'))
edit("reservation/rs-04-availability-and-rate-search/availability-chart.html", lambda t: t.replace('href="/reservation/rs-21-reservation-reports/#RS-R01"', 'href="/reservation/rs-21-reservation-reports/"'))
