#!/usr/bin/env python3
"""
Regression tests for the POI Closures scripts — pure logic, no network.

    python3 telus-ai-skills/poi-closures-evaluator/scripts/test_closure_recon.py

Run after any edit to closure_recon.py, evidence_shot.py, or the base poi_recon.py
this skill imports. The addresses are the guideline's own examples.
"""

from __future__ import annotations

import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closure_recon as cr  # noqa: E402
import evidence_shot as es  # noqa: E402

FAILED: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if cond:
        print(f"  pass  {name}")
    else:
        FAILED.append(name)
        print(f"  FAIL  {name}  {detail}")


def test_parse_address() -> None:
    print("\nparse_address — guideline example addresses")
    p = cr.parse_address("4506 Lorain Ave Unit 1, Cleveland, OH 44102")
    check("number", p["number"] == "4506", str(p))
    check("street key stops at the suffix", p["street"] == ["lorain"], str(p))
    check("city and state", (p["city"], p["state"]) == ("Cleveland", "OH"), str(p))
    check("postal", p["postal"] == "44102", str(p))

    p = cr.parse_address("3200 N Water Street, Pittsburgh, PA 15203")
    check("leading direction skipped", p["street"] == ["water"], str(p))

    p = cr.parse_address("112 West 1st Ave, North Wildwood, NJ 08260")
    check("numbered street kept", p["street"] == ["1st"], str(p))

    p = cr.parse_address("1/141 Woolooware Rd Burraneer NSW 2230")
    check("unit/number takes the number", p["number"] == "141", str(p))
    check("AU postcode", p["postal"] == "2230", str(p))

    p = cr.parse_address("2424 Kalākaua Ave, Ste 220B, Honolulu, HI 96815")
    check("accent folded", p["street"] == ["kalakaua"], str(p))

    p = cr.parse_address("1 Broadway, New York, NY 10004")
    check("suffix-only street name", p["street"] == ["broadway"], str(p))

    p = cr.parse_address("100 First Ave SW, Rochester, MN 55902, United States")
    check("live task layout: country line dropped",
          (p["city"], p["state"], p["postal"]) == ("Rochester", "MN", "55902"), str(p))
    check("spelled ordinal becomes 1st", p["street"] == ["1st"], str(p))


def test_address_on_page() -> None:
    print("\naddress_on_page")
    p = cr.parse_address("2424 Kalākaua Ave, Ste 220B, Honolulu, HI 96815")
    lvl = cr.address_on_page("Visit us: 2424 Kalakaua Avenue, Honolulu", p)["level"]
    check("number+street across accents", lvl == "number+street", lvl)
    lvl = cr.address_on_page("Our shop on Kalakaua Avenue", p)["level"]
    check("street only", lvl == "street only", lvl)
    lvl = cr.address_on_page("Mail: PO Box 1, HI 96815", p)["level"]
    check("postal only", lvl == "postal only", lvl)
    lvl = cr.address_on_page("Call 24245 for details", p)["level"]
    check("number inside a longer number does not match", lvl == "none", lvl)

    p = cr.parse_address("100 First Ave SW, Rochester, MN 55902, United States")
    lvl = cr.address_on_page("Find us at 100 1st Ave SW, Rochester", p)["level"]
    check("First Ave on the listing matches 1st Ave on the page",
          lvl == "number+street", lvl)
    lvl = cr.address_on_page("Find us at 100 First Avenue Southwest", p)["level"]
    check("and the other way round", lvl == "number+street", lvl)

    p = cr.parse_address("112 West 1st Ave, North Wildwood, NJ 08260")
    lvl = cr.address_on_page("Lodge #1896, 109 W. 1st Avenue", p)["level"]
    check("nearby street number is street only, not a full match",
          lvl == "street only", lvl)


