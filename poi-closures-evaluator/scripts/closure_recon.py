#!/usr/bin/env python3
"""
POI Closures recon — the mandatory gate before rating.

    python3 telus-ai-skills/poi-closures-evaluator/scripts/closure_recon.py TELUS-TASKS/url_content/closure-<name>.md

Built on the base POI recon: fetching goes through its phase1 (check_urls.py) and
geocoding through its Nominatim helpers at its pace. This file adds what the
closures task turns on:

  Phase 0  input gate, and the 3-month window counted back from the rating date
  Phase 1  one parallel fetch of the listed URL and any candidate URLs
  Phase 2  per page: does the listed address appear, does the name appear,
           explicit closure / relocation / temporary wording, implicit-only
           signals that may NOT be used, and dated activity inside the window
  Phase 3  Wayback Machine: captures of each official URL, whether the earliest,
           middle and latest captures list the address, and the domain's captured
           contact / location pages. Official means the listed URL or a URL the
           rater marked (`## Official URLs:` or an `official:` prefix on a
           candidate); a `wayback:` candidate gets its own lookup, never the reading
  Phase 4  the listed address on the map: forward geocode, what sits there now,
           same-name places elsewhere, and links for the Street View check

It never assigns a rating. Every phase produces evidence and open questions; the
rating is yours, made against the guideline.
"""

from __future__ import annotations

import argparse
import calendar
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

BASE_SCRIPTS = (Path(__file__).resolve().parent.parent.parent
                / "poi-evaluation-evaluator" / "scripts")
sys.path.insert(0, str(BASE_SCRIPTS))
import poi_recon as base  # noqa: E402

WAYBACK = "https://web.archive.org"
WB_PAUSE = 1.0  # archive.org throttles bursts; one request a second is safe.
WB_TIMEOUT = 40

FIELDS = {
    "name": "Name",
    "address": "Address",
    "url": "URL",
    "phone": "Phone",
    "category": "Category",
    "coords": "Pin (lat, lng)",
    "rating_date": "Rating date",
    "candidates": "Candidate URLs",
    "officials": "Official URLs",
    "sv_date": "Street View capture date",
    "sv_shows": "Street View shows",
    "sv_older": "Older capture shows",
}

# Never the POI's own source. Reviews are Step 4; registries and directories are
# Step 5 at best, and aggregators are not used at all (§1.2.4).
REVIEW_HOSTS = ("yelp.", "tripadvisor.", "foursquare.com", "opentable.com",
                "doordash.com", "grubhub.com", "ubereats.com", "seamless.com",
                "booking.com", "expedia.", "hotels.com", "zomato.com",
                "restaurantji.com", "birdeye.com", "nextdoor.com", "angi.com",
                "houzz.com", "thumbtack.com", "vagaro.com", "styleseat.com",
                "booksy.com", "fresha.com", "google.com", "bing.com")
# Government business registries (Step 5). opencorporates is an index of those
# registries, not a registry itself: follow it to the state / national record.
# plugshare and afdc are the EV-charger exceptions of §1.2.5.
REGISTRY_HOSTS = ("opencorporates.com", "sos.", "sunbiz.org",
                  "companieshouse.gov.uk",
                  "find-and-update.company-information.service.gov.uk",
                  "plugshare.com", "afdc.energy.gov")
# Data aggregators and directories: unreliable, never used for a rating (§1.2.4).
AGGREGATOR_HOSTS = ("manta.com", "yellowpages.", "mapquest.com", "bbb.org",
                    "dnb.com", "bizapedia.com", "corporationwiki.com",
                    "chamberofcommerce.com", "superpages.com", "loc8nearme.com",
                    "buzzfile.com")
# Candidate URL prefixes the rater can put on a Candidate URLs entry.
MARK_OFFICIAL = "official:"   # this page is the POI's own source
MARK_WAYBACK = "wayback:"     # uncertain site: run the Wayback lookup, don't trust it

SUFFIX = {"st", "street", "ave", "avenue", "av", "rd", "road", "blvd", "boulevard",
          "dr", "drive", "ln", "lane", "way", "ct", "court", "pl", "place", "pkwy",
          "parkway", "hwy", "highway", "ter", "terrace", "cir", "circle", "sq",
          "square", "trl", "trail", "pike", "loop", "plz", "plaza", "cres",
          "crescent", "close", "walk", "row", "esplanade", "broadway"}
DIRECTION = {"n", "s", "e", "w", "ne", "nw", "se", "sw", "north", "south", "east",
             "west"}
UNIT_WORDS = {"ste", "suite", "unit", "apt", "apartment", "fl", "floor", "bldg",
              "building", "rm", "room", "shop", "level", "lvl"}
COUNTRIES = {"united states", "united states of america", "usa", "us", "canada",
             "australia", "united kingdom", "uk", "england", "scotland", "wales",
             "northern ireland", "ireland", "new zealand"}
ORDINALS = {"first": "1st", "second": "2nd", "third": "3rd", "fourth": "4th",
            "fifth": "5th", "sixth": "6th", "seventh": "7th", "eighth": "8th",
            "ninth": "9th", "tenth": "10th", "eleventh": "11th", "twelfth": "12th"}
ORDINAL_RE = re.compile(r"\b(" + "|".join(ORDINALS) + r")\b")
POSTAL_RE = re.compile(r"\b(\d{5}(?:-\d{4})?|[a-z]{1,2}\d[a-z\d]?\s*\d[a-z]{2}|"
                       r"[a-z]\d[a-z]\s*\d[a-z]\d|\d{4})\b", re.I)

# Shared generic name elements don't make a name match on their own (§3.2.2.1).
GENERIC = {"the", "and", "of", "at", "a", "an", "co", "inc", "llc", "ltd", "corp",
           "company", "store", "shop", "market", "cafe", "coffee", "tea",
           "restaurant", "kitchen", "bar", "grill", "pizza", "burger", "burgers",
           "salon", "studio", "studios", "center", "centre", "services", "service",
           "group", "chinese", "mexican", "thai", "deli", "bakery", "pub", "house",
           "hotel", "inn", "spa", "clinic", "dental", "auto", "repair"}

