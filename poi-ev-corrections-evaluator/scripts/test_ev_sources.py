#!/usr/bin/env python3
"""Offline tests for ev_sources.py parsers (no network). Run: python3 test_ev_sources.py"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ev_sources as s  # noqa: E402

FAILS = 0


def check(label: str, cond: bool) -> None:
    global FAILS
    print(("ok   " if cond else "FAIL ") + label)
    FAILS += not cond


PIN = (33.871967, -117.736789)

# Shapes follow the public API docs; values are made up for the test.
AFDC = {"fuel_stations": [{
    "id": 1, "station_name": "Test Center", "street_address": "1 Test Dr", "city": "Town",
    "state": "CA", "zip": "90000", "ev_network": "eVgo Network", "status_code": "E",
    "date_last_confirmed": "2020-01-01", "latitude": 33.872100, "longitude": -117.736700,
    "ev_connector_types": ["CHADEMO", "J1772", "J1772COMBO"], "ev_dc_fast_num": 1,
    "ev_level2_evse_num": 1, "access_days_time": "24 hours daily",
    "groups_with_access_code": "Public", "ev_pricing": "$0.40 per kWh"}]}

OSM = {"elements": [{"type": "node", "id": 42, "lat": 33.872500, "lon": -117.737500,
                     "tags": {"amenity": "charging_station", "operator": "EVgo",
                              "socket:chademo": "1", "socket:type1_combo": "1",
                              "socket:chademo:output": "50 kW", "capacity": "2"}},
                    {"type": "way", "id": 7, "center": {"lat": 33.8730, "lon": -117.7380},
                     "tags": {"amenity": "charging_station", "operator": "ChargePoint"}}]}

OCM = [{"ID": 9, "AddressInfo": {"Title": "OCM Site", "Latitude": 33.871967, "Longitude": -117.736789},
        "OperatorInfo": {"Title": "EVgo"}, "StatusType": {"Title": "Operational"},
        "Connections": [{"ConnectionType": {"Title": "CHAdeMO"}, "CurrentType": {"Title": "DC"},
                         "PowerKW": 50, "Voltage": 400, "Amps": 125, "Quantity": 1}]}]

check("haversine 0", s.haversine_m(*PIN, *PIN) == 0)
check("haversine ~111 m per 0.001 lat", 105 < s.haversine_m(33.0, -117.0, 33.001, -117.0) < 115)

a = s.parse_afdc(AFDC, *PIN)
check("afdc one row", len(a) == 1)
check("afdc status mapped", a[0]["status"] == "available")
check("afdc connectors mapped", a[0]["connectors"] == ["CHAdeMO (DC)", "J1772 (AC)", "CCS1 (DC)"])
check("afdc old confirmation flagged", "OVER 1 YEAR" in a[0]["last_confirmed"])
check("afdc distance ~15 m", 10 <= a[0]["distance_m"] <= 20)

o = s.parse_overpass(OSM, *PIN)
check("osm two rows", len(o) == 2)
check("osm sockets exclude sub-keys", o[0]["sockets"] == {"chademo": "1", "type1_combo": "1"})
check("osm way uses center", o[1]["lat"] == 33.8730)

c = s.parse_ocm(OCM, *PIN)
check("ocm connection parsed", c[0]["connections"][0]["amps"] == 125)
check("ocm distance 0", c[0]["distance_m"] == 0)

rep = "\n".join(s.report(a + o + c, "evgo"))
check("report sorted nearest first", rep.index("OCM Site") < rep.index("Test Center"))
check("report network match", "[network match]" in rep)
check("report flags other network", "[other network?]" in rep)
check("report ≤25 m flag", "≤25 m" in rep)
check("empty report", "No stations" in s.report([], None)[0])
check("afdc url miles", "radius=0.093" in s.afdc_url(*PIN, 150, "K"))
check("overpass query has radius", b"around%3A150" in s.overpass_query(*PIN, 150))

print(f"\n{FAILS} failure(s)")
sys.exit(1 if FAILS else 0)
