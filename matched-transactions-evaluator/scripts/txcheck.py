#!/usr/bin/env python3
"""Helpers for TELUS Matched Transactions tasks. Standard library only.

Commands
  clean "TRANSACTION RECORD"
      Strip payment-processor prefixes (SQ *, TST*, OPS*, PAYPAL *, PP*, ...),
      pull out store numbers and likely location words, and give search strings.

  pins --tr LAT,LNG --poi "NAME|LAT,LNG[|CATEGORY]" [--poi ...]
      Distance from the Transaction Record pin to each Possible POI, and between
      every pair of POIs, with a name-similarity score and a duplicate hint.
      Pins can be imprecise: distances are evidence, never the decision.

Examples
  python3 scripts/txcheck.py clean "SQ *MMM...COFFEE| PALE"
  python3 scripts/txcheck.py pins --tr 51.39933,-0.76995 \
      --poi "Great Hollands Off Licence|51.3994174,-0.7708211|shopping.food_mart.beverage_store.liquor_store"
"""
import difflib, math, re, sys

PREFIXES = [
    r"SQ\s*\*", r"SQU\*", r"SQUARE\s*\*\s*SQ\s*\*", r"TST\s*\*", r"OPS\s*\*", r"PAYPAL\s*\*", r"PP\s*\*",
    r"SP\s*\*", r"SP\s+", r"IC\s*\*", r"CKE\s*\*", r"DD\s*\*", r"DOORDASH\s*\*", r"UBER\s*\*", r"LYFT\s*\*",
    r"HOP\s*\*", r"CMSVEND\s*\*", r"FSP\s*\*", r"GOOGLE\s*\*", r"APPLE\.COM", r"AMZN\s*MKTP", r"VENMO\s*\*",
    r"CASH\s*APP\s*\*", r"ZETTLE_\*", r"IZ\s*\*", r"SUMUP\s*\*", r"WPY\s*\*", r"CLOVER\s*\*",
]
PROCESSOR_NAMES = {
    "SQ": "Square", "SQU": "Square", "TST": "Toast", "OPS": "a payment processor (OPS*)", "PAYPAL": "PayPal",
    "PP": "PayPal", "SP": "Shopify Payments", "IC": "Instacart", "DD": "DoorDash", "FSP": "a payment processor (FSP*)",
    "IZ": "iZettle/Zettle", "ZETTLE_": "Zettle", "SUMUP": "SumUp", "WPY": "WePay", "CLOVER": "Clover",
}
KNOWN3 = {"INN", "BAR", "PUB", "SPA", "GAS", "CVS", "KFC", "BBQ", "INC", "LLC", "LTD", "USA", "AND", "THE", "CAR", "ZOO", "GYM"}
UNIT_WORDS = {"F/B", "FUEL", "INSIDE", "WHSE", "#"}
CONTAINED = {"CAFE", "CAFETERIA", "CANTEEN", "KIOSK", "CAFÉ", "DINING", "COMMISSARY", "FOOD", "CONCESSIONS", "GIFT"}
GENERIC = r"\b(pharmacy|drugstore|gas station|gas|fuel|station|center|centre|coffee|cafe|restaurant|store|shop|market|supermarket|express|hotel|inn|grill|bar)\b"
ABBREV = {
    "WHSE": "warehouse", "F/B": "food & beverage", "TRM": "terminal", "SVC": "service", "CTR": "center",
    "MKT": "market", "RSTRNT": "restaurant", "REST": "restaurant", "PHARM": "pharmacy", "INTL": "international",
    "LICENC": "licence (cut off)", "CLI": "clinic (cut off)", "ST": "street / saint", "S": "south",
    "FUEL": "fuel pumps -> gas-station POI, not the store", "GAS": "fuel pumps -> gas-station POI",
    "EXPRESS": "often a different unit (e.g. Coles Express = petrol/convenience)", "PHOTO": "photo counter (not the pharmacy)",
    "PHARMACY": "pharmacy unit", "DELI": "deli", "SUPERMKT": "supermarket", "HTL": "hotel", "INN": "inn/hotel",
}