def test_names() -> None:
    print("\nname matching aids")
    check("generic elements dropped",
          cr.name_tokens("Cheung Hing Chinese Restaurant - Newark") ==
          ["cheung", "hing", "newark"], str(cr.name_tokens("Cheung Hing Chinese Restaurant - Newark")))
    check("an all-generic name keeps its words",
          cr.name_tokens("Coffee") == ["coffee"])
    n = cr.name_on_page("Welcome to Cheung Hing Kitchen", "Cheung Hing Chinese Restaurant")
    check("distinctive elements found", n["found"] == ["cheung", "hing"], str(n))
    check("exact name", cr.name_on_page("HEYTEA at 165 4th St", "Heytea")["exact"])


def test_dates() -> None:
    print("\ndates and the 3-month window")
    check("window from 15 Oct", cr.months_back(date(2026, 10, 15), 3) == date(2026, 7, 15))
    check("window clamps month end", cr.months_back(date(2026, 5, 31), 3) == date(2026, 2, 28))
    check("window crosses the year", cr.months_back(date(2026, 1, 10), 3) == date(2025, 10, 10))

    today = date(2026, 10, 15)
    body = ("Posted October 2, 2026 · menu from 3 March 2025 · event 2026-12-01 · "
            "reviewed 2 weeks ago · © 2019 · Summer 2026 hours from August 2026")
    ds = cr.find_dates(body, today)
    got = {(d["date"], d["precision"]) for d in ds}
    check("month-day-year", (date(2026, 10, 2), "day") in got, str(got))
    check("day-month-year", (date(2025, 3, 3), "day") in got, str(got))
    check("iso", (date(2026, 12, 1), "day") in got, str(got))
    check("relative", (date(2026, 10, 1), "relative") in got, str(got))
    check("month-year resolves to month end", (date(2026, 8, 31), "month") in got, str(got))
    check("no double count of 'October 2, 2026' as month-year",
          sum(1 for d in ds if d["date"].month == 10 and d["date"].year == 2026
              and d["precision"] == "month") == 0, str(got))

    s = cr.date_summary(ds, cr.months_back(today, 3), today)
    check("future date kept apart", [d["date"] for d in s["future"]] == [date(2026, 12, 1)])
    check("latest past date", s["latest"]["date"] == date(2026, 10, 2), str(s["latest"]))
    check("recent count", s["recent_count"] == 3, str(s["recent_count"]))


def test_wording() -> None:
    print("\nexplicit and implicit wording")
    kinds = {h["kind"] for h in cr.explicit_hits(
        "Big news! We've moved to 12 Oak St. Thank you for 20 years.")}
    check("moved and closed both caught", {"moved", "closed"} <= kinds, str(kinds))
    check("opening hours 'Closed' alone is not a hit",
          cr.explicit_hits("Mon 9-5 · Sun Closed") == [])
    imp = cr.implicit_hits("Site under construction. © 2015 Jeffrey's Toys",
                           date(2026, 10, 15))
    check("under construction flagged", any("under construction" in i for i in imp), str(imp))
    check("old copyright flagged", any("copyright 2015" in i for i in imp), str(imp))
    check("current copyright not flagged",
          cr.implicit_hits("© 2026 Exodus", date(2026, 10, 15)) == [])
    check("'coming soon' is not a dead-site hit",
          not any("coming soon" in i for i in cr.implicit_hits(
              "Grand opening coming soon!", date(2026, 10, 15))))
    check("'coming soon' is still a temporary lead",
          any(h["kind"] == "temporary" for h in cr.explicit_hits(
              "New store coming soon - opening on 1 December")))