MONTH_RE = (r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|"
            r"aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|"
            r"dec(?:ember)?)\.?")
MONTHS = {m: i for i, m in enumerate(
    ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov",
     "dec"), 1)}

# Explicit wording: an announcement from the POI itself (§3.3.3). Each hit is
# reported with its surrounding text, because "new location" on a chain site is
# usually a different branch opening, not this one moving.
EXPLICIT = {
    "closed": base.CLOSURE_PATTERNS + [
        r"closed (?:its|our) doors", r"permanently clos\w*", r"final day",
        r"last day of (?:business|service|operation)", r"we(?:'re| are) closing",
        r"thank you for (?:\d+|many|all (?:these|the)) (?:wonderful )?years"],
    "moved": [r"we(?:'ve| have) moved", r"we are moving", r"(?:has|have) moved to",
              r"relocat(?:ed|ing) to", r"now located at", r"new location",
              r"moved to (?:a |our )?new"],
    "renamed": [r"formerly known as", r"now known as", r"under new (?:name|ownership)",
                r"rebrand\w*", r"new name"],
    # base.TEMP_PATTERNS carries "coming soon". It and "opening on/in" are a
    # Temporarily Closed lead only when the POI itself announces an opening date
    # (§3.1, Coming Soon POIs); on a placeholder page they mean nothing.
    "temporary": base.TEMP_PATTERNS + [r"closed until", r"temporarily unavailable",
                                       r"closed for the season", r"opening (?:on|in) "],
}

# Implicit signals: never a closure signal (§3.3.3). Reported so the step can be
# rated correctly, which for a dead site is Can't Verify, not Permanently Closed.
DEAD_SITE = [r"this domain (?:name )?(?:is|may be) for sale", r"buy this domain",
             r"domain (?:has )?expired", r"parked (?:free|domain)",
             r"under construction", r"account (?:has been )?suspended",
             r"site (?:is )?(?:no longer|not) available"]
COPYRIGHT_RE = re.compile(r"(?:©|\(c\)|copyright)\s*(?:©\s*)?(?:(?:19|20)\d\d\s*[-–]\s*)?"
                          r"((?:19|20)\d\d)", re.I)


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def fold(text: str) -> str:
    """Lower-case and strip accents, so 'Kalākaua' matches 'Kalakaua'."""
    norm = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in norm if not unicodedata.combining(c)).lower()


def ordinals(text: str) -> str:
    """'First Ave' and '1st Ave' are one street. Expects folded text."""
    return ORDINAL_RE.sub(lambda m: ORDINALS[m.group(1)], text)


def months_back(d: date, n: int) -> date:
    y, m = d.year, d.month - n
    while m <= 0:
        m += 12
        y -= 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def snippet(text: str, start: int, end: int, pad: int = 80) -> str:
    s = text[max(0, start - pad):min(len(text), end + pad)]
    return " ".join(s.split())


def host(url: str) -> str:
    h = (urllib.parse.urlparse(url if "://" in url else "http://" + url).hostname or "")
    return h[4:] if h.startswith("www.") else h


def norm_url(url: str) -> str:
    """'https://www.X.com/a/' and 'x.com/a' are one page."""
    u = url.strip().lower()
    u = re.sub(r"^[a-z]+://", "", u)
    u = u[4:] if u.startswith("www.") else u
    return u.split("#")[0].rstrip("/")


def _marked(url: str, marked) -> bool:
    """Exact match on a marked URL, or another page on the same host. Host matching
    is skipped for shared platforms, where one host carries many businesses."""
    n, h = norm_url(url), host(url)
    shared = (base.SOCIAL + REVIEW_HOSTS + REGISTRY_HOSTS + AGGREGATOR_HOSTS
              + ("web.archive.org",))
    for m in marked or ():
        if norm_url(m) == n:
            return True
        if h and host(m) == h and not any(s in h for s in shared):
            return True
    return False


def kind_of(url: str, official=(), wayback=()) -> str:
    """official: the task's listed URL or a URL the rater marked official, and
    nothing else (p24: 'Address on Official Source' needs an official source).
    wayback: an uncertain site the rater marked for a Wayback lookup; still not
    official. Everything unrecognised is 'other' (news, mall directory, ...)."""
    u = url.lower()
    if any(s in u for s in base.SOCIAL):
        return "social"
    if "web.archive.org" in u:
        return "wayback"
    if _marked(url, official):
        return "official"
    if any(r in u for r in REVIEW_HOSTS):
        return "review"
    if any(r in u for r in AGGREGATOR_HOSTS):
        return "aggregator"
    if any(r in u for r in REGISTRY_HOSTS):
        return "registry"
    if _marked(url, wayback):
        return "uncertain"
    return "other"


def strip_html(raw: str) -> str:
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<!--.*?-->", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return re.sub(r"[ \t\r\f\v]+", " ", html.unescape(raw))


# --------------------------------------------------------------------------
# the listed address and name
# --------------------------------------------------------------------------

def parse_address(address: str) -> dict:
    """Split a one-line address into the parts §3.2.1 matches on.

    Heuristic on purpose: it produces search keys, not a verdict. The street key is
    the first distinctive word after the number ('Lorain' in '4506 Lorain Ave'),
    skipping a leading direction ('Water' in '3200 N Water St').
    """
    a = ordinals(fold(address))
    parts = [p.strip() for p in a.split(",") if p.strip()]
    while len(parts) > 2 and parts[-1] in COUNTRIES:  # the task's 'United States' line
        parts.pop()
    first = parts[0] if parts else a
    m = re.match(r"\s*(\d+[a-z]?(?:\s*[/-]\s*\d+[a-z]?)?)\s+(.*)", first)
    number, rest = (m.group(1), m.group(2)) if m else (None, first)
    if number and "/" in number:  # '1/141 Woolooware Rd': unit 1, number 141
        number = number.split("/")[-1].strip()

    core: list[str] = []
    for tok in re.findall(r"[a-z0-9']+", rest):
        if tok in UNIT_WORDS:
            break
        if tok in DIRECTION and not core:
            continue
        if tok in SUFFIX:
            if not core:
                core.append(tok)  # 'Broadway', or a street named only by suffix
            break
        core.append(tok)
        if len(core) == 3:
            break

    postal = POSTAL_RE.findall(a)
    postal = postal[-1] if postal else None
    if postal and number and postal == number:
        postal = None

    city = state = None
    if len(parts) >= 3:
        city = parts[-2]
        sm = re.match(r"([a-z]{2,3})\b", parts[-1])
        state = sm.group(1) if sm and not sm.group(1).isdigit() else None
    elif len(parts) == 2:
        sm = re.match(r"(.+?)\s+([a-z]{2})\s+\d", parts[1])
        if sm:
            city, state = sm.group(1), sm.group(2)

    return {"number": number, "street": core, "postal": postal,
            "city": city.title() if city else None,
            "state": state.upper() if state else None}


