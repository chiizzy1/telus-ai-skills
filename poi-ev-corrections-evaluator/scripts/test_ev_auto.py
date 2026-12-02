#!/usr/bin/env python3
"""Offline tests for ev_auto.decide(). Run: python3 test_ev_auto.py"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ev_auto, ev_recon  # noqa: E402

FAILS = 0
def check(label, cond):
    global FAILS
    print(("ok   " if cond else "FAIL ") + label); FAILS += not cond

ROWS = []
for raw, lvl, pw, v in [("chademo", "3", "50", "400"), ("J1772", "2", "7.2", "240"), ("ccs1", "3", "50", "400")]:
    c = ev_recon.Connector(len(ROWS) + 1, raw, lvl, pw, v); ev_recon.classify(c); ROWS.append(c)
L = {"name": "EVgo", "network": "EVgo", "url": "https://www.evgo.com/", "hours": "24/7"}
SITE = {"source": "AFDC", "name": "Savi Ranch", "network": "eVgo Network", "status": "available",
        "distance_m": 18, "connectors": ["CHAdeMO (DC)", "J1772 (AC)", "CCS1 (DC)"],
        "hours": "24 hours daily", "access": "Public", "last_confirmed": "2026-11-01"}
OTHER = {"source": "AFDC", "name": "Kohl's", "network": "Non-Networked", "distance_m": 256}

r = ev_auto.decide(L, ROWS, [OTHER], {"result": "not listed", "url": "u"})
check("unlisted → No", r["answers"]["exist"][0] == "No")
check("unlisted → store-finder follow-up", r["answers"]["follow"][0].startswith("Official Website states"))
check("No stops attributes", "name" not in r["answers"])
check("No asks street view", any("Street view" in e for e in r["eyes"]))

r = ev_auto.decide(L, ROWS, [OTHER], {"result": "store finder unreachable (HTTP 429)", "afdc_city": []})
check("unreachable → Web Research", r["answers"]["follow"][0] == "Web Research")

r = ev_auto.decide(L, ROWS, [SITE, OTHER], {"result": "listed", "url": "u"})
a = r["answers"]
check("listed → Yes high", a["exist"][:2] == ("Yes", "high"))
check("verify Official Website", a["verify"][0] == "Official Website")
check("name Correct", a["name"][0] == "Correct")
check("website Correct", a["website"][0] == "Correct")
check("hours Yes", a["hours"][0] == "Yes")
check("type DC", a["type"][0] == "Fast Charger (DC)")
check("connectors all correct", a["connectors"][0] == "Yes, all are correct")
check("access public", a["access"][0] == "Anyone, it's public")
check("pin leans Yes at 18 m", a["pin"][0] == "Yes")

r = ev_auto.decide(L, ROWS, [dict(SITE, status="temporarily unavailable")], {"result": "store finder unreachable (HTTP 429)"})
check("AFDC T → out of service", r["answers"]["exist"][0].startswith("Yes, but"))

host = dict(L, name="Westfield Garage")
r = ev_auto.decide(host, ROWS, [SITE], {"result": "listed"})
check("host name Incorrect", r["answers"]["name"][0] == "Incorrect")

r = ev_auto.decide(L, ROWS, [dict(SITE, connectors=["CHAdeMO (DC)", "J1772 (AC)", "CCS1 (DC)", "NACS"])], {"result": "listed"})
check("site has extra NACS → SOME missing", r["answers"]["connectors"][0] == "No, SOME are missing")

r = ev_auto.decide(L, ROWS, [dict(SITE, access="Private - Fleet use only")], {"result": "listed"})
check("private → Restrictions apply", r["answers"]["access"][0] == "Restrictions apply")

check("same_network eVgo Network", ev_auto.same_network("EVgo", "eVgo Network"))
check("not same ChargePoint", not ev_auto.same_network("EVgo", "ChargePoint Network"))
print(f"\n{FAILS} failure(s)"); sys.exit(1 if FAILS else 0)