def test_urls() -> None:
    print("\nURL handling")
    check("facebook is social", cr.kind_of("https://www.facebook.com/LaTaqSF") == "social")
    check("yelp is review", cr.kind_of("https://www.yelp.com/biz/x") == "review")
    check("registry", cr.kind_of("https://opencorporates.com/companies/x") == "registry")
    check("state registry", cr.kind_of("https://search.sunbiz.org/x") == "registry")
    check("EV exception stays registry", cr.kind_of("https://www.plugshare.com/location/1")
          == "registry")
    for agg in ("https://www.manta.com/c/x", "https://www.yellowpages.com/x",
                "https://www.bbb.org/us/x", "https://www.mapquest.com/x",
                "https://www.bizapedia.com/x", "https://www.dnb.com/x"):
        check(f"aggregator {cr.host(agg)}", cr.kind_of(agg) == "aggregator", cr.kind_of(agg))
    listed = ["https://www.ikessandwich.com/"]
    check("listed URL is official",
          cr.kind_of("https://www.ikessandwich.com/", listed) == "official")
    check("another page on the listed host is official",
          cr.kind_of("https://ikessandwich.com/contact", listed) == "official")
    check("unlisted own-looking site is not official",
          cr.kind_of("https://www.ikessandwich.com/") == "other")
    news = "https://www.sfchronicle.com/food/article/ikes-closes-123.php"
    check("unlisted news URL is not official", cr.kind_of(news, listed) == "other",
          cr.kind_of(news, listed))
    mall = "https://www.valleyplaza.com/directory/ikes"
    check("marked official URL is official",
          cr.kind_of(mall, listed + [mall]) == "official")
    check("marking a Facebook page keeps it social",
          cr.kind_of("https://facebook.com/ikes", ["https://facebook.com/ikes"]) == "social")
    check("marking one yelp page doesn't make all of yelp official",
          cr.kind_of("https://www.yelp.com/biz/other", ["https://www.yelp.com/biz/ikes"])
          == "review")
    unsure = "https://ikes-bakersfield.com/"
    check("wayback: candidate is uncertain, not official",
          cr.kind_of(unsure, listed, [unsure]) == "uncertain")
    check("host strips www", cr.host("https://www.hawaiian-quilts.com/a") == "hawaiian-quilts.com")

    p = cr.parse_address("2701 Ming Ave, Bakersfield, CA 93304")
    hi = cr.score_url("https://locations.ikessandwich.com/ca/bakersfield/", p)
    lo = cr.score_url("https://www.ikessandwich.com/menu", p)
    asset = cr.score_url("https://www.ikessandwich.com/contact/logo.png", p)
    check("city locator page scores high", hi >= 4, str(hi))
    check("menu page scores low", lo < 2, str(lo))
    check("assets score zero", asset == 0, str(asset))
    check("shopify pixel frames score zero", cr.score_url(
        "https://www.x.com/wpm@3698dd31/web-pixel-shopify-custom-pixel@0575/sandbox/"
        "modern/pages/contact-us", p) == 0)
    check("font folder under a location path scores zero", cr.score_url(
        "https://www.x.com/menu/location/bakersfield/fonts/Sign.woff/", p) == 0)
    roch = cr.parse_address("100 First Ave SW, Rochester, MN 55902, United States")
    check("blog post naming the city scores zero", cr.score_url(
        "https://www.eatnupa.com/blog/categories/eat-nupa-rochester", roch) == 0)
    check("hashtag page scores zero", cr.score_url(
        "https://www.eatnupa.com/blog/hashtags/EatNupaRochester", roch) == 0)
    check("contact page still scores", cr.score_url(
        "https://www.eatnupa.com/contact-us", roch) >= 2)
    check("geocode variant spells First as 1st",
          cr.address_variants("100 First Ave SW, Rochester, MN 55902")[-1]
          == "100 1st Ave SW, Rochester, MN 55902",
          str(cr.address_variants("100 First Ave SW, Rochester, MN 55902")))
    check("query string ignored", cr.score_url(
        "https://www.x.com/?___store=japanese", p) == 0)
    v = cr.address_variants("2424 Kalākaua Ave, Ste 220B, Honolulu, HI 96815")
    check("geocode variants drop the unit, then accents",
          v[1:] == ["2424 Kalākaua Ave, Honolulu, HI 96815",
                    "2424 Kalakaua Ave, Honolulu, HI 96815"], str(v))
    check("evidence slug for wayback",
          es.slug("https://web.archive.org/web/20190301000000/https://www.x.com/contact")
          .startswith("wayback-20190301-x-com-contact"),
          es.slug("https://web.archive.org/web/20190301000000/https://www.x.com/contact"))