def address_on_page(body: str, parsed: dict) -> dict:
    """How much of the listed address a page carries: number+street, street, postal."""
    text = ordinals(fold(body))
    street = parsed.get("street") or []
    key = street[0] if street else None
    num = parsed.get("number")

    if num and key:
        m = re.search(rf"(?<![\d]){re.escape(num)}(?![\d])[^\n]{{0,60}}?\b{re.escape(key)}\b",
                      text)
        if m:
            return {"level": "number+street", "snippet": snippet(body, m.start(), m.end(), 60)}
    if key:
        m = re.search(rf"\b{re.escape(key)}\b", text)
        if m:
            return {"level": "street only", "snippet": snippet(body, m.start(), m.end(), 60)}
    postal = parsed.get("postal")
    if postal:
        m = re.search(rf"\b{re.escape(postal)}\b", text)
        if m:
            return {"level": "postal only", "snippet": snippet(body, m.start(), m.end(), 60)}
    return {"level": "none", "snippet": ""}


def name_tokens(name: str) -> list[str]:
    toks = re.findall(r"[a-z0-9']+", fold(name))
    return [t for t in toks if t not in GENERIC and len(t) > 1] or toks


def name_on_page(body: str, name: str) -> dict:
    text = fold(body)
    if fold(name).strip() and fold(name).strip() in text:
        return {"exact": True, "found": name_tokens(name), "missing": []}
    toks = name_tokens(name)
    found = [t for t in toks if re.search(rf"\b{re.escape(t)}\b", text)]
    return {"exact": False, "found": found, "missing": [t for t in toks if t not in found]}


# --------------------------------------------------------------------------
# wording and dates
# --------------------------------------------------------------------------

def explicit_hits(body: str) -> list[dict]:
    text = body.lower()
    hits = []
    for kind, pats in EXPLICIT.items():
        for pat in pats:
            m = re.search(pat, text)
            if m:
                hits.append({"kind": kind, "pattern": pat,
                             "snippet": snippet(body, m.start(), m.end())})
                break
    return hits


def implicit_hits(body: str, rating: date) -> list[str]:
    text = body.lower()
    out = []
    for pat in DEAD_SITE:
        m = re.search(pat, text)
        if m:
            out.append(f"'{m.group(0)}' — {snippet(body, m.start(), m.end(), 50)}")
    years = [int(y) for y in COPYRIGHT_RE.findall(body)]
    if years and max(years) < rating.year:
        out.append(f"copyright {max(years)} — an outdated copyright is an implicit "
                   "signal and is never evidence of closure")
    return out


def find_dates(body: str, today: date) -> list[dict]:
    """Every date written on the page, with the text around it.

    A date is a lead, not activity: a 2026 date may be an event, a menu revision
    or a footer. Read the snippet before counting it.
    """
    found: list[dict] = []
    taken: list[tuple[int, int]] = []

    def free(s: int, e: int) -> bool:
        return all(e <= a or s >= b for a, b in taken)

    def add(d: date, s: int, e: int, precision: str) -> None:
        taken.append((s, e))
        found.append({"date": d, "precision": precision,
                      "snippet": snippet(body, s, e, 60)})

    patterns = [
        (rf"\b{MONTH_RE}\s+(\d{{1,2}})(?:st|nd|rd|th)?,?\s+(20\d\d)\b", "mdy"),
        (rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+{MONTH_RE},?\s+(20\d\d)\b", "dmy"),
        (r"\b(20\d\d)-(\d{2})-(\d{2})\b", "iso"),
        (r"\b(\d{1,2})/(\d{1,2})/(20\d\d)\b", "slash"),
        (rf"\b{MONTH_RE}\s+(20\d\d)\b", "my"),
        (r"\b(\d+|an?|one)\s+(day|week|month|year)s?\s+ago\b", "rel"),
    ]
    for pat, kind in patterns:
        for m in re.finditer(pat, body, re.I):
            if not free(m.start(), m.end()):
                continue
            try:
                g = m.groups()
                if kind == "mdy":
                    d = date(int(g[2]), MONTHS[g[0][:3].lower()], int(g[1]))
                elif kind == "dmy":
                    d = date(int(g[2]), MONTHS[g[1][:3].lower()], int(g[0]))
                elif kind == "iso":
                    d = date(int(g[0]), int(g[1]), int(g[2]))
                elif kind == "slash":
                    a, b = int(g[0]), int(g[1])
                    mo, dy = (b, a) if a > 12 else (a, b)
                    d = date(int(g[2]), mo, dy)
                elif kind == "my":
                    y, mo = int(g[1]), MONTHS[g[0][:3].lower()]
                    add(date(y, mo, calendar.monthrange(y, mo)[1]), m.start(), m.end(),
                        "month")
                    continue
                else:
                    n = 1 if g[0].lower() in ("a", "an", "one") else int(g[0])
                    days = {"day": 1, "week": 7, "month": 30, "year": 365}[g[1].lower()]
                    d = today - timedelta(days=n * days)
                    add(d, m.start(), m.end(), "relative")
                    continue
            except (ValueError, KeyError):
                continue
            add(d, m.start(), m.end(), "day")
    return found


def date_summary(dates: list[dict], cutoff: date, rating: date) -> dict:
    past = [d for d in dates if d["date"] <= rating]
    future = [d for d in dates if d["date"] > rating]
    recent = sorted([d for d in past if d["date"] >= cutoff], key=lambda d: d["date"],
                    reverse=True)
    latest = max(past, key=lambda d: d["date"]) if past else None
    return {"latest": latest, "recent": recent[:4], "recent_count": len(recent),
            "future": future[:3]}


# --------------------------------------------------------------------------
# Wayback Machine
# --------------------------------------------------------------------------

def _wb_get(url: str, as_json: bool = True):
    time.sleep(WB_PAUSE)
    req = urllib.request.Request(url, headers={"User-Agent": base.UA})
    try:
        with urllib.request.urlopen(req, timeout=WB_TIMEOUT) as r:
            raw = r.read().decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError, OSError):
        return None
    if not as_json:
        return raw
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return None  # 'Temporarily Offline' comes back as an HTML page


