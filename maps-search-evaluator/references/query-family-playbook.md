# Query-Family Playbook

Official Chapter 10 ("How to Rate Results", pages 179–272) and Chapter 11 ("Top Rating Tips", pages 273–276) turned into per-branch decision guidance.

Find the branch that matches the query, then apply its **initial rating** and work demotions from there. Exact labels come from `rating-contract.md`; this file decides *which* label.

## Contents

- [The navigational question](#the-navigational-question)
- [Address queries](#address-queries) — [specific](#specific-address) · [non-specific](#non-specific-partial-address) · [does not exist](#query-address-does-not-exist) · [street / locality / region](#street-locality-region-country)
- [POI queries](#poi-queries) — [prominent POI](#prominent-poi) · [multiple interpretations](#multiple-query-interpretations)
- [Business queries](#business-queries) — [non-chain](#non-chain-business) · [chain](#chain-business) · [general modifier](#chain-with-general-location-modifier) · [specific modifier](#chain-with-specific-location-modifier) · [back office](#back-office-and-no-physical-location) · [does not exist](#businesspoi-does-not-exist)
- [Category queries](#category-queries) — [distance demotion](#category-distance-demotion) · [intent fit](#category-intent-fit) · [prominence](#category-prominence) · [location modifier](#category-with-location-modifier) · [navigational](#navigational-result-for-a-category-query) · [clear vs soft](#clear-vs-soft-categories) · [parking](#parking)
- [Other query types](#other-query-types) — [routing](#routing-queries) · [coordinates and my location](#coordinate-and-my-location-queries)
- [Unclear results](#unclear-results)
- [Top Rating Tips](#top-rating-tips)

## The navigational question

Answered once per query, before rating any results, "whether or not any results are shown" (Chapter 3, p25). It asks whether the intent is unique and clear enough that only a single result in the real world could fully satisfy it:

- "If there is a real-world navigational result for the query, answer Yes"
- "If there are no possible real-world navigational results for the query, answer No"

It depends on the real world, not on what was returned: you "don't need to know what the results are". A query can be Yes even when no returned result is the navigational one.

## Address queries

### Specific Address

**Cues** — The query is an address that names a locality, so location intent is explicit. Viewport and user location are **irrelevant**.

**Initial rating** — `Navigational` for a result at that exact location.

**Demotions** — Anything not at the queried location is demoted on distance and intent fit.

**Common wrong answer** — Demoting the exact-match result because it sits far from the user or outside the viewport. An explicit locality overrides both.

> `[12112 sugarloaf key st tampa fl 33626]` → the matching address result is `Navigational`, Name `n/a`, Address `Correct`. It is an apartment complex where every building shares the address, so a pin on any one rooftop is `Perfect`.
>
> **Many businesses at the queried address.** `[220 yonge st toronto]` (p181–184): CF Toronto Eaton Centre → `Navigational` "due to its prominence"; Indigo inside it → `Good`, "less prominent than the Eaton Centre"; Moneysworth & Best shoe repair → `Acceptable` (`Distance/Prominence`), "much less prominent and a much less likely intent"; Subway at 260 Yonge St → `Bad` (`User Intent`). `[1141 Highbury Ave, London, Ontario]` (p185): four businesses "of similar prominence" share the address → all `Excellent`, none `Navigational`.

### Non-Specific / Partial Address

**Cues** — An address with no stated locality: a partial address, or a street address without its locality (`[479 margarita ave]`, p24). Could refer to many places. The location intent is implicit, so user location, viewport and viewport age decide (10.2, p194).

**Initial rating** — `Navigational` is available when the exact location exists and is very close to the user, or sits inside a fresh viewport — **unless** other addresses satisfying the same intent are also very close, which removes the uniqueness that Navigational needs.

**Demotions** — Demote on distance, and on the **density** of potential results in the area. A farther result that could still satisfy intent goes as high as `Good` (`Distance/Prominence`). Too far → `Bad` (`Distance/Prominence`).

**Common wrong answer** — Awarding `Navigational` to a partial address when several equally close candidates exist.

> `[154 orchard st]`, user and fresh viewport over Midtown Manhattan (p195–197): 154 Orchard St, New York (Lower Manhattan, very close to the user) → `Navigational`; 154 Orchard St in Newark, NJ and in Garfield, NJ → `Good` (`Distance/Prominence`); 154 Orchard **Dr**, Levittown, PA → `Bad` (`Distance/Prominence`).
>
> Same query, user and viewport in Maine, with no matching address nearby (p198–200): navigational question `No`; the three 154 Orchard St results are each "among the closest possible results" → `Excellent`; 154 Orchard Dr is farther and the wrong street type → `Bad` (`User Intent`).
>
> `[1600 pennsylvania ave]` (p201–202): it "overwhelmingly refers to the location of the White House", so the White House is `Navigational` unless the query adds a locality or another 1600 Pennsylvania Ave is in or very near the location intent. With a fresh viewport in Los Angeles, the Richmond, CA address is `Acceptable/Bad` (`Distance/Prominence`); with a fresh viewport in San Francisco (near Richmond), both are `Excellent` and the navigational question is `No`.

### Query Address Does Not Exist

**Cues** — Research shows the full queried address has no building and no officially assigned plot.

**The navigational question is always `No`.**

Three result shapes, each with a fixed treatment:

| Result shown | Relevance | Notes |
|---|---|---|
| Closest verified address — same street, same city/state | `Excellent` | Where odd and even numbers sit on opposite sides, it must be "the closest existing address on the same side of the street as the query"; otherwise the closest number (p203, p276) |
| The same non-existent address as queried | `Excellent` | Address → `Incorrect – Address does not exist`; Pin → `Can't Verify` |
| The queried street with no street number | `Acceptable` | Technically satisfies a broad intent |

**Common wrong answer** — Rating the non-existent address `Bad` for relevance. Relevance stays `Excellent`; the fault is recorded under Address Accuracy.

### Street, Locality, Region, Country

**Cues** — The query names a whole street, locality, postal code, region, or country.

**Location intent** — A locality, postal code, region or country names the area itself, and a street given with its locality (`[Stevens Creek Blvd, Cupertino CA]`) is explicit. A bare street name with no locality is **implicit**: user location, viewport and viewport age decide which street the user means, and same-named streets elsewhere are demoted by distance (`[Wartestraße]`, user and fresh viewport close to Berlin, 5.8, p46).

**Initial rating** — The matching feature result is the intended answer.

**Demotions** — A **single business or single address on** a queried street is too specific for a broad intent → `Bad` (`User Intent`). Name, address, and pin are still rated as usual. A street query answered by just the locality → `Bad` (5.1.7, p36).

**Common wrong answer** — Treating a well-known business on the street as a good answer to a street query.

> `[Stevens Creek Blvd]` → `Happy Lamb Hot Pot, 19062 Stevens Creek Blvd` is `Bad` (`User Intent`), while Name `Correct`, Address `Correct`, Pin `Perfect`.

The full set from 10.1 (p186–193). Streets, neighbourhoods, intersections and cities "are eligible for Navigational":

| Query | Result | Relevance |
|---|---|---|
| `[stevens creek blvd cupertino]` | the street; Cupertino (city); 19062 Stevens Creek Blvd; Happy Lamb Hot Pot; Stevens Creek and De Anza Blvd. Stop | `Navigational`; `Bad`; `Bad`; `Bad`; `Bad` (all `User Intent`). The stop "lacks prominence compared to the very long street" |
| `[upper east side]` | the neighbourhood; Metropolitan Museum of Art; Boqueria Upper East Side; 1596 2nd Ave | `Navigational`; `Good` (`User Intent`, "extremely high international prominence"); `Bad` (`User Intent`) though "the business name contains the query terms"; `Bad` (`User Intent`) |
| `[Cork]` | Cork; Cork Airport; Cork City Library | `Navigational`; `Good` (`User Intent`, transit POI); `Bad` (`User Intent`) |
| `[Stevens Creek and De Anza]` | the intersection; the bus stop of that name; Stevens Creek Blvd alone | `Navigational`; `Good/Acceptable` (`User Intent`); `Bad` (`User Intent`) |
| `[95051]` | Santa Clara, CA, 95051 | `Navigational` |

## POI queries

### Prominent POI

**Cues** — A named point of interest, prominent and unambiguous enough that its location *is* the location intent.

**Initial rating** — `Navigational` for the correct location. Viewport and user location are irrelevant — the user wants that place wherever they are.

**Common wrong answer** — Demoting for distance because the POI is far from the user.

> `[mount rushmore]` → `Navigational`, no matter where the user is. Mount Rushmore KOA campground and Mount Rushmore Gift Shop → `Bad` (`User Intent`), "not the park the user asked for" (p204–205).
>
> `[route 66]`, fresh viewport on Amarillo, TX (p206): Route 66 → `Navigational` "regardless of user location, viewport, or the locality in the address"; Route 66 Indian buffet in Irving, TX → `Bad` (`User Intent`), "a randomly chosen business far from the user whose name includes the query terms".
>
> `[Machu Picchu]`, fresh viewport over Massachusetts, some distance from Somerville (p207): Machu Picchu, Peru → `Navigational`; Machu Picchu Restaurant, Somerville, MA → `Good` (`User Intent`), "Since the result is reasonably close to the fresh user viewport, it will be considered secondary intent for this query."

**A business named after the place.** The guideline rules both ways, so match the task to the nearest example rather than to a general rule:

- Near the fresh viewport → `Good` (`User Intent`): Machu Picchu Restaurant (p207). Inside the viewport or close to the user **and prominent** → `Excellent`, "This will be rare" (`[Hong Kong]`, p48). For `[europe]`, a local business whose name "exactly matches the query with no extra words … should be rated based on distance from the user or viewport. All other businesses are Bad." (p210)
- Far away → `Bad`: Route 66 Indian buffet (p206); the "Hong Kong" restaurant in Rome for a user in Naples (p48).
- `Bad` even nearby: Sarku Japan for `[japan]` with the user in Seattle (p40), and Boqueria Upper East Side for `[upper east side]` (p189), "Even though the business name contains the query terms".

### Multiple Query Interpretations

**Cues** — The query supports several readings, and viewport plus user location do not settle it. **Research the query rather than guessing.**

**Initial rating** — `Navigational` for the dominant interpretation when one is clearly most prominent; secondary interpretations are real results, demoted on intent.

**Common wrong answer** — Rating a secondary interpretation `Bad`. If it genuinely satisfies a lesser reading of the query, it is a demotion, not a failure.

The guideline's examples (10.5, p208–211):

| Query, setup | Result | Relevance | The guideline's words |
|---|---|---|---|
| `[new york]`, user and viewport in France | New York City | `Navigational` | "a very prominent result" |
| | New York State | `Good` (`User Intent`) | "satisfies a secondary intent" |
| | Avenue de New York, Paris | `Good` (`User Intent`) | "within the fresh viewport, but is not a very prominent street … overshadowed by the prominence of New York City" |
| `[amsterdam cafe]`, user and fresh viewport in New York | Amsterdam Cafe, 481 Amsterdam Ave | `Navigational` | "an exact match, and can therefore be considered the main intent" |
| `[amsterdam cafe]`, user and viewport in Europe | Café de Jaren, Amsterdam | `Excellent`; navigational question `No` | "cafes in the city of Amsterdam are the expected results" |
| `[amsterdam cafe]`, user and fresh viewport in Maine | Café de Jaren, Amsterdam | `Excellent`; `No` | "a rural area and there is no relevant result in the area, so the strongest matches are cafes in the city of Amsterdam" |
| `[europe]`, user and viewport in the US | Europe | `Navigational` | "If the name of a local business exactly matches the query with no extra words then that business may be a reasonable interpretation of the query and should be rated based on distance from the user or viewport. All other businesses are Bad." |
| `[paris]`, user and fresh viewport in San Francisco | Paris, France | `Navigational` | unless "the query's location intent is within or very close to one of these small US cities" |
| | Paris, Texas | `Acceptable/Bad` (`User Intent`) | "unlikely to satisfy the user intent" |
| `[hunan]`, user and fresh viewport in San Francisco | Brandy Ho's Hunan Food | `Excellent`; `No` | "the dominant intent of this query is for the cuisine" |
| | Hunan province | `Acceptable` | "a less likely, but still viable, intent" |
| `[1600 pennsylvania ave]` | see [Non-Specific / Partial Address](#non-specific-partial-address) | | |

## Business queries

### Non-Chain Business

**Cues** — A business with only one location. Treat exactly like a navigational query.

**Initial rating** — `Navigational` for the correct location; every other result is `Bad` (`User Intent`).

> `[klein high school]` → the school is `Navigational`; Klein Independent School District Central Office → `Bad` (`User Intent`), "not relevant for the query" (p212).

**Several unrelated businesses share the name** — "rate each business independently considering its relevance and distance from the location intent of the query" (p214). Navigational question `No`.

> `[lighthouse]`, user inside a fresh viewport in Dearborn, MI (p214–215): ① The Lighthouse, a pub, "one of the closest results" → `Excellent`; ② Lighthouse Ministries of Free Methodist Church, "about the same distance from the user's location … but is less likely to be the user's intent" → `Good` (`User Intent`).

Before rating any business query, weigh (10.6, p211): other readings of the name ("French Laundry is both a famous restaurant in Napa and a type of laundromat/cleaner"); the number of locations ("If there are many of them (like Starbucks) then the user expects to find locations in or very close to the their location intent"); and population density ("City dwellers are less willing to travel longer distances than suburban and rural users").

### Chain Business

**Cues** — More than one location, from national chains down to small local ones.

**Initial rating** — `Excellent`. A bare chain query is **not** eligible for `Navigational` unless a location modifier pins one unique location.

**Demotions** — Distance, judged against **all real-world chain locations**, not only the results shown. A closer location that was not returned still demotes the ones that were.

"The more locations the chain business has in the area, the closer the results should be in order to be considered relevant. The fewer locations the chain business has in the area, the more you can widen the distance for relevant results." (p216)

> `[whole foods]`, user and fresh viewport in Irvine, CA (p217–219): ① Tustin, "within the user's viewport as well as the closest Whole Foods location to Irvine" → `Excellent`; ② Newport Beach, "in the same metro area, but is outside the user's viewport" → `Good` (`Distance/Prominence`); ③ Laguna Niguel, "in a neighboring city, outside of the viewport and a considerable distance away" → `Acceptable` (`Distance/Prominence`).
>
> Contrast `[starbucks]` (p43): with "many locations close to the user", a branch significantly farther and outside the viewport is `Bad`. A sparser chain keeps such branches at `Good`/`Acceptable`.

**Common wrong answer** — Awarding `Navigational` to the nearest branch of a chain, or judging distance only against the displayed result set. Also: rating a sparse chain's out-of-viewport branch `Bad` by the Starbucks rule.

### Chain With General Location Modifier

**Cues** — Modifier is a locality or area — `[kfc philadelphia]`.

**Initial rating** — Results **inside** the named location get **no distance demotion**: `Excellent` when there are several, `Navigational` when there is only one (10.6.3.1, p219–220). User and viewport are ignored.

**Demotions** — Outside the named location, demote by distance from it and by how many real-world candidates exist inside (p220–221):

| Chain locations inside the named location | Results outside it |
|---|---|
| None | Demoted less severely, by closeness to the named location and how many branches exist; "Ratings may range from Excellent to Bad." |
| Few | Demoted less severely; "Ratings may range from Good to Bad." |
| Many | `Bad` — "there's no need to look outside it." |

> `[Starbucks san francisco]` (p222–224): every Starbucks in San Francisco → `Excellent`; those in Emeryville, Daly City and Pacifica → `Bad` (`Distance/Prominence`).
>
> `[Aldi waco tx]`, user and fresh viewport in Houston (p225–227): the one Aldi in Waco → `Navigational`; Temple, nearby → `Good` (−2, `Distance/Prominence`); Corsicana, significantly farther → `Acceptable` (−3, `Distance/Prominence`), because Aldi stores are sparse around Waco.

### Chain With Specific Location Modifier

**Cues** — Modifier is a street, full address, or a named POI — `[university of kentucky starbucks]` (10.6.3.2, p227).

**Initial rating** — Results satisfying the location intent are **not** demoted for distance. One result there → `Navigational`; several → all `Excellent`; none → treat the modifier as a general one and demote by distance from the specified location (p227–228).

**Demotions** — A branch that doesn't satisfy the specific modifier → `Bad`.

> `[kate spade 789 Madison Ave, New York]` (p228): the branch at that address → `Navigational`; another Manhattan branch → `Bad` (`User Intent`).
>
> `[tacodeli burnet rd]`, user and fresh viewport in Austin (p229–230): two branches on Burnet Rd → both `Excellent`; the one on N. Lamar Blvd → `Bad` (`User Intent`). "if there are no results present on this road, consider the location modifier as a general one and demote results based on distance to the road".

### Back Office and No Physical Location

**Cues** — Mobile-only businesses (locksmith, dog groomer) and administrative offices not open to the public.

**Initial rating** — `Bad`. They carry little or no maps intent.

**Data ratings** — Address from the official website or a consensus of three sources, else `Can't Verify`. Entire address missing → `Can't Verify`. Pin judged against the address in the result; no address present → Pin `Can't Verify`.

**Exception worth knowing** — When the query is for a POI on a named street, a result for that POI **on** the named street whose official address is on a different street can still be `Excellent`.

**Home businesses** (p231): "give businesses running out of a home very low prominence … The most likely relevance rating is Bad, unless there is a likely user intent or the suggestion is similar to a bed and breakfast or other business that a user may want to visit." Back offices: "In most cases the relevance rating will be Bad unless these offices match the specific user intent."

> `[flower shop]`, user and fresh viewport in Provo, UT (p232): Wendy's Flower Affair, "a business run out of a residential home, not a showroom full of flowers" → `Bad` (`User Intent`). Name, address and pin rated as usual, and **not** `Business/POI is closed or does not exist`: "we want to reserve that option for businesses and POIs that truly do not exist."

### Business/POI Does Not Exist

**Cues** — Research shows the business is closed or never existed. That needs evidence the business is no longer operational (p31). A result whose data points to a real business under another name is a data fault, not closure — see [Unclear Results](#unclear-results).

**Initial rating** — Rate relevance **as if it were open**. Check `Business/POI is closed or does not exist`.

**Field gating** — Name, Address, and Pin questions **do not appear**. Produce no data ratings.

**Common wrong answer** — Demoting to `Bad` because of the closure, or reporting data ratings for a gated result.

> `[sushi]`, user in Sunnyvale → a closed sushi restaurant nearby gets the checkbox and `Excellent`, because if it were open it would be one of the best answers. `[hotel]`, fresh viewport over North Shore, CA → North Shore Hotel, no longer at that address → checkbox and `Excellent` (p233).

Expected vs unexpected `PERMANENT_CLOSURE` is a separate axis — see `result-level-issues.md`, which carries the `[gaslight grill]` and `[mcdonalds]` examples (10.8, p258–261).

## Category queries

A category query asks for a group of entities sharing characteristics. "The highest relevance rating most category query results will receive is Excellent." Only category queries with a location modifier are eligible for `Navigational` — see the exception below (10.7, p234).

"Give prominence more weight than distance when rating them" (p234).

Intent bands (p234): primary intent → up to `Excellent`; secondary intent (fits the category but not the user's first choice) → −1, initial `Good`; unlikely intent (technically matches but not an obvious or even secondary intent) → −2, initial `Acceptable`.

### Category Distance Demotion

The rule, verbatim (10.7, p234): "Given how many results are often within close proximity to the location intent, results for category queries are not demoted for distance simply because there is something closer (in the result set or in real life). Instead, use significant increases in distance to group possible results for the appropriate demotions."

- Understand the real-world distribution of all possible results first; that sets what counts as a significant increase. The guideline says the point where demotion starts "will vary depending on how many or few results are available in a given area". The guideline's own figures below set the scale. Don't copy one task's cut-off to another without checking how many candidates the new area has.
- **The scale (p234, p236).** In a dense area "demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away) due to the high number of possible results". The [pizza] ladder (p236): about 1 km and among the closest → Excellent; significantly farther → Good (-1); over 4 km → Acceptable (-2). The sparse ladder, [bicycle path] (p239–240): the closest group, "within 13km" → Excellent; "about 25km away" → Good (-1); "about 30km away" → Acceptable (-2). The more possible results, the sooner the steps come. **Reviewer-confirmed (TELUS feedback, Oct 2026):** `[Food]`, stale viewport, user in Garden Grove, CA with 100+ food places nearby → Puesto at 2.4 km = **Acceptable** (`Distance/Prominence`), "Since there are plenty of restaurants and cafes that are near the user" (10.7). `[food]` has far more candidates than `[pizza]`, so it reaches Acceptable well inside the pizza ladder's 4 km. Count the swept candidates closer than the result: dozens closer means a big step, not a small one.
- Results in the same general range get the same rating. A result is not demoted just because another one is a little closer.
- "No results inside the fresh Viewport should be demoted to Bad for distance alone."

Worked examples:

| Configuration | Example | Grouping |
|---|---|---|
| User **inside** a fresh viewport (10.7.1, p235–236) | `[pizza]`, user and fresh viewport in Campbell, CA, many pizza options | ① Domino's, "At about 1 km away … among the closest" → `Excellent`; "Other results in the same general range would also receive this rating." ② Luigi's, significantly farther → `Good`, "as are all other results in this general range". ③ Pizza My Dear, "over 4km away … significantly further than many other results" → `Acceptable`, demoted −2. |
| User **outside** a fresh viewport (10.7.2, p237–238) | `[guns]`, fresh viewport in New Braunfels, TX, user north of San Antonio | ① EDC TX, inside the viewport → `Excellent`. ② Freddy's Pawn, very close to the viewport → `Excellent`. ③ Guntrap and ④ River City Pawn, significantly farther from the viewport ("in a more rural area, with fewer such stores close by" for ③) → `Good`. |
| **Fewer possible results** (10.7.3, p239–240) | `[bicycle path]`, user and fresh viewport in Kennesaw, GA | ① Deerfield Park, among the closest group, with "other possible results that are within 13km" → `Excellent`. ② Allatoona Creek, "about 25km away … significantly more distant than the closest group of results" → `Good` (−1), "and others in the same general range". ③ Iron Hill Trail Head, "about 30km away" → `Acceptable` (−2), "still within the Acceptable group … given the smaller number of possible results in the area". |
| **Stale** viewport, category with many matches (10.7.4, p241) | `[art]`, user in Chicago | ② Arts & Artisans gallery → `Good` (`User Intent` & `Distance/Prominence`), "demoted due to distance to user as there are many other possible art-related matches in the user's area". |
| Reviewer-confirmed, Oct 2026 | `[Food]`, stale viewport, user in Garden Grove, CA, 100+ food places nearby | Puesto, 2.4 km → `Acceptable` (`Distance/Prominence`), "Since there are plenty of restaurants and cafes that are near the user". |

The examples label these demotions "Significant Distance"; the tool's checkbox for them is `Distance/Prominence` (working practice, not in the guideline).

**Common wrong answer** — Demoting each result one step for every closer competitor, or applying dense-urban distance expectations to a sparse area. Group by significant jumps in distance, and let density set the scale.

### Category Intent Fit

Results must actually belong to the category. Demote via `User Intent` when a result only partly fits, independent of any distance demotion.

> `[art]`, user in Chicago, stale viewport (10.7.4, p241): The Art Institute of Chicago → `Excellent`; Arts & Artisans, an art gallery → `Good` (`User Intent` & `Distance/Prominence`), demoted for distance "as there are many other possible art-related matches in the user's area"; The Art of Pizza → `Bad` (`User Intent`) despite "art" in its name.

### Category Prominence

Prominence carries more weight than distance for category queries (p234). Demote a result that is much less prominent than other possible results via `Distance/Prominence`.

> `[museum]`, fresh viewport, no user location (p242): Solomon R. Guggenheim Museum and 9/11 Memorial & Museum, "highly prominent" → `Excellent`; Houdini Museum, "a small museum that's much less prominent" → `Good/Acceptable` (`Distance/Prominence`); Museum of the Moving Image, much less prominent **and** outside the viewport while there are many options inside it → `Bad` (`Distance/Prominence`).

### Category With Location Modifier

**Initial rating** — Every result **inside** the named location gets the highest initial rating of `Excellent`. **Disregard user and viewport location entirely.**

**Demotions** — Outside the location, demote by distance from it and by how many real-world candidates it contains. Further demote on category fit.

Modifiers take many forms — cities, neighbourhoods, streets, and POIs, as in `[aeropuerto barcelona gasolinera]`.

> `[Food montgomery tx]`, user and viewport outside Montgomery (p243–244): any food provider inside Montgomery → `Excellent`; Taco Bell in Conroe, outside it → `Bad` (`Distance/Prominence`), "Given the large number of places to get food in Montgomery".

### Navigational Result for a Category Query

Sometimes a query that looks like a category with a modifier resolves to one prominent result, which **can** be `Navigational`. Judge it on the actual wording, the real-world candidates, and local knowledge.

**Even when a Navigational result exists, keep treating the query as a potential category query** and consider the other results relevant rather than dismissing them.

> `[hotel kilkenny]` (p245): Hotel Kilkenny, "an exact match to the query" → `Navigational`; Newpark Hotel, Kilkenny → `Excellent`, "there is still a possibility that the intent is for any hotel in Kilkenny".
>
> `[Kilkenny hotel]` (p246): "no result that matches the exact wording of the query" → navigational question `No`; both hotels → `Excellent`.
>
> `[airport berlin]` (p247): "two equally prominent airports in Berlin" → navigational question `No`; Tegel and Schönefeld → both `Excellent`.

### Clear vs Soft Categories

| | Clear category | Soft category |
|---|---|---|
| Example | `[mall]`, `[italian restaurant]` | `[ski shop]`, mapping to the broader Sporting Goods category |
| Rule | Results must belong to that category; those that do not are `Bad` (`User Intent`) | Several result types can satisfy the intent to differing degrees |
| Approach | Straightforward membership test | Research each result; market customs decide what belongs |

The guideline's examples (10.7.8–10.7.9, p248–253):

| Query, setup | Result | Relevance |
|---|---|---|
| `[mall]`, Santa Clara | Sephora inside Westfield Valley Fair | `Bad` (`User Intent`); "If the result had been the entire mall, the result would be rated Excellent." |
| `[airports]`, New York | Terminal 8, JFK | `Bad` (`User Intent`), "a specific terminal and not the airport itself" |
| `[ski shop]`, user and fresh viewport in Denver | Meier Skis, "a shop dedicated to skiing" | `Excellent` |
| | Patagonia (Sports Wear) | `Good` (`User Intent`): "Stores that sell ski clothing would be considered secondary intent" |
| `[italian]`, user and fresh viewport in Houston | Riva's Italian Restaurant | `Excellent`: "The most likely user intent for this query is Italian restaurants" |
| | Cafe Dolce Gelato (Ice Cream) | `Good` (`User Intent`): "An Italian ice cream café is mostly likely a secondary intent" |
| | Prada Houston Galleria | `Bad` (`User Intent`): "An Italian clothing store is an unlikely intent" |

**Common wrong answer** — Applying a strict membership test to a soft category and rating partial fits `Bad` when they deserve a middle rating.

### Parking

"Parking" covers parking lots, garages, and decks. Judge whether the result is the kind of parking the query implies, then apply the normal category distance and prominence demotions.

## Other query types

### Routing Queries

**Cues** — Two distinct locations that are not near each other, separated by a comma or "to" — the user wants directions.

**Initial rating** — **Each of the two endpoint locations is `Excellent`.** Returning either endpoint is the best experience Search can offer. Navigational question `No`.

> `[66 Chandos Pl, London WC2N 4HG Oxford]` (p261–262): Oxford → `Excellent`; 66 Chandos Pl, London → `Excellent`.
>
> `[route to Oxford]` (p262): "This routing query contains only one location" → Oxford is `Navigational`, navigational question `Yes`.

**Common wrong answer** — Rating one endpoint `Bad` because it is not the "real" destination.

### Coordinate and "My Location" Queries

These are rated **differently from everything else in the guideline**. Applies to coordinates and to `[my location]`, `[current location]`, `[where I am]`, and similar.

Draw a **50 m radius** around the queried coordinates, or around the user location for "my location" queries.

| Dimension | Rule |
|---|---|
| Relevance | Exists and within 50 m → `Excellent`. Does not exist, or outside 50 m → `Bad`. **No Navigational results, ever.** A result with any part of its Perfect area inside the circle counts as inside (p265). "If no result can be found within 50m, then the closest address or street up to 100m away will be accepted. If no address or street can be found within 100m, depending on the market, a locality or sub-locality will also be accepted." (p264) |
| Pin Accuracy | Within 50 m → `Perfect`. Outside → `Wrong`. |
| Name and Address Accuracy | Normal guidelines |

**Common wrong answer** — Answering the navigational question `Yes` for a coordinate query, or applying ordinary pin rules instead of the 50 m test.

## Unclear Results

10.10, p265–272. When the business name can't be identified with certainty, or the business does not correspond with the given location and can't be confirmed as closed, use **all** provided information, including fields you do not rate such as URL and phone number. **Never call a business.**

Gather every signal (name, URL, phone, category, pin, street imagery, surrounding entities), then match the outcome the guideline shows. Relevance is always rated as if the result's name and category were correct and the business existed.

| What the research shows | Rating | Guideline case |
|---|---|---|
| A business with the result's name and phone is found in the immediate surrounding area, at a different address | Business exists → no closure box. Name `Correct`, Address `Incorrect`, pin rated on its own. | `[caribou]` → Caribou Coffee, address belongs to the Nike store (p266); `[furniture store]` → Pottery Barn, address belongs to Wells Fargo (p267) |
| All the result's information **except the name** (address, phone, pin, URL) points to a real business at that address under a different name | **Data fault, not closure.** Name `Incorrect` (Name Issue); address and pin rated as usual. When rating the other results, "treat this one as closed/does not exist and don't demote the relevance of other, more distant, results" (p270). | `[bar]` → The Lot Bar, all data points to Round Corner Tavern (p267–268); `[santa's dog grooming]` → Santa's Professional Dog Grooming, data belongs to Paula's Professional Dog Grooming (p269–270) |
| The result's information "does not overwhelmingly point" to the business at that location | Check `Business/POI is closed or does not exist`. | `[holiday inn]` → address is a Sonesta, phone belongs to no business, URL points to no particular Holiday Inn, no Holiday Inn nearby (p268) |
| The data points to two different businesses and "no clear consensus of what the result is pointing to can be made" | Check `Business/POI is closed or does not exist`. | `[gas station]` → Shell name and URL, Mobil address and phone (p270–271) |
| The data belongs to other entities and there is no evidence the business exists, or the data is ambiguous and does not represent a single POI | Check `Business/POI is closed or does not exist`. | `[dinosaur]` → Dinosaur Inc (p272); a job-opening result for `[Salon di jalan tebet timur dalam raya jakarta selatan]` (p272, relevance `Bad` on intent) |
| "a tie in the evidence", or you are rating Search Relevance only | Check `Business/POI is closed or does not exist`, then rate relevance as if it existed. | p266 |
| You can't decide about closure "due to lack of resources" | Assume the business could exist; Name, Address and Pin `Can't Verify`, unless there is an obvious data issue (a missing mandatory address component, a pin in the ocean). | 4.3, p31 |

The checkbox needs evidence: "Use this checkbox to indicate a POI has closed only if there is evidence to prove the business indicated in the result is no longer operational" (p31). Working practice (not in the guideline): a 404 on a guessed URL, a branch missing from a chain locator, aggregator listings and search snippets are not that evidence on their own.

The 50 m circle belongs to coordinate and "my location" queries (10.9.2, p263–265), not to unclear results.

## Top Rating Tips

Official Chapter 11 — the most common rating dilemmas.

**Query is business/POI name + address, result is the address alone.** Relevance `Bad` (`User Intent`) — the user cannot tell whether the result refers to the business they named. Address and pin are rated as usual.
> `[Gary Danko 800 North Point St, San Francisco, California 94109]` → the bare `800 North Point` address result is `Bad`, with Address `Correct` and Pin `Perfect`.

**Query is a street name, result is a single business on that street.** Relevance `Bad` (`User Intent`) — too specific for a broad intent. Name, address, and pin as usual.

**Location intent with a fresh viewport.** User **inside** → the user's location is the intent. User **outside** → results are expected in or near the viewport, no matter how far away the user is. User **missing** → the viewport remains the location intent (p274). When the viewport age is missing, consider the viewport fresh (p25).

**Location intent with a stale viewport.** Consider only the user location. When the user location is missing, fall back to the stale viewport.

**A full address result that does not exist.** Relevance stays `Excellent`; record `Incorrect – Address does not exist` and Pin `Can't Verify`. See [Query Address Does Not Exist](#query-address-does-not-exist).