def test_wayback_reading() -> None:
    print("\nWayback step reading")
    check("no official source",
          "Official Source Does Not Exist" in cr.wayback_reading([], [], False))
    check("address live on site",
          "Address on Official Source" in cr.wayback_reading(["number+street"], [], True))
    hit = [{"count_months": 5, "checked": [
        {"ts": "20190301000000", "url": "u", "level": "number+street"}]}]
    check("old capture lists it", "Permanently Closed" in cr.wayback_reading(["none"], hit, True))
    two = [{"count_months": 5, "checked": [
        {"ts": "20140918000000", "url": "late", "level": "number+street"},
        {"ts": "20010813000000", "url": "early", "level": "number+street"}]}]
    r = cr.wayback_reading(["none"], two, True)
    check("span runs first to last, links the latest",
          "13 Aug 2001 to 18 Sep 2014" in r and r.endswith("late"), r)
    same = [{"count_months": 1, "checked": [
        {"ts": "20211021014813", "url": "a", "level": "number+street"},
        {"ts": "20211021024923", "url": "b", "level": "number+street"}]}]
    r = cr.wayback_reading(["none"], same, True)
    check("same-day hits read as one capture",
          r.startswith("The capture of 21 Oct 2021 lists the address"), r)
    miss = [{"count_months": 5, "checked": [
        {"ts": "20190301000000", "url": "u", "level": "street only"}]}]
    check("captures without the address", "No Signal" in cr.wayback_reading(["none"], miss, True))
    walled = [{"count_months": 95, "checked": [
        {"ts": "20200805024835", "url": "contact", "level": "number+street"},
        {"ts": "20260609075744", "url": "home", "level": "none"}]}]
    r = cr.wayback_reading([], walled, True, live_read=False)
    check("unread live site is not claimed to lack the address",
          "live page doesn't" not in r and "couldn't be read" in r
          and "09 Jun 2026 capture doesn't list it" in r, r)
    none = [{"count_months": 0, "checked": []}]
    check("no captures", "Can't Verify" in cr.wayback_reading(["none"], none, True))

    w = {"count_months": 3, "checked": [
        {"ts": "20200101000000", "url": "cap", "level": "street only", "name": True}]}
    check("uncertain site: name in capture ties it to the POI",
          "may be the POI's own site" in cr.uncertain_reading(w), cr.uncertain_reading(w))
    w = {"count_months": 3, "checked": [
        {"ts": "20200101000000", "url": "cap", "level": "none", "name": False}]}
    check("uncertain site: no name or address → not official",
          "don't treat it as official" in cr.uncertain_reading(w))


def test_official_and_wayback_targets() -> None:
    print("\nofficial marking and Wayback targets")
    p0 = {"listed_url": "https://www.ikessandwich.com/",
          "official_urls": ["https://www.ikessandwich.com/",
                            "https://www.valleyplaza.com/directory/ikes"],
          "wayback_urls": ["https://ikes-bakersfield.com/"]}
    p1 = {"all_urls": ["https://www.ikessandwich.com/",
                       "https://www.sfchronicle.com/food/ikes-closes.php",
                       "https://www.manta.com/c/ikes",
                       "https://www.valleyplaza.com/directory/ikes",
                       "https://ikes-bakersfield.com/"]}
    official, uncertain = cr.wayback_targets(p0, p1)
    check("official targets: listed + marked only",
          official == ["https://www.ikessandwich.com/",
                       "https://www.valleyplaza.com/directory/ikes"], str(official))
    check("news and aggregator get no Wayback lookup",
          not any("sfchronicle" in u or "manta" in u for u in official + uncertain))
    check("wayback: candidate gets a lookup but is not official",
          uncertain == ["https://ikes-bakersfield.com/"]
          and "https://ikes-bakersfield.com/" not in official, str(uncertain))
    rows = [{"url": "https://www.sfchronicle.com/food/ikes-closes.php", "kind": "other",
             "usable": True, "address": {"level": "number+street"}}]
    live = [r["address"]["level"] for r in rows if r["kind"] == "official"]
    check("address on a news page doesn't give Address on Official Source",
          "Address on Official Source" not in cr.wayback_reading(live, [], False))