def captures(url: str) -> dict:
    """One capture per month of exactly this URL, from the CDX index."""
    q = (f"{WAYBACK}/cdx/search/cdx?url={urllib.parse.quote(url, safe='')}"
         "&output=json&fl=timestamp,original&filter=statuscode:200"
         "&collapse=timestamp:6")
    rows = _wb_get(q)
    if isinstance(rows, list):
        rows = [r for r in rows[1:] if len(r) == 2]
        return {"ok": True, "via": "cdx", "rows": rows}
    # CDX is intermittently offline; the availability API still gives the ends.
    ends = []
    for ts in ("19960101", date.today().strftime("%Y%m%d")):
        av = _wb_get(f"https://archive.org/wayback/available?url="
                     f"{urllib.parse.quote(url, safe='')}&timestamp={ts}")
        snap = ((av or {}).get("archived_snapshots") or {}).get("closest")
        if snap and snap.get("available"):
            ends.append([snap["timestamp"], url])
    if ends:
        uniq = sorted({tuple(e) for e in ends})
        return {"ok": True, "via": "availability", "rows": [list(e) for e in uniq]}
    return {"ok": False, "via": None, "rows": []}


def domain_urls(domain: str) -> list[list[str]] | None:
    q = (f"{WAYBACK}/cdx/search/cdx?url={urllib.parse.quote(domain)}&matchType=domain"
         "&output=json&fl=original,timestamp&filter=statuscode:200"
         "&collapse=urlkey&limit=8000")
    rows = _wb_get(q)
    if not isinstance(rows, list):
        return None
    return [r for r in rows[1:] if len(r) == 2]


def score_url(url: str, parsed: dict) -> int:
    """Rank a captured URL as a likely contact / location page. Path only: a query
    string such as '?___store=japanese' says nothing about the page."""
    if re.search(r"/wpm@|web-pixel|/sandbox/", url):
        return 0  # Shopify tracking frames, captured by the hundred
    parts = urllib.parse.urlparse(url)
    u = fold(urllib.parse.unquote((parts.netloc or "") + (parts.path or "")))
    # Blog posts and tag pages name the city in their slugs and push the real
    # contact page out of the top picks (eatnupa.com, Oct 2026).
    if re.search(r"/(blog|posts?|tags?|hashtags|search|categor(y|ies)|author|feed)(/|$)",
                 u):
        return 0
    score = 0
    if re.search(r"contact|location|store|find-?us|visit|direction|address|"
                 r"branches|our-?shops|where", u):
        score += 2
    city = fold(parsed.get("city") or "").replace(" ", "")
    if city and len(city) > 2 and city in u.replace("-", "").replace("_", ""):
        score += 3
    for tok in (parsed.get("street") or [])[:1]:
        if len(tok) > 2 and tok in u:
            score += 3
    state = (parsed.get("state") or "").lower()
    if state and re.search(rf"/{state}(/|$|\.)", u):
        score += 1
    if re.search(r"\.(css|js|png|jpe?g|gif|svg|ico|woff2?|ttf|eot|pdf)(/|\?|$)|/fonts?/",
                 u):
        score = 0
    return score


def snapshot_text(ts: str, url: str) -> str | None:
    raw = _wb_get(f"{WAYBACK}/web/{ts}id_/{url}", as_json=False)
    return strip_html(raw) if raw else None


def fmt_ts(ts: str) -> str:
    try:
        return datetime.strptime(ts[:8], "%Y%m%d").strftime("%d %b %Y")
    except ValueError:
        return ts


def _snap_check(text: str | None, parsed: dict, name: str | None) -> dict:
    if not text:
        return {"level": "unread", "snippet": "", "name": False}
    return {**address_on_page(text, parsed),
            "name": bool(name) and name_on_page(text, name)["exact"]}


