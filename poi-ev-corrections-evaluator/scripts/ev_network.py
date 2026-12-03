#!/usr/bin/env python3
"""
Network store-finder checks: is a station at this pin listed on the network's own site?

    python3 ev_network.py 33.871967 -117.736789 --network EVgo
    python3 ev_network.py --city "Yorba Linda" --state CA --network EVgo

Steps: reverse-geocode the pin (OpenStreetMap Nominatim) to city/state, open the network's
store-finder page for that city, pull every listed station (name + address), geocode
each address, and report the nearest listed station and its distance from the pin.

Adapters: EVgo (city pages). Other networks report "no adapter" so the caller falls back
to AFDC/OSM evidence. Standard library only.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ev_sources import haversine_m  # noqa: E402

UA = "ev-location-check/1.0 (research script)"
TIMEOUT = 30
STATES = {"Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
          "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
          "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
          "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
          "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS",
          "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV",
          "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
          "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK",
          "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
          "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
          "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI",
          "Wyoming": "WY", "District of Columbia": "DC"}


def fetch(url: str, tries: int = 4, accept: str = "text/html,application/json") -> tuple[int, str]:
    """GET with backoff on 429/5xx. Returns (status, body)."""
    delay = 3.0
    last = (0, "")
    for _ in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:  # noqa: S310
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = (e.code, e.read().decode("utf-8", "replace") if e.fp else "")
            if e.code not in (429, 500, 502, 503, 504):
                return last
            ra = e.headers.get("Retry-After") if e.headers else None
            time.sleep(float(ra) if ra and ra.isdigit() else delay)
            delay *= 2
        except (urllib.error.URLError, TimeoutError) as e:
            last = (0, str(e))
            time.sleep(delay)
            delay *= 2
    return last


# ---------- geocoding (Nominatim; 1 request/second policy) ----------

def reverse_geocode(lat: float, lng: float) -> dict:
    q = urllib.parse.urlencode({"lat": lat, "lon": lng, "format": "jsonv2", "zoom": 18,
                                "addressdetails": 1})
    st, body = fetch(f"https://nominatim.openstreetmap.org/reverse?{q}", accept="application/json")
    time.sleep(1.1)
    if st != 200:
        return {"error": f"HTTP {st}"}
    d = json.loads(body)
    a = d.get("address", {})
    city = a.get("city") or a.get("town") or a.get("village") or a.get("hamlet") or a.get("suburb")
    return {"city": city, "state": STATES.get(a.get("state", ""), a.get("state")),
            "postcode": a.get("postcode"), "road": a.get("road"),
            "house_number": a.get("house_number"), "display": d.get("display_name")}


def geocode(address: str) -> tuple[float, float] | None:
    q = urllib.parse.urlencode({"q": address, "format": "jsonv2", "limit": 1, "countrycodes": "us"})
    st, body = fetch(f"https://nominatim.openstreetmap.org/search?{q}", accept="application/json")
    time.sleep(1.1)
    if st != 200:
        return None
    hits = json.loads(body)
    return (float(hits[0]["lat"]), float(hits[0]["lon"])) if hits else None


# ---------- EVgo ----------

def slug(city: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", city.lower()).strip("-")


ADDR = re.compile(r"\d{1,6}\s[^<>\n,]{3,80},\s*[A-Za-z .'-]{2,40},\s*[A-Z]{2}\s*\d{5}")


def parse_evgo_city(page: str) -> list[dict]:
    """Station cards: a name line followed by a 'street, city, ST zip' line."""
    text = html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>", " ", page, flags=re.S))
    stations: list[dict] = []
    # JSON-ish data first (Next.js pages embed props)
    for m in re.finditer(r'"(?:name|title|siteName)"\s*:\s*"([^"]{3,120})"[^{}]{0,400}?'
                         r'"(?:address|address1|street|fullAddress)"\s*:\s*"([^"]{5,160})"', text):
        stations.append({"name": m.group(1), "address": m.group(2)})
    if not stations:
        plain = re.sub(r"<[^>]+>", "\n", text)
        lines = [ln.strip() for ln in plain.splitlines() if ln.strip()]
        for i, ln in enumerate(lines):
            if ADDR.fullmatch(ln) and i > 0:
                stations.append({"name": lines[i - 1], "address": ln})
    seen, out = set(), []
    for s in stations:
        k = s["address"].lower()
        if k not in seen:
            seen.add(k)
            out.append(s)
    return out


def evgo_city(state: str, city: str) -> dict:
    path = f"find-a-charger/{state.lower()}/{slug(city)}/"
    st, body, url = 0, "", ""
    for host in ("https://www.evgo.com/", "https://evgo.com/"):
        url = host + path
        st, body = fetch(url, tries=2)
        if st in (200, 404):
            break
    res = {"network": "EVgo", "url": url, "status": st, "stations": []}
    if st == 200:
        res["stations"] = parse_evgo_city(body)
    elif st == 404:
        res["note"] = "no EVgo city page: EVgo lists no station in this city"
    return res


ADAPTERS = {"evgo": evgo_city}


def check(lat: float | None, lng: float | None, network: str, city: str | None = None,
          state: str | None = None, geocode_stations: bool = True) -> dict:
    out: dict = {"network": network}
    if (not city or not state) and lat is not None:
        rg = reverse_geocode(lat, lng)
        out["reverse_geocode"] = rg
        city, state = city or rg.get("city"), state or rg.get("state")
    key = re.sub(r"[^a-z]", "", network.lower())
    adapter = next((f for k, f in ADAPTERS.items() if k in key), None)
    if not adapter:
        out["result"] = "no adapter"
        return out
    if not city or not state:
        out["result"] = "could not determine city/state"
        return out
    res = adapter(state, city)
    out.update(res)
    if lat is not None and geocode_stations:
        for s in res["stations"]:
            p = geocode(s["address"])
            if p:
                s["lat"], s["lng"] = p
                s["distance_m"] = round(haversine_m(lat, lng, *p))
    near = [s for s in res["stations"] if s.get("distance_m") is not None]
    near.sort(key=lambda s: s["distance_m"])
    out["nearest"] = near[0] if near else None
    if res["status"] == 404:
        out["result"] = "not listed"
    elif res["status"] != 200:
        out["result"] = f"store finder unreachable (HTTP {res['status']})"
    elif near and near[0]["distance_m"] <= 150:
        out["result"] = "listed"
    elif res["stations"]:
        out["result"] = "not listed"
    else:
        out["result"] = "page loaded but no stations parsed"
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lat", type=float, nargs="?")
    ap.add_argument("lng", type=float, nargs="?")
    ap.add_argument("--network", required=True)
    ap.add_argument("--city")
    ap.add_argument("--state")
    a = ap.parse_args(argv)
    print(json.dumps(check(a.lat, a.lng, a.network, a.city, a.state), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
