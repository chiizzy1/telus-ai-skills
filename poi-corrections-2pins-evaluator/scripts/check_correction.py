#!/usr/bin/env python3
"""
Format check for POI with Corrections (2 pins) correction fields.

    python3 check_correction.py phone "+31206241769"
    python3 check_correction.py pin "52.358834,4.893867"
    python3 check_correction.py hours "Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00"

Checks the FORMAT the task guideline prescribes, nothing else. A string that
passes can still be the wrong value. Exit code 0 = pass, 1 = fail.
No network, standard library only.
"""

from __future__ import annotations

import re
import sys

DAYS = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
TIME = r"(?:[01]\d|2[0-4]):[0-5]\d"
NA = "NA"


def check_phone(value: str) -> tuple[list[str], list[str]]:
    if value == NA:
        return [], []
    errors = []
    if not re.fullmatch(r"\+[1-9]\d{6,14}", value):
        errors.append("phone must be E.164: a '+', the country code, then digits only "
                      "— no spaces, dashes, brackets or leading trunk 0 "
                      "(e.g. +31206241769, +14155550123)")
    return errors, []


def check_pin(value: str) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    m = re.fullmatch(r"(-?\d{1,2}(?:\.\d+)?),(-?\d{1,3}(?:\.\d+)?)", value)
    if not m:
        errors.append("pin must be 'latitude,longitude' in decimal degrees with no "
                      "space and no degree symbols (e.g. 52.358834,4.893867)")
        return errors, warnings
    lat, lng = float(m.group(1)), float(m.group(2))
    if not -90 <= lat <= 90:
        errors.append(f"latitude {lat} is outside -90..90 — lat and lng swapped?")
    if not -180 <= lng <= 180:
        errors.append(f"longitude {lng} is outside -180..180")
    for part in m.groups():
        decimals = len(part.split(".")[1]) if "." in part else 0
        if decimals < 5:
            warnings.append(f"{part} has {decimals} decimal places; 6 places is "
                            "rooftop precision (5 is ~1 m, 4 is ~11 m)")
    return errors, warnings


def _minutes(t: str) -> int:
    h, m = t.split(":")
    return int(h) * 60 + int(m)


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


def check_hours(value: str) -> tuple[list[str], list[str]]:
    if value in (NA, "24/7"):
        return [], []
    errors, warnings, seen = [], [], {}
    for block in [b.strip() for b in value.split(";")]:
        if not block:
            errors.append("empty block — a stray or trailing ';'")
            continue
        m = re.fullmatch(r"(\S+) (.+)", block)
        if not m:
            errors.append(f"'{block}': a block is 'day_range time_range'")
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
            rm = re.fullmatch(rf"({TIME})-({TIME})", r)
            if not rm:
                errors.append(f"'{r}' is not HH:MM-HH:MM on a 24-hour clock with no "
                              "spaces (e.g. 08:00-12:00)")
                continue
            start, end = (_minutes(x) for x in rm.groups())
            if start > 24 * 60 or end > 24 * 60:
                errors.append(f"'{r}': the latest time is 24:00")
            elif end == start:
                errors.append(f"'{r}' opens and closes at the same minute")
            elif end < start:
                warnings.append(f"'{r}' runs past midnight. The task guideline does "
                                "not say how to write that; say so in the comment")
        for d in days:
            if d in seen:
                errors.append(f"{d} appears in two blocks ('{seen[d]}' and "
                              f"'{block}') — put all of a day's ranges in one block")
            seen[d] = block
    if "24/7" in value:
        errors.append("'24/7' stands alone; it cannot be combined with other blocks")
    if len(seen) == 7 and all(seen[d].endswith("00:00-24:00") for d in DAYS):
        warnings.append("open 24 hours every day — write it as '24/7'")
    return errors, warnings


CHECKS = {"phone": check_phone, "pin": check_pin, "hours": check_hours}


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