def test_loader() -> None:
    print("\nloader")
    with tempfile.TemporaryDirectory() as tmp:
        good = Path(tmp) / "t.md"
        good.write_text(
            "POI CLOSURES EVALUATION\n## Name: `Exodus Barbershop`\n"
            "## Address: `1275 W 9th Street, Cleveland, OH 44113`\n## URL: ``\n"
            "## Candidate URLs: `https://a.com https://b.com,https://c.com`\n"
            "## Rating date: `2024-03-15`\n", encoding="utf-8")
        t = cr.load_task(good)
        check("fields read", t["name"] == "Exodus Barbershop" and t["url"] is None, str(t))
        check("candidates split", t["candidate_urls"] ==
              ["https://a.com", "https://b.com", "https://c.com"], str(t["candidate_urls"]))
        p0 = cr.phase0(t)
        check("rating date sets the window", p0["cutoff"] == date(2023, 12, 15), str(p0["cutoff"]))
        check("nothing official unless marked", t["official_urls"] == [], str(t))

        marked = Path(tmp) / "m.md"
        marked.write_text(
            "POI CLOSURES EVALUATION\n## Name: `Exodus Barbershop`\n"
            "## Address: `1275 W 9th Street, Cleveland, OH 44113`\n"
            "## URL: `https://exodus.com`\n"
            "## Candidate URLs: `official:https://mall.com/dir/exodus "
            "wayback:https://old-exodus.com https://news.com/a`\n"
            "## Official URLs: `https://exodus.com/locations`\n", encoding="utf-8")
        t = cr.load_task(marked)
        check("prefixes stripped before fetching", t["candidate_urls"] ==
              ["https://mall.com/dir/exodus", "https://old-exodus.com",
               "https://news.com/a", "https://exodus.com/locations"],
              str(t["candidate_urls"]))
        check("official: prefix and Official URLs field both mark official",
              t["official_urls"] == ["https://exodus.com/locations",
                                     "https://mall.com/dir/exodus"], str(t["official_urls"]))
        check("wayback: prefix recorded", t["wayback_urls"] == ["https://old-exodus.com"])
        p0 = cr.phase0(t)
        check("listed URL joins the official set",
              p0["official_urls"][0] == "https://exodus.com", str(p0["official_urls"]))

        wrong = Path(tmp) / "w.md"
        wrong.write_text("POI EVALUATION\n## Name: `x`\n", encoding="utf-8")
        try:
            cr.load_task(wrong)
            check("other questionnaire refused", False)
        except ValueError:
            check("other questionnaire refused", True)

    template = cr.base.WORKSPACE / "TELUS-TASKS" / "task-templates" / "poi-closures.md"
    if template.exists():
        t = cr.load_task(template)
        check("blank template loads with empty fields",
              t["name"] is None and t["candidate_urls"] == [], str(t))


if __name__ == "__main__":
    test_parse_address()
    test_address_on_page()
    test_names()
    test_dates()
    test_wording()
    test_urls()
    test_wayback_reading()
    test_official_and_wayback_targets()
    test_loader()
    print(f"\n{'ALL PASSED' if not FAILED else f'{len(FAILED)} FAILED: {FAILED}'}")
    sys.exit(1 if FAILED else 0)
