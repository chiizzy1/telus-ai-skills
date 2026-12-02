#!/usr/bin/env python3
"""
Look up an EV charging location in the open datasets that have public APIs.

    python3 ev_sources.py 33.871967 -117.736789
    python3 ev_sources.py 33.871967 -117.736789 --radius-m 200 --network EVgo --json out.json

Sources:
  AFDC (US DOE, developer.nlr.gov; developer.nrel.gov retired 2026-05-29)   key: $NREL_API_KEY, else DEMO_KEY (low rate limit)
  OpenStreetMap Overpass amenity=charging_station within the radius (no key)
  Open Charge Map        /v3/poi        only when $OCM_API_KEY is set

PlugShare and the networks' own station maps (EVgo, ChargePoint, ...) have no open API
and are not scraped: open them in a browser. Everything here is third-party evidence.
Standard library only. Only the coordinates are sent.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import urllib.parse
import urllib.request
from datetime import date

UA = "ev-location-check/1.0 (research script)"
TIMEOUT = 45
OVERPASS = ["https://overpass-api.de/api/interpreter",
            "https://overpass.kumi.systems/api/interpreter",
            "https://overpass.private.coffee/api/interpreter"]


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def _get(url: str, data: bytes | None = None) -> dict:
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:  # noqa: S310 (fixed https hosts)
        return json.loads(r.read().decode("utf-8"))


# ---------- AFDC ----------

AFDC_STATUS = {"E": "available", "P": "planned", "T": "temporarily unavailable"}
AFDC_CONN = {"CHADEMO": "CHAdeMO (DC)", "J1772COMBO": "CCS1 (DC)", "J1772": "J1772 (AC)",
             "TESLA": "Tesla/NACS", "NACS": "NACS", "NEMA515": "NEMA 5-15",
             "NEMA520": "NEMA 5-20", "NEMA1450": "NEMA 14-50"}


def afdc_url(lat: float, lng: float, radius_m: float, key: str, limit: int | str = 20) -> str:
    q = {"api_key": key, "latitude": lat, "longitude": lng, "fuel_type": "ELEC",
         "status": "all", "radius": f"{max(radius_m / 1609.344, 0.05):.3f}", "limit": limit}
    return "https://developer.nlr.gov/api/alt-fuel-stations/v1/nearest.json?" + urllib.parse.urlencode(q)


def parse_afdc(d: dict, lat: float, lng: float) -> list[dict]:
    out = []
    for s in d.get("fuel_stations", []):
        conns = [AFDC_CONN.get(c, c) for c in (s.get("ev_connector_types") or [])]
        confirmed = s.get("date_last_confirmed") or ""
        age = ""
        try:
            age_days = (date.today() - date.fromisoformat(confirmed)).days
            age = f"{age_days} d ago" + (" (OVER 1 YEAR)" if age_days > 365 else "")
        except ValueError:
            pass
        out.append({
            "source": "AFDC", "id": s.get("id"), "name": s.get("station_name"),
            "address": ", ".join(x for x in (s.get("street_address"), s.get("city"),
                                              s.get("state"), s.get("zip")) if x),
            "network": s.get("ev_network"),
            "status": AFDC_STATUS.get(s.get("status_code"), s.get("status_code")),
            "last_confirmed": f"{confirmed} {age}".strip(),
            "lat": s.get("latitude"), "lng": s.get("longitude"),
            "distance_m": round(haversine_m(lat, lng, s["latitude"], s["longitude"]))
            if s.get("latitude") is not None else None,
            "connectors": conns,
            "dc_fast_ports": s.get("ev_dc_fast_num"), "level2_ports": s.get("ev_level2_evse_num"),
            "level1_ports": s.get("ev_level1_evse_num"),
            "hours": s.get("access_days_time"),
            "access": s.get("groups_with_access_code") or s.get("access_code"),
            "restricted": s.get("restricted_access"),
            "pricing": s.get("ev_pricing"), "cards": s.get("cards_accepted"),
            "phone": s.get("station_phone"), "facility": s.get("facility_type"),
            "web": f"https://afdc.energy.gov/stations#/station/{s.get('id')}",
        })
    return out


# ---------- Overpass ----------

def overpass_query(lat: float, lng: float, radius_m: float) -> bytes:
    q = (f"[out:json][timeout:25];nwr(around:{int(radius_m)},{lat},{lng})"
         "[amenity=charging_station];out center tags;")
    return urllib.parse.urlencode({"data": q}).encode()


def parse_overpass(d: dict, lat: float, lng: float) -> list[dict]:
    out = []
    for e in d.get("elements", []):
        t = e.get("tags", {})
        elat = e.get("lat", e.get("center", {}).get("lat"))
        elng = e.get("lon", e.get("center", {}).get("lon"))
        sockets = {k.split(":", 1)[1]: v for k, v in t.items()
                   if k.startswith("socket:") and k.count(":") == 1}
        out.append({
            "source": "OSM", "id": f"{e.get('type')}/{e.get('id')}",
            "name": t.get("name"), "network": t.get("network") or t.get("brand"),
            "operator": t.get("operator"), "lat": elat, "lng": elng,
            "distance_m": round(haversine_m(lat, lng, elat, elng)) if elat is not None else None,
            "sockets": sockets, "capacity": t.get("capacity"),
            "hours": t.get("opening_hours"), "access": t.get("access"), "fee": t.get("fee"),
            "check_date": t.get("check_date") or t.get("survey:date"),
            "web": f"https://www.openstreetmap.org/{e.get('type')}/{e.get('id')}",
        })
    return out


# ---------- Open Charge Map ----------

def ocm_url(lat: float, lng: float, radius_m: float, key: str) -> str:
    q = {"latitude": lat, "longitude": lng, "distance": f"{max(radius_m / 1000, 0.05):.3f}",
         "distanceunit": "km", "maxresults": 20, "compact": "false", "verbose": "false",
         "key": key}
    return "https://api.openchargemap.io/v3/poi/?" + urllib.parse.urlencode(q)


def parse_ocm(items: list, lat: float, lng: float) -> list[dict]:
    out = []
    for p in items or []:
        a = p.get("AddressInfo") or {}
        conns = []
        for c in p.get("Connections") or []:
            conns.append({
                "type": (c.get("ConnectionType") or {}).get("Title"),
                "current": (c.get("CurrentType") or {}).get("Title"),
                "kw": c.get("PowerKW"), "volts": c.get("Voltage"), "amps": c.get("Amps"),
                "qty": c.get("Quantity"),
            })
        out.append({
            "source": "OCM", "id": p.get("ID"), "name": a.get("Title"),
            "address": ", ".join(x for x in (a.get("AddressLine1"), a.get("Town"),
                                              a.get("StateOrProvince"), a.get("Postcode")) if x),
            "network": (p.get("OperatorInfo") or {}).get("Title"),
            "status": (p.get("StatusType") or {}).get("Title"),
            "last_status_update": p.get("DateLastStatusUpdate"),
            "usage": (p.get("UsageType") or {}).get("Title"),
            "points": p.get("NumberOfPoints"), "connections": conns,
            "lat": a.get("Latitude"), "lng": a.get("Longitude"),
            "distance_m": round(haversine_m(lat, lng, a["Latitude"], a["Longitude"]))
            if a.get("Latitude") is not None else None,
            "web": f"https://map.openchargemap.io/?id={p.get('ID')}",
        })
    return out


# ---------- report ----------

def report(rows: list[dict], network: str | None) -> list[str]:
    lines = []
    rows = sorted(rows, key=lambda r: (r.get("distance_m") is None, r.get("distance_m") or 0))
    if not rows:
        return ["No stations found within the radius in any source that answered."]
    for r in rows:
        tag = ""
        if network:
            blob = " ".join(str(r.get(k) or "") for k in ("name", "network", "operator")).lower()
            tag = "  [network match]" if network.lower() in blob else "  [other network?]"
        d = r.get("distance_m")
        dist = f"{d} m" if d is not None else "? m"
        flag = "  ≤25 m" if d is not None and d <= 25 else ("  25–50 m" if d is not None and d <= 50 else "")
        lines.append(f"[{r['source']}] {r.get('name') or '(no name)'} — {dist} from pin{flag}{tag}")
        for k, v in r.items():
            if k in ("source", "name", "distance_m") or v in (None, "", [], {}):
                continue
            lines.append(f"    {k}: {v}")
    lines.append("")
    lines.append("Distances are to the dataset's coordinates, not to the physical chargers. Confirm the bays "
                 "in street view / satellite before rating the pin.")
    return lines


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lat", type=float)
    ap.add_argument("lng", type=float)
    ap.add_argument("--radius-m", type=float, default=150)
    ap.add_argument("--network", help="network name to highlight, e.g. EVgo")
    ap.add_argument("--json", help="save raw responses to this file")
    a = ap.parse_args(argv)

    rows: list[dict] = []
    raw: dict = {}
    notes: list[str] = []

    key = os.environ.get("NREL_API_KEY", "DEMO_KEY")
    try:
        raw["afdc"] = _get(afdc_url(a.lat, a.lng, a.radius_m, key))
        rows += parse_afdc(raw["afdc"], a.lat, a.lng)
        notes.append(f"AFDC: {len(raw['afdc'].get('fuel_stations', []))} station(s)")
    except Exception as e:  # noqa: BLE001
        notes.append(f"AFDC: failed ({e}). DEMO_KEY is rate-limited; get a free key at "
                     "https://developer.nlr.gov/signup/ and export NREL_API_KEY")

    osm_err = []
    for ep in OVERPASS:
        try:
            raw["osm"] = _get(ep, overpass_query(a.lat, a.lng, a.radius_m))
            rows += parse_overpass(raw["osm"], a.lat, a.lng)
            notes.append(f"OSM ({ep.split('/')[2]}): {len(raw['osm'].get('elements', []))} element(s)")
            break
        except Exception as e:  # noqa: BLE001
            osm_err.append(f"{ep.split('/')[2]}: {e}")
    else:
        notes.append("OSM Overpass: failed (" + "; ".join(osm_err) + ")")

    ocm_key = os.environ.get("OCM_API_KEY")
    if ocm_key:
        try:
            raw["ocm"] = _get(ocm_url(a.lat, a.lng, a.radius_m, ocm_key))
            rows += parse_ocm(raw["ocm"], a.lat, a.lng)
            notes.append(f"OCM: {len(raw['ocm'])} POI(s)")
        except Exception as e:  # noqa: BLE001
            notes.append(f"Open Charge Map: failed ({e})")
    else:
        notes.append("Open Charge Map: skipped (set OCM_API_KEY; free key at https://openchargemap.org)")

    print(f"# EV sources near {a.lat},{a.lng} (radius {int(a.radius_m)} m)")
    for n in notes:
        print(f"  {n}")
    print()
    print("\n".join(report(rows, a.network)))
    print("\nStill open in a browser: the network's station map, PlugShare (check-ins from the last 6 months), "
          "street view.")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(raw, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
