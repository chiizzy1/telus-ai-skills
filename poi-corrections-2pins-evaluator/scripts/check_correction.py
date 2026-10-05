#!/usr/bin/env python3
"""
Format check for POI correction fields (base §4.4, §5.3, §7.10, §8.3, §10.7, and
the 2-pin variant's single-line hours format).

    python3 check_correction.py phone "+31206241769"
    python3 check_correction.py pin "52.358834,4.893867"
    python3 check_correction.py url "https://www.example.com/store/123"
    python3 check_correction.py name "new york marriott marquis"
    python3 check_correction.py hours "Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00"   # 2-pin single field
    python3 check_correction.py hours-day "09:00-13:00;17:00-19:00"            # base, one day's box

Checks FORMAT only. A string that passes can still be the wrong value.
Exit code 0 = pass, 1 = fail. No network, standard library only.
"""

from __future__ import annotations

import re
import sys
import urllib.parse

DAYS = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
TIME = r"(?:[01]\d|2[0-4]):[0-5]\d"
# §10.7 exceptions to the 24-hour clock, usable as either end of a range.
WORDS = ("sunrise", "sunset", "late", "evening", "other")
NA = "NA"
SHORTENERS = ("bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly", "is.gd",
              "buff.ly", "rebrand.ly", "cutt.ly", "shorturl.at", "lnkd.in")
TRACKING = re.compile(r"^(utm_\w+|y_source|gclid|fbclid|msclkid|source|campaign|"
                      r"medium|term|content|cid|ref)$", re.I)
CORPORATE = re.compile(r"\b(inc|llc|llp|ltd|corp|co|gmbh|plc|pty|s\.?a\.?|b\.?v\.?)\b\.?$",
                       re.I)

Result = tuple[list[str], list[str]]


def check_phone(value: str) -> Result:
    if value == NA:
        return [], []
    if not re.fullmatch(r"\+[1-9]\d{6,14}", value):
        return ["phone must be E.164 (§8.3): '+', country code, subscriber number — "
                "digits only, no spaces, dashes, brackets, extension or domestic "
                "trunk 0 (e.g. +448445717410)"], []
    return [], []


def check_pin(value: str) -> Result:
    errors, warnings = [], []
    if ":" in value:
        return ["this looks like the map readout with the zoom level appended "
                "('37.895642,-121.667754 : 17.29'). Paste only 'lat,lng' — and take "
                "it from the Pin Drop place card, not the cursor readout"], []
    compact = value.replace(" ", "")
    if compact != value:
        warnings.append("contains a space. The 2-pin sheet's format is "
                        "'latitude,longitude' with none; §7.10.1 says paste the place "
                        "card unedited. If the place card itself shows the space, "
                        "keep it")
    m = re.fullmatch(r"(-?\d{1,3})\.(\d+),(-?\d{1,3})\.(\d+)", compact)
    if not m:
        return ["pin must be 'latitude,longitude' in decimal degrees "
                "(e.g. 52.358834,4.893867)"], warnings
    lat, lng = float(f"{m.group(1)}.{m.group(2)}"), float(f"{m.group(3)}.{m.group(4)}")
    if not -90 <= lat <= 90:
        errors.append(f"latitude {lat} is outside -90..90 — lat and lng swapped?")
    if not -180 <= lng <= 180:
        errors.append(f"longitude {lng} is outside -180..180")
    for whole, dec in ((m.group(1), m.group(2)), (m.group(3), m.group(4))):
        if len(dec) != 6:
            errors.append(f"{whole}.{dec} has {len(dec)} decimals; §7.10.1 requires "
                          "exactly six (58.301124, not 58.3011)")
    return errors, warnings


def check_url(value: str) -> Result:
    if value == NA:
        return [], []
    errors, warnings = [], []
    if not re.match(r"https?://", value):
        errors.append("URL must begin with https:// or http:// (§4.4)")
    if re.search(r"\s", value):
        errors.append("URL contains whitespace — paste the URL alone, no notes (§4.4)")
    parsed = urllib.parse.urlparse(value)
    host = parsed.netloc.lower().removeprefix("www.")
    if host in SHORTENERS:
        errors.append(f"{host} is a URL shortener — paste the full source URL (§4.4)")
    tracked = [k for k, _ in urllib.parse.parse_qsl(parsed.query) if TRACKING.match(k)]
    if tracked:
        errors.append(f"tracking parameters {tracked} — this came from an ad or maps "
                      "result; open the official page directly (§4.4)")
    elif parsed.query:
        warnings.append("URL has a query string — confirm it is part of the official "
                        "page address, not tracking")
    return errors, warnings


def check_name(value: str) -> Result:
    errors, warnings = [], []
    if value != value.lower():
        errors.append(f"names are lower-case only (§5.3): '{value.lower()}'")
    if len(value) > 65:
        errors.append(f"{len(value)} characters; the limit is 65 (§5.3)")
    if value.lower().startswith("http"):
        errors.append("a name must not begin with 'http' (§5.3)")
    if "  " in value or value != value.strip():
        errors.append("extra spaces — single spaces between words only (§5.3)")
    if re.search(r"[()]|\.$", value):
        errors.append("unnecessary punctuation — no parentheses or trailing periods (§5.3)")
    if CORPORATE.search(value.strip()):
        errors.append("corporate structure (Inc, LLC, Ltd…) must be dropped (§5.3)")
    if re.search(r"\s[-–—]\s", value):
        warnings.append("' - ' often introduces a geographic qualifier "
                        "('best buy – downtown'), which §5.3 bars unless it is part of "
                        "the official brand name")
    return errors, warnings


