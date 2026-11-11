"""All modules: dropdowns made complete against their setup lists, and names made consistent."""
from kit import *
import glob, json

log = {}
P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))


def first_col(code, idx=0):
    for p in P:
        if p["code"] == code:
            return [r[0] for r in p["tables"][idx]["cells"]]
    return []


def add_opts(pattern, label, adds, first_word=True):
    """add values to every dropdown whose label matches; existing values are left alone"""
    rx = re.compile(label + r"\s*(?:<span[^>]*>[^<]*</span>\s*)?$", re.I)
    total = 0
    for f in glob.glob(str(ROOT / pattern)):
        s = pathlib.Path(f).read_text(encoding="utf-8")
        out, pos, n = [], 0, 0
        for m in re.finditer(r"<select\b[^>]*>(.*?)</select>", s, re.S):
            before = s[max(0, m.start() - 400):m.start()]
            head = m.group(0)[:m.group(0).find(">") + 1]
            aria = re.search(r'aria-label="([^"]*)"', head)
            txt = re.sub(r"<svg.*?</svg>", "", before, flags=re.S)
            txt = re.sub(r"<(?!span\b)(?!/span)[^>]*>", " ", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            if not (rx.search(txt) or (aria and re.search(label, aria.group(1), re.I))):
                continue
            have = " ".join(re.findall(r">([^<]*)</option>", m.group(1))).lower()
            miss = [a for a in adds if a.split(" · ")[0].split(" – ")[0].lower() not in have]
            if not miss:
                continue
            e = m.end() - len("</select>")
            out.append(s[pos:e] + "".join(f"<option>{a}</option>" for a in miss))
            pos = e
            n += 1
        if n:
            pathlib.Path(f).write_text("".join(out) + s[pos:], encoding="utf-8", newline="")
            total += n
    log[pattern.split("/")[-2][:12] + "|" + label[:16]] = total


# outlets of RTS-02 / RTS-10
for pat in ("restaurant-pos/rt-*/*.html", "kitchen-display/kt-*/*.html", "cost-control/cc-*/*.html", "kitchen-display-setup/kts-02*/*.html"):
    add_opts(pat, "Outlet", ["Pool Café"])
# ID types of FDS-06
IDS = ["Passport", "Aadhaar (masked)", "Driving licence", "Voter ID", "PAN card", "OCI card", "Government employee ID", "Other photo ID"]
for pat, lab in (("front-desk/fd-07-in-house-guests/*.html", r"ID type(?: \(adults\))?"), ("front-desk/fd-03-check-in/*.html", r"ID type(?: \(adults\))?"), ("front-desk/fd-26-visitor-register/*.html", "ID type"), ("lost-and-found/lf-03-item-detail/*.html", "ID type"), ("reservation/rs-18-guest-profile/*.html", "Document type")):
    add_opts(pat, lab, IDS)
# technicians of MTS-04
tech = [re.sub(r"\s+EMP-.*", "", x) for x in first_col("MTS-04") if "EMP-" in x]
for pat, lab in (("engineering-and-maintenance/mt-02*/*.html", "Technician"), ("engineering-and-maintenance/mt-03*/*.html", "Technician"), ("engineering-and-maintenance/mt-05*/*.html", "Assigned to"), ("engineering-and-maintenance/mt-12*/*.html", "By"), ("engineering-and-maintenance/mt-r07*/*.html", "Technician")):
    add_opts(pat, lab, tech)
# sections of HKS-03
SEC = ["S1 · Floor 1 east", "S2 · Floors 1–2 link", "S3 · Floor 2 west", "S4 · Floor 3 east", "S5 · Floors 3–4 link", "S6 · Floor 4 west", "S7 · Floor 5"]
for f in ("hk-13", "hk-20", "hk-r02", "hk-r06"):
    add_opts(f"housekeeping/{f}*/*.html", "Section", SEC)
# machines of LAS-07
mach = [re.sub(r"\s+", " ", x)[:44] for x in first_col("LAS-07")]
for f in ("la-07", "la-10", "la-r07"):
    add_opts(f"laundry/{f}*/*.html", "Machine", mach)
# venues of BQS-01
add_opts("banquets-and-events/bq-02*/*.html", "Venue / session", ["Vembanad Boardroom", "Poolside Lawn"])
add_opts("banquets-and-events/bq-03*/*.html", "Venue", ["Periyar + Meenachil (combined)", "Vembanad Boardroom", "Poolside Lawn"])
# disposal methods of LFS-04
for f in ("lf-07", "lf-r03"):
    add_opts(f"lost-and-found/{f}*/*.html", "Method", ["Hand to police", "Give to finder", "Return to hotel stock", "Hand to embassy / consulate"])
# HR
add_opts("hr-and-payroll/hr-11*/*.html", "Leave type", ["ML · Maternity leave", "PL · Paternity leave"])
add_opts("hr-and-payroll/hr-05*/*.html", "Department", ["Security"])
add_opts("hr-and-payroll/hr-08*/*.html", "Type", ["Education advance"])
add_opts("hr-and-payroll/hr-04*/*.html", "Template", ["Confirmation letter", "Increment letter", "Warning letter", "Relieving letter", "Experience certificate"])
# tax
add_opts("purchase-setup/prs-01*/*.html", "TDS section", ["194O", "194A"])
# reservation and front desk
add_opts("reservation/rs-19*/*.html", "Rate plan", ["CLUB", "ADV15", "PKG-AYUR", "COMP"])
add_opts("reservation/rs-19*/*.html", "Meal plan in the rate", ["AP"])
add_opts("reservation/rs-23*/*.html", "Rate plan", ["BAR-AP", "CLUB", "CORP", "AGENT", "GROUP", "PKG-AYUR", "COMP"])
add_opts("reservation/rs-05*/*.html", "Approved by", ["Revenue Manager"])
add_opts("reservation/rs-10*/*.html", "Mode", ["Payment link", "Company credit", "OTA prepaid", "Corporate prepaid", "Gift voucher"])
add_opts("front-desk/fd-19*/*.html", "Currency", ["AUD"])
add_opts("front-desk/fd-22*/*.html", "VIP level", ["VIP-A", "VIP-B", "VIP-C", "VIP-D"])
add_opts("front-desk/fd-28*/*.html", "Department", ["Kitchen", "Security"])
add_opts("front-desk/fd-35*/*.html", "Mode", ["Foreign currency cash", "Advance transfer"])
add_opts("banquets-and-events/bq-05*/*.html", "Mode", ["Payment link"])
add_opts("banquets-and-events/bq-08*/*.html", "Mode", ["Payment link"])
# measuring units of STS-03
UNITS = ["tray", "kg", "g", "litre", "ml", "nos", "bottle", "can", "pair", "roll", "sachet", "kit", "m", "dozen", "packet", "case", "box"]
add_opts("linen-and-amenities-setup/lns-03*/*.html", "Measuring unit", UNITS)
add_opts("minibar-setup/mbs-02*/*.html", "Measuring unit", UNITS)
# linen
add_opts("linen-and-amenities/ln-04*/*.html", "Item 1", ["Herbal soap (Ayurvedic)", "Hair oil 30 ml (coconut)"])

# ---- names that differ from their master
def sub_all(pattern, rx, rep):
    t = 0
    for f in glob.glob(str(ROOT / pattern)):
        s = pathlib.Path(f).read_text(encoding="utf-8")
        i = s.find("<main")
        if i < 0:
            continue
        b, n = re.subn(rx, rep, s[i:])
        if n:
            pathlib.Path(f).write_text(s[:i] + b, encoding="utf-8", newline="")
            t += n
    log["sub " + rx[:18]] = t


for pat in ("housekeeping-setup/*/*.html", "housekeeping/*/*.html", "minibar-setup/*/*.html", "minibar/*/*.html"):
    sub_all(pat, r"\bVIP1\b", "VIP-A")
    sub_all(pat, r"\bVIP2\b", "VIP-B")
    sub_all(pat, r"\bVIP3\b", "VIP-C")
for pat in ("general-ledger-setup/*/*.html", "general-ledger/*/*.html"):
    sub_all(pat, r"\bAccountant\b", "Accounts Executive")
sub_all("lost-and-found/lf-07*/*.html", r"<option([^>]*)>Sell</option>", r"<option\1>Auction / sell</option>")
sub_all("lost-and-found/lf-r03*/*.html", r"<option([^>]*)>Sell</option>", r"<option\1>Auction / sell</option>")
sub_all("hr-and-payroll/hr-07*/*.html", r"<option([^>]*)>Earned leave</option>", r"<option\1>EL · Earned / privilege leave</option>")
print(log)
