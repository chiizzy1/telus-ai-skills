#!/usr/bin/env python3
"""
Format check for POI with Correction - EV correction fields.

    python3 ev_check.py phone "+31206241769"
    python3 ev_check.py pin "52.358834,4.893867"
    python3 ev_check.py url "https://www.evgo.com/"
    python3 ev_check.py hours "Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00"
    python3 ev_check.py ports "4"
    python3 ev_check.py bool "False"
    python3 ev_check.py country "US"
    python3 ev_check.py connector "Incorrect: Connector1, power - 50 kW"

phone, pin, url and hours reuse the 2-pin variant's checker (same formats). Checks
FORMAT only. Exit 0 = pass, 1 = fail. Standard library only.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

NA = "NA"
Result = tuple[list[str], list[str]]

_TWO_PIN = (Path(__file__).resolve().parents[2]
            / "poi-corrections-2pins-evaluator" / "scripts" / "check_correction.py")


def _load_two_pin():
    spec = importlib.util.spec_from_file_location("two_pin_check", _TWO_PIN)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


_tp = _load_two_pin()

PARAMS = {"power": r"\d+(?:\.\d+)?\s?kW",
          "voltage": r"\d+(?:\.\d+)?\s?V",
          "amperage": r"\d+(?:\.\d+)?\s?A"}
PARAM_ALIASES = {"current": "amperage", "amps": "amperage", "volts": "voltage"}


def check_ports(value: str) -> Result:
    if value == NA:
        return [], []
    if not re.fullmatch(r"[1-9]\d*", value):
        return ["Number of Ports correction must be a positive whole number, digits only"], []
    return [], []


def check_bool(value: str) -> Result:
    if value == NA:
        return [], ["NA on a True/False flag: only if the fee really can't be found"]
    if value in ("True", "False"):
        return [], []
    if value in ("true", "false"):
        return [], ["the format section says 'True'/'False' (capitalised); the examples use "
                    "lower case. Prefer the capitalised form"]
    return ["Free Charging / ApplePay correction must be 'True' or 'False'"], []


def check_country(value: str) -> Result:
    if not re.fullmatch(r"[A-Z]{2}", value):
        return ["Country correction is a 2-letter upper-case code, e.g. US"], []
    return [], []


def _check_connector_line(line: str) -> Result:
    m = re.fullmatch(r"Incorrect: Connector(\d+), (\w+) - (.+)", line)
    kind = "incorrect"
    if not m:
        m = re.fullmatch(r"Missing parameter: Connector(\d+), (\w+): (.+)", line)
        kind = "missing"
    if not m:
        return [f"'{line}' doesn't match 'Incorrect: Connector1, power - 50 kW' or "
                "'Missing parameter: Connector1, amperage: 200A'"], []
    n, param, val = m.groups()
    errors, warnings = [], []
    if n == "0":
        errors.append("connectors are numbered from 1 (EV Table row 1 = Connector1)")
    p = param.lower()
    if p in PARAM_ALIASES:
        warnings.append(f"use '{PARAM_ALIASES[p]}' instead of '{param}' to match the guideline")
        p = PARAM_ALIASES[p]
    if p not in PARAMS:
        errors.append(f"unknown parameter '{param}': use power, voltage or amperage")
    elif not re.fullmatch(PARAMS[p], val.strip()):
        unit = {"power": "kW", "voltage": "V", "amperage": "A"}[p]
        errors.append(f"{p} value '{val}' should be a number with unit {unit}")
    if kind == "incorrect" and p in PARAMS and " " not in val and p == "power":
        warnings.append("guideline example writes power as '50 kW' (with a space)")
    return errors, warnings


def check_connector(value: str) -> Result:
    if value == NA:
        return [], []
    errors, warnings = [], []
    for line in [l.strip().rstrip(";") for l in value.splitlines() if l.strip()]:
        e, w = _check_connector_line(line)
        errors += e
        warnings += w
    return errors, warnings


CHECKS = {"phone": _tp.check_phone, "pin": _tp.check_pin, "url": _tp.check_url,
          "hours": _tp.check_hours, "ports": check_ports, "bool": check_bool,
          "country": check_country, "connector": check_connector}


def run(kind: str, value: str) -> Result:
    return CHECKS[kind](value.strip())


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in CHECKS:
        print(__doc__, file=sys.stderr)
        return 2
    kind, value = argv[0], argv[1].strip()
    errors, warnings = run(kind, value)
    for e in errors:
        print(f"FAIL  {e}")
    for w in warnings:
        print(f"warn  {w}")
    if not errors:
        print(f"ok    {kind}: {value}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
