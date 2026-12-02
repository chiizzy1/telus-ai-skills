#!/usr/bin/env python3
"""Tests for ev_check.py and ev_recon.py. Run: python3 test_ev.py"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ev_check  # noqa: E402
import ev_recon  # noqa: E402

FAILS = 0


def check(label: str, cond: bool) -> None:
    global FAILS
    print(("ok   " if cond else "FAIL ") + label)
    FAILS += not cond


SAMPLE = """
## Request ID: `728236717`
## Map readout: `33.871997,-117.736789 : 19`
## Name: `EVgo`
## Network: `EVgo`
## Phone: `not provided`
## URL: `https://www.evgo.com/`
## Hours: `24/7`
## Category: `transportation.ev_charging_station.ev_fast_charging_station`
## Pin red (Lat/Long): `33.871967, -117.736789`
## Number of Ports: `3`
## Free Charging: `not provided`
## Apple Pay: `not shown`
## Access: `PUBLIC`

## EV Table:

| Connector Type | Level | Power | Voltage | Current |
|---|---|---|---|---|
| chademo | 3 | 50 | 400 |  |
| J1772 | 2 | 7.2 | 240 |  |
| ccs1 | 3 | 50 | 400 |  |
"""


def ok(kind: str, v: str) -> bool:
    return not ev_check.run(kind, v)[0]


# checker
check("ports digits", ok("ports", "4"))
check("ports rejects words", not ok("ports", "four"))
check("ports rejects 0", not ok("ports", "0"))
check("bool True", ok("bool", "True"))
check("bool lower passes with warning", ok("bool", "false") and ev_check.run("bool", "false")[1])
check("bool rejects yes", not ok("bool", "yes"))
check("country US", ok("country", "US"))
check("country rejects USA", not ok("country", "USA"))
check("connector incorrect", ok("connector", "Incorrect: Connector1, power - 50 kW"))
check("connector missing", ok("connector", "Missing parameter: Connector1, amperage: 200A"))
check("connector multi-line", ok("connector",
      "Incorrect: Connector1, power - 50 kW\nMissing parameter: Connector2, voltage: 240V"))
check("connector bad unit", not ok("connector", "Incorrect: Connector1, power - 50 V"))
check("connector Connector0", not ok("connector", "Incorrect: Connector0, power - 50 kW"))
check("connector free text", not ok("connector", "power is 50"))
check("connector 'current' warns", bool(ev_check.run(
      "connector", "Missing parameter: Connector1, current: 200A")[1]))
check("pin reuses 2-pin (zoom suffix fails)", not ok("pin", "33.871997,-117.736789 : 19"))
check("pin six decimals", ok("pin", "33.871967,-117.736789"))
check("phone E.164", ok("phone", "+31206241769"))
check("hours 24/7", ok("hours", "24/7"))

# parser + classifier
f, rows = ev_recon.parse(SAMPLE)
check("parses 3 rows", len(rows) == 3)
check("parses network", f.get("network") == "EVgo")
for c in rows:
    ev_recon.classify(c)
check("chademo DC", rows[0].kind == "DC" and rows[0].family == "CHAdeMO")
check("J1772 AC", rows[1].kind == "AC")
check("ccs1 DC", rows[2].kind == "DC" and rows[2].family == "CCS/Combo")

out = "\n".join(ev_recon.recon(SAMPLE))
check("expects Fast Charger (DC)", "Fast Charger (DC)" in out)
check("category matches, no flag", "Category doesn't match" not in out)
check("free charging Not Provided", "Free Charging blank → Not Provided" in out)
check("phone Not Provided", "PHONE blank → Not Provided" in out)
check("map readout warned", "map centre plus zoom" in out)
check("no URL-network flag for evgo.com", "URL domain doesn't contain" not in out)

ac_only = SAMPLE.replace("| chademo | 3 | 50 | 400 |  |\n", "").replace(
    "| ccs1 | 3 | 50 | 400 |  |\n", "")
out2 = "\n".join(ev_recon.recon(ac_only))
check("AC-only → slow option", "slow / AC option" in out2)
check("AC-only with fast category flagged", "Category doesn't match" in out2)

legacy = SAMPLE.replace("transportation.ev_charging_station.ev_fast_charging_station",
                        "auto.evcharger")
check("legacy family expects dcfast", "auto.evcharger.dcfast" in "\n".join(ev_recon.recon(legacy)))

gb = SAMPLE.replace("J1772 | 2 | 7.2 | 240", "3-pin UK plug | 1 | 2.3 | 230")
check("GB 3-pin flagged", "isn't an EV connector" in "\n".join(ev_recon.recon(gb)))

host = SAMPLE.replace("## Name: `EVgo`", "## Name: `Westfield Mall Garage`")
check("host-building name flagged", "Name differs from Network" in "\n".join(ev_recon.recon(host)))

wrongurl = SAMPLE.replace("https://www.evgo.com/", "https://www.westfield.com/")
check("URL not network flagged", "URL domain doesn't contain" in "\n".join(ev_recon.recon(wrongurl)))

print(f"\n{FAILS} failure(s)")
sys.exit(1 if FAILS else 0)
