# Calibration Examples

Worked examples for **checking your calibration when a rating is genuinely uncertain**. Read the branch in `query-family-playbook.md` first — it decides which rating applies. Come here to sanity-check a borderline call against a fully worked case.

> **The guideline is the authority.** `decided-cases.md` quotes its rulings on lack of connection, the shapes it rates the other way, and the distance ladders verbatim. Where this file and the guideline ever differ, follow the guideline. Examples marked *constructed* are built from the guideline's rules, not copied from a worked example.

For the complete set of roughly 90 official examples, see `TELUS-TASKS/maps-requal-extracted/text.md` Section 10, "How to Rate Results" (pages 179–272).

Release Survey rules live in `rating-contract.md`, which is the single authority for them.

## Contents

- [Worked Examples by Query Type](#worked-examples-by-query-type) — 17 cases spanning category, navigational, address, POI, transit, parking, routing, viewport, and rural queries
- [Pin Accuracy Examples Summary](#pin-accuracy-examples-summary)
- [Quick Reference: Common Rating Patterns](#quick-reference-common-rating-patterns)

## Worked Examples by Query Type

### Example 1: Chain Business Query — Many Results Available

**Source**: 5.6, p43
**Query**: `[starbucks]`
**User**: User and fresh viewport in San Francisco, CA, user inside the viewport
**Query Type**: Business (chain), not a category query: a chain name is a business query (10.6.2, p215)
**Location Intent**: User location (user inside fresh viewport)
**Navigational?**: No — a bare chain query is not eligible for Navigational (p215)

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① Starbucks, 865 Market St (close to user) | **Excellent** | Close proximity to user inside viewport. |
| ② Starbucks, 170 O'Farrell St (moderate distance) | **Good** (Distance/Prominence) | A bit farther from the closest relevant locations. |
| ③ Starbucks, 264 Kearny St (farther, still in viewport) | **Acceptable** (Distance/Prominence) | Even farther but still inside viewport. |
| ④ Starbucks, 580 California St (outside viewport) | **Bad** (Distance/Prominence) | Many closer locations available; this one is significantly farther and outside viewport. |
| ⑤ Starbucks, 140 Mason St (close to user, outside viewport) | **Excellent** | "in close proximity to the user, even if they are outside the viewport". |

### Example 2: Navigational Query — Specific Business

**Source**: 5.19.1.1, p66–67
**Query**: `[99 bottles santa cruz]`
**User**: User and fresh viewport in San Luis Obispo, CA
**Query Type**: Business with location modifier
**Location Intent**: Explicit location (Santa Cruz)
**Navigational?**: Yes — unique business in specific city

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① 99 Bottles Of Beer On The Wall, PERMANENT_CLOSURE, Santa Cruz, CA | **Navigational** + "Closed" checkbox | Expected PERMANENT_CLOSURE — only result matching intent. Rate as if open. |
| ② 99 Cents Only Stores, Gilroy, CA | **Bad** (User Intent) | Different business, wrong location. |
| ③ 99 Bottles & Cocktails, Anaheim, CA | **Bad** (User Intent) | Different restaurant, not in Santa Cruz. |

### Example 3: Category Query with Unexpected Closed Result

**Source**: 5.19.2.1, p70–71
**Query**: `[vintage store]`
**User**: User and fresh viewport in Washington, DC
**Query Type**: Category
**Navigational?**: No — many vintage stores exist

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① Meeps Vintage, 2104 18th St NW, Washington, DC | **Excellent** | Matches intent, close to user inside viewport. |
| ② Miss Pixie's, 1626 14th St NW, Washington, DC | **Excellent** | Vintage clothing, among closest results. |
| ③ Buffalo Exchange, PERMANENT_CLOSURE, 1318 14th St NW | **Bad or Acceptable** (User Intent) + "Closed" checkbox | Unexpected PERMANENT_CLOSURE — open options nearby. Demote by 2 (highest = Acceptable). Given abundance, Bad is also defensible. |

### Example 4: Address Query — Full Address (constructed)

*Constructed from 10.1 (p179). The guideline lists this query as a full-address example on p19 but rates no result for it; the rated full-address example is `[12112 sugarloaf key st tampa fl 33626]`, p179–181.*

**Query**: `[717 E El Camino Real, Sunnyvale, CA 94087]`
**Query Type**: Address (full), explicit location (names its locality)
**Navigational?**: Yes — unique full address

| Result | Relevance | Name Accuracy | Address Accuracy | Pin |
|--------|-----------|--------------|-----------------|-----|
| 717 E El Camino Real, Sunnyvale, CA 94087 | **Navigational** | **n/a** (address result) | **Correct** | Based on rooftop placement |

Rated rows from the 12112 Sugarloaf Key St example (p179–181): the business at the address (Camden Westchase Park Apartments) → **Navigational**; the address missing its mandatory postal code → **Navigational**, Address Incorrect – Postal Code; the street only → **Acceptable** (User Intent); a different address → **Bad** (User Intent).

### Example 5: POI Query — Famous Landmark

**Source**: 5.3, p39
**Query**: `[Sydney]`
**User**: Not stated in the guideline example
**Navigational?**: Yes — the city of Sydney

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| Sydney, Australia | **Navigational** | Primary intent — the city. |
| Sydney Opera House, Sydney, NSW | **Good** (User Intent) | Not primary intent, but promoted to secondary due to international prominence. |
| Sydney Town Hall, 483 George St, Sydney | **Bad** (User Intent) | Not internationally prominent — no promotion. |
| Sydney Buses Depot, 34-36 King St, Randwick | **Bad** (User Intent) | Unlikely intent, very low prominence. |

### Example 6: Transit Query — Specific Station

**Source**: 5.16.1, p57
**Query**: `[12th st oakland bart]`
**User**: User and viewport in California
**Navigational?**: Yes — specific named BART station

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| 12th St. Oakland Station, Oakland, CA | **Navigational** | Exact match for the specific station. |
| 19th St. Oakland Station, Oakland, CA | **Bad** (User Intent) | Different BART station — doesn't satisfy the specific query intent. |

### Example 7: Service-Level Mismatch

**Source**: 5.18, p61–63

**Query**: `[walmart supercenter]`

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| Walmart Supercenter, 3435 E Broadway Blvd, Tucson | **Excellent** | Exact service level match. *(Constructed: the guideline rates only the Neighborhood Market for this query.)* |
| Walmart Neighborhood Market, 5500 E 22nd St, Tucson | **Good** (User Intent) | Lower service level than requested — satisfies intent but to a lesser degree. |

**Query**: `[walmart]` (generic)

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| Walmart Supercenter | **Excellent** | Any Walmart is fine; more service = still satisfies. |
| Walmart Neighborhood Market | **Excellent** | Any Walmart is fine when no service level specified; "Demote further for distance." |

**Other rows from the same table:**

| Query | Result | Relevance | Explanation |
|-------|--------|-----------|-------------|
| `[nordstrom rack]` | Nordstrom, 55 E Grand Ave, Chicago | **Good** (User Intent) | Outlet requested, full-price store returned: satisfies the intent "to a lesser degree". |
| `[bank of america]` | Bank of America branch / Bank of America ATM | **Excellent** (both) | "an ATM or a branch location of that specific brand are equally relevant." |
| `[ATM]` | Citibank branch | **Excellent** | "many branches contain ATMs"; rate **Bad** if research shows the branch offers no cash services. |
| `[burger king]` | McDonald's | **Bad** (User Intent) | A different named restaurant, even with similar service. |

### Example 8: Few Results + Greater Distance

**Source**: 5.8, p46
**Query**: `[Wartestraße]`
**User**: User and fresh viewport close to Berlin, Germany
**Location Intent**: Implicit — a street name with no locality, so user and viewport decide
**Context**: Only 4 streets in Germany with this name

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① Wartestraße, Gransee (closest) | **Excellent** | Closest to user/viewport. |
| ② Wartestraße, Siegen | **Good** (Distance/Prominence) | Far from user but second closest of only 4 results. |
| ③ Wartestraße, Wiesbaden | **Good** (Distance/Prominence) | Similar distance to Siegen, same rating. |
| ④ Wartestraße, Geislingen | **Acceptable** (Distance/Prominence) | Fourth closest, significantly farther — but only 4 exist in the country. |

### Example 9: Name & Category Accuracy

| Result Name | Official Name | Name Rating | Reason |
|-------------|--------------|-------------|--------|
| McDonald's | McDonald's | ✅ Correct | Exact match. |
| Macys | Macy's | ⚠️ Partially Correct | Missing apostrophe. |
| Seven Eleven | 7-Eleven | ⚠️ Partially Correct | Unexpected form. |
| Taco Bull | Taco Bell | ❌ Incorrect | Meaning change — ambiguous. |
| IEA | IKEA | ❌ Incorrect | Short names are very sensitive to errors. |
| Mickey D's | McDonald's | ❌ Incorrect | Slang, not official. |

### Example 10: Address Accuracy — Component Issues

| Result Address | Official Address | Rating | Issue |
|---------------|-----------------|--------|-------|
| 836 E Fremont Ave, Sunnyvale, CA | 834 E Fremont Ave, Sunnyvale, CA | Incorrect — Street Number | Wrong street number. |
| Museumplein 6, 1071 DJ Amsterdam | Museumplein 6, 1071 DJ Amsterdam | ✅ Correct | All components match. |
| Museumplein 6, 1071 DJ Utrecht | Museumplein 6, 1071 DJ Amsterdam | Incorrect — Locality | Wrong city (Utrecht instead of Amsterdam). |
| Museumplein 6, 1071 DM Amsterdam | Museumplein 6, 1071 DJ Amsterdam | Incorrect — Postal Code | "DM" instead of "DJ". |
| 118 El Camino Real, Sunnyvale, CA | 118 E El Camino Real, Sunnyvale, CA | Incorrect — Street Name | Missing direction "E". |

### Example 11: Parking Intent (constructed)

*Constructed from the 5.17 rules (p61). The guideline's worked parking examples are in 10.7.10 (p254–257).*

**Query**: `[parking]`

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| Public garage close to user | **Excellent** | Public parking, close. |
| Free street parking close to user | **Excellent** | Free and paid are equally relevant. |
| Long-term parking lot, farther away than closer options | **Good/Acceptable** (Distance/Prominence) | Time limits don't affect relevance — demote only for distance. |
| Residents-only parking lot | **Bad** (User Intent) | Private parking — "not useful for the general public" (p257). |
| Can't confirm if public or private | Rate as if public | Benefit of the doubt. |

From the worked examples: `[parking free]` → a paid lot would be **Bad**, because the query asks for free parking (p255).

### Example 12: No Maps Intent

**Query**: `[eureka temperature]`
**Maps Intent**: No — information query
**Action**: Rate ALL results **Bad**.

### Example 13: Routing Query

**Query**: `[london, brighton]`
**Query Type**: Routing
**Action**: Returning either "London" or "Brighton" individually → **Excellent**.

### Example 14: User Outside Fresh Viewport — Many Results

**Source**: 5.6, p44
**Query**: `[starbucks]`
**User**: In Alameda (outside viewport), Fresh viewport in San Francisco

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| Any Starbucks inside the viewport | **Excellent** | User is outside viewport — all results inside viewport get no distance demotion. |
| Starbucks outside viewport (many inside) | **Bad** (Distance/Prominence) | "When there are many possible results within the viewport, including those not returned for rating (purple dots), rate Bad for results outside it." |

Contrast (5.11, p49): with the user outside a **large** fresh viewport that holds only a limited number of possible results (`[great wolf lodge]`, user in Savannah), a result outside the viewport that is relatively close goes to **Good/Acceptable** (Distance/Prominence), not Bad.

### Example 15: Rural Area — Few Results

**Source**: 5.9, p47
**Query**: `[american legion]`
**User**: Bismarck, ND (rural)

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① American Legion (closest, in Bismarck) | **Excellent** | Closest result. |
| ② American Legion (significantly further north) | **Good** | Second closest in a rural area — greater leniency. |
| ③ American Legion (quite remote) | **Acceptable** | Still a viable option given only 2 closer results. |
| ④ American Legion (similar distance to ③) | **Acceptable** | Similar distance, similar leniency in rural context. |


### Example 16: Chain Business — Fewer Branches, User Inside Fresh Viewport

**Source**: 10.6.2, p217–219
**Query**: `[whole foods]`
**User**: User and fresh viewport in Irvine, CA
**Navigational?**: No

| Result | Relevance | Explanation |
|--------|-----------|-------------|
| ① Whole Foods, The District, Tustin | **Excellent** | "within the user's viewport as well as the closest Whole Foods location to Irvine" |
| ② Whole Foods, Fashion Island, Newport Beach | **Good** (Distance/Prominence) | "in the same metro area, but is outside the user's viewport" |
| ③ Whole Foods, Aliso Village, Laguna Niguel | **Acceptable** (Distance/Prominence) | "in a neighboring city, outside of the viewport and a considerable distance away" |

Compare Example 1: Starbucks ④ outside the viewport is Bad because "there are many locations close to the user". "The fewer locations the chain business has in the area, the more you can widen the distance for relevant results" (p216).

### Example 17: Category Query — The Guideline's Distance Figures

**Source**: 10.7, p234–240; reviewer feedback, Oct 2026

| Query, setup | Result | Relevance | Distance given |
|---|---|---|---|
| `[pizza]`, user and fresh viewport in Campbell, CA | Domino's | **Excellent** | "about 1 km away … among the closest" |
| | Luigi's | **Good** (Significant Distance) | "significantly further away" |
| | Pizza My Dear | **Acceptable** (Significant Distance), −2 | "over 4km away" |
| `[bicycle path]`, user and fresh viewport in Kennesaw, GA | Deerfield Park | **Excellent** | closest group, others "within 13km" |
| | Allatoona Creek | **Good** (Significant Distance), −1 | "about 25km away" |
| | Iron Hill Trail Head | **Acceptable** (Significant Distance), −2 | "about 30km away" |
| `[Food]`, stale viewport, user in Garden Grove, CA, 100+ food places nearby (reviewer-confirmed) | Puesto | **Acceptable** (Distance/Prominence) | 2.4 km; "Since there are plenty of restaurants and cafes that are near the user" |

In a dense area "demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away) due to the high number of possible results" (p234). The broader the category, the more candidates, and the sooner each step comes.

---

## Pin Accuracy Examples Summary

| Scenario | Perfect | Approximate | Next Door | Wrong |
|----------|---------|-------------|-----------|-------|
| **Single residential home** | On rooftop | On property (yard, driveway) | Immediate neighbor (same street, same side, same block) | Everything else |
| **Store in strip mall (with evidence)** | On the confirmed section of shared rooftop | Rest of shared rooftop + shared parking | N/A (no Next Door in shared spaces) | Outside the shared parcel |
| **Store in strip mall (no evidence)** | Entire shared rooftop | Shared parking lot | N/A | Outside the shared parcel |
| **Campus (university, hospital, zoo)** | Entire campus parcel (all buildings) | N/A | N/A | Outside campus boundaries |
| **Gas station, own property** (p146) | On any structure (building, canopy) | On property | Next-door property | Everything else |
| **Gas station on a shared parcel** (p147) | The confirmed rooftops (with strong evidence); without it, all rooftops are Can't Verify | Rest of the parcel | N/A (no Next Door in shared spaces, p117) | Outside the parcel |
| **Natural feature (mountain, river, lake)** (9.6.1, p160) | On the defining feature (water, peak or cliffs, sand), or inside the polygon of an arbitrarily bounded feature (park, national forest) | Off the defining feature but still on it: slope of a mountain rather than the peak, shore of a river or lake. Not every natural feature has one. | **N/A** — "Natural features do not have Next Door ratings" | Everything else |
| **Transit POI (stop or station)** (9.8, p168) | On the transit POI polygon, where you would wait for transit, or in the entrance polygon of an underground station | "within 50 meters of where you would wait for transit or within station parking lots and surrounding property up to where the Half 'n' Half rule allows" | **N/A** — "Transit POIs do not have Next Door ratings" | Farther than 50 m from the ideal location; within 50 m but on a non-associated rooftop; outside the Half 'n' Half bounds |
| **Missing pin or pin at 0,0** | — | — | — | Always **Wrong** |
| **Leaning building** | On actual location (research-confirmed) | On property | Next door | Everything else |

---

## Quick Reference: Common Rating Patterns

| Scenario | Relevance | Key Rule |
|----------|-----------|----------|
| Query = specific business name → result = that business nearby | Excellent to Navigational | Depends on uniqueness |
| Query = specific business → result = competitor | Bad (User Intent) | Different business entirely |
| Query = category → result = matching business nearby | Excellent | Satisfies category intent |
| Query = city name → result = famous landmark in that city | Good (User Intent) | Secondary intent via international prominence |
| Query = city name → result = random business in that city | Bad (User Intent) | Too specific for broad query |
| Query = street → result = specific address on that street | Bad (User Intent) | Too specific for street-level query |
| Query = address → result = business at that address | Navigational | Business name adds correct info (p54). When many businesses share the address, the most prominent can be Navigational and less prominent ones are demoted (`[220 yonge st toronto]` → Indigo inside the Eaton Centre is Good, p181–182) |
| Query = business + address → result = address only (no business name) | Bad (User Intent) | Users can't tell if it's the right place |
| Query = bank brand → result = that brand's ATM or branch | Excellent | "equally relevant" (p62) |
| Query = transit POI → result = another transit POI at it | Good (initial) | Secondary intent; Acceptable if less likely (5.15, p54) |
| Result inside fresh viewport, user outside | No distance demotion | User outside = viewport-based rating. Exception: a viewport as large as a continent (p49) |
| Result inside fresh viewport, user inside | Can demote for distance | But cannot rate Bad for distance alone |
| Category query, results at similar distances | Same rating | Group by significant increases in distance, not by rank (10.7, p234) |
| Category query, dense area | Demotion starts ~500 m out | "approximately 500m away from the user (around 3 to 6 blocks away)" (p234); [pizza] ~1 km Excellent, 4 km+ Acceptable (p236) |
| Query = famous place → business named after it, reasonably close to the fresh viewport | Good (User Intent) | `[Machu Picchu]` → Machu Picchu Restaurant, Somerville (p207); far away → Bad (`[route 66]` buffet, p206) |
| Query = country or neighbourhood → nearby business with the query in its name | Bad (User Intent) | Sarku Japan for `[japan]`, user in Seattle (p40); Boqueria Upper East Side (p189). See the playbook's *Prominent POI* note: the guideline rules both ways |
| Query = address shared by businesses of similar prominence | Excellent (all) | `[1141 Highbury Ave]` (p185); none is Navigational |
| Same-name unrelated businesses at similar distance | Excellent / Good (User Intent) | `[lighthouse]` pub vs church (p215): the less likely reading is demoted |
| Soft category, partial fit | Good (User Intent) | Patagonia for `[ski shop]` (p251); gelato café for `[italian]` (p252) |
| Street query → bus stop on the street | Bad (User Intent) | p188; only an *intersection* query makes its bus stop Good/Acceptable (p192) |