def _endpoint(t: str) -> int | str | None:
    if t in WORDS:
        return t
    if re.fullmatch(TIME, t):
        h, m = t.split(":")
        mins = int(h) * 60 + int(m)
        return mins if mins <= 24 * 60 else None
    return None


def _check_range(r: str) -> tuple[list[str], list[str], bool]:
    """One HH:MM-HH:MM range (either end may be a §10.7 word). Returns
    (errors, warnings, used_word)."""
    rm = re.fullmatch(r"([^-\s]+)-([^-\s]+)", r)
    if not rm:
        return [f"'{r}' is not HH:MM-HH:MM on a 24-hour clock with no spaces"], [], False
    a, b = _endpoint(rm.group(1)), _endpoint(rm.group(2))
    if a is None or b is None:
        return [f"'{r}': each end is HH:MM (00:00–24:00) or one of "
                f"{', '.join(WORDS)}"], [], False
    used_word = isinstance(a, str) or isinstance(b, str)
    if not used_word and a == b and a != 0:
        return [f"'{r}' opens and closes at the same minute"], [], False
    # b < a is past midnight, which §10.7 writes exactly this way (11:00-03:00).
    return [], [], used_word


def _days(spec: str) -> list[str] | None:
    if spec in DAYS:
        return [spec]
    m = re.fullmatch(r"(\w\w)-(\w\w)", spec)
    if m and m.group(1) in DAYS and m.group(2) in DAYS:
        a, b = DAYS.index(m.group(1)), DAYS.index(m.group(2))
        if a == b:
            return None
        return DAYS[a:b + 1] if a < b else DAYS[a:] + DAYS[:b + 1]
    return None


def check_hours(value: str) -> Result:
    """The 2-pin variant's single-field format: 'Mo-Fr 09:00-21:00; Sa 10:00-17:00'."""
    if value in (NA, "24/7"):
        return [], []
    errors, warnings, seen = [], [], {}
    if "24/7" in value:
        errors.append("'24/7' stands alone; it cannot be combined with other blocks")
    for block in [b.strip() for b in value.split(";")]:
        if not block:
            errors.append("empty block — a stray or trailing ';'")
            continue
        m = re.fullmatch(r"(\S+) (.+)", block)
        if not m:
            errors.append(f"'{block}': a block is 'day_range time_range'. If this is "
                          "a single day's box, check it with hours-day instead")
            continue
        day_spec, times = m.groups()
        days = _days(day_spec)
        if days is None:
            hint = ""
            if "," in day_spec:
                hint = " — list separate days as separate ';' blocks, not with commas"
            elif re.fullmatch(r"[A-Za-z]{3,}", day_spec):
                hint = " — two letters only (Fr, not Fri)"
            errors.append(f"'{day_spec}' is not Mo..Su or a Mo-Fr style range{hint}")
            continue
        ranges = [r.strip() for r in times.split(",")]
        if times != ", ".join(ranges):
            warnings.append(f"'{times}': write multiple ranges as "
                            f"'{', '.join(ranges)}' (comma then one space)")
        for r in ranges:
            e, w, used_word = _check_range(r)
            errors += e
            warnings += w
            if used_word:
                warnings.append(f"'{r}' uses a §10.7 word. The 2-pin sheet does not "
                                "define these for its single-line format — explain in "
                                "the comment")
        for d in days:
            if d in seen:
                errors.append(f"{d} appears in two blocks ('{seen[d]}' and "
                              f"'{block}') — put all of a day's ranges in one block")
            seen[d] = block
    if len(seen) == 7 and all(seen[d].endswith(("00:00-24:00", "00:00-00:00"))
                              for d in DAYS):
        warnings.append("open 24 hours every day — write it as '24/7'")
    return errors, warnings


def check_hours_day(value: str) -> Result:
    """Base §10.7: one day's box — '09:00-13:00;17:00-19:00', 'closed', etc."""
    if value in ("closed", "appointment", "other"):
        return [], []
    if re.search(r"\s", value):
        return ["no spaces anywhere in an hours box (§10.7)"], []
    if re.search(r"am|pm", value, re.I):
        return ["24-hour clock only — no am/pm (§10.7)"], []
    if "," in value:
        return ["separate ranges in one day with ';', not ',' (§10.7)"], []
    errors, warnings = [], []
    for r in value.split(";"):
        e, w, used_word = _check_range(r)
        errors += e
        warnings += w
        if used_word and ("other" in r):
            warnings.append(f"'{r}' uses 'other' — §10.7 requires an explanation in "
                            "the comment")
    return errors, warnings


CHECKS = {"phone": check_phone, "pin": check_pin, "url": check_url, "name": check_name,
          "hours": check_hours, "hours-day": check_hours_day}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in CHECKS:
        print(__doc__, file=sys.stderr)
        return 2
    kind, value = argv[0], argv[1].strip()
    errors, warnings = CHECKS[kind](value)
    for e in errors:
        print(f"FAIL  {e}")
    for w in warnings:
        print(f"warn  {w}")
    if not errors:
        print(f"ok    {kind}: {value}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