def wayback_for(url: str, parsed: dict, with_domain: bool,
                name: str | None = None) -> dict:
    cap = captures(url)
    out = {"url": url, "calendar": f"{WAYBACK}/web/*/{url}",
           "url_list": f"{WAYBACK}/web/*/{host(url)}*", "via": cap["via"],
           "count_months": len(cap["rows"]), "checked": [], "location_pages": [],
           "domain_list": None}
    rows = cap["rows"]
    if rows:
        out["first"], out["last"] = rows[0][0], rows[-1][0]
        picks = [rows[0]]
        if len(rows) > 2:
            picks.append(rows[len(rows) // 2])
        if len(rows) > 1:
            picks.append(rows[-1])
        for ts, orig in picks:
            m = _snap_check(snapshot_text(ts, orig), parsed, name)
            out["checked"].append({"ts": ts, "url": f"{WAYBACK}/web/{ts}/{orig}",
                                   **m})

    if with_domain:
        listed = domain_urls(host(url))
        out["domain_list"] = None if listed is None else len(listed)
        if listed:
            scored = sorted(((score_url(u, parsed), u, ts) for u, ts in listed),
                            key=lambda t: (-t[0], t[2]))
            top = [t for t in scored if t[0] >= 2][:12]
            out["location_pages"] = [{"score": s, "url": u, "first": ts}
                                     for s, u, ts in top]
            for s, u, ts in top[:4]:
                m = _snap_check(snapshot_text(ts, u), parsed, name)
                out["checked"].append({"ts": ts, "url": f"{WAYBACK}/web/{ts}/{u}", **m})
    return out


def wayback_reading(live_levels: list[str], wb: list[dict], has_official: bool,
                    live_read: bool = True) -> str:
    """Which §3.3.1.3 case the fetched evidence matches. Confirm by opening it.

    `live_read` False means no official page was readable (a Cloudflare wall, say),
    so nothing here can claim what today's site shows.
    """
    if not has_official:
        return ("No official website among the listed or candidate URLs → if research "
                "finds none either, the step is **Official Source Does Not Exist**.")
    if "number+street" in live_levels:
        return ("The live official page carries the listed address → **Address on "
                "Official Source**; the Wayback step isn't needed.")
    snaps = [c for w in wb for c in w["checked"]]
    if not any(w["count_months"] or w["checked"] for w in wb):
        return ("No captures of the official URL were found → **Can't Verify**, unless "
                "a manual look at the URL list turns up an older page.")
    hit = sorted((c for c in snaps if c["level"] == "number+street"),
                 key=lambda c: c["ts"])
    if hit:
        first, last = hit[0], hit[-1]
        span = (f"The capture of {fmt_ts(first['ts'])} lists"
                if first["ts"][:8] == last["ts"][:8] else
                f"Captures from {fmt_ts(first['ts'])} to {fmt_ts(last['ts'])} list")
        if live_read:
            now = "and the live page doesn't"
        else:
            later = [c for c in snaps if c["ts"] > last["ts"]
                     and c["level"] not in ("number+street", "unread")]
            now = ("but the live site couldn't be read here"
                   + (f"; the {fmt_ts(max(later, key=lambda c: c['ts'])['ts'])} capture "
                      "doesn't list it" if later else "")
                   + ". Confirm in a browser that today's site doesn't either")
        return (f"{span} the address, {now} → **Permanently Closed** signal (the POI "
                f"was here, then moved or closed). Open it to confirm: {last['url']}")
    return ("Captures exist but none read here lists the address → **No Signal**, "
            "after you've checked the URL list for an older contact or location page.")


def uncertain_reading(w: dict) -> str:
    """A site the rater wasn't sure belongs to the POI (Common Mistakes #1). A
    capture showing the listed name or address is what ties it to the POI."""
    tied = [c for c in w["checked"] if c["level"] == "number+street" or c.get("name")]
    if not w["count_months"] and not w["checked"]:
        return ("No captures found. Nothing ties this site to the POI; leave it out of "
                "Steps 1 and 3.")
    if tied:
        c = max(tied, key=lambda c: c["ts"])
        what = ("the listed address" if c["level"] == "number+street"
                else "the listed name")
        return (f"The {fmt_ts(c['ts'])} capture shows {what} → this may be the POI's "
                f"own site. Open it ({c['url']}); if it is, mark the URL `official:` "
                "and re-run so Steps 1 and 3 use it.")
    return ("No capture read here shows the listed name or address. Not the POI's "
            "site on this evidence; don't treat it as official.")


# --------------------------------------------------------------------------
# loading
# --------------------------------------------------------------------------

def _value(text: str, label: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(label)}\s*:\s*`([^`]*)`", text, re.I | re.M)
    if not m:
        return None
    v = m.group(1).strip()
    return None if v.lower() in base.EMPTY_VALUES | {"na", "n/a", "-"} else v


def load_task(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    if "POI CLOSURES" not in text.upper():
        raise ValueError(
            "Not a POI Closures questionnaire: missing the 'POI CLOSURES' heading. "
            "Copy TELUS-TASKS/task-templates/poi-closures.md and fill it in.")
    task = {k: _value(text, label) for k, label in FIELDS.items()}
    raw = [u for u in re.split(r"[\s,]+", task.pop("candidates") or "") if u]
    marked_official = [u for u in re.split(r"[\s,]+", task.pop("officials") or "")
                       if u]
    cands, wb = [], []
    for u in raw:
        low = u.lower()
        if low.startswith(MARK_OFFICIAL):
            u = u[len(MARK_OFFICIAL):]
            marked_official.append(u)
        elif low.startswith(MARK_WAYBACK):
            u = u[len(MARK_WAYBACK):]
            wb.append(u)
        if u and u not in cands:
            cands.append(u)
    for u in marked_official:  # an Official URL is fetched too
        if u and u not in cands and u != task.get("url"):
            cands.append(u)
    task["candidate_urls"] = cands
    task["official_urls"] = [u for u in marked_official if u]
    task["wayback_urls"] = wb
    return task


# --------------------------------------------------------------------------
# phases
# --------------------------------------------------------------------------

def phase0(task: dict) -> dict:
    name = (task.get("name") or "").strip()
    address = (task.get("address") or "").strip()
    if not name:
        base.refuse("`Name` is empty. Every research step matches on the listed name "
                    "(§3.2.2); a page title is not a substitute.")
    if not address:
        base.refuse("`Address` is empty. Closure is judged at the listed address: a POI "
                    "that moved is Closed there (§3.1), so nothing can be rated "
                    "without it.")
    raw = task.get("rating_date")
    if raw:
        try:
            rating = datetime.strptime(raw, "%Y-%m-%d").date()
        except ValueError:
            base.refuse(f"`Rating date` must be YYYY-MM-DD, got {raw!r}.")
    else:
        rating = date.today()
    coords = task.get("coords")
    if coords:
        try:
            base._coords(coords)
        except (ValueError, AttributeError):
            base.refuse(f"`Pin (lat, lng)` is not a 'lat,lng' pair: {coords!r}")
    listed = task.get("url")
    official = ([listed] if listed else []) + list(task.get("official_urls") or [])
    return {"name": name, "address": address, "parsed": parse_address(address),
            "listed_url": listed, "official_urls": official,
            "wayback_urls": list(task.get("wayback_urls") or []),
            "phone": task.get("phone"),
            "category": task.get("category"), "coords": coords,
            "rating": rating, "cutoff": months_back(rating, 3),
            "sv": {"date": task.get("sv_date"), "shows": task.get("sv_shows"),
                   "older": task.get("sv_older")}}


def phase2(pages: list[Path], p0: dict) -> list[dict]:
    today = date.today()
    out = []
    for path in pages:
        d = base._read_page(path)
        row = {"url": d["url"], "final_url": d["final_url"], "code": d["code"],
               "usable": d["usable"], "blocked": d["blocked"],
               "kind": kind_of(d["url"], p0["official_urls"], p0["wayback_urls"])}
        if d["usable"]:
            body = d["body"]
            row["address"] = address_on_page(body, p0["parsed"])
            row["name"] = name_on_page(body, p0["name"])
            row["explicit"] = explicit_hits(body)
            row["implicit"] = implicit_hits(body, p0["rating"])
            row["dates"] = date_summary(find_dates(body, today), p0["cutoff"],
                                        p0["rating"])
        out.append(row)
    return out


def phase3(p0: dict, p1: dict, page_rows: list[dict], skip: bool) -> dict:
    official, uncertain = wayback_targets(p0, p1)
    live = [r["address"]["level"] for r in page_rows
            if r.get("address") and r["kind"] == "official"]
    if skip:
        return {"ran": False, "official": official, "uncertain": uncertain,
                "results": [], "uncertain_results": [],
                "reading": "Skipped with --no-wayback. Do Step 3 by hand."}
    results = [wayback_for(u, p0["parsed"], with_domain=(i == 0), name=p0["name"])
               for i, u in enumerate(official[:2])]
    unc = []
    for u in uncertain[:2]:
        w = wayback_for(u, p0["parsed"], with_domain=False, name=p0["name"])
        w["reading"] = uncertain_reading(w)
        unc.append(w)
    live_read = any(r["usable"] for r in page_rows if r["kind"] == "official")
    return {"ran": True, "official": official, "uncertain": uncertain,
            "results": results, "uncertain_results": unc,
            "reading": wayback_reading(live, results, bool(official), live_read)}


def wayback_targets(p0: dict, p1: dict) -> tuple[list[str], list[str]]:
    """Official URLs (one per host) get the Step 3 reading; `wayback:` candidates
    get a lookup of their own that never feeds that reading."""
    urls = [u for u in [p0.get("listed_url")] + (p1.get("all_urls") or []) if u]
    seen, official, uncertain = set(), [], []
    for u in urls:
        k = kind_of(u, p0.get("official_urls"), p0.get("wayback_urls"))
        if k == "official" and host(u) not in seen:
            seen.add(host(u))
            official.append(u)
    for u in urls:
        k = kind_of(u, p0.get("official_urls"), p0.get("wayback_urls"))
        if (u in (p0.get("wayback_urls") or []) and k != "official"
                and host(u) not in seen):
            seen.add(host(u))
            uncertain.append(u)
    return official, uncertain


def address_variants(address: str) -> list[str]:
    """The address as listed, then without unit parts, then without accents, then
    with spelled ordinals as digits. Nominatim returns nothing for
    '2424 Kalākaua Ave, Ste 220B, ...' or '100 First Ave SW, Rochester, ...'."""
    no_unit = re.sub(r"\s{2,}", " ", base.UNIT_RE.sub("", address))
    no_unit = re.sub(r"\s*,\s*(?=,)|,\s*$", "", no_unit).strip(" ,")
    plain = "".join(c for c in unicodedata.normalize("NFKD", no_unit)
                    if not unicodedata.combining(c))
    digits = re.sub(ORDINAL_RE.pattern, lambda m: ORDINALS[m.group(1).lower()], plain,
                    flags=re.I)
    out: list[str] = []
    for v in (address, no_unit, plain, digits):
        if v and v not in out:
            out.append(v)
    return out


def phase4(p0: dict) -> dict:
    parsed = p0["parsed"]
    out: dict = {"forward": None, "at_address": None, "same_name": [], "notes": []}
    fwd = None
    for variant in address_variants(p0["address"]):
        time.sleep(base.PAUSE)
        fwd = base._get(f"{base.NOMINATIM}/search?format=jsonv2&limit=1&q="
                        + urllib.parse.quote(variant))
        if isinstance(fwd, list) and fwd:
            break
    point = None
    if isinstance(fwd, list) and fwd:
        point = (float(fwd[0]["lat"]), float(fwd[0]["lon"]))
        out["forward"] = {"display": fwd[0].get("display_name"),
                          "coords": f"{point[0]:.6f},{point[1]:.6f}",
                          "type": fwd[0].get("type")}
    if p0.get("coords"):
        pin = base._coords(p0["coords"])
        if point:
            out["notes"].append(f"Listed pin is {round(base._m(pin, point))} m from "
                                "where the address geocodes.")
        point = pin
    if point:
        time.sleep(base.PAUSE)
        rev = base._get(f"{base.NOMINATIM}/reverse?format=jsonv2&zoom=18"
                        f"&lat={point[0]}&lon={point[1]}")
        in_mall = (out["forward"] or {}).get("type") == "mall"
        if in_mall:
            out["notes"].append(
                "The address is a mall. Its online directory is an official source "
                "for a POI with no site of its own, and an older Wayback capture of "
                "the directory listing the POI when today's doesn't is a closure "
                "signal (§3.3.1.6, Permanently Closed Example 6). Street View won't "
                "see inside.")
        if isinstance(rev, dict) and rev.get("display_name"):
            out["at_address"] = {"name": rev.get("name"), "type": rev.get("type"),
                                 "display": rev.get("display_name")}
            nm = fold(rev.get("name") or "")
            if nm and not in_mall and not any(t in nm for t in name_tokens(p0["name"])):
                out["notes"].append(
                    f"OpenStreetMap names '{rev.get('name')}' ({rev.get('type')}) at this "
                    "spot. Map data is a lead, never evidence — check Street View for a "
                    "successor business.")
        lat, lng = point
        out["street_view"] = (f"https://www.google.com/maps/@?api=1&map_action=pano"
                              f"&viewpoint={lat:.6f},{lng:.6f}")
    out["maps_search"] = ("https://www.google.com/maps/search/?api=1&query="
                          + urllib.parse.quote(p0["address"]))

    where = parsed.get("city") or parsed.get("postal")
    if where:
        time.sleep(base.PAUSE)
        hits = base._get(f"{base.NOMINATIM}/search?format=jsonv2&limit=5&q="
                         + urllib.parse.quote(f"{p0['name']}, {where}"))
        for h in hits if isinstance(hits, list) else []:
            here = (float(h["lat"]), float(h["lon"]))
            dist = round(base._m(here, point)) if point else None
            out["same_name"].append({"display": h.get("display_name"), "m": dist})
            if dist is not None and dist > 150:
                out["notes"].append(
                    f"A place named like this POI is mapped {dist} m away: "
                    f"{h.get('display_name')}. Another branch, or the POI moved? A move "
                    "makes the listed location Closed (§3.1).")
    return out


# --------------------------------------------------------------------------
# report
# --------------------------------------------------------------------------

def _page_lines(r: dict) -> list[str]:
    L = [f"### {r['url']}  _[{r['kind']}]_", ""]
    if r["kind"] == "aggregator":
        L.append("- **Aggregator: not usable as evidence (guideline §1.2.4).** Read "
                 "for leads only; cite nothing from it.")
    elif r["kind"] == "other":
        L.append("- Not an official source (not the listed URL, not marked). Usable "
                 "only as a reliable Step 5 source, e.g. a primary news report. If it "
                 "is the POI's own page, add it under `Official URLs` and re-run.")
    elif r["kind"] == "uncertain":
        L.append("- Marked `wayback:` — uncertain ownership. Not official unless a "
                 "capture shows the listed name or address (see Step 3).")
    elif r["kind"] == "registry" and "opencorporates" in r["url"].lower():
        L.append("- opencorporates indexes registries; cite the state / national "
                 "registry record it points to.")
    if not r["usable"]:
        why = ("blocked" if r["blocked"] else f"HTTP {r['code'] or '?'}, nothing read")
        L.append(f"- **Not read ({why}).** Don't cite it. A 404 on the operator's own "
                 "page is an implicit signal, not closure. If it won't open in the "
                 "rater's browser either because of locale, §3.3.1.1 says release the "
                 "task under Other.")
        return L + [""]
    if r.get("final_url") and r["final_url"].rstrip("/") != r["url"].rstrip("/"):
        L.append(f"- Redirects to {r['final_url']}")
    a = r["address"]
    L.append(f"- Listed address on page: **{a['level']}**"
             + (f" — “{a['snippet']}”" if a["snippet"] else ""))
    n = r["name"]
    L.append("- Name on page: " + ("exact" if n["exact"] else
             f"found {n['found'] or 'nothing'}, missing {n['missing'] or 'nothing'}"))
    for h in r["explicit"]:
        L.append(f"- ⚠ **{h['kind']}** wording — “{h['snippet']}”")
    for i in r["implicit"]:
        L.append(f"- implicit only (not a signal): {i}")
    ds = r["dates"]
    if ds["latest"]:
        lt = ds["latest"]
        L.append(f"- Latest date on page: {lt['date']:%d %b %Y} ({lt['precision']}) — "
                 f"“{lt['snippet']}”")
    else:
        L.append("- No dates found on the page.")
    L.append(f"- Dates inside the window: **{ds['recent_count']}**")
    for d in ds["recent"]:
        L.append(f"  - {d['date']:%d %b %Y} — “{d['snippet']}”")
    for d in ds["future"]:
        L.append(f"- Future date {d['date']:%d %b %Y} — an event, or an announced "
                 f"opening (Coming Soon = Temporarily Closed)? “{d['snippet']}”")
    return L + [""]


def write_report(run_dir: Path, run_id: str, p0, p1, rows, p3, p4) -> Path:
    win = (f"Rating date **{p0['rating']:%d %b %Y}** → recent means dated on or after "
           f"**{p0['cutoff']:%d %b %Y}**")
    pa = p0["parsed"]
    L = [f"# POI Closures recon — {p0['name']}", "",
         f"RUN ID: `{run_id}`", f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}", "",
         win, "",
         "This is evidence, not ratings. Every step rating is yours, made against the "
         "guideline.", "",
         "## Listing", "",
         f"- **Name:** {p0['name']}  (distinctive elements: {name_tokens(p0['name'])})",
         f"- **Address:** {p0['address']}",
         f"  - parsed: number `{pa['number']}`, street {pa['street']}, city "
         f"`{pa['city']}`, state `{pa['state']}`, postal `{pa['postal']}`",
         f"- **URL:** {p0['listed_url'] or '(none listed)'}",
         f"- **Phone:** {p0['phone'] or '(none listed)'}",
         f"- **Category:** {p0['category'] or '(none listed)'}", ""]

    official = [r for r in rows if r["kind"] in ("official", "social")]
    others = [r for r in rows if r["kind"] not in ("official", "social")]
    L += ["## Step 1 — Official sources", ""]
    if official:
        for r in official:
            L += _page_lines(r)
    else:
        L += ["No official page was fetched. Search for the official website and a "
              "claimed social page, add them under Official URLs, and re-run. With "
              "none at all, Step 1 is Can't Verify.", ""]

    L += ["## Step 2 — Street imagery", ""]
    sv = p0["sv"]
    if sv["date"] or sv["shows"]:
        L.append(f"- From the rater's screenshot: capture **{sv['date'] or '?'}**, shows "
                 f"**{sv['shows'] or '?'}**"
                 + (f"; older capture shows **{sv['older']}**" if sv["older"] else ""))
    else:
        L.append("- No Street View screenshot transcribed. The agent can't open Street "
                 "View; this step needs the rater's frame with its capture date.")
    if p4.get("street_view"):
        L.append(f"- Street View: {p4['street_view']}")
    L.append(f"- Address search: {p4['maps_search']}")
    L += [f"- Recent capture = on or after {p0['cutoff']:%d %b %Y}. A POI replaced since "
          "an older capture is Permanently Closed whatever the dates.", ""]

    L += ["## Step 3 — Wayback Machine", "", f"**Reading:** {p3['reading']}", ""]
    for w in p3["results"]:
        L.append(f"### {w['url']}")
        L.append("")
        if w["count_months"]:
            L.append(f"- Captures: {w['count_months']} month(s) with a capture, "
                     f"{fmt_ts(w['first'])} → {fmt_ts(w['last'])}  (via {w['via']})")
        else:
            L.append("- No captures of this exact URL found"
                     + (" (CDX offline, availability API used)"
                        if w["via"] == "availability" else ""))
        for c in w["checked"]:
            L.append(f"- {fmt_ts(c['ts'])}: address **{c['level']}** — {c['url']}"
                     + (f" — “{c['snippet']}”" if c.get("snippet") else ""))
        if w["domain_list"] is None:
            L.append(f"- Domain URL list unavailable (CDX offline?). Open it by hand: "
                     f"{w['url_list']}")
        elif w["location_pages"]:
            L.append(f"- Domain has {w['domain_list']} captured URLs. Likely contact / "
                     "location pages (first capture):")
            L += [f"  - {fmt_ts(p['first'])} {p['url']}" for p in w["location_pages"]]
        L.append(f"- Calendar: {w['calendar']}  ·  URL list: {w['url_list']}")
        L.append("")
    if p3.get("uncertain_results") or (p3.get("uncertain") and not p3["ran"]):
        L += ["### Uncertain sites (`wayback:`) — not part of the reading above", ""]
    for w in p3.get("uncertain_results") or []:
        L.append(f"#### {w['url']}")
        L.append("")
        L.append(f"- **Reading:** {w['reading']}")
        for c in w["checked"]:
            L.append(f"- {fmt_ts(c['ts'])}: address **{c['level']}**, name "
                     f"{'exact' if c.get('name') else 'not exact'} — {c['url']}")
        L.append(f"- Calendar: {w['calendar']}")
        L.append("")
    if not p3["ran"]:
        L += [f"- {u} — look it up by hand: {WAYBACK}/web/*/{u}"
              for u in p3.get("uncertain") or []]
        if p3.get("uncertain"):
            L.append("")

    L += ["## Step 4 — User reviews", ""]
    walled = [u for u in (p1.get("skipped_walled") or [])
              if kind_of(u, p0["official_urls"], p0["wayback_urls"]) == "review"]
    reviews = [r for r in others if r["kind"] == "review"]
    for r in reviews:
        L += _page_lines(r)
    for u in walled:
        L.append(f"- {u} — bot-walled, open it via WebSearch / the rater's browser")
    L += ["- Count only **written** reviews dated on or after "
          f"{p0['cutoff']:%d %b %Y}, on a page whose address matches. Closed banners "
          "and reviews shown inside a search results page don't count (§1.2.6, "
          "§3.3.1.4).", ""]

    L += ["## Step 5 — Other reliable sources", ""]
    for r in [r for r in others if r["kind"] in ("registry", "wayback", "other",
                                                  "uncertain", "aggregator")]:
        L += _page_lines(r)
    L += ["- Priority: government business registry → primary news reporting → postal "
          "authority → official government maps (§3.3.1.5). Required when no other "
          "step gave a signal.", ""]

    L += ["## The listed address on the map (leads only)", ""]
    if p4.get("forward"):
        f = p4["forward"]
        L.append(f"- Address geocodes to: {f['display']} (`{f['coords']}`, {f['type']})")
    else:
        L.append("- Address did not geocode. Check it exists before trusting any match.")
    if p4.get("at_address"):
        a = p4["at_address"]
        L.append(f"- Mapped at that spot: {a['name'] or '(no name)'} — {a['display']}")
    for n in p4["notes"]:
        L.append(f"- {n}")
    L.append("")

    L += ["## Pages", ""]
    if p1.get("ran"):
        L.append(f"Fetched {len(p1.get('pages', []))} page(s) into `{run_dir}`.")
        if p1.get("unchecked"):
            L += ["", "**NOT actually read — do not cite:**"]
            L += [f"- {u}" for u in p1["unchecked"]]
    else:
        L.append(p1.get("note", "Phase 1 did not run."))
    L += ["", "## Reminders", "",
          "- A POI that moved or was renamed is Permanently Closed at the listed "
          "address.",
          "- Implicit signals (dead site, quiet social page, missing from the parent "
          "locator, old copyright) never decide a step.",
          "- Active needs explicit activity inside the window AND an address and name "
          "match.",
          "- Read the saved page, not the status code. Cite nothing you did not open.",
          ""]
    path = run_dir / "recon.md"
    path.write_text("\n".join(L), encoding="utf-8")
    return path


def _jsonable(obj):
    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    raise TypeError(type(obj))


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="POI Closures recon.")
    ap.add_argument("task", help="Path to the filled poi-closures questionnaire.")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--fast", action="store_true",
                    help="Skip the browser fallback. Faster, but loses Facebook and "
                         "any JS-rendered official site.")
    ap.add_argument("--no-wayback", action="store_true",
                    help="Skip the Wayback Machine phase.")
    args = ap.parse_args(argv)

    try:
        task = load_task(Path(args.task))
    except (OSError, ValueError) as exc:
        ap.error(str(exc))

    p0 = phase0(task)
    slug = "".join(c if c.isalnum() else "-" for c in p0["name"].lower())[:32]
    run_id = args.run_id or f"closure-{slug.strip('-')}-{datetime.now():%Y%m%d-%H%M%S}"

    p1, run_dir, pages = base.phase1(task, run_id, args.fast)
    if run_dir is None:
        run_dir = base.OUT_ROOT / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
    run_id = run_dir.name
    p1["all_urls"] = [u for u in [task.get("url")] + task["candidate_urls"] if u]

    rows = phase2(pages, p0)
    p3 = phase3(p0, p1, rows, args.no_wayback)
    p4 = phase4(p0)

    report = write_report(run_dir, run_id, p0, p1, rows, p3, p4)
    (run_dir / "recon.json").write_text(json.dumps(
        {"run_id": run_id, "phase0": p0, "phase1": p1, "pages": rows,
         "wayback": p3, "map": p4}, indent=2, default=_jsonable), encoding="utf-8")

    print(f"\nRUN ID: {run_id}")
    print(f"REPORT: {report}\n")
    print(f"Window: recent = on or after {p0['cutoff']:%d %b %Y}")
    for r in rows:
        if r.get("explicit"):
            for h in r["explicit"]:
                print(f"⚠  {h['kind']} wording on {r['url']}")
    if p1.get("unchecked"):
        print(f"⚠  {len(p1['unchecked'])} URL(s) were NOT actually read — do not cite.")
    print(f"Wayback: {re.sub(r'[*]', '', p3['reading'])[:160]}")
    print(f"\nRead {report.name} before rating.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
