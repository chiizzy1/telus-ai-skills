#!/usr/bin/env python3
"""
POI with Corrections (2 pins) recon — the mandatory gate before rating.

    python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/two_pin_recon.py TELUS-TASKS/task.md

A thin wrapper over the base POI recon. Every phase is the base script's own
code; this file only changes what the variant changes:

  * two pins, either or both of which may be absent, instead of one required pin
  * each present pin is geometry-checked separately against the claimed address,
    and the two pins are measured against each other
  * when a pin is absent, the claimed address is forward-geocoded as a STARTING
    POINT for the coordinates correction the tool will ask for
  * the base flags that name `OK Without`, `Missing` or URL `Can't Verify` are
    rewritten, because this variant offers `Not Provided` instead and has no URL
    `Can't Verify`

It never assigns a rating.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
from datetime import datetime
from pathlib import Path

BASE_SCRIPTS = (Path(__file__).resolve().parent.parent.parent
                / "poi-evaluation-evaluator" / "scripts")
sys.path.insert(0, str(BASE_SCRIPTS))
import poi_recon as base  # noqa: E402

ABSENT = base.EMPTY_VALUES | {"missing", "not provided", "n/a", "na", "-"}

# Registries and directories: good for VERIFYING a POI, never its URL (base §4.3).
REGISTRY = ("safer.fmcsa.dot.gov", "fmcsa.dot.gov", "opencorporates.com",
            "bizapedia.com", "manta.com", "yellowpages.", "yelp.com", "bbb.org",
            "dnb.com", "buzzfile.com", "corporationwiki.com", "sos.", "sunbiz.org",
            "companieshouse.gov.uk", "find-and-update.company-information.service.gov.uk",
            "mapquest.com", "chamberofcommerce.com", "superpages.com")

FIELDS = {
    "name": "Name",
    "address": "Address",
    "address_absent": "Address absent?",
    "pin1": "Pin 1 (red)",
    "pin2": "Pin 2 (blue)",
    "url": "URL",
    "phone": "Phone",
    "category": "Category",
    "hours": "Hours",
}


def _value(text: str, label: str) -> str | None:
    match = re.search(rf"^##\s+{re.escape(label)}\s*:\s*`([^`]*)`", text, re.I | re.M)
    if not match:
        return None
    value = match.group(1).strip()
    return None if value.lower() in ABSENT else value


def load_task(path: Path) -> dict:
    """Read the 2-pin questionnaire. Refuses the single-pin one by name."""
    text = path.read_text(encoding="utf-8-sig")
    if "2 PINS" not in text.upper():
        raise ValueError(
            "Not a POI with Corrections (2 pins) questionnaire: missing the "
            "'2 PINS' heading. For single-pin POI Evaluation use "
            "poi-evaluation-evaluator/scripts/poi_recon.py instead.")
    return {key: _value(text, label) for key, label in FIELDS.items()}


def _forward_only(address: str) -> dict:
    """Forward-geocode the claimed address when there is no pin to compare."""
    time.sleep(base.PAUSE)
    fwd = base._get(f"{base.NOMINATIM}/search?format=jsonv2&limit=1&q="
                    + urllib.parse.quote(address))
    if isinstance(fwd, list) and fwd:
        return {"forward": fwd[0].get("display_name"),
                "forward_coords": f"{float(fwd[0]['lat']):.6f},{float(fwd[0]['lon']):.6f}"}
    return {"forward": None, "forward_coords": None}


def pin_report(task: dict, p0: dict) -> tuple[dict, list[str]]:
    """Per-pin geometry from the base phase2, plus the pin-to-pin distance."""
    pins = {"Pin 1 (red)": task.get("pin1"), "Pin 2 (blue)": task.get("pin2")}
    geometry: dict = {}
    lines = ["## Two pins", ""]

    for label, coords in pins.items():
        if not coords:
            lines.append(f"### {label} — not provided")
            lines.append("")
            lines.append("Rate it **Missing**, then enter coordinates from the rating "
                         "tool's Pin Drop place card (six decimals, §7.10.1). Never "
                         "from a geocoder or online map.")
            geometry[label] = None
            lines.append("")
            continue
        try:
            base._coords(coords)
        except (ValueError, AttributeError):
            base.refuse(f"`{label}` is not a 'lat,lng' pair: {coords!r}")
        g = base.phase2({**p0, "coords": coords})
        geometry[label] = g
        lines.append(f"### {label} — `{coords}`")
        lines.append("")
        lines.append(f"- Reverse-geocodes to: {g['reverse'] or '(nothing returned)'}")
        if g.get("forward"):
            lines.append(f"- Claimed address forward-geocodes to: {g['forward']} "
                         f"(`{g['forward_coords']}`)")
        lines += [f"- {n}" for n in g["notes"]]
        lines.append("")

    present = [c for c in pins.values() if c]
    if len(present) == 2:
        gap = round(base._m(base._coords(present[0]), base._coords(present[1])))
        lines.append(f"**Pin 1 and Pin 2 are {gap} m apart.** Each is rated on its "
                     "own against the POI, not against the other pin. Two pins can "
                     "both be Perfect, both be Wrong, or split.")
        lines.append("")
        lines.append("Pins rated Approximate, Next Door or Wrong also need a "
                     "correction from the Pin Drop tool (§7.10).")
        lines.append("")
    elif not present and p0.get("address"):
        fwd = _forward_only(p0["address"])
        geometry["address_only"] = fwd
        lines.append("Both pins are absent: rate both **Missing** and enter "
                     "coordinates for each.")
        if fwd["forward_coords"]:
            lines.append(f"- Claimed address forward-geocodes to {fwd['forward']} "
                         f"(`{fwd['forward_coords']}`). This is a hint about where "
                         "to look on the tool's map. It is NOT a correction value: "
                         "§7.10.1 bars coordinates from outside the rating tool.")
        else:
            lines.append("- The claimed address did not forward-geocode. Locate the "
                         "POI from the official site and imagery.")
        lines.append("")

    lines.append("> Distance never decides a pin rating. Boundaries do (§7.3). "
                 "Approximate and Next Door are judged from imagery, per pin.")
    lines.append("")
    return geometry, lines


def variant_flags(flags: list[str], task: dict) -> list[str]:
    """Rewrite base flags whose option names this variant does not offer."""
    out = []
    for f in flags:
        if f.startswith("No URL in the listing"):
            continue
        if "HTTP 503" in f:
            out.append("Listed URL returns HTTP 503. This variant has NO Can't Verify "
                       "for URLs. Establish whether the URL is the right official page "
                       "from other evidence (official social links, an archived copy) "
                       "and rate Correct, Partially Correct or Incorrect; record the "
                       "downtime in the comment.")
            continue
        out.append(f)

    url = (task.get("url") or "").lower()
    if any(r in url for r in REGISTRY):
        out = [f for f in out if not f.startswith("URL band turns on")]
        out.insert(0, "Listed URL is a registry or directory page. It can VERIFY name, "
                      "address, phone and status, but it is never the POI's URL (base "
                      "§4.3) — rate Incorrect. Correction: the official site, else a "
                      "claimed social page updated within a year, else NA.")

    for key, label in (("url", "URL"), ("phone", "Phone"), ("hours", "Hours")):
        if not task.get(key):
            fmt = {"url": "the full URL",
                   "phone": "E.164, e.g. +31206241769",
                   "hours": "single line, e.g. 'Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00'"}[key]
            out.insert(0, f"{label} is not in the source data: the only option is "
                          f"**Not Provided**. Search for it anyway and enter it in "
                          f"the correction field ({fmt}), or `NA` if none exists.")
    if not task.get("category"):
        out.insert(0, "Category is not in the source data: rate **Missing** and enter "
                      "a category from the Category Reference List.")
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="POI with Corrections (2 pins) recon.")
    ap.add_argument("task", help="Path to the 2-pin Markdown questionnaire.")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--fast", action="store_true",
                    help="Skip the browser fallback (loses Facebook and JS sites).")
    args = ap.parse_args(argv)

    try:
        task = load_task(Path(args.task))
    except (OSError, ValueError) as exc:
        ap.error(str(exc))

    # The base gate requires a pin; this variant does not. Satisfy it with the
    # first present pin, or a placeholder that is never geocoded.
    gate_coords = task.get("pin1") or task.get("pin2") or "0,0"
    p0 = base.phase0({**task, "coords": gate_coords})
    p0["coords"] = (f"Pin 1: {task.get('pin1') or 'missing'} · "
                    f"Pin 2: {task.get('pin2') or 'missing'}")

    slug = "".join(c if c.isalnum() else "-" for c in p0["name"].lower())[:32]
    run_id = args.run_id or f"poi2-{slug.strip('-')}-{datetime.now():%Y%m%d-%H%M%S}"

    p1, run_dir, pages = base.phase1(task, run_id, args.fast)
    if run_dir is None:
        run_dir = base.OUT_ROOT / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
    run_id = run_dir.name

    geometry, pin_lines = pin_report(task, p0)
    first = next((g for k, g in geometry.items() if k.startswith("Pin") and g), None)
    p2 = first or {"reverse": None, "forward": None, "delta_m": None,
                   "notes": ["no pin listed — see the Two pins section"],
                   "reminder": "Both pins are absent; nothing to rate but Missing."}
    p3 = base.phase3(pages, p0, p2)
    p4 = base.phase4(pages, p0, p1)
    p4["flags"] = variant_flags(p4["flags"], task)

    report = base.write_report(run_dir, run_id, p0, p1, p2, p3, p4)
    text = report.read_text(encoding="utf-8")
    if first:
        text = text.replace("## Pin geometry", "\n".join(pin_lines) + "\n## First pin's geometry (detail)", 1)
    else:
        text = re.sub(r"## Pin geometry\n.*?(?=## Pages)", "\n".join(pin_lines) + "\n", text, count=1, flags=re.S)
    text = text.replace("# POI recon — ", "# POI 2-pin recon — ", 1)
    report.write_text(text, encoding="utf-8")
    (run_dir / "recon.json").write_text(json.dumps(
        {"run_id": run_id, "variant": "poi-corrections-2pins", "phase0": p0,
         "phase1": p1, "pins": geometry, "phase3": p3, "phase4": p4},
        indent=2), encoding="utf-8")

    print(f"\nRUN ID: {run_id}")
    print(f"REPORT: {report}\n")
    for s in p3["signals"]:
        print(f"⚠  [{s['kind']}] {s['pattern']} — {s['url']}")
    for label in ("Pin 1 (red)", "Pin 2 (blue)"):
        g = geometry.get(label)
        if g is None:
            print(f"{label}: not provided — rate Missing, enter coordinates")
        elif g.get("delta_m") is not None:
            print(f"{label}: {g['delta_m']} m from the claimed address")
    print(f"Open questions: {len(p4['flags'])} — read {report.name} before rating.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
