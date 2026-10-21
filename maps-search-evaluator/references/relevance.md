# Relevance Rating

Relevance measures how well a result satisfies the user's query intent. It is rated **independently of data accuracy** — always assume the result exists and the displayed data is correct.

## Contents

- [Relevance Rating Scale](#relevance-rating-scale)
- [General Rating Rules](#general-rating-rules)
- [Intent Types](#intent-types)
- [Query-Result Connection Types](#query-result-connection-types)
- [Prominence](#prominence)
- [Distance](#distance)
- [Distance by Viewport Position](#distance-by-viewport-position)
- [Special Viewport Rules](#special-viewport-rules)
- [Partial Address Does Not Exist](#partial-address-does-not-exist) · [Full Query Address Does Not Exist](#full-query-address-does-not-exist)
- [City vs. Municipality](#city-vs-municipality)
- [Unexpected Results](#unexpected-results)
- [Transit-Specific Relevance Rules](#transit-specific-relevance-rules)
- [Parking Intent](#parking-intent)
- [Service-Level Mismatch](#service-level-mismatch)
- [PERMANENT_CLOSURE Relevance Rules](#permanent_closure-relevance-rules)
- [Location – User Intent Deviation](#location-user-intent-deviation)

---

## Relevance Rating Scale

| Rating | Definition | Demotion Required? |
|--------|-----------|-------------------|
| **Navigational** | The single most likely result that completely satisfies a distinct user intent. Distinct intent is defined by: extreme prominence (e.g., Eiffel Tower), uniqueness (e.g., a full unique address), or proximity (e.g., incomplete address pointing to an unambiguous, extremely close option). | No |
| **Excellent** | A high-quality result that clearly satisfies user intent. Multiple results can be Excellent. Highest possible initial rating for ambiguous queries or queries ineligible for Navigational. | No |
| **Good** | Only partially satisfies user intent due to relevance, prominence, or distance. | Yes — select User Intent and/or Distance/Prominence checkbox(es). Comment required. |
| **Acceptable** | Technically satisfies user intent but does so poorly due to relevance or distance. | Yes — select checkbox(es). Comment required. |
| **Bad** | Does not satisfy user intent due to lack of relevance or great distance (when closer satisfying results are available). | Yes — select checkbox(es). Comment required. |

One Navigational result does **not** prevent other results from satisfying the query to a lesser degree. It is rare (but possible) to have both a Navigational AND an Excellent result in the same set.

---

## General Rating Rules

1. **Rate each result individually.** Ignore the order of results.
2. **Do not demote duplicates.** Rate each duplicate on its own merits.
3. **Always rate against the real world.** If a better result exists but isn't shown, demote the shown result(s) while considering the missing one(s).
4. **Ignore closed/non-existent results when judging distance/prominence.** Only compare against open, existing results (5.1, p33). A result whose name is wrong because the address, phone and pin belong to a different business counts here too: "When rating other results, treat this one as closed/does not exist and don't demote the relevance of other, more distant, results" (10.10, p270).
5. **Adult content**: Navigational to Bad if the query clearly requests adult content; **Bad** if the query does not imply such intent.
6. **Extremely inappropriate or illegal content**: Rate **Bad**. If the result would be embarrassing to show users, it's inappropriate.

---

## Intent Types

Satisfying user intent is the first step. This determines the **Initial Rating** before distance/prominence adjustments.

| Intent Type | Definition | Highest Initial Rating |
|-------------|-----------|----------------------|
| **Primary Intent** | Result satisfies the most obvious and likely user intent. | Navigational or Excellent |
| **Secondary Intent** | Result is less likely to be user's intent but still satisfies the query. Often less prominent than the primary target. | Good (User Intent) |
| **Unlikely Intent** | Result matches the query but is very unlikely to be what the user wanted. | Acceptable (User Intent) |
| **Non-Relevant Intent** | Issues make the result useless for the user. | Bad (User Intent) |

---

## Query-Result Connection Types

For a result to be relevant at all, there must be a connection between the query and the result.

### 1. General Connection
The result satisfies the most specific part of the query's intent.
- `[marriot]` → "San Francisco Marriott Union Square" → **General connection** (satisfies the brand search near the user).
- `[Houston airport]` → "George Bush Intercontinental" → **General connection** (airport in Houston).
- `[london, brighton]` → "London" → **General connection** (routing query — returning either city is Excellent).

### 2. Abbreviation / Alternate Name Connection
The query uses an abbreviation or former name; the result provides the full/current name.
- `[ewr]` → "Newark Liberty International Airport" → EWR is the airport code.
- `[sears tower]` → "Willis Tower" → Former name of the building.

### 3. Category Connection
The query is a category; the result belongs to that category.
- `[food]` → "La Ciccia" (Italian restaurant) → Category connection.

### 4. Spell Correction Connection
The query is misspelled; the result corrects the error. The guideline's condition (5.1.4, p35): "This kind of connection only applies to obvious issues when no result for the actual query exists at the user's location or when the user intent is clearly satisfied by the spell-corrected results." It also applies "when a query address does not exist but the result address does, correcting the issue and creating a match."
- `[aple store]` → "Apple Store" → Obvious spelling correction.
- `[Lodz]` → "Łódź" → Adds the diacritics the user may have missed.
- `[23 Clair street]` → "23 Clair Boulevard" → No "Clair St" exists near the viewport; "Clair Boulevard" is the most likely intent.

### 5. Transit Intent Connection
The result satisfies the transit intent of the query. Must match the specific transit system if one is named.
- `[bart]` → "Richmond BART Station" → Transit intent satisfied.

### 6. Special Character Connection
Special characters (diacritics, etc.) are considered valid variations per language conventions.
- `[möllersdorf]` → "Moellersdorf" → "oe" is a valid variation of "ö" in German.

### 7. Address-Result Connection
When query and result addresses differ:

| Scenario | Rating |
|----------|--------|
| Same street number, different/missing unit number (not a street extension) | **Good** |
| Full address query, result is street name only | **Acceptable** (unlikely secondary intent) |
| Street query, result is just the locality | **Bad** (does not satisfy intent) |

### 8. Lack of Connection
No logical relationship between query and result, or the connection won't be immediately obvious to the user → **Bad** (5.1.8, p36–37).

Key examples of lack of connection:
- `[Raging Waters]` → "2333 South White Rd, San Jose" (address without business name) → **Bad** — users can't tell if this is the right place.
- `[valley fair mall]` → "Macy's, 2801 Stevens Creek Blvd" (a store inside the mall) → **Bad** — result is a store, not the mall.
- `[macy's]` → "Westfield Valley Fair" (the mall containing Macy's) → **Bad** — result is a mall, not a store.
- `[costco]` → "Costco Gasoline" → **Bad** — gas station ≠ store, even at the same address.
- `[costco gas]` → "Costco" (the store) → **Bad** — store ≠ gas station.
- `[The Pruneyard]` → "Pruneyard Cinemas", same name and address → **Bad** (User Intent) (5.14, p54).

These are Bad because the result doesn't give the user what the query asked for. Sharing a brand or an address is not Bad in itself: a bank query answered by that brand's ATM, an `[ATM]` query answered by a bank branch, an address query answered by the business at that address, and a transit POI at the queried POI are all rated well. See `decided-cases.md` → *Where the guideline rules the other way*, and [Service-Level Mismatch](#service-level-mismatch) below.

---

## Prominence

After establishing initial intent, consider prominence. Prominence refers to a feature's popularity (visitors, media references). Prominence varies by locale.

**Prominence hierarchy** (most to least):
1. Known internationally
2. Known nationally
3. Known regionally
4. Known locally
5. May not even be known locally

**Promoting for prominence**: A result that doesn't directly satisfy primary intent can be **promoted to secondary intent (Good)** if it is internationally prominent.
- `[Sydney]` → "Sydney Opera House" → Not primary intent (the city is), but promoted to Good due to international prominence.
- `[Sydney]` → "Sydney Town Hall" → NOT internationally prominent → stays **Bad**.

**When NOT to promote**: Only internationally prominent POIs get promoted. Regional or local prominence is not enough.

---

## Distance

The farther a result is from the area of expected results, the less desirable it becomes. Distance is measured as a **straight line** (not driving distance).

### Distance Factors
- Number of possible results in the real world
- Distribution of all possible results
- Population density (rural, urban, suburban)

### Do NOT Demote for Distance When
- This is the **closest possible result**, even if far away.
- Other closer results are found to be **closed or non-existent**.

### Demote for Distance When
- Other results that satisfy the query and provide the same/similar service are **closer**.

The guideline gives no distance figures for these demotions. "Defining what is close and what is far depends on the context of each individual query" (5.4, p40).

### Category Queries: Significant Increases in Distance
Category queries follow their own rule (10.7, p234). "Give prominence more weight than distance when rating them." And: "results for category queries are not demoted for distance simply because there is something closer (in the result set or in real life). Instead, use significant increases in distance to group possible results for the appropriate demotions." Judge "significant" against the real-world distribution of all possible results; the guideline says the point where demotion starts "will vary depending on how many or few results are available in a given area". "No results inside the fresh Viewport should be demoted to Bad for distance alone."

**The scale (p234, p236).** In a dense area "demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away) due to the high number of possible results". The [pizza] ladder (p236): about 1 km and among the closest → Excellent; significantly farther → Good (-1); over 4 km → Acceptable (-2). The broader the category, the more results there are and the sooner the steps come. For [food] or [restaurants] in a city, results 2 km or more out are -2 (TELUS reviewer feedback, Oct 2026: [Food], stale viewport, Anaheim/Garden Grove, Puesto at 2.4 km = **Acceptable**, "Since there are plenty of restaurants and cafes that are near the user"). Count the swept candidates closer than the result: dozens closer means a big step, not a small one.

| Worked example | Grouping | Source |
|---|---|---|
| `[pizza]`, user and fresh viewport in Campbell, CA (many options) | Among the closest results → **Excellent**, and "Other results in the same general range would also receive this rating". Significantly farther → **Good**, "as are all other results in this general range". Significantly farther than many other results → **Acceptable** (−2). | 10.7.1, p235–236 |
| `[guns]`, fresh viewport in New Braunfels, TX, user outside it | Inside the viewport → **Excellent**. Very close to the viewport → **Excellent**. Significantly farther from the viewport, in a more rural area → **Good**. | 10.7.2, p237–238 |
| `[bicycle path]`, user and fresh viewport in Kennesaw, GA (fewer possible results) | Closest group → **Excellent**. Significantly more distant group → **Good** (−1). Next group → **Acceptable** (−2) "given the smaller number of possible results in the area". | 10.7.3, p239–240 |

The examples label these demotions "Significant Distance"; the tool's checkbox for them is Distance/Prominence (working practice, not in the guideline).

---

## Distance by Viewport Position

> These ladders restate the guideline's worked examples (5.6–5.11, p42–50). `decided-cases.md` quotes them verbatim. The guideline is the authority: if either file ever differs from it, follow the guideline.
>
> Which location to measure from is decided in `user-intent.md` → *Location Intent*. In short: the location intent is explicit when the query states a location: a locality, region, country, postal code or neighbourhood, or a business/chain/category with a street or address modifier (§10.6.3, p219). Then user and viewport are ignored. A query that is only a street name, a partial address, or a street address without a locality is implicit, and user location, viewport and viewport age decide.

### Many Possible Results (e.g., `[starbucks]`)

**User INSIDE fresh viewport:**

| Result Position | Rating | Explanation |
|----------------|--------|-------------|
| Close to user, inside viewport | **Excellent** | Closest relevant results. |
| Farther from user, inside viewport | **Good** (Distance/Prominence) | A bit farther from the closest options. |
| Even farther, still inside viewport | **Acceptable** (Distance/Prominence) | Still inside viewport but far from user. |
| Significantly farther **and** outside viewport, while many locations are close to the user | **Bad** (Distance/Prominence) | Both conditions are needed in this configuration (p43). |
| Close to user, outside viewport | **Excellent** | "in close proximity to the user, even if they are outside the viewport" (p43). |

**User OUTSIDE fresh viewport:**

| Result Position | Rating | Explanation |
|----------------|--------|-------------|
| Inside viewport | **Excellent** | All results inside the viewport receive no distance demotion (p44). |
| Outside viewport, many possible results inside it | **Bad** (Distance/Prominence) | "rate Bad for results outside it", counting results not returned for rating too (p44). |
| Outside a large viewport that holds a limited number of possible results; result relatively close | **Good** or **Acceptable** (Distance/Prominence) | "Because there are a limited number of possible results within the viewport and this one is relatively close, demote to Good or Acceptable" (`[great wolf lodge]`, 5.11, p49). |

**Stale viewport:** "the user's position is considered the location intent whether the user is inside or outside of the viewport" (p41; 11.4, p275). Demote by distance from the user. If the user location is missing, use the stale viewport.

### Few Possible Results (e.g., `[zara]` with only a few stores)
Be **more lenient** on distance (5.7, p45). Results a bit farther away group together in Good; significantly farther ones drop further:

| Result Position | Rating | Explanation |
|----------------|--------|-------------|
| Closest result (even outside viewport) | **Excellent** | "the closest Zara location, even when outside the fresh viewport". |
| A bit farther away from the user/viewport | **Good** (Distance/Prominence) | Several results can share Good: Zara ②, ③ and ④ all do. |
| Significantly farther than the others | **Acceptable** (Distance/Prominence) | Zara ⑤: "located significantly further away than the second closest stores". |

**User inside a large fresh viewport, few results** (`[great wolf lodge]`, 5.11, p50): the two closest → **Excellent**; inside the viewport but significantly farther with closer options → **Good**; inside the viewport but very far from the user → **Acceptable**; very far from the user **and** outside the fresh viewport → **Bad** (Distance/Prominence).

### Rural Areas
Results are often farther away. Apply **greater leniency** on distance. Similar to "few possible results" but with emphasis on distance tolerance.

### Few Results + Greater Distance
When there are very few results nationally (e.g., only 4 streets named "Wartestraße" in all of Germany), each result's relevance remains fairly high even over longer distances.

---

## Special Viewport Rules

### Fresh Viewport, User Inside — Cannot Rate Bad for Distance Alone
Results inside the fresh viewport can be demoted for distance, but **cannot be rated Bad for distance alone**. They can still be rated Bad for other reasons (e.g., no connection to query).

### Fresh Viewport, User Outside — No Distance Demotion Inside Viewport
Results inside the fresh viewport receive **no distance demotion**. Exception: If the viewport is extremely large (e.g., an entire continent), results within it that wouldn't realistically be useful can be demoted.

### Large Viewport Exception
With the user outside a large fresh viewport that holds a limited number of possible results, the results within it "still might be useful or interesting" and are not demoted; results just outside it that are relatively close go to Good or Acceptable (5.11, p49).

---

## Partial Address Does Not Exist

Relevance is rated independently of data accuracy, including addresses that don't exist.
- **Do not demote existing addresses** because closer non-existent addresses are returned.
- Evaluate distance **separately** for existent and non-existent addresses.
- A non-existent address close to the user can still be rated **Excellent** for relevance (because relevance ignores data issues). Its address accuracy would be rated "Address Does Not Exist."
- Worked example `[2373 chestnut]`, user and fresh viewport around Half Moon Bay, CA (5.12, p51): 2373 Chestnut St, San Francisco (the only one that exists) → **Excellent**; 2373 Chestnut St, Redwood City (closer, does not exist) → **Excellent**, Address Incorrect – Address does not exist; 2373 Chestnut St, Oakland (significantly farther, does not exist) → **Good/Acceptable** (Distance/Prominence).

### Full Query Address Does Not Exist
When research shows the full queried address doesn't exist (10.3, p202–203; 11.5, p275–276):
- **The closest verified address on the same street, in the same city and state** → **Excellent**. "For a locale that uses the rule of even numbers on one side of the street and the odd numbers on the other, we need to return the closest existing address on the same side of the street as the query. If the rule of odds and evens does not apply then the closest numeric number will be considered correct." (`[2001 Duncan St, San Francisco]` → 1099 Duncan St, p276.)
- **The same non-existent address** → **Excellent**; Address Incorrect – Address does not exist; Pin Can't Verify.
- **The queried street without a street number** → **Acceptable** (User Intent).
- The navigational question is always **No**.

---

## City vs. Municipality

When city and state/county/municipality share a name:
- The **city** is typically more prominent → **Navigational**.
- The state/county/municipality → **Good** (secondary intent).
- If the query specifically requests the county/municipality, that result is **Navigational** and the city is **Bad**.

Examples:
- `[new york]` → "New York City" = **Navigational**, "New York State" = **Good** (Distance/Prominence).
- `[santa clara county]` → "Santa Clara County" = **Navigational**, "Santa Clara" (city) = **Bad** (User Intent).

---

## Unexpected Results

When a straightforward query produces unexpected results:
- Ask: Is there a logical relationship? How likely is the user looking for this?
- Result can satisfy secondary intent due to **prominence** or **transit intent**.
- Promoting for prominence → only for internationally prominent POIs.

Key rules (5.14, p52–54):
- Street query → single business on that street → **Bad** (User Intent), too specific for a broad query (`[stevens creek blvd cupertino]` → Happy Lamb Hot Pot).
- Street query → single address on that street → **Bad** (User Intent), too specific.
- Neighbourhood query → a single restaurant in it → **Bad** (User Intent) (`[soho]` → Mildreds Restaurant).
- Intersection query → bus stop named after that intersection → **Good/Acceptable** (User Intent): "users tend to look for intersections when seeking transit POIs" (`[mission & 14th street]`). Choose Good when it is strongly likely to satisfy the intent, Acceptable when less likely (p53).
- City query → the airport within that city → **Good** (User Intent), "which satisfies the secondary transit intent" (`[san francisco]` → San Francisco International Airport, p54).
- Address query → the business at that address → **Navigational**: "Including the business name provides additional correct information" (`[One Ferry Building #3 San Francisco, California 94111]` → The Slanted Door, p54).
- Business + address query → the bare address → **Bad** (User Intent) (`[The Slanted Door One Ferry Building #3 …]` → One Ferry Building #3, p54).
- Mall query → a cinema inside it sharing its name and address → **Bad** (User Intent) (`[The Pruneyard]` → Pruneyard Cinemas, p54).
- City query → famous landmark in that city → **Good** (User Intent), only if internationally prominent (`[Sydney]` → Sydney Opera House, p39; `[Agra]` → Taj Mahal, p40).

---

## Transit-Specific Relevance Rules

### Multiple Transit POIs with the Same Name (5.15, p54)
Large transit POIs often hold several means of transport at one location (an airport with a train station, a station that is a hub for trains, metros and buses). "Other transit POIs at the queried transit POI should be treated as secondary intent with an initial rating of **Good**, but can also be considered **Acceptable** if the result is less likely to satisfy the user's intent. Additional demotions can be applied based on the prominence of the returned feature."

### POIs and Transit Intent (5.16, p55–56)
A non-transit POI can be associated with a transit POI with the same name. Use local knowledge and prominence research to learn whether the query has a distinct navigational intent or whether both POIs are prominent enough to be the intent.

| Query | Result | Rating | Guideline's reason |
|---|---|---|---|
| `[hamburg airport]`, user and fresh viewport in Germany | Hamburg Airport | **Navigational** | The queried airport. |
| | Hamburg Airport Station | **Good** (User Intent) | The train station at the airport. |
| | Lufthansa Basis | **Bad** (User Intent) | A small bus stop serving the Lufthansa training center; it "does not share the same name as the queried transit. Therefore, the result is not relevant." |
| `[Embarcadero Station]`, user and fresh viewport in San Jose, CA | Embarcadero Station (BART) | **Navigational** | A unique transit station. |
| | Ferry Building & Embarcadero Station (historic streetcar) | **Acceptable** (User Intent & Distance/Prominence) | The name includes the queried station name, "but has low prominence, given that there is a unique Embarcadero Station". |
| `[mall of America]`, user and fresh viewport in Minnesota | Mall of America | **Navigational** | The POI requested. |
| | Mall of America Station | **Good/Acceptable** (User Intent & Distance/Prominence) | Same name as the POI, but "not prominent and therefore demoted". |
| `[Piccadilly circus]`, user and viewport in London | Piccadilly Circus (square) and Piccadilly Circus Station | **Excellent** (both) | "As both features are equally prominent, it is hard to establish a distinct user intent." |
| `[dam square]`, user and viewport in Amsterdam | Dam Square | **Navigational** | The famous square. |
| | Dam Square Line 2 (tram stop) | **Good/Acceptable** (Distance/Prominence) | On an adjacent street and not prominent. |

### Transit Queries (5.16.1, p56–59)
"In general, the fewer the results that satisfy the user intent, the farther away the results can be and still be considered relevant. The more available results that can satisfy the user intent, the closer they need to be." When a result is promoted to Navigational, other results that could satisfy the intent "should be demoted further for distance and prominence".

| Situation | Rating | Example |
|---|---|---|
| Clear navigational intent for one specific station | That station **Navigational**; every other result **Bad** | `[12th st oakland bart]` → 12th St. Oakland Station Navigational; 19th St. Oakland Station Bad (User Intent) (p57) |
| Station query for a locality; one station's name matches the query exactly | That station **Navigational**; other stations inside the locality **Excellent** | `[BART daly city]` → Daly City Station (p57); `[stockport station]` → Stockport Station Navigational, Davenport and Heaton Chapel Excellent (p58) |
| Station query for a locality; no station name matches exactly | Every station inside the locality **Excellent** | `[san jose station]` → San Jose Diridon and Tamien (p58) |
| Station just outside the locality, in a neighbouring one | **Good** (Distance/Prominence) | Colma Station (p57); Burnage Station (p58); Lawrence Caltrain Station (p58) |
| Station in a neighbouring locality but farther away than those | **Acceptable** (Distance/Prominence) | San Francisco International Airport Station for `[BART daly city]`, "farther away than the Colma station" (p57); Sunnyvale Caltrain Station for `[san jose station]` (p59) |
| Station far from the queried one | **Bad** (Distance/Prominence) | Palo Alto Train Station for `[san jose station]` (p59) |

### Stops vs. Stations
- **Station** = larger structure with platforms, ticketing, enclosed areas.
- **Stop** = bench, sign, or street marking.
- All stations are stops, but NOT all stops are stations.
- **Station query → stop result** = **Bad** (User Intent).
- **Stop query → station result** = OK (stations satisfy stop intent).
- **Category `[bus stops]`** → rate mainly on distance from the user location or fresh viewport and on the physical size of the stop. Large bus hubs should be promoted even if farther; small stops close to user should not be demoted because a larger hub exists farther away (5.16.2, p59).
- `[bus station in san francisco]`, user and viewport in San Francisco (p60): Greyhound Lines, 200 Folsom St → **Excellent**; small local bus stops → **Bad** (User Intent); Sacramento Bus Station → **Bad** (Distance/Prominence), "quite far from San Francisco. There are closer real world results we could return."
- `[bus stop]`, user and viewport in Chicago (p60): Chicago Bus Station (Greyhound) and a nearby stop → **Excellent**; a stop in Worth, IL → **Bad** (Distance/Prominence), "there are many bus stops closer to the user in the real world".

---

## Parking Intent

- Free and paid parking are equally relevant.
- Parking time limits do not affect relevance.
- Parking for any vehicle type is equally relevant.
- **Public parking** → relevant. Includes limited-use parking (e.g., parking available only when visiting a specific business) and mixed residential/visitor parking (not in a gated community).
- **Private parking** (residents only, staff only, permit only, gated community) → **Bad**.
- If you can't confirm public vs. private → give benefit of the doubt, treat as public.

---

## Service-Level Mismatch

5.18, p61–63:

**Service level is not a department.** §5.18 covers the *same kind of store* at a different level of service: Supercenter vs Neighborhood Market, Nordstrom vs Nordstrom Rack, a store vs its outlet. A **department or separately functioning part** of a business at the same site is §5.1.8 and **Bad in both directions**: a pharmacy, a gas station, a tire centre, a cinema in a mall, a store in a mall. `[costco gas]` → the Costco store is Bad even though "the store and the station are at the same address and share a brand name" (p37). So `[Walmart Pharmacy 80 Waterville Commons Dr]` → Walmart Supercenter at that address is **Bad**, not a service-level Good. The bank/ATM rulings are the only exceptions, because the guideline names them explicitly (p62–63).

| Scenario | Initial Rating |
|----------|---------------|
| Query asks for specific service level (e.g., `[walmart supercenter]`), result is a lower service level (e.g., Walmart Neighborhood Market) | **Good** (User Intent), then demote as needed for how well it satisfies the intent. |
| Query asks for an outlet store (`[nordstrom rack]`), result is the full-price store (Nordstrom) | **Good** (User Intent): "The result satisfies the query intent, but to a lesser degree." |
| Query asks for generic brand (e.g., `[walmart]`), result is a higher service level (e.g., Walmart Supercenter) | **Excellent** — more service than requested still satisfies intent. |
| Query doesn't specify the type of service (`[walmart]` → Walmart Neighborhood Market) | **Excellent**: "any Walmart can be rated Excellent. Demote further for distance." |
| Query is for a bank or general bank brand (`[bank of america]`), result is that brand's ATM or branch | **Excellent**: "an ATM or a branch location of that specific brand are equally relevant." |
| `[ATM]`, result is a bank branch | **Excellent**: "Since many branches contain ATMs … this result usually fulfills the user's intent." If research shows the branch offers no cash services → **Bad**. |
| `[ATM]`, result is an ATM inside another business (Citibank ATM 7-Eleven) | **Excellent** — satisfies the primary intent of the category. |
| Query asks for one specific brand, result is a competitor (e.g., `[burger king]` → McDonald's) | **Bad** (User Intent) — different business entirely, even if similar service. |

---

## PERMANENT_CLOSURE Relevance Rules

See [result-level-issues.md](result-level-issues.md) for the full expected/unexpected decision logic. Summary:

### Expected PERMANENT_CLOSURE
The result is the only/best match for the intent and no open alternatives exist nearby.
- Rate as if the business were open (can be Navigational, Excellent, etc.).
- Check "Business/POI Closed/Does not exist" box.

### Unexpected PERMANENT_CLOSURE
Open alternatives exist nearby.
- **Demote by 2** — highest initial rating is **Acceptable**.
- Check "Business/POI Closed/Does not exist" box.

---

## Location – User Intent Deviation

When user/viewport are in an atypical location (e.g., middle of the ocean) and the query doesn't match:
- Rate with a focus on **high prominence**.
- `[Hong Kong]` with user near Naples, Italy → "Hong Kong" (territory) = **Navigational**; businesses named "Hong Kong" near the user = depends on prominence and distance.
