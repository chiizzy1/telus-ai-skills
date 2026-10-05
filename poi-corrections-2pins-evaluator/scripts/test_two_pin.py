#!/usr/bin/env python3
"""
Regression tests for the 2-pin variant scripts — pure logic, no network.

    python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/test_two_pin.py

Run after any edit to two_pin_recon.py, check_correction.py, or the base
poi_recon.py this variant imports.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_correction as cc  # noqa: E402
import two_pin_recon as tp  # noqa: E402

FAILED: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if cond:
        print(f"  pass  {name}")
    else:
        FAILED.append(name)
        print(f"  FAIL  {name}  {detail}")


def ok(kind: str, value: str) -> bool:
    return not cc.CHECKS[kind](value)[0]


def test_phone() -> None:
    print("\nphone — E.164")
    check("guideline example passes", ok("phone", "+31206241769"))
    check("NA passes", ok("phone", "NA"))
    check("spaces fail", not ok("phone", "+31 20 624 1769"))
    check("missing plus fails", not ok("phone", "31206241769"))
    check("trunk zero after country code fails", not ok("phone", "+031206241769"))


def test_pin() -> None:
    print("\npin — lat,lng")
    check("guideline example passes", ok("pin", "52.358834,4.893867"))
    check("space after comma fails", not ok("pin", "52.358834, 4.893867"))
    check("out-of-range latitude fails", not ok("pin", "123.1,45.2"))
    check("low precision warns but passes",
          ok("pin", "52.35,4.89") and cc.check_pin("52.35,4.89")[1])


def test_hours() -> None:
    print("\nhours — day_range time_range; ...")
    good = [
        "Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00",
        "Mo-We 08:00-12:00, 14:00-17:00; Fr 08:00-12:00, 14:00-17:00",
        "24/7",
        "Sa-Su 00:00-24:00",
        "NA",
    ]
    for g in good:
        check(f"passes: {g}", ok("hours", g))
    bad = {
        "Fri, three letters": "Fr-Sa 09:00-17:00; Fri 08:00-12:00",
        "12-hour clock": "Mo-Fr 9am-5pm",
        "comma-listed days": "Mo,We 09:00-17:00",
        "day in two blocks": "Mo-Fr 09:00-17:00; Fr 18:00-20:00",
        "space inside a range": "Mo 08:00- 12:00",
        "24/7 combined": "24/7; Mo 09:00-10:00",
    }
    for label, b in bad.items():
        check(f"fails: {label}", not ok("hours", b))
    check("overnight warns but passes",
          ok("hours", "Fr 18:00-02:00") and cc.check_hours("Fr 18:00-02:00")[1])
    check("wraparound range Sa-Mo expands",
          cc._days("Sa-Mo") == ["Sa", "Su", "Mo"])


def test_load(d: Path) -> None:
    print("\nload_task — 2-pin questionnaire")
    f = d / "task.md"
    f.write_text(
        "POI WITH CORRECTIONS (2 PINS)\n"
        "## Name: `Jacks`\n## Address: `1 Main St, Town`\n"
        "## Pin 1 (red): `52.1,4.2`\n## Pin 2 (blue): `missing`\n"
        "## URL: `not provided`\n## Phone: `+31206241769`\n"
        "## Category: ``\n## Hours: `Data not available`\n",
        encoding="utf-8")
    t = tp.load_task(f)
    check("pin 1 parsed", t["pin1"] == "52.1,4.2")
    check("'missing' pin reads as absent", t["pin2"] is None)
    check("'not provided' URL reads as absent", t["url"] is None)
    check("'Data not available' hours read as absent", t["hours"] is None)

    single = d / "single.md"
    single.write_text("POI EVALUATION\n## Name: `Jacks`\n", encoding="utf-8")
    try:
        tp.load_task(single)
        check("single-pin questionnaire refused", False)
    except ValueError:
        check("single-pin questionnaire refused", True)

    flags = tp.variant_flags(
        ["No URL in the listing. The answer is OK Without ...",
         "Listed URL returns HTTP 503. §4.1 puts temporary downtime at Can't Verify"],
        t)
    joined = " ".join(flags)
    check("base OK Without flag removed", "OK Without" not in joined)
    check("503 flag rewritten without URL Can't Verify",
          "NO Can't Verify for URLs" in joined)
    check("Not Provided flag added for URL and Hours",
          "URL is not in the source data" in joined
          and "Hours is not in the source data" in joined)
    check("Category Missing flag added", "Category is not in the source data" in joined)


def main() -> int:
    test_phone()
    test_pin()
    test_hours()
    with tempfile.TemporaryDirectory() as tmp:
        test_load(Path(tmp))
    print(f"\n{'ALL PASS' if not FAILED else f'{len(FAILED)} FAILED: {FAILED}'}")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