def clean(rec):
    if rec.strip() in ("-h", "--help", ""):
        print(__doc__)
        return
    raw = rec.strip()
    up = raw.upper()
    proc = None
    for p in PREFIXES:
        m = re.match(r"^\s*" + p, up)
        if m:
            key = re.sub(r"[^A-Z_]", "", m.group(0).split("*")[0]) or m.group(0)
            if key == "SQUARE":
                key = "SQ"
            proc = PROCESSOR_NAMES.get(key, m.group(0).strip())
            up = up[m.end():]
            raw = raw[m.end():]
            break
    addr = re.search(r"\b(\d+)\s+(?:[NSEW]\s*)?\w*\s*\b(ST|RD|AVE|BLVD|DR|LN|HWY|PKWY|WAY|SQ)\b", up)
    house = addr.group(1) if addr else None
    span = addr.span() if addr else (0, 0)
    nums = [m.group(0) for m in re.finditer(r"#\s*\d+|\b[A-Z]?-?\d{2,}\b", up)
            if not (span[0] <= m.start() < span[1])]
    if house:
        body = raw
        for n in nums:
            body = body.replace(n.strip(), " ")
    else:
        body = re.sub(r"#\s*\d+|\b[A-Z]?-?\d{2,}\b", " ", raw)
    body = re.sub(r"[|*]+", " ", body)
    body = re.sub(r"\s+", " ", body).strip(" -/")
    words = body.split()
    hints = [f"{w} = {ABBREV[w.upper()]}" for w in words if w.upper() in ABBREV]
    print("Record          :", rec)
    print("Processor prefix:", proc or "none found")
    print("Name part       :", body or "(nothing left: record may be only an address or number)")
    print("Store/ID numbers:", ", ".join(n.strip() for n in nums) or "none")
    if house:
        print("House number    :", house, "(street address, not a store number)")
    if hints:
        print("Abbreviations   :", "; ".join(hints))
    if any(w.upper() in CONTAINED for w in words) and len(words) > 1:
        print("Note            : a cafe/cafeteria/canteen/kiosk word after a company or venue name may be an outlet INSIDE that place (contained); the building or company POI would then not match (example 18, Ruling 11).")
    if house:
        print("Note            : looks like it contains a street address; match it against POI addresses (inline examples 4a/4b, 19).")
    if len(rec.strip()) in (22, 23, 24, 25):
        print("Note            : length", len(rec.strip()), "- statement names are often cut at 22-25 characters; the last word may be truncated.")
    brand = " ".join(w for w in words if w.upper() not in UNIT_WORDS) or body
    q = brand
    ideas = [f'"{q}" + the town or area of the TR pin', f'"{q}" on a map, searched around the TR pin']
    if nums and words and not house:
        n = re.sub(r"\D", "", nums[0]).lstrip("0") or "0"
        ideas.append(f'"{q} store {n}" (chain store locator; also try with leading zeros)')
    last = words[-1].upper() if words else ""
    if not house and (re.search(r"\b[A-Z]{9,}\b", body.upper()) or (last.isalpha() and len(last) == 3 and last not in KNOWN3)):
        ideas.append("statement text may be cut off or run together (e.g. COF = coffee, JOESBIKES = Joe's Bikes): try fuller forms")
    print("Search ideas    :", " | ".join(ideas))


def parse_ll(s):
    a, b = [float(x) for x in s.replace(" ", "").split(",")[:2]]
    return a, b


def dist_m(p, q):
    r = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, (p[0], p[1], q[0], q[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def norm_name(n):
    n = n.lower().replace("&", "and")
    n = re.sub(r"[^a-z0-9 ]+", " ", n)
    n = re.sub(r"\b(the|inc|llc|ltd|store|shop|co)\b", " ", n)
    return re.sub(r"\s+", " ", n).strip()


def pins(tr, pois):
    print("Distances are straight-line metres. Pins can be imprecise (guideline: they should not decide the rating on their own).\n")
    for i, (name, ll, cat) in enumerate(pois, 1):
        d = dist_m(tr, ll) if tr else None
        print(f"POI {i}: {name}  [{cat or '-'}]" + (f"  {d:,.0f} m from TR pin" if d is not None else ""))
    if len(pois) > 1:
        print("\nPairs (duplicate question):")
        for i in range(len(pois)):
            for j in range(i + 1, len(pois)):
                a, b = pois[i], pois[j]
                d = dist_m(a[1], b[1])
                sim = difflib.SequenceMatcher(None, norm_name(a[0]), norm_name(b[0])).ratio()
                ba = re.sub(GENERIC, " ", norm_name(a[0])).split()
                bb = re.sub(GENERIC, " ", norm_name(b[0])).split()
                same_brand = bool(ba and bb and ba[0] == bb[0])
                ca, cb = a[2] or "", b[2] or ""
                same_branch = ca.split(".")[:2] == cb.split(".")[:2] if ca and cb else None
                hint = []
                if not same_brand:
                    hint.append("DIFFERENT brand/name -> not duplicates (CVS vs Walgreens)")
                elif sim >= 0.8:
                    hint.append("same brand, similar names")
                else:
                    hint.append("same brand word, names differ")
                if same_branch is True:
                    hint.append("same category family")
                elif same_branch is False:
                    hint.append("DIFFERENT category family -> different business types, usually not dupes")
                if d < 60:
                    hint.append("pins very close")
                elif d > 300 and same_brand:
                    hint.append("different locations: a dupe only under the Circle K Las Cruces rule (same brand + name + category)")
                print(f"  {i+1} vs {j+1}: {d:,.0f} m apart, name similarity {sim:.2f}; " + ", ".join(hint))
        print("\nDuplicate rule reminder: same place = similar name + same type of business (category concept); "
              "small address/pin differences are fine. Same chain + same name + same category counts as a duplicate "
              "even at different addresses (inline guideline, Circle K Las Cruces). Different chains or different "
              "business types are not duplicates.")


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return
    if a[0] == "clean":
        clean(" ".join(a[1:]))
    elif a[0] == "pins":
        tr, pois = None, []
        i = 1
        while i < len(a):
            if a[i] == "--tr":
                tr = parse_ll(a[i + 1]); i += 2
            elif a[i] == "--poi":
                parts = a[i + 1].split("|")
                k = next(n for n, x in enumerate(parts) if re.fullmatch(r"\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*", x))
                pois.append(("|".join(parts[:k]).strip(), parse_ll(parts[k]), "|".join(parts[k + 1:]).strip()))
                i += 2
            else:
                i += 1
        pins(tr, pois)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
