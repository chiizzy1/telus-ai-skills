#!/usr/bin/env python3
"""
Offline recon for a POI with Correction - EV listing.

    python3 ev_recon.py TELUS-TASKS/url_content/ev-<name>.md

Reads the transcription (template: TELUS-TASKS/task-templates/poi-ev-corrections.md)
and prints what can be derived WITHOUT research: AC/DC per connector, the expected
charger type and category, connector families, ports vs. EV Table rows, the
Free Charging / ApplePay logic, Not Provided fields and listing-format problems.
It cannot rate existence, the pin's eyesight, access or the real port count.
Standard library only; no network.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ev_check  # noqa: E402

EMPTY = {"", "not provided", "none", "none displayed", "-", "n/a"}

# family, current type (AC/DC/either/none)
CONNECTORS = [
    (r"chademo", "CHAdeMO", "DC"),
    (r"ccs\s*1|ccs1|ccs\s*2|ccs2|\bccs\b|combo|sae\s*combo|j1772\s*combo", "CCS/Combo", "DC"),
    (r"tesla\s*super|supercharger", "Tesla Supercharger", "DC"),
    (r"gb\s*/?\s*t", "GB/T", "either"),
    (r"nacs|tesla|j3400", "NACS/Tesla", "either"),
    (r"j1772|type\s*1\b|type1", "J1772/Type 1", "AC"),
    (r"mennekes|type\s*2\b|type2|iec\s*62196", "Mennekes/Type 2", "AC"),
    (r"nema|wall|household|bs\s*1363|3\s*-?\s*pin|uk\s*plug|type\s*g", "Domestic plug", "none"),
]

LEGACY = {"AC": "auto.evcharger", "DC": "auto.evcharger.dcfast",
          "TESLA": "auto.evcharger.teslasupercharger"}
MODERN = {"AC": "transportation.ev_charging_station",
          "DC": "transportation.ev_charging_station.ev_fast_charging_station",
          "TESLA": "transportation.ev_charging_station.ev_fast_charging_station"}


@dataclass
class Connector:
    n: int
    raw: str
    level: str = ""
    power: str = ""
    voltage: str = ""
    current: str = ""
    family: str = "unknown"
    kind: str = "unknown"   # AC / DC / unknown / not-ev
    why: list[str] = field(default_factory=list)


def _num(s: str) -> float | None:
    m = re.search(r"\d+(?:\.\d+)?", s or "")
    return float(m.group()) if m else None


def parse(text: str) -> tuple[dict[str, str], list[Connector]]:
    fields: dict[str, str] = {}
    for m in re.finditer(r"^##\s*([^:\n]+?):\s*`([^`]*)`", text, re.M):
        fields[m.group(1).strip().lower()] = m.group(2).strip()
    rows: list[Connector] = []
    header: list[str] | None = None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            header = None if not rows else header
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
            continue
        if cells and cells[0].lower().startswith("connector"):
            header = [c.lower() for c in cells]
            continue
        if header is None:
            continue
        get = lambda key: next((cells[i] for i, h in enumerate(header)  # noqa: E731
                                if key in h and i < len(cells)), "")
        if not cells[0]:
            continue
        rows.append(Connector(len(rows) + 1, cells[0], get("level"), get("power"),
                              get("voltage"), get("current") or get("amper")))
    return fields, rows


def classify(c: Connector) -> None:
    low = c.raw.lower()
    family, ctype = "unknown", "unknown"
    for pat, fam, t in CONNECTORS:
        if re.search(pat, low):
            family, ctype = fam, t
            break
    c.family = family
    lvl, volt, pw = _num(c.level), _num(c.voltage), _num(c.power)
    if ctype == "none":
        c.kind = "not-ev"
        c.why.append("domestic / 3-pin plug: not an EV connector (guideline: GB 3-pin)")
        return
    if ctype in ("AC", "DC"):
        c.kind = ctype
        c.why.append(f"connector {family} is {ctype}")
    if lvl is not None:
        lk = "DC" if lvl >= 3 else "AC"
        c.why.append(f"level {c.level} → {lk}")
        if c.kind == "unknown":
            c.kind = lk
        elif c.kind != lk:
            c.why.append(f"CONFLICT: level says {lk}, connector says {c.kind}")
    if volt is not None:
        vk = "DC" if volt > 240 else "AC"
        c.why.append(f"{c.voltage} V → {vk} (rule: DC mostly > 240 V)")
        if c.kind == "unknown":
            c.kind = vk
        elif c.kind != vk:
            c.why.append(f"CONFLICT: voltage says {vk}, classified {c.kind}")
    if c.kind == "AC" and pw is not None and pw > 22:
        c.why.append(f"{c.power} kW on an AC connector is unusual: check power")
    if c.kind == "DC" and pw is not None and pw < 20:
        c.why.append(f"{c.power} kW on a DC connector is low: check power")


def recon(text: str) -> list[str]:
    f, rows = parse(text)
    out: list[str] = []
    say = out.append

    def val(*keys: str) -> str:
        for k in keys:
            if k in f:
                return f[k]
        return ""

    def absent(v: str) -> bool:
        return v.strip().lower() in EMPTY

    say("# EV recon")
    name, network = val("name"), val("network")
    say(f"Name: {name or '—'} · Network: {network or '—'}")
    if name and network and name.lower() != network.lower():
        say("  ! Name differs from Network. Name must be the network or sub-operator on the "
            "charger, not the host building. Check the signage")

    say("\n## Connectors")
    if not rows:
        say("  ! No EV Table rows parsed. Copy the table into the template")
    for c in rows:
        classify(c)
        say(f"  Connector{c.n}: {c.raw} → {c.family}, {c.kind}  ({'; '.join(c.why) or 'no clues'})")
    kinds = {c.kind for c in rows}
    fams = {c.family for c in rows}
    if "not-ev" in kinds:
        say("  ! A listed connector isn't an EV connector, so Connector types is incorrect")
    if {"CHAdeMO", "CCS/Combo"} & fams:
        say("  · CCS ≡ CHAdeMO for 'Are the connector types correct?' (either satisfies the other)")

    tesla = any(c.family == "Tesla Supercharger" for c in rows) or \
        "tesla" in (network + name).lower() and "DC" in kinds
    has_dc = "DC" in kinds
    say("\n## Charger type and category")
    if has_dc:
        say("  Expected charger type: Fast Charger (DC) (at least one DC port)")
    elif rows and kinds <= {"AC", "not-ev"}:
        say("  Expected charger type: the slow / AC option (no DC port)")
    else:
        say("  Charger type: unresolved. Check the connector types on the OW")
    cat = val("category")
    key = "TESLA" if tesla else ("DC" if has_dc else "AC")
    fam = "legacy" if cat.startswith("auto.") else "modern"
    expect = (LEGACY if fam == "legacy" else MODERN)[key]
    say(f"  Listed category: {cat or '—'}  ({fam})")
    say(f"  Expected from the table: {expect}")
    if cat and cat != expect:
        if cat.startswith(("auto.evcharger", "transportation.ev_charging_station")):
            say("  ! Category doesn't match the connectors. Confirm the AC/DC mix on the OW before "
                "rating it Incorrect")
        else:
            say("  ! Not an EV category, so Incorrect. Correct it from the Category Reference List")

    say("\n## Ports")
    ports = val("number of ports")
    if absent(ports):
        say("  Number of Ports not listed. Count cords in photos or street view and give a numeric "
            "correction")
    else:
        pn = _num(ports)
        say(f"  Listed: {ports} · EV Table rows: {len(rows)}")
        if pn is not None and rows and int(pn) != len(rows):
            say("  · Count differs from the table rows. Rows are connector types, ports are cords. "
                "Count cords on site")
        e, _ = ev_check.check_ports(ports)
        if e:
            say(f"  ! Listed ports not a clean number: {e[0]}")

    say("\n## Free Charging / ApplePay")
    free, apay = val("free charging"), val("apple pay", "applepay")
    if absent(free):
        say("  Free Charging blank → Not Provided. Correct to True/False from the OW rates")
    else:
        say(f"  Free Charging listed: {free}. Verify against the OW rates")
    if apay.strip().lower() == "not shown":
        say("  ApplePay field not in the listing. If the question appears anyway → Not Provided")
    elif absent(apay):
        say("  ApplePay blank → Not Provided (if the question appears)")
    else:
        fl, al = free.strip().lower(), apay.strip().lower()
        if fl == "true" and al == "false":
            say("  Free=True, ApplePay=False: consistent, so 'Yes' if free is confirmed")
        elif fl == "true" and al == "true":
            say("  ! Free=True, ApplePay=True: 'No' if free is confirmed (correction False)")
        else:
            say("  If charging is confirmed paid → ApplePay 'Cannot Verify' unless proof is found")

    say("\n## Access / Hours / Phone / URL")
    access = val("access")
    say(f"  Access listed: {access or '—'}. Public by default. Dealership, hotel or employer → "
        "Restrictions apply")
    hours = val("hours")
    if absent(hours):
        say("  Hours blank → Not Provided. Ungated lot or street → 24/7. Gated → parent POI hours")
    else:
        e, _ = ev_check.run("hours", hours)
        say(f"  Hours listed: {hours}" + (f"  (format note: {e[0]})" if e else ""))
    for label, kind in (("phone", "phone"), ("url", "url")):
        v = val(label)
        if absent(v):
            say(f"  {label.upper()} blank → Not Provided. Research a value, or NA")
        else:
            e, w = ev_check.run(kind, v)
            say(f"  {label.upper()} listed: {v}" + (f"  (format: {(e or w)[0]})" if e or w else ""))
    url, net = val("url").lower(), (network or name).lower()
    if url and net:
        token = re.sub(r"[^a-z0-9]", "", net.split()[0])
        if token and token not in re.sub(r"[^a-z0-9]", "", url):
            say("  ! URL domain doesn't contain the network name. The URL should be the network's site, "
                "or PlugShare if there's no network")

    say("\n## Pin")
    pin = val("pin red (lat/long)", "pin (lat/long)", "pin")
    if absent(pin):
        say("  No pin listed")
    else:
        say(f"  Listed pin: {pin}. Rate it on 25 m + eyesight + correct side of the street")
        readout = val("map readout")
        if readout:
            say(f"  Map readout {readout} is the map centre plus zoom, not the pin")
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    print("\n".join(recon(Path(argv[0]).read_text(encoding="utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
