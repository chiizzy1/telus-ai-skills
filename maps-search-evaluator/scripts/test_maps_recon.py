#!/usr/bin/env python3
"""
Regression tests for maps_recon.py — pure logic, no network, runs in milliseconds.

    python3 telus-ai-skills/maps-search-evaluator/scripts/test_maps_recon.py

Every case here is a bug that actually shipped. Two of them were caught only
because a task happened to exercise them:

  * phase4 keyed on the *note text* rather than the data, so a later reword of
    that note silently disabled the whole rebrand check.
  * the viewport fallback measured every swept candidate instead of the RETURNED
    results, so it never fired and the second sweep got rate-limited into a
    silent Nominatim fallback.

Later cases guard rules the guideline does not have, removed after an audit:
a 40 m "one multi-tenant building" pin verdict, a "corroborates Perfect" name
match, a 404 filed as positive closure evidence, and a refusal when the user
location is missing (the viewport is then the intent, p24-25).

Run this after any edit to maps_recon.py. It does not replace a live run; it
stops the logic from rotting between them.
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import maps_recon as m  # noqa: E402

FAILED: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if cond:
        print(f"  pass  {name}")
    else:
        FAILED.append(name)
        print(f"  FAIL  {name}  {detail}")


def page(d: Path, fname: str, url: str, status: str, automation: str,
         body: str, captcha: str = "False") -> Path:
    p = d / fname
    p.write_text(
        f"URL: {url}\nFinal URL: {url}\nStatus: {status}\nTitle: t\n"
        f"Captcha Detected: {captcha}\nBlock Detected: False\n"
        f"Automation Result: {automation}\n" + "=" * 80 + f"\n\n{body}\n",
        encoding="utf-8")
    return p


# --------------------------------------------------------------------------
# _read_page — "a file is not a fetch"
# --------------------------------------------------------------------------

def test_read_page(d: Path) -> None:
    print("\n_read_page")
    ok = m._read_page(page(d, "a.txt", "https://ok.test/", "200 - OK",
                           "accessible", "real extracted content here"))
    check("200 with body is usable", ok["usable"] and not ok["blocked"])

    wall = m._read_page(page(d, "b.txt", "https://yelp.test/", "403 - Forbidden",
                             "manual_review_needed", "Please enable JS", captcha="True"))
    check("403 bot wall is NOT usable", not wall["usable"] and wall["blocked"],
          "a captcha page still writes ~700 chars; non-empty is not evidence")

    empty = m._read_page(page(d, "c.txt", "https://js.test/", "200 - OK",
                              "manual_review_needed", "[No extractable content]"))
    check("200 with no extractable content is NOT usable", not empty["usable"])

    gone = m._read_page(page(d, "d.txt", "https://brand.test/store/1",
                             "404 - Not found", "likely_cu", "page not found"))
    check("404 is detected by code", gone["code"] == 404)


# --------------------------------------------------------------------------
# phase0 — location intent, the highest-leverage decision in the skill
# --------------------------------------------------------------------------

def test_phase0() -> None:
    print("\nphase0 — location intent")
    base = {"query": "coffee", "user": "40.0,-80.0", "viewport_age": "FRESH"}

    r = m.phase0({**base, "query": "coffee in Boise, ID",
                  "explicit_location": "Boise, ID", "intent_coords": "43.6,-116.2",
                  "user_in_viewport": True})
    check("explicit location wins over user AND viewport",
          r["columns_that_matter"] == "neither", r["columns_that_matter"])

    r = m.phase0({**base, "query": "coffee near me", "user_in_viewport": False})
    check("'near me' uses the user even on a FRESH viewport",
          r["intent"] == "user location")

    r = m.phase0({**base, "viewport_age": "STALE", "user_in_viewport": False})
    check("STALE viewport is ignored outright", r["intent"] == "user location")

    r = m.phase0({**base, "user_in_viewport": True})
    check("FRESH + user inside -> user location", r["intent"] == "user location")

    r = m.phase0({**base, "user_in_viewport": False, "viewport_coords": "41.0,-81.0"})
    check("FRESH + user outside -> viewport", r["intent"] == "the viewport")
    check("fallback is offered when intent is the viewport",
          r.get("viewport_fallback_available") is True)

    # p24-25: "When the user is missing, the viewport is the location intent", and
    # "Use the stale viewport as location intent when the user location is missing".
    # The old code refused here, claiming the intent resolved to the absent user.
    nouser = {"query": "coffee", "user": None, "viewport_coords": "41.0,-81.0"}
    r = m.phase0({**nouser, "viewport_age": "STALE"})
    check("STALE viewport + missing user -> viewport (p25)", r["intent"] == "the viewport",
          r["intent"])
    r = m.phase0({**nouser, "viewport_age": "FRESH", "user_in_viewport": None})
    check("FRESH viewport + missing user -> viewport, no Show All needed",
          r["intent"] == "the viewport", r["intent"])
    check("no user, so no secondary-intent fallback is offered",
          r.get("viewport_fallback_available") is False)

    with contextlib.redirect_stderr(io.StringIO()):
        for label, task in [
            ("refuses when user_in_viewport is unknown", {**base, "user_in_viewport": None}),
            ("refuses explicit location without intent_coords",
             {**base, "explicit_location": "Boise, ID", "user_in_viewport": True}),
            ("refuses missing user without viewport_coords",
             {"query": "coffee", "user": None, "viewport_age": "STALE"}),
            ("refuses an unrecognised viewport_age", {**base, "viewport_age": "OLD"}),
        ]:
            try:
                m.phase0(task)
                check(label, False, "did not refuse")
            except SystemExit as e:
                check(label, e.code == 2)


# --------------------------------------------------------------------------
# viewport fallback — must measure the RETURNED results, not swept candidates
# --------------------------------------------------------------------------

def test_viewport_fallback() -> None:
    print("\nviewport fallback")
    vp, far, near = (28.0, -82.8), (37.2, -77.4), (28.05, -82.85)
    check("results 1000+ km from the viewport trigger the fallback",
          m._km(vp, far) > m.VIEWPORT_FALLBACK_KM)
    check("results inside the viewport do NOT trigger it",
          m._km(vp, near) < m.VIEWPORT_FALLBACK_KM)

    def p0():
        return {"intent": "the viewport", "basis": "Rule 3.", "intent_coords": "28.0,-82.8",
                "user_coords": "37.0,-77.0", "columns_that_matter": "Distance to Viewport",
                "viewport_fallback_available": True}

    fired = m.apply_viewport_fallback(p0(), [{"coords": "37.2,-77.4"}])
    check("fallback switches ranking to the user", fired["intent_coords"] == "37.0,-77.0")
    check("fallback labels its km cut-off as working practice, not a guideline rule",
          "working practice" in fired["basis"] and "guideline gives no distance" in fired["basis"],
          fired["basis"])
    kept = m.apply_viewport_fallback(p0(), [{"coords": "28.05,-82.85"}])
    check("fallback does NOT fire when a returned result is near the viewport",
          kept["intent_coords"] == "28.0,-82.8")
    swept_only = m.apply_viewport_fallback(p0(), [{"coords": None}])
    check("fallback ignores results without coordinates",
          swept_only["intent_coords"] == "28.0,-82.8")


# --------------------------------------------------------------------------
# pin_note — Phase 2 reports facts, never a pin verdict
# --------------------------------------------------------------------------

VERDICT_WORDS = ("multi-tenant", "wrong unit", "corroborates", "Perfect", "Next Door",
                 "Approximate", "consistent with")


def test_pin_note() -> None:
    print("\npin_note — facts only")
    # The removed rule: <= 40 m from the claimed address produced "consistent with one
    # multi-tenant building. Do not read this as the wrong unit".
    close = m.pin_note({"name": "Angel Hands Massage", "pin_to_claimed_m": 12,
                        "reverse": "BitBranding, 550, South Watters Road, Allen, Texas"})
    for w in VERDICT_WORDS:
        check(f"12 m from the claimed address: no {w!r} in the note", w not in close, close)
    check("the distance is still reported as a fact", "12 m" in close, close)
    check("the reverse-geocode is still reported as a fact", "BitBranding" in close, close)

    # The removed rule: first word of the name in the reverse string -> "corroborates Perfect".
    itself = m.pin_note({"name": "IHOP", "pin_to_claimed_m": 3,
                         "reverse": "IHOP, 2190, Walker Lake Road, Ontario, Ohio"})
    for w in VERDICT_WORDS:
        check(f"reverse naming the result: no {w!r} in the note", w not in itself, itself)

    far = m.pin_note({"name": "X", "pin_to_claimed_m": 900,
                      "reverse": "Other Shop, 12, Main St"})
    check("a large distance is not turned into a verdict either",
          not any(w in far for w in VERDICT_WORDS) and "DIFFERENT FEATURE" not in far, far)

    failed = m.pin_note({"name": "X", "reverse": None})
    check("failed reverse lookup points to the frames", "frames" in failed, failed)

    note = m.PIN_FACTS_NOTE
    check("facts note says the rating comes from the most generous TryRating layer (p125)",
          "more generous" in note and "p125" in note, note)
    check("facts note says pins are rated independently of the address (p115)",
          "independently of the address" in note and "p115" in note, note)
    check("facts note keeps the back-office exception (p231)", "p231" in note, note)
    # The guideline's own pin figures must not be dropped by the "distance never
    # decides" line (the p234 ~500 m loss was this kind of omission).
    check("facts note carries the 50 m coordinate/'my location' circle (p263-264)",
          "50 m" in note and "p263-264" in note, note)
    check("facts note carries the 50 m transit figure (p168-178)",
          "transit" in note and "p168-178" in note, note)


# --------------------------------------------------------------------------
# query_point / COORD_PIN_RULE — the p263-264 50 m pin circle
# --------------------------------------------------------------------------

def test_query_point() -> None:
    print("\nquery_point — coordinate and 'my location' queries (p263-264)")
    qp = m.query_point({"query": "38.764, -117.4041"})
    check("a coordinate query is drawn around the queried coordinates",
          qp is not None and qp["basis"] == "the queried coordinates"
          and qp["coords"] == "38.764,-117.4041", str(qp))
    qp = m.query_point({"query": "[38.764,-117.4041]"})
    check("bracketed coordinates are recognised", qp is not None, str(qp))
    for q in ("my location", "current location", "where I am"):
        qp = m.query_point({"query": q, "user": "37.35,-121.95"})
        check(f"{q!r} is drawn around the user location",
              qp is not None and qp["coords"] == "37.35,-121.95"
              and qp["basis"] == "the user location", str(qp))
    qp = m.query_point({"query": "my location"})
    check("'my location' with no user says the user is missing",
          qp is not None and qp["coords"] is None and "MISSING" in qp["basis"], str(qp))
    for q in ("pizza", "154 orchard st", "pizza near me", "route 66"):
        check(f"{q!r} is not a coordinate query", m.query_point({"query": q}) is None)

    check("the rule keeps the guideline's 50 m figure", m.COORD_PIN_RADIUS_M == 50)
    rule = m.COORD_PIN_RULE
    check("the rule quotes Perfect inside / Wrong outside",
          "Rate any pin inside the circle Perfect and any pin outside the circle Wrong"
          in rule, rule)
    check("the rule scopes the 100 m fallback to which result is accepted",
          "100 m" in rule and "will be accepted" in rule, rule)

    # phase2 measures from the queried point without a network when the result row
    # has no reverse lookup to do (coords missing is handled before any fetch).
    rows = m.phase2([{"n": 1, "name": "X", "address": None}],
                    {"coords": "38.764,-117.4041", "basis": "the queried coordinates"})
    check("a row without pin coordinates gets no query-point distance",
          "pin_to_query_point_m" not in rows[0], str(rows[0]))

    near = m.pin_note({"reverse": "Shop, 1, Main St", "pin_to_query_point_m": 31,
                       "query_point_basis": "the queried coordinates"})
    check("pin_note reports the distance from the queried point as a fact",
          "31 m from the queried coordinates" in near and "50 m" in near, near)
    for w in VERDICT_WORDS:
        check(f"query-point note: no {w!r} verdict", w not in near, near)


# --------------------------------------------------------------------------
# category_note — the p234 rule beside a distance-sorted table
# --------------------------------------------------------------------------

def test_category_note() -> None:
    print("\ncategory_note — p234 next to the ranking")
    cat = m.category_note({"query_type": "category"})
    check("category query prints the p234 rule",
          cat is not None and "not demoted for distance simply because there is something "
          "closer" in cat and "significant increases in distance" in cat, str(cat))
    check("category rule says prominence outweighs distance",
          cat is not None and "prominence more weight than distance" in cat, str(cat))
    unknown = m.category_note({})
    check("unknown query type prints the rule conditionally",
          unknown is not None and unknown.startswith("If this is a category query"),
          str(unknown))
    check("a non-category query type prints nothing",
          m.category_note({"query_type": "chain"}) is None)


# --------------------------------------------------------------------------
# phase4 — closure signals. False positives are worse than misses here:
# the checkbox gates all three data dimensions.
# --------------------------------------------------------------------------

def test_term_pattern() -> None:
    print("\n_term_pattern — sweep term collisions")
    import re as _re
    spa = m._term_pattern("spa")
    check("short term is boundary-anchored", spa != "spa", spa)
    check("anchored 'spa' still matches 'Season Spa'",
          bool(_re.search(spa, "Season Spa", _re.I)))
    for bad in ("Kate Spade New York", "Spanish Moss Drive"):
        check(f"anchored 'spa' does NOT match {bad!r}",
              not _re.search(spa, bad, _re.I),
              "bare 'spa' matched these and 504'd the server")

    mas = m._term_pattern("massage")
    check("long term stays unanchored", mas == "massage")
    check("unanchored 'massage' still matches plurals",
          bool(_re.search(mas, "Massages by Anna", _re.I)),
          "anchoring long terms would break plurals")

    check("quotes and backslashes are stripped",
          '"' not in m._term_pattern('sp"a') and "\\" not in m._term_pattern("sp\\a"))


def test_phase4(d: Path) -> None:
    print("\nphase4 — closure signals")

    successor = [{"n": 1, "name": "Beaunuts", "claimed": "404 N Sycamore St",
                  "reverse": "Comeback Burger & Fries, 404, North Sycamore Street, "
                             "Petersburg, Virginia"}]
    r = m.phase4([], {}, successor)
    check("successor tenant at the same number FIRES", len(r["closed_signals"]) == 1)

    bare = [{"n": 3, "name": "Cakes and Moore Bakery", "claimed": "2112 Boulevard",
             "reverse": "2112, Boulevard, Woodlawn, Colonial Heights, Virginia"}]
    check("bare address node does NOT fire",
          len(m.phase4([], {}, bare)["closed_signals"]) == 0,
          "a numeric first component is an address, not a business")

    itself = [{"n": 2, "name": "IHOP", "claimed": "2190 Walker Lake Rd",
               "reverse": "IHOP, 2190, Walker Lake Road, Ontario, Ohio"}]
    check("reverse naming the result itself does NOT fire",
          len(m.phase4([], {}, itself)["closed_signals"]) == 0)

    # Co-tenant: a different business at the address, but the result's own page
    # was read and names it. Angel Hands shares 550 S Watters Rd with BitBranding.
    cot = [{"n": 3, "name": "Angel Hands Massage", "claimed": "550 S Watters Rd",
            "reverse": "BitBranding, 550, South Watters Road, Allen, Texas"}]
    live = [page(d, "live.txt", "https://angelhands.test/", "200 - OK", "accessible",
                 "Angel Hands Massage — Swedish, Lomi Lomi, open daily 9-7")]
    check("co-tenant is SUPPRESSED when the result's own page was read",
          len(m.phase4(live, {}, cot)["closed_signals"]) == 0,
          "false closure gates 3 data dimensions — suppression matters more than firing")
    check("same co-tenant FIRES when nothing was read",
          len(m.phase4([], {}, cot)["closed_signals"]) == 1,
          "unread is not the same as alive")

    # A 404 used to be filed as "positive evidence of closure". A guessed or moved URL
    # 404s too, and p31 needs evidence the business is no longer operational.
    p404 = [page(d, "gone.txt", "https://brand.test/store/1535", "404 - Not found",
                 "likely_cu", "not found")]
    r = m.phase4(p404, {"https://brand.test/store/1535": "#3 Store"}, [])
    check("404 does NOT fire a closure signal", len(r["closed_signals"]) == 0,
          "a 404 on a guessed URL proves nothing (p31)")
    check("404 is listed as page-not-found instead", len(r.get("not_found", [])) == 1)
    check("404 entry is attributed to its result",
          r.get("not_found") and r["not_found"][0].get("owner") == "#3 Store")
    check("404 entry says it is not closure evidence",
          r.get("not_found") and "proves nothing" in r["not_found"][0]["context"]
          and "p31" in r["not_found"][0]["context"])
    check("404 page is not counted as scanned", r["scanned"] == [])

    body = [page(d, "closed.txt", "https://x.test/", "200 - OK", "accessible",
                 "Yelpers report this location has closed. Find a similar spot.")]
    check("closure phrase in body FIRES", len(m.phase4(body, {}, [])["closed_signals"]) == 1)

    hours = [page(d, "hours.txt", "https://y.test/", "200 - OK", "accessible",
                  "Mon 9-5 Tue 9-5 Sun Closed")]
    check("'Closed' in an opening-hours table does NOT fire",
          len(m.phase4(hours, {}, [])["closed_signals"]) == 0,
          "bare 'closed' must never match")


def test_phase3_candidates() -> None:
    print("phase3 keeps other branches of a returned chain")
    results = [{"n": 1, "name": "Starbucks", "coords": "37.7900,-122.4200"}]
    check("same name, same spot is the returned result",
          m._is_returned("Starbucks", 37.79001, -122.42001, results))
    check("same name, a branch elsewhere is not the returned result",
          not m._is_returned("Starbucks", 37.7600, -122.4400, results))
    check("different name at the same spot is not the returned result",
          not m._is_returned("Peet's Coffee", 37.79001, -122.42001, results))
    check("a returned name longer than the candidate's still matches",
          m._is_returned("Kate Spade", 40.0, -73.0,
                         [{"name": "Kate Spade New York", "coords": "40.0,-73.0"}]))
    check("a candidate name longer than the returned one still matches",
          m._is_returned("Kate Spade New York", 40.0, -73.0,
                         [{"name": "Kate Spade", "coords": "40.0,-73.0"}]))
    check("a result with no pin can't hide a candidate",
          not m._is_returned("Green Tara Yoga Studio", 41.5, -81.57,
                             [{"name": "I couldn't find any places matching "
                                       "'green tara yoga studio'"}]))
    check("a blank candidate name matches nothing",
          not m._is_returned("", 37.79, -122.42, results))

    real_overpass = m._overpass
    m._overpass = lambda *a, **k: [
        {"lat": "37.79001", "lon": "-122.42001", "name": "Starbucks", "addr": "", "hours": ""},
        {"lat": "37.7600", "lon": "-122.4400", "name": "Starbucks", "addr": "", "hours": ""},
    ]
    try:
        out = m.phase3({"results": results}, "37.7600,-122.4400", ["Starbucks"])
    finally:
        m._overpass = real_overpass
    labels = [r.get("label", "") for r in out["ranked"]]
    check("ranking lists the returned branch and the closer one, with no duplicate",
          len(labels) == 2 and "not returned" in labels[0] and "RETURNED" in labels[1], str(labels))


def test_phase1_refusal() -> None:
    print("\nphase1 — refusal wording")
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        try:
            m.phase1({"query": "q", "results": [{"n": 1, "name": "Shop", "type": "BUSINESS"}]},
                     "test-run", True)
            check("refuses a business result with no url", False, "did not refuse")
        except SystemExit as e:
            check("refuses a business result with no url", e.code == 2)
    msg = err.getvalue()
    check("refusal says a guessed URL that 404s proves nothing",
          "proves nothing" in msg and "Do not build a URL from a pattern" in msg
          and "p31" in msg, msg)
    check("refusal no longer calls locator absence or a 404 closure evidence",
          "positive evidence" not in msg and "drops a closed store" not in msg, msg)


def test_report(d: Path) -> None:
    print("\nwrite_report — what the bundle tells the rater")
    p0 = {"intent": "user location", "basis": "Rule 3.", "columns_that_matter": "Distance to User"}
    p2 = [{"n": 1, "name": "Angel Hands Massage", "claimed": "550 S Watters Rd",
           "reverse": "BitBranding, 550, South Watters Road", "delta_m": 4,
           "pin_to_claimed_m": 12,
           "note": m.pin_note({"reverse": "BitBranding, 550, South Watters Road",
                               "pin_to_claimed_m": 12})}]
    p3 = {"ranked": [{"label": "RETURNED #1 Angel Hands Massage", "km": 1.0,
                      "km_text": "1.0 km"}], "candidates_found": 1}
    p1 = {"ran": True, "urls": ["https://brand.test/store/1"]}
    p4 = {"scanned": [], "closed_signals": [], "temporary_signals": [],
          "not_found": [{"url": "https://brand.test/store/1", "owner": "#1 Angel Hands Massage",
                         "context": "x"}]}
    out = m.write_report(d, "run", {"query": "massage", "query_type": "category"},
                         p0, p2, p3, p1, p4).read_text(encoding="utf-8")
    check("report states Phase 2 is facts only, rated on the most generous layer",
          "facts only" in out and m.PIN_FACTS_NOTE in out)
    check("report prints the p234 rule beside the category ranking",
          "not demoted for distance simply because there is something closer" in out)
    check("report lists 404s as not closure evidence",
          "Pages that returned 404 (not closure evidence)" in out)
    check("report no longer calls locator absence a closure signal",
          "Absence from a chain locator is a closure signal" not in out)
    for w in ("multi-tenant", "corroborates", "positive evidence of closure"):
        check(f"report carries no {w!r} claim", w not in out)
    check("report sends rooftop-vs-parcel to the TryRating layers (p125)",
          "more generous to the pin (p125)" in out)
    check("no coordinate query: the p263-264 rule is not printed",
          m.COORD_PIN_RULE not in out)

    p2c = [{"n": 1, "name": "United Furniture Club", "claimed": "3503 El Camino Real",
            "reverse": "Shop, 3495, El Camino Real", "delta_m": 3,
            "pin_to_query_point_m": 20, "query_point_basis": "the queried coordinates",
            "note": "x"}]
    outc = m.write_report(d, "run2", {"query": "37.35, -121.99"}, p0, p2c, p3, p1, p4
                          ).read_text(encoding="utf-8")
    check("coordinate query: the report prints the p263-264 rule",
          m.COORD_PIN_RULE in outc)
    check("coordinate query: the report prints the distance from the queried point",
          "**20 m** from the queried coordinates" in outc, outc)


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        test_read_page(d)
        test_phase0()
        test_viewport_fallback()
        test_term_pattern()
        test_pin_note()
        test_query_point()
        test_category_note()
        test_phase3_candidates()
        test_phase1_refusal()
        test_phase4(d)
        test_report(d)
    print(f"\n{'FAILED: ' + ', '.join(FAILED) if FAILED else 'all checks passed'}")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
