#!/usr/bin/env python3
"""
One-shot EV task solver: transcription file in, paste-ready answers out.

    python3 ev_auto.py TELUS-TASKS/url_content/ev-<name>.md [--radius-m 300] [--json out.json]

Runs, in order:
  1. ev_recon    – parse the listing, AC/DC per connector, expected type
  2. ev_sources  – AFDC (network-fed, daily) + OSM (+ Open Charge Map if OCM_API_KEY)
  3. ev_network  – the network's own store finder (EVgo adapter; others fall back to AFDC)
  4. decide()    – maps the evidence to the live form's options (SKILL.md "Questions")

Every answer carries a confidence (high / medium / low) and the evidence behind it.
Anything a script cannot see (pin eyesight, units standing in street view) is listed
under "NEEDS YOUR EYES". Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ev_network  # noqa: E402
import ev_recon  # noqa: E402
import ev_sources  # noqa: E402

MATCH_M = 150      # a dataset station this close, same network, is "this site"
AREA_M = 10000     # the network's other sites around the pin (AFDC, network-fed)
DC_TYPES = {"CHAdeMO (DC)", "CCS1 (DC)"}


def norm_net(s: str | None) -> str:
    s = (s or "").lower()
    s = re.sub(r"\b(network|networks|inc|llc|charging|fast)\b", " ", s)
    s = s.replace("evgo", "evgo").replace("nrg evgo", "evgo")
    return re.sub(r"[^a-z0-9]", "", s)


def same_network(a: str | None, b: str | None) -> bool:
    x, y = norm_net(a), norm_net(b)
    return bool(x and y) and (x in y or y in x)


def listing_families(rows: list) -> set[str]:
    fams = set()
    for c in rows:
        f = c.family
        if f in ("CHAdeMO", "CCS/Combo"):
            fams.add("DCFAST")          # CCS ≡ CHAdeMO for this question
        elif f == "J1772/Type 1":
            fams.add("J1772")
        elif f != "unknown":
            fams.add(f)
    return fams


def afdc_families(conns: list[str]) -> set[str]:
    fams = set()
    for c in conns or []:
        if c in DC_TYPES:
            fams.add("DCFAST")
        elif c.startswith("J1772"):
            fams.add("J1772")
        elif c.startswith(("Tesla", "NACS")):
            fams.add("NACS/Tesla")
        else:
            fams.add(c)
    return fams


def decide(listing: dict, rows: list, evidence: list[dict], store: dict | None) -> dict:
    """Pure function: evidence → answers. Each answer = (option, confidence, why)."""
    ans: dict[str, tuple[str, str, str]] = {}
    eyes: list[str] = []
    comments: list[str] = []
    network = listing.get("network") or listing.get("name") or ""

    same = [e for e in evidence if e.get("distance_m") is not None and e["distance_m"] <= MATCH_M
            and same_network(network, e.get("network") or e.get("operator") or e.get("name"))]
    same.sort(key=lambda e: e["distance_m"])
    site = same[0] if same else None
    others = [e for e in evidence if e not in same and e.get("distance_m") is not None]

    store_result = (store or {}).get("result")
    store_url = (store or {}).get("url")
    listed = store_result == "listed"
    unlisted = store_result == "not listed"

    # ---- Q1 existence
    if listed or site:
        status = (site or {}).get("status")
        if status == "temporarily unavailable":
            ans["exist"] = ("Yes, but it appears to be out of service", "medium",
                            f"AFDC marks the site temporarily unavailable ({site.get('last_confirmed')})")
            ans["follow"] = ("Other (add comments)", "medium", "source is AFDC, the network-fed DOE database")
            eyes.append("Check PlugShare for check-ins in the last 6 months: if any port works, answer Yes")
        else:
            conf = "high" if listed else "medium"
            why = (f"listed on {network}'s store finder ({store_url})" if listed else
                   f"AFDC lists a {site.get('network')} station {site['distance_m']} m from the pin, "
                   f"status {status}, confirmed {site.get('last_confirmed')}")
            ans["exist"] = ("Yes", conf, why)
            ans["verify"] = ("Official Website" if listed else "Other (add comments)", conf,
                             "store finder" if listed else "AFDC (network-fed); open the network map to upgrade to Official Website")
    else:
        why = []
        if unlisted:
            why.append(f"not listed on {network}'s store finder ({store_url})")
        area = (store or {}).get("afdc_area")
        if area is not None:
            if area:
                lst = ", ".join(f"{s.get('name')}, {s.get('address')} ({s['distance_m'] / 1000:.1f} km away)"
                                for s in area[:3])
                why.append(f"nearest {network} sites in AFDC (fed by the network): {lst}")
            else:
                why.append(f"AFDC (fed by the network) lists no {network} site within {AREA_M // 1000} km")
        why.append(f"no {network} station within {MATCH_M} m of the pin in AFDC/OpenStreetMap")
        if others:
            o = sorted(others, key=lambda e: e["distance_m"])[0]
            why.append(f"nearest charger is {o.get('name')} ({o.get('network') or o.get('operator')}) "
                       f"{o['distance_m']} m away")
        ans["exist"] = ("No", "high" if unlisted else "medium", "; ".join(why))
        ans["follow"] = ("Official Website states business is closed, or not listed on store finder"
                         if unlisted else "Web Research", "high" if unlisted else "medium",
                         "store finder checked" if unlisted else "AFDC/OSM search")
        eyes.append(f"Street view at the pin: if {network} units still stand there, switch to "
                    "'Yes, but it appears to be out of service' → 'Not listed on Official Network Website'")
        comments.append("Existence: " + "; ".join(why))
        return {"answers": ans, "eyes": eyes, "comments": comments, "site": None}

    # ---- attributes (only after Yes / out of service)
    name = listing.get("name", "")
    if not name or name.lower() in ev_recon.EMPTY:
        ans["name"] = ("Not Provided", "high", "name blank")
    elif same_network(network, name):
        ans["name"] = ("Correct", "high", f"'{name}' is the network name")
    else:
        ans["name"] = ("Incorrect", "medium", f"'{name}' is not the network ({network}); host-building names are wrong here")

    url = listing.get("url", "")
    if not url or url.lower() in ev_recon.EMPTY:
        ans["website"] = ("Not Provided", "high", "URL blank")
    elif norm_net(network)[:5] and norm_net(network)[:5] in re.sub(r"[^a-z0-9]", "", url.lower()):
        ans["website"] = ("Correct", "high", "URL is the network's site")
    elif "plugshare" in url.lower():
        ans["website"] = ("Correct", "medium", "PlugShare is accepted when there is no network")
    else:
        ans["website"] = ("Incorrect", "medium", "URL is not the network's site")

    hours = (listing.get("hours") or "").lower()
    s_hours = (site or {}).get("hours") or ""
    if not hours or hours in ev_recon.EMPTY:
        ans["hours"] = ("Not Provided", "high", "hours blank")
    elif "24" in hours and ("24 hours" in s_hours.lower() or not s_hours):
        ans["hours"] = ("Yes", "high" if s_hours else "medium",
                        f"AFDC: {s_hours}" if s_hours else "open lot assumption; confirm no gate")
    elif s_hours:
        ans["hours"] = ("No", "medium", f"listing '{listing.get('hours')}' vs AFDC '{s_hours}'")
    else:
        ans["hours"] = ("Not Sure", "low", "no hours source")

    kinds = {c.kind for c in rows}
    fams_l = listing_families(rows)
    tesla = any(c.family == "Tesla Supercharger" for c in rows) or "tesla" in network.lower() and "DC" in kinds
    if tesla:
        ans["type"] = ("Tesla Supercharger", "high", "Tesla Supercharger connectors")
    elif "DC" in kinds or (site or {}).get("dc_fast_ports"):
        ans["type"] = ("Fast Charger (DC)", "high", "at least one DC connector")
    elif kinds and kinds <= {"AC", "not-ev"}:
        ans["type"] = ("Slow Charger (AC)", "high", "AC connectors only")
    else:
        ans["type"] = ("Not Sure", "low", "connector types unclear")

    if site and site.get("connectors"):
        fams_s = afdc_families(site["connectors"])
        if fams_l == fams_s:
            ans["connectors"] = ("Yes, all are correct", "high", f"AFDC connectors {site['connectors']}")
        elif fams_l and not (fams_l & fams_s):
            ans["connectors"] = ("No, ALL are incorrect", "medium", f"AFDC {site['connectors']}")
        elif fams_s - fams_l and not (fams_l - fams_s):
            ans["connectors"] = ("No, SOME are missing", "medium", f"listing lacks {sorted(fams_s - fams_l)}")
        else:
            ans["connectors"] = ("No, SOME are correct, some are incorrect", "medium",
                                 f"listing {sorted(fams_l)} vs AFDC {sorted(fams_s)}")
    else:
        ans["connectors"] = ("Not Sure", "low", "no connector source")

    ans["params"] = ("Not Sure", "low", "no source gives per-connector kW/V/A; answer only if the network page shows them")

    access = ((site or {}).get("access") or "").lower()
    if "private" in access or (site or {}).get("restricted"):
        ans["access"] = ("Restrictions apply", "medium", f"AFDC access: {site.get('access')}")
    elif "residential" in access:
        ans["access"] = ("No one, it is residential", "medium", f"AFDC access: {site.get('access')}")
    else:
        ans["access"] = ("Anyone, it's public", "high" if "public" in access else "medium",
                         f"AFDC access: {site.get('access')}" if access else "default public")

    d = (site or {}).get("distance_m")
    if d is not None:
        lean = "Yes" if d <= 25 else "No"
        ans["pin"] = (lean, "low", f"dataset coordinates {d} m from the pin (not the physical bays)")
    else:
        ans["pin"] = ("Not Sure", "low", "no coordinates for the site")
    eyes.append("Pin: measure pin → charger bays with the ruler; Yes only if ≤25 m, in clear view, same side of the street")
    return {"answers": ans, "eyes": eyes, "comments": comments, "site": site}


LABELS = [("exist", "Does the EV Charger exist"), ("follow", "  How do you know"),
          ("verify", "How did you verify existence"), ("name", "Name"),
          ("pin", "Pin within eyesight"), ("website", "Website"), ("hours", "Hours"),
          ("type", "Charger type"), ("connectors", "Connector types"),
          ("params", "Level/Power/Voltage/Current"), ("access", "Who can access")]


def render(res: dict) -> str:
    out = ["## ANSWERS"]
    for k, label in LABELS:
        if k in res["answers"]:
            opt, conf, why = res["answers"][k]
            out.append(f"{label}: {opt}   [{conf}]")
            out.append(f"    ↳ {why}")
    if res["eyes"]:
        out.append("\n## NEEDS YOUR EYES")
        out += [f"- {e}" for e in res["eyes"]]
    out.append("\n## COMMENT DRAFT")
    out.append(";\n".join(res["comments"]) or "(add sources and dates)")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("task")
    ap.add_argument("--radius-m", type=float, default=300)
    ap.add_argument("--json")
    a = ap.parse_args(argv)

    text = Path(a.task).read_text(encoding="utf-8")
    fields, rows = ev_recon.parse(text)
    for c in rows:
        ev_recon.classify(c)
    pin = fields.get("pin red (lat/long)") or fields.get("pin") or ""
    m = re.match(r"\s*(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)", pin)
    if not m:
        print("No usable pin in the transcription.", file=sys.stderr)
        return 2
    lat, lng = float(m.group(1)), float(m.group(2))
    listing = {"name": fields.get("name", ""), "network": fields.get("network", ""),
               "url": fields.get("url", ""), "hours": fields.get("hours", "")}
    net = listing["network"] or listing["name"]

    evidence: list[dict] = []
    notes = []
    key = os.environ.get("NREL_API_KEY", "DEMO_KEY")
    try:
        evidence += ev_sources.parse_afdc(ev_sources._get(ev_sources.afdc_url(lat, lng, a.radius_m, key)), lat, lng)
        notes.append("AFDC ok")
    except Exception as e:  # noqa: BLE001
        notes.append(f"AFDC failed: {e}")
    for ep in ev_sources.OVERPASS:
        try:
            evidence += ev_sources.parse_overpass(
                ev_sources._get(ep, ev_sources.overpass_query(lat, lng, a.radius_m)), lat, lng)
            notes.append("OSM ok")
            break
        except Exception as e:  # noqa: BLE001
            notes.append(f"OSM {ep.split('/')[2]} failed: {e}")
    store = ev_network.check(lat, lng, net)
    notes.append(f"store finder: {store.get('result')}")
    try:
        area = ev_sources.parse_afdc(ev_sources._get(ev_sources.afdc_url(lat, lng, AREA_M, key, limit="all")), lat, lng)
        store["afdc_area"] = sorted([r for r in area if same_network(net, r.get("network"))],
                                    key=lambda r: r["distance_m"])
        notes.append(f"AFDC {net} sites within {AREA_M // 1000} km: {len(store['afdc_area'])}")
    except Exception as e:  # noqa: BLE001
        notes.append(f"AFDC area list failed: {e}")

    res = decide(listing, rows, evidence, store)
    print(f"# EV auto — {net} @ {lat},{lng}")
    print("sources: " + " | ".join(notes))
    print()
    print("\n".join(ev_recon.recon(text)))
    print()
    print(render(res))
    if a.json:
        Path(a.json).write_text(json.dumps({"evidence": evidence, "store": store,
                                            "answers": res["answers"]}, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
