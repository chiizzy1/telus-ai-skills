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
    check("out-of-range latitude fails", not ok("pin", "123.1,45.2"))
    check("map readout with zoom fails",
          not ok("pin", "37.895642,-121.667754 : 17.29"))
    check("four decimals fail (§7.10.1 needs six)", not ok("pin", "58.3011,4.893867"))
    check("seven decimals fail", not ok("pin", "52.3588341,4.893867"))
    check("space warns but passes (place card verbatim)",
          ok("pin", "52.358834, 4.893867") and cc.check_pin("52.358834, 4.893867")[1])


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
    check("past midnight passes (§10.7 11:00-03:00)", ok("hours", "Fr 18:00-02:00"))
    check("wraparound range Sa-Mo expands",
          cc._days("Sa-Mo") == ["Sa", "Su", "Mo"])


def test_phone_pdf_table() -> None:
    print("\nphone — §8.3 table")
    for v in ["+448445717410", "+61296679111", "+14162477678", "+494050750",
              "+390665951", "+81357578111", "+88633982194", "+596596605707"]:
        check(f"passes: {v}", ok("phone", v))


def test_url() -> None:
    print("\nurl — §4.4")
    check("location page passes", ok("url", "https://www.mcdonalds.com/us/en-us/"
          "location/ca/sunnyvale/696-n-mathilda-ave/37235.html"))
    check("NA passes", ok("url", "NA"))
    check("no scheme fails", not ok("url", "www.example.com"))
    check("shortener fails", not ok("url", "https://bit.ly/abc"))
    check("tracking parameters fail", not ok("url",
          "https://locations.tacobell.com/ca/exeter/1107-visalia-rd.html?"
          "source=campaign&medium=referral&y_source=1_NjE"))


def test_name() -> None:
    print("\nname — §5.3")
    for v in ["starbucks", "ikea", "7-eleven", "joe’s liquor", "ellis-o’farrell garage"]:
        check(f"passes: {v}", ok("name", v))
    check("capitals fail", not ok("name", "IKEA"))
    check("corporate suffix fails", not ok("name", "starbucks coffee co ltd"))
    check("over 65 characters fails", not ok("name", "a" * 66))
    check("parentheses fail", not ok("name", "starbucks (downtown)"))


def test_hours_day() -> None:
    print("\nhours-day — §10.7 table")
    for v in ["09:00-23:00", "12:30-23:59", "09:00-13:00;17:00-19:00",
              "09:00-13:00;17:00-19:00;20:00-00:00", "20:00-00:00", "00:00-00:00",
              "11:00-03:00", "closed", "appointment", "sunrise-sunset",
              "10:00-sunset", "10:00-evening", "11:00-late", "10:00-other",
              "other-19:00", "other"]:
        check(f"passes: {v}", ok("hours-day", v))
    check("space fails", not ok("hours-day", "09:00-13:00; 17:00-19:00"))
    check("am/pm fails", not ok("hours-day", "9am-5pm"))
    check("comma separator fails", not ok("hours-day", "09:00-13:00,17:00-19:00"))
    check("variant block in a day box fails", not ok("hours-day", "Mo-Fr 09:00-17:00"))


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

    reg = tp.variant_flags(["URL band turns on a fact you must go and get"],
                           {**t, "url": "https://safer.fmcsa.dot.gov/query.asp?x=1"})
    check("registry URL flagged Incorrect", any("registry" in f for f in reg))
    check("location-page hint dropped for a registry URL",
          not any(f.startswith("URL band turns on") for f in reg))


def main() -> int:
    test_phone()
    test_pin()
    test_hours()
    test_phone_pdf_table()
    test_url()
    test_name()
    test_hours_day()
    with tempfile.TemporaryDirectory() as tmp:
        test_load(Path(tmp))
    print(f"\n{'ALL PASS' if not FAILED else f'{len(FAILED)} FAILED: {FAILED}'}")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
