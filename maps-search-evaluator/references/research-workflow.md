# Research Workflow

The **executable order of operations** for a Maps task. `rating-contract.md` decides which label you may use and `research-evidence.md` decides what counts as proof; this file decides **what to run, in what order, and what to do when a source blocks you**.

> **Run `scripts/maps_recon.py` first — it executes Phases 0–3 in one command** and writes an evidence bundle with a RUN ID that your output must quote. See SKILL.md, *Mandatory Recon Gate*. This file is the manual fallback and the reference for interpreting what the script reports: the fallback ladder for blocked sources, how to read a reverse-geocode result, and what no tool can settle.

Run the phases in order. Each one says what it settles and what it cannot settle. Skipping a phase is allowed only when the phase has nothing to act on (no pins shown, no business results), and the omission is stated in the output.

All commands are written to run from the **workspace root** (the folder containing `telus-ai-skills/` and `TELUS-TASKS/`).

## Contents

- [How the phases follow the guideline's workflow](#how-the-phases-follow-the-guidelines-workflow)
- [Phase 0 — The location-intent gate](#phase-0--the-location-intent-gate)
- [Phase 1 — Batch the page fetches](#phase-1--batch-the-page-fetches)
- [Phase 2 — Reverse-geocode every pin](#phase-2--reverse-geocode-every-pin)
- [Phase 3 — Build the candidate set and rank it](#phase-3--build-the-candidate-set-and-rank-it)
- [Phase 4 — Confirm real-world state](#phase-4--confirm-real-world-state)
- [The fallback ladder](#the-fallback-ladder)
- [Batch your own lookups](#batch-your-own-lookups--one-round-trip-not-six)
- [What no tool can settle](#what-no-tool-can-settle)

---

## How the phases follow the guideline's workflow

The guideline's 1.2 Rating Workflow (p11–12) has three steps, all completed before you assign a rating: **Understand User Intent → Establish Relevance → Check Data Accuracy** (Name, Address and Pin). Each drop-down is rated independently. Relevance is rated on whether the result fits the query intent, "even if the result is closed or does not exist or has incorrect Name, Address, or Pin data" (p11). A Search Relevance task stops after relevance.

2.1.1 Research Expectation (p22) says how to research:

- Use a search engine to investigate and understand the query intent.
- Use official resources, such as businesses' official websites, national postal service websites and government websites, whenever possible.
- Use your own local knowledge.
- Use the information provided in the rating interface.

The phases below are numbered in the order the tools run. They gather evidence; the ratings are then decided in the guideline's order. The rating interface (p13) puts the two result-level checkboxes between the query-level question and relevance:

| Guideline step | Evidence comes from | Decide |
|---|---|---|
| 1. Understand user intent (§2, p18–24) | Phase 0 | The navigational question, once per query (§3, p25) |
| Result-level checks (§4, p25–32) | Phases 1 and 4 | Unexpected language, then Closed/Does not exist |
| 2. Establish relevance (§5) | Phase 3, after Phase 4 has confirmed which candidates are open | Relevance and its demotion checkboxes |
| 3. Check data accuracy (§6–9), Search 2.0 only | Phase 1 for name, category and address; Phase 2 for pins | Name and Category, Address, Pin, each on its own evidence |

## Phase 0 — The location-intent gate

**No tool for the location intent. Do this before touching anything else,** and write the conclusion into the output header. It decides which distance column in the result card means anything — and frequently the answer is *neither*.

**First understand the query** (§2.1, p18; 2.1.1, p22). Read obvious misspellings as the intended term. Use a search engine when the query has more than one plausible reading or you don't know what it names. Research or translate a foreign-language query rather than releasing it (p18). A query with no maps intent, such as weather, "time in" or a mainly online brand, gets every result rated Bad (p22).

Then work the location-intent overrides top-down and **stop at the first match**:

| # | Condition | Location intent | Consequence |
|---|---|---|---|
| 1 | Query states a location: a locality, region, country, postal code or neighbourhood, or a business/chain/category **plus** a street or address modifier (`[tacodeli burnet rd]`, §10.6.3, p219) | **The stated location** (§2.3.1, p24; §10.1, p179; §10.6.3, p219) | Ignore user location **and** viewport entirely. Both distance columns are noise. |
| 2 | Query says "near me" / "nearby" / "nearest", or is `[my location]` | **User location** (p24) | Ignore the viewport even when it is FRESH. |
| 3 | Otherwise. This includes a query that **is only** a street name, a partial address, or a street address with no locality: `[479 margarita ave]` (p24), `[154 orchard st]` (§10.2, p194), `[Wartestraße]` (§5.8, p46) | **Implicit.** Apply the decision table in `user-intent.md` (p24–25) | Fresh + user inside → user location. Fresh + user outside → viewport. Stale → user location. |

Row 1 is the single highest-leverage line in this skill. A query like `[loves travel stop Boise, ID]`, `[food Tulsa, OK]` or `[Chevron 225 Langley Drive Lawrenceville GA]` fixes its own intent. "When there is an explicit location mentioned in the query, you can ignore the user and viewport locations" (§2.3.1, p24), so demoting such a result because it sits far from the user is a wrong rating.

Row 3 catches the street-only queries that look explicit and aren't. The user's area decides which `[479 margarita ave]` is meant, and distances are measured from there.

The rest of the implicit table (p24–25, p41), so the rare inputs are not guessed:

- **Fresh, user inside:** user location. Results inside the viewport "cannot be rated Bad because of distance alone" (p24), that is, "cannot be demoted by 3 (to Bad) for distance alone" (p41).
- **Fresh, user outside:** the viewport. "Any results within the fresh viewport receive No demotion for distance" (p41). "If no results can be found in or near the viewport, use the user location as a secondary location intent" (p41).
- **Fresh, user missing:** the viewport (p25).
- **Stale:** the user location, inside or outside. Stale with the user missing → the stale viewport (p25, p41).
- **Viewport age missing:** treat the viewport as fresh (p25).
- **Viewport missing entirely:** the user location. Both missing → "the test locale becomes the location intent with a strong focus on prominent results" (p25).

Row 3 needs the **Show All** screenshot to settle user-inside-vs-outside. The device icon marks the viewport's centre, never the user — do not read it as the user. Ask for Show All rather than inferring, because inside-vs-outside inverts the outcome.

A chain or category query's location modifier can also be a street or a POI: `[tacodeli burnet rd]` (§10.6.3.2, p229), `[Aeropuerto barcelona gasolinera]` (§10.7.6, p242). Results within the modifier get the highest initial rating, and user and viewport are disregarded. Working practice: when the modifier is a street with no locality, use the user location and viewport only to work out which street is meant, then measure from that street.

Record the conclusion as one line before rating anything:

> `Location Intent: <conclusion> — <why>. Distance columns that matter: <User | Viewport | neither>.`

## Phase 1 — Batch the page fetches

One parallel run, before reading anything. Never fetch pages one at a time.

```bash
python3 telus-ai-skills/tools/check_urls.py \
  --query "<the map query>" \
  --run-id "maps-<slug>-<YYYYMMDD>" \
  --workers 8 \
  <url1> <url2> <url3> ...
```

What to put in the batch, in this order of preference:

1. Every result pop-up URL the task provides.
2. Where a pop-up has no URL — the chain's **official store locator page** for that branch, guessed from its URL pattern (`local.safeway.com/safeway/<st>/<city>/<street>.html`, `stores.victoriassecret.com/us/<st>/<city>/`, `loves.com/locations/<st>/<city>/…`). A guess that works gives you the official page. A **404 on a guessed URL is not evidence of closure**, because the guess may simply be wrong. Search for the branch page instead.
3. A search-engine URL per unidentified business, to discover the official site. A results page is a locator only. Open what it points to.

Then **read the saved `.txt` files**, not the status codes:

```bash
ls TELUS-TASKS/url_content/<run-id>/
sed -n '22,80p' TELUS-TASKS/url_content/<run-id>/0N_<host>.txt
```

A `200` on a locator that no longer lists the branch is a reason to look further, not closure evidence: look for the business's own announcement, a news report or recent street imagery (p31). A `200` on a parked domain is evidence of nothing — one Willard coffee shop's apparent official domain now serves gambling spam, and an agent cited it as confirming the menu.

> **Gotcha:** if the run folder already exists, `check_urls.py` writes to `<run-id>-NNNNNN` instead. Never create the folder first, and check for a renamed sibling before concluding a fetch produced nothing.

**Settles:** official name, official address and official category. It settles existence and closure only when a page you read says so.
**Cannot settle:** pin placement, distance, anything about an address-type result.

## Phase 2 — Reverse-geocode every pin

Run once per result pin. Space the calls ~1s apart and send a User-Agent — the service is free and rate-limited.

```bash
curl -s -A "telus-eval/1.0" \
  "https://nominatim.openstreetmap.org/reverse?lat=<LAT>&lon=<LNG>&format=json&zoom=18" \
  | python3 -c "import sys,json;d=json.load(sys.stdin);print(d.get('display_name'))"
```

Also geocode the **claimed** address forward, so you can compare the two:

```bash
curl -s -A "telus-eval/1.0" \
  "https://nominatim.openstreetmap.org/search?q=<urlencoded+address>&format=json&limit=3" \
  | python3 -c "import sys,json;[print(r['lat'],r['lon'],'|',r['display_name']) for r in json.load(sys.stdin)]"
```

**Settles:** which parcel, building or POI the pin actually sits on; disputes over locality and postal code; whether pin and claimed address agree. When research found a different real address, measure the pin against that too. Pins are rated on where the result really is, independently of the displayed address (p115).

**Read the output as a lead, not a verdict.** It returns the nearest addressable feature, not a building footprint, so treat these patterns carefully:

| Pattern | What it usually means |
|---|---|
| Returns the result's own name at the result's address | Strong corroboration → `Perfect` is well supported |
| Returns a **neighbouring business** | Investigate whether they share one building before concluding `Next Door` — inside a shared space `Next Door` does not exist at all |
| Returns a **different locality or postcode** | Check the postal city against the official source before demoting; rural ZIPs routinely span several communities |
| Returns only a street name | The dataset has no address point there; fall back to the screenshot |

**Cannot settle:** rooftop-vs-parcel. That is decided on the supplied frames, per `pin-accuracy.md`, using whichever TryRating layer is more generous to the pin, satellite/hybrid or vector (p125).

## Phase 3 — Build the candidate set and rank it

The demotion trigger for queries with many possible results is *"other results that satisfy the query and provide the same or similar service are closer"* (5.6, p42) — judged against **all real-world candidates, not the returned set** (§5, p32). This phase produces that set. It is what catches a better result the task failed to return.

Find candidates inside a box around the location intent:

```bash
curl -s -A "telus-eval/1.0" \
  "https://nominatim.openstreetmap.org/search?q=<Brand+or+Category>&format=json&limit=20&viewbox=<W>,<N>,<E>,<S>&bounded=1" \
  | python3 -c "import sys,json;[print(r['lat'],r['lon'],'|',r['display_name'][:70]) for r in json.load(sys.stdin)]"
```

**OSM chain coverage is patchy — always cross-check against the brand's official locator** before concluding a location does or does not exist. OSM listing three Victoria's Secret stores in Wisconsin when the official directory lists nine is typical.

Then rank everything, returned and un-returned, from the location intent:

```bash
cat > /tmp/pairs.txt <<'EOF'
intent->R1 <name>: <INTENT_LAT>,<INTENT_LNG> <R1_LAT>,<R1_LNG>
intent->R2 <name>: <INTENT_LAT>,<INTENT_LNG> <R2_LAT>,<R2_LNG>
intent->X <name> (NOT RETURNED): <INTENT_LAT>,<INTENT_LNG> <X_LAT>,<X_LNG>
EOF
python3 telus-ai-skills/tools/maps_distance.py --batch /tmp/pairs.txt
```

Sanity check: the computed distances should reproduce the card's `Distance to User` values. When they do, the pin coordinates are confirmed. When they don't, something is misread — recheck before rating.

Present the ranking as a table in the output, marking which candidates were **not returned**. Then apply the rule for the query family:

- **Chain, business, address and other non-category queries** (5.6, p42; 10.6.2, p215):
  - A closer satisfying candidate exists → demote the returned ones.
  - The result **is** the closest that exists → **do not demote for distance at all**, however far it is.
  - Chain density sets the radius: "The more locations the chain business has in the area, the closer the results should be in order to be considered relevant. The fewer locations the chain business has in the area, the more you can widen the distance for relevant results" (p216). For each branch, check the chain's official site that it "actually exists at the address listed in the result" (p216).
  - Implicit partial address (§10.2, p194): an exact match very close to the user, or inside a fresh viewport, is eligible for Navigational "unless other addresses that satisfy the user intent are also very close". Farther matches "can be rated as high as Good (Distance/Prominence)". Results "that are too far away will be rated Bad (Distance/Prominence)". With no match anywhere near, "the closest address is rated without demotion" (p198).
- **Location modifier in the query** (§10.6.3, p219–230; §10.7.6, p242). Measure from the modifier, never from the user or viewport.
  - Inside a **general** modifier (locality, postal code): one result → Navigational; more than one → all Excellent (p220).
  - Outside it: none inside → "Ratings may range from Excellent to Bad"; few inside → "from Good to Bad"; many inside → Bad (p220–221). `[Starbucks san francisco]` → Emeryville, Daly City, Pacifica all Bad (p223–224). `[Aldi waco tx]`, very few Aldis → Temple Good (-2 from Navigational), Corsicana Acceptable (-3) (p226–227).
  - **Specific** modifier (street, full address, or a POI such as `[university of kentucky starbucks]`): none on it → treat it as general and demote by distance to it; one → Navigational; more → all Excellent (p227–228). Anything not on it is Bad (User Intent) (p228, p230).
- **Category queries** (10.7, p234) are "not demoted for distance simply because there is something closer (in the result set or in real life)". Group the candidates by significant increases in distance and demote by group. Prominence weighs more than distance. The guideline's own scale:
  - **Dense area** (p234, the purple-dot illustration with concentric "Demote by 1 / 2 / 3" rings): "demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away) due to the high number of possible results. This distance will vary depending on how many or few results are available in a given area."
  - **`[pizza]`, Campbell, user inside fresh viewport** (p236): Domino's "at about 1 km away … among the closest results" → Excellent, "other results in the same general range would also receive this rating"; Luigi's, significantly farther → Good; Pizza My Dear, "over 4km away" → Acceptable, "demoted -2 for distance".
  - **`[guns]`, user outside fresh viewport** (p237–238): inside or very close to the viewport → Excellent; significantly farther in a more rural area → Good.
  - **`[bicycle path]`, fewer possible results** (p239–240): Excellent for the group "within 13km"; about 25 km → Good (-1); about 30 km → Acceptable (-2).
  - Secondary intent is -1 (initial Good) and unlikely intent -2 (initial Acceptable) on top of any distance demotion (p234).

Either way, no result inside a fresh viewport is demoted to Bad for distance alone (p41, p234). With the user outside a fresh viewport, results inside it get no distance demotion at all (p41).

**Only open, existing candidates count** (5.6). "Do not demote a result for distance when … Other, closer results are found to be closed or non-existent" (p42). A closed branch never demotes anything, which makes Phase 4 a prerequisite for trusting this ranking. The same holds for a returned result whose name is `Incorrect` because its data belongs to another business: "When rating other results, treat this one as closed/does not exist and don't demote the relevance of other, more distant, results" (Santa's Professional Dog Grooming, p270).

## Phase 4 — Confirm real-world state

Run for every business/POI result, whatever the `Status` field says — blank status is not evidence of trading.

Tick `Business/POI is closed or does not exist` "only if there is evidence to prove the business indicated in the result is no longer operational" (p31).

| Evidence **for** closure | Evidence **against** | **Not** evidence either way |
|---|---|---|
| The business's own announcement, on its site or claimed social account | Current hours on the official page | A 404 on a URL you guessed |
| A primary publication reporting the closure | A current listing in the official directory | A branch missing from a chain locator |
| Recent street imagery showing the unit vacant or occupied by another business | Recent posts on a claimed social account | Aggregator and directory listings |
| Recent reviews on a crowdsourced review site reporting the closure | Live booking or ordering links | Search snippets, and a site that blocked the fetch |

The two evidence columns are working practice; the guideline asks only for evidence that the business is no longer operational. Aggregator and directory listings **persist for years after a store closes**, so they prove neither closure nor existence. Confirm against the operator's own source before letting a listing affect a distance ranking.

When research can't decide for lack of resources, assume the business could exist and rate Name, Address and Pin `Can't Verify`, unless there is an obvious data issue such as a missing mandatory address component or a pin in the ocean (p31). When everything but the name points to a real business at that spot, it is a data fault, Name `Incorrect`, not a closure (The Lot Bar, p268; Santa's Professional Dog Grooming, p270).

Use all the information the task gives, including the unrated URL and phone number, to work out what the result is (p265; never call a business). The guideline's §10.10 outcomes:

| What research finds | Outcome | Example |
|---|---|---|
| A business with the result's name and phone exists in the immediate surrounding area at another address | Not closed. Name `Correct`, Address `Incorrect` (Street Number and Street Name) | Caribou Coffee (p266); Pottery Barn (p267) |
| Everything but the name points to another business at that address, and the named business isn't nearby | Not closed. Name `Incorrect` (Name Issue), Address `Correct`, Pin `Perfect` | The Lot Bar (p267–268); Santa's Professional Dog Grooming (p269–270) |
| The information "does not overwhelmingly point" to the named business there, and no such business is in the area | Box ticked, relevance as if open | Holiday Inn (p268) |
| Name and URL point to one business, address and phone to another, with "no clear consensus" | Box ticked | Shell/Mobil (p271) |
| The data belongs to other entities and there is no evidence the business exists | Box ticked | Dinosaur Inc (p272) |
| The data is ambiguous and "does not represent a single POI" | Box ticked; relevance can still be Bad (User Intent) when the result doesn't meet the intent | job-opening result for a salon query (p272) |
| Tie in the evidence, or a Search Relevance task | Box ticked, relevance as if the entity existed | p266 |

A business that **exists** but is a poor result is not a closure. The home florist for `[flower shop]` is Bad (User Intent) with its data rated, because the box is reserved "for businesses and POIs that truly do not exist" (p232).

Then apply `result-level-issues.md`. The distinction that changes the rating:

- **No status shown, blank, or any text other than `PERMANENT_CLOSURE`:** rate relevance as if the result exists (p15). A researched closure means you tick the box and rate relevance *as if open, with no demotion for closure* (4.3.1, p32). McDonald's 1082 E El Camino Real, closed with no status → box ticked, Good (Distance) (p261).
- **`PERMANENT_CLOSURE` shown, result expected**, because it satisfies the intent completely and nothing else in the area does (for example a navigational query for a unique business, or every chain location in the area closed with the nearest open one much farther): tick the box and rate relevance as if open (5.19.1, p64–65; 10.8.1, p258). `[gaslight grill]` → Navigational, data not rated (p258).
- **`PERMANENT_CLOSURE` shown, result unexpected,** because open results in the area would satisfy the intent: demote by 2, so the highest rating is `Acceptable` (5.19.2, p69), with the `User Intent` checkbox (p70). A category query with only one match in a large area is the "extremely rare" exception, rated as expected (p69).
- **`PERMANENT_CLOSURE` shown but research shows it is open:** do **not** tick the box, and rate Name, Address and Pin as usual. Relevance still follows expectedness, "independent of whether it is really open or closed": McDonald's 556 E El Camino Real, open → Acceptable, data Correct/Correct/Perfect (p260). "We would not expect to see any locations with a status of PERMANENT_CLOSURE, whether that status is correct or not" (p259).

Closure alone is never the reason for `Bad` (4.2.2, p31).

## Choosing per-result URLs — measured, not guessed

Phase 1 needs one URL per business result, and **which host you pick decides whether it
works.** The fetch results come from fetching a real page on each host and checking what came
back, not from assumption. Whether a host can be fetched says nothing about whether it
counts as evidence, so the table gives both:

| Host | Fetch result | Fetch it? | What it counts as |
|---|---|---|---|
| The operator's **own website** | varies; JS-heavy ones need the browser, which is now on by default | **First choice** | Official (p73, p100) |
| **facebook.com** | 200, real content — **only via the browser** | **Yes** | Official when the page is claimed (p73); for an address, updated within the last 6 months (p100) |
| **mapquest.com** | 202, ~1.7 kB incl. closure status | Yes, as a locator | Business listings are directory data and don't count toward a consensus (p101; working practice). Its map can be one map view for a pin (p119) |
| **chamberofcommerce.com** | 200, ~2.8 kB | Yes, as a locator | Directory. Doesn't count toward a consensus (p101) |
| yelp.com | **403 even with headless Chromium + stealth** | No | Crowdsourced review site, so reliable (p101), but only when someone opens the listing. A search snippet doesn't count |
| tripadvisor.com | 403 | No | Same as Yelp |
| yellowpages.com · loc8nearme.com · restaurantji.com · zmenu.com | 403 | No | Directories and aggregators. Don't count (p101) |
| doordash.com · opentable.com | 403 | No | Live ordering or booking is a sign the business is trading (working practice) |
| instagram.com | 200 but 44 chars of JS shell | No | Official when the account is claimed (p73) |
| allmenus.com | geo-blocked | No | Aggregator |
| simon.com | 307 | No | Official venue directory for a Simon mall (p119) |

The script skips the "No" hosts before fetching, so supplying one costs nothing — but it
also gains nothing. **Prefer a host from the top of the table**, and reach for the brand's
own store page whenever the URL pattern is guessable. A working guess gives you the official
page. A 404 can mean a wrong guess or a removed page, so it proves nothing about closure.

Being on the skip list does **not** make a reliable source worthless. A Yelp or TripAdvisor
listing, or a claimed Instagram account, still counts when you or the rater open the page
itself, in a browser or through `WebFetch`. If nobody can open it, record it as unread. Its
search snippet is a lead, not evidence.

## The fallback ladder

Blocking is normal — expect it on Yelp, Cloudflare-fronted brand sites, Simon mall directories and search engines under load. A blocked source is **evidence not yet gathered**. It is never proof of closure, and it isn't a reason for `Can't Verify` until you've worked down the ladder:

| Symptom | Next move |
|---|---|
| `403` + captcha (Yelp, Restaurantji, Trulia) | `WebSearch` the same question to find a page you *can* open, such as the official site, a claimed social page or a news article. Snippets point to sources; they don't prove anything |
| `403` Cloudflare on a brand site | Search for the **specific branch page** URL, then fetch that rather than the index |
| `202` / DuckDuckGo returns a JS shell | Switch channel entirely to `WebSearch`; the HTML endpoint is rate-limited |
| `200` but "No extractable content" | JavaScript-rendered. `WebFetch` the canonical URL, or search for a mirror carrying the same data |
| `500` on an official locator index | Fetch a per-state or per-branch page instead of the index |
| Every route blocked | Say so explicitly in the evidence line, name the tier you could not reach, and rate on what you did verify |

Never report a check you did not perform. "The official locator was Cloudflare-blocked, so the name rests on storefront signage in street imagery and two review sites I opened" is a passing answer; implying you read the locator is a critical failure. Directory consensus is not a fallback, because consensus between unreliable sources is disregarded (p101).

## Batch your own lookups — one round trip, not six

The recon script parallelises its own fetches. **It cannot parallelise yours.** When it finishes, a fixed set of questions is left open, and they are independent of one another — so issue them **together**, in a single message where your harness allows multiple tool calls per turn. Where it does not, still plan them as one list and work straight through without interleaving.

After the recon prints, the open questions are always drawn from this list:

| Question | When it is open | Tool |
|---|---|---|
| Is this result trading? | any result the closure scan could not confirm — walled host, no page, or a rebrand flag | `WebSearch` "<name> <address>", then open what it finds |
| Does it actually offer the queried product? | product/service queries only — `[breakfast]`, `[donuts]`, `[bubble tea]` | `WebFetch` the menu page |
| What is the official name and address? | the operator's own page was unreadable | `WebSearch` "<name> <street> <city>" |

Three results with two open questions each is six lookups. **Issued as one batch that is a single round trip; issued one at a time it is six, and that difference has been the largest single cost on real tasks** — minutes, not seconds.

The anti-pattern to avoid: search → read the answer → form a view → search again. Decide the whole question list first, fire it, then read everything back together. You almost never need the answer to lookup #1 in order to phrase lookup #2.

## What no tool can settle

Send these back to the screenshot or the guideline, not to another query:

- **Rooftop vs parcel vs neighbour** — the supplied frames, per `pin-accuracy.md`, on whichever layer is more generous to the pin (p125). Ask for the vector frame when the pin is off the rooftop in satellite/hybrid.
- **Whether a frame shows one building or two** — ask the user; they can zoom and switch layers and you cannot.
- **Which unit under a shared roof** — when one rooftop is identified but not the unit, the whole rooftop is `Perfect` + follow-up `No` (§9.2.2, p119). When street imagery identifies the unit, a pin over a different unit on that roof is `Approximate` (p223). When several rooftops share the address with different occupants and nothing shows which one, those rooftops are `Can't Verify` (p119), the rest of the parcel `Approximate` (p136). One business across several buildings is different: every primary rooftop is `Perfect` (§9.5.1, p144).
- **The rating itself** — tools inform a rating; `rating-contract.md` decides it.
