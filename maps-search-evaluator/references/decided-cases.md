# Decided Cases

Cases the official guideline (March 2025) has **already ruled on**, quoted verbatim from the rendered PDF.

The guideline is the authority. This file quotes it so you can find a ruling quickly. **Apply a decided case when the task's shape truly matches it.** When the guideline has a more specific ruling for the shape (bank/ATM, an address query answered by the business at that address, transit POIs, service level of the same kind of store), that ruling wins. See [Where the guideline rules the other way](#where-the-guideline-rules-the-other-way).

**Service level is not a department.** §5.18 covers the *same kind of store* at a different level of service: Supercenter vs Neighborhood Market, Nordstrom vs Nordstrom Rack, a store vs its outlet. A **department or separately functioning part** of a business at the same site is §5.1.8 and **Bad in both directions**: a pharmacy, a gas station, a tire centre, a cinema in a mall, a store in a mall. `[costco gas]` → the Costco store is Bad even though "the store and the station are at the same address and share a brand name" (p37). So `[Walmart Pharmacy 80 Waterville Commons Dr]` → Walmart Supercenter at that address is **Bad**, not a service-level Good. The bank/ATM rulings are the only exceptions, because the guideline names them explicitly (p62–63).

Look the shape up here **before** forming a view on relevance, not after.

## Contents

- [How to search the source](#how-to-search-the-source)
- [Lack of connection — Bad because the result is not what the query asked for](#lack-of-connection--bad-because-the-result-is-not-what-the-query-asked-for)
- [Where the guideline rules the other way](#where-the-guideline-rules-the-other-way)
- [The three defences the guideline rejects for these shapes](#the-three-defences-the-guideline-rejects-for-these-shapes)
- [Distance ladder — many possible results](#distance-ladder--many-possible-results)
- [Distance ladder — few possible results](#distance-ladder--few-possible-results)
- [Distance ladder — category queries](#distance-ladder--category-queries)
- [Applying a case to a new task](#applying-a-case-to-a-new-task)

---

## How to search the source

> **The extracted text contains non-breaking spaces.** `grep "Rate Bad"` returns **zero hits** even though seven Bad cases exist. An agent trusting that grep would conclude the guideline never rates anything Bad. Always normalise the NBSP (U+00A0) to a plain space first.

```bash
python3 - <<'PY'
import re
p = "TELUS-TASKS/maps-requal-extracted/text.md"
t = open(p, encoding="utf-8").read().replace("\u00a0", " ")
for m in re.finditer(r"Rate (Bad|Excellent|Good|Acceptable|Navigational)\b", t):
    print(re.sub(r"\s+", " ", t[max(0, m.start() - 700):m.end()]), "\n---")
PY
```

A `grep` that tolerates the NBSP as a single character also works: `grep -nE "Rate.(Bad|Excellent|Good|Acceptable)" TELUS-TASKS/maps-requal-extracted/text.md`

## Lack of connection — Bad because the result is not what the query asked for

All seven sit in one table in §5.1.8 *Lack of Connection* (p36–37). Reasons are the guideline's own words.

| Query | Result returned | The guideline's reason | Rating |
|---|---|---|---|
| `[airport]` | Santa Cruz Boardwalk | "no connection between the query and the result" | **Bad** |
| `[Raging Waters 2333 South White Rd San Jose]` | 2333 South White Rd | "correct address, but does not include the business named in the query, so users will have no way of knowing if this is truly connected to the business or not" | **Bad** |
| `[Raging Waters]` | 2333 South White Rd | "Query is the name of a business and result is for the correct address, but does not include the business name" | **Bad** |
| `[valley fair mall]` | Macy's, inside that mall | "Result is for a store, not a mall. This store is inside the requested mall, but does not satisfy the intent of the query, which is the whole mall" | **Bad** |
| `[macy's]` | Westfield Valley Fair, the containing mall | "This mall contains the requested store, but this result is the whole mall, not the single store the user asked for" | **Bad** |
| `[costco]` | Costco Gasoline, 1601 Coleman Ave | "The store and the station are at the same address and share a brand name, **but the result is not what the user asked for**" | **Bad** |
| `[costco gas]` | Costco store, 1601 Coleman Ave | same wording, reversed | **Bad** |

The same shape appears elsewhere in the guideline:

| Query | Result | Guideline | Rating |
|---|---|---|---|
| `[The Pruneyard]` | Pruneyard Cinemas, same address | "Even though the cinema shares the mall's name and address, it does not match the query intent" (5.14, p54) | **Bad** (User Intent) |
| `[mount rushmore]` | Mount Rushmore Gift Shop; Mount Rushmore KOA campground | "not the park the user asked for" (10.4, p205) | **Bad** (User Intent) |
| `[mall]` | Sephora, inside Westfield Valley Fair | "the result is a specific store, which the user did not ask for" (10.7.8, p248) | **Bad** (User Intent) |
| `[airports]` | Terminal 8, JFK | "a specific terminal and not the airport itself" (10.7.8, p248) | **Bad** (User Intent) |
| `[Gary Danko 800 North Point St …]` | 800 North Point, bare address | "the user cannot be certain that the query and the result refer to the same thing" (10.6.1 p213; 11.1 p273) | **Bad** (User Intent) |

**What makes these Bad.** In every row the query names entity A and the result is entity B (inside A, containing A, or a same-brand sibling at the same address that does a different job), **and B does not give the user what the query asked for**. That last part is the reason. The guideline says it in its own words: "the result is not what the user asked for and does not satisfy the query intent." Being inside, containing, or sharing a brand and address is not Bad on its own. The next section lists the shapes where the guideline rates such a result highly. Data dimensions are still rated normally: Bad relevance does not imply a wrong name, address or pin.

## Where the guideline rules the other way

These results also share a brand, an address or a location with what the query names, and the guideline rates them well because they serve the query. When a task matches one of these shapes, this ruling wins over the lack-of-connection table.

| Query | Result | Guideline | Rating |
|---|---|---|---|
| `[bank of america]` | Bank of America branch, or Bank of America ATM at the same address | "When the query is for a bank or a general bank brand, an ATM or a branch location of that specific brand are equally relevant." (5.18, p62) | **Excellent** (both) |
| `[ATM]` | Citibank branch | "Since many branches contain ATMs, and would be able to provide the same level of service as an ATM, this result usually fulfills the user's intent." (5.18, p63) | **Excellent** |
| `[ATM]` | a bank branch that research shows offers no cash services | "Note that if research indicates the result does not offer cash services, rate it Bad." (p63; the note sits on the bank-branch row) | **Bad** |
| `[ATM]` | Citibank ATM inside a 7-Eleven | "It satisfies the primary intent of the category." (p63) | **Excellent** |
| `[One Ferry Building #3 San Francisco, California 94111]` | The Slanted Door, the business at that address | "The query is for an address and the result is the business at this address. Including the business name provides additional correct information." (5.14, p54) | **Navigational** |
| `[12112 sugarloaf key st tampa fl 33626]` | Camden Westchase Park Apartments, at that address | "The result includes the name of the business, which is located at this address." (10.1, p180) | **Navigational** |
| `[220 yonge st toronto]` | CF Toronto Eaton Centre / Indigo inside it, same address | The mall is Navigational "due to its prominence"; the bookstore "is demoted to Good because it is less prominent than the Eaton Centre" (10.1, p181–182) | **Navigational** / **Good** |
| `[220 yonge st toronto]` | Moneysworth & Best shoe repair, same address; Subway at 260 Yonge St | The shoe repair is "much less prominent and a much less likely intent than other stores in the mall"; Subway "is not located at 220 Yonge Street" (p183–184) | **Acceptable** (Distance/Prominence) / **Bad** (User Intent) |
| `[1141 Highbury Ave, London, Ontario]` | Swiss Chalet, Wings Kitchen, Fast Photo, Globally Local, all at that address | "of similar prominence. They are all equally likely to be the intent of a user with this query. This means that all results can be rated Excellent." (p185) | **Excellent** (all four) |
| a transit POI | another transit POI at the queried one | "Other transit POIs at the queried transit POI should be treated as secondary intent with an initial rating of Good, but can also be considered Acceptable if the result is less likely to satisfy the user's intent." (5.15, p54) | initial **Good** |
| `[hamburg airport]` | Hamburg Airport Station | "Result refers to the train station at Hamburg Airport." (5.16, p55) | **Good** (User Intent) |
| `[san francisco]` | San Francisco International Airport | "the airport within the queried locality, which satisfies the secondary transit intent" (5.14, p54) | **Good** (User Intent) |
| `[mall of America]` | Mall of America Station | "Even though the station has the same name as the POI, it is not prominent and therefore demoted." (5.16, p56) | **Good/Acceptable** (User Intent & Distance/Prominence) |
| `[mission & 14th street]` | Mission St & 14th St Bus Stop | "users tend to look for intersections when seeking transit POIs" (5.14, p53) | **Good/Acceptable** (User Intent) |
| `[nordstrom rack]` | Nordstrom, a full-price store | "The result satisfies the query intent, but to a lesser degree." (5.18, p62) | **Good** (User Intent) |
| `[walmart supercenter]` | Walmart Neighborhood Market | "Query is for a store with specific level of service." (5.18, p62) | **Good** (User Intent) |

## The three defences the guideline rejects for these shapes

Each is a plausible argument for rating a lack-of-connection result higher. Each is explicitly considered and overruled in the first table:

1. **"Same address."** Rejected twice, in both Costco rows, in those exact words.
2. **"Shares a brand name."** Rejected in the same sentence, both times.
3. **"It is inside / it contains the thing they asked for."** Rejected in the Valley Fair and Macy's rows.

These defences fail there because the result still doesn't serve what the query asked for. They are not rejected everywhere: the bank/ATM, address-to-business and transit rows above show the guideline accepting a same-address or same-brand result when it does serve the query.

A fourth (working practice, not in the guideline): *"navigating there gets the user to the right building"* doesn't rescue a result that isn't what the user asked for. The Costco store and its gas station are one site, and the guideline still rates both directions Bad.

**Applications on past tasks** (the skill's own applications, not guideline examples):

| Task query | Result | Matching case | Rating |
|---|---|---|---|
| `[walmart in Elkton, MD]` | Walmart Pharmacy, a department inside the Supercenter, same address | `[costco]` → Costco Gasoline | **Bad** (User Intent) |
| `[Walmart Pharmacy 80 Waterville Commons Dr, Waterville, ME]` (TELUS practice quiz, Oct 2026) | Walmart Supercenter, same address | `[costco gas]` → Costco | **Bad** (User Intent) |
| `[walmart in Elkton, MD]` | Walmart Connection Center, same | `[costco]` → Costco Gasoline | **Bad** (User Intent) |
| `[loves travel stop Boise, ID]` | Love's Truck Care, same address | `[costco]` → Costco Gasoline | **Bad** (User Intent) |
| `[Chevron 225 Langley Drive Lawrenceville GA]` | 225 Langley Dr, bare address | `[Raging Waters …address]`, 11.1 | **Bad** (User Intent) |
| `[211 w119th st, Pretty flawless hair, Chicago]` | 211 W 119th St, bare address | `[Raging Waters …address]`, 11.1 | **Bad** (User Intent) |

## Distance ladder — many possible results

`[starbucks]`, user and fresh viewport in San Francisco, user **inside** the viewport (5.6, p43). Verbatim:

| Result | Rating | The guideline's words |
|---|---|---|
| ① 865 Market Street | **Excellent** | "for Starbucks locations that are in close proximity to the user" |
| ② 170 O'Farrell St | **Good** (Distance/Prominence) | "for locations that are a bit farther away from the closest relevant locations to the user" |
| ③ 264 Kearny St | **Acceptable** (Distance/Prominence) | "for relevant locations that are even farther away from the user but still inside the viewport" |
| ④ 580 California St | **Bad** (Distance/Prominence) | "When there are many locations close to the user, rate Bad for locations that are significantly farther away **and** outside the viewport" |
| ⑤ 140 Mason Street | **Excellent** | "in close proximity to the user, even if they are outside the viewport" |

What this settles. **Multiple results can be Excellent**: ① and ⑤ both are. And **for a user inside a fresh viewport with many locations close to the user**, Bad on distance needs both conditions: significantly farther *and* outside the viewport. Results inside the fresh viewport can't be rated Bad for distance alone (2.3.2 p24; p41).

That two-condition test belongs to this configuration only. Others work differently:

| Configuration | Rule | Source |
|---|---|---|
| User **outside** the fresh viewport, many possible results inside it | Every result inside the viewport is Excellent. "When there are many possible results within the viewport, including those not returned for rating (purple dots), rate Bad for results outside it." The same ⑤ 140 Mason Street that was Excellent above is **Bad** here. | 5.6, p44 |
| User **outside** a large fresh viewport with a limited number of possible results in it | A result outside the viewport that is relatively close: "Because there are a limited number of possible results within the viewport and this one is relatively close, demote to Good or Acceptable." | 5.11, p49 |
| User **inside** a fresh viewport, a chain much sparser than Starbucks (`[whole foods]`, Irvine) | Closest, inside the viewport → **Excellent**; "in the same metro area, but is outside the user's viewport" → **Good**; "in a neighboring city, outside of the viewport and a considerable distance away" → **Acceptable**. Outside the viewport is not Bad here. | 10.6.2, p217–219 |
| User **inside** a large fresh viewport, few results (`[great wolf lodge]`) | A result inside the viewport but very far from the user is Acceptable (Niagara Falls). Results "very far away from the user" and "also outside the fresh viewport" are **Bad** (Pocono Mountains, Traverse City). | 5.11, p50 |
| **Stale** viewport | "the user's position is considered the location intent whether the user is inside or outside of the viewport." Demote by distance from the user; the fresh-viewport rules above don't apply. | p41; 11.4, p275 |
| **Explicit** location in the query | User and viewport are ignored. `[bus station in san francisco]` → Sacramento Bus Station is **Bad** (Distance/Prominence): "quite far from San Francisco. There are closer real world results we could return." `[Starbucks san francisco]` → Starbucks in Emeryville, Daly City and Pacifica are **Bad** "since there are so many Starbucks to choose from in San Francisco." | p60; 10.6.3.1, p223–224 |

## Distance ladder — few possible results

`[zara]`, user and fresh viewport in North Miami Beach, FL (5.7, p45). Verbatim:

| Result | Rating | The guideline's words |
|---|---|---|
| ➀ 19501 Biscayne Blvd, Aventura | **Excellent** | "for the closest Zara location, **even when outside the fresh viewport**" |
| ② 420 Lincoln Rd, Miami Beach | **Good** (Distance/Prominence) | "When there aren't any possible results in the fresh viewport, rate Good for locations that are a bit farther away from the user/viewport" |
| ③ 590 Collins Ave, Miami Beach | **Good** (Distance/Prominence) | identical wording |
| ④ 701 S Miami Ave, Miami | **Good** (Distance/Prominence) | identical wording |
| ⑤ 7535 N Kendall Dr, Miami | **Acceptable** (Distance/Prominence) | "The Zara store is located significantly further away than the second closest stores and is therefore rated Acceptable." |

**In sparse markets, results a bit farther away group together in Good, and significantly farther ones drop further.** Three Zara stores share one Good band, and the one significantly farther drops to Acceptable. The other few-results examples follow the same pattern:

| Example | Ratings | Source |
|---|---|---|
| `[Wartestraße]`, user and fresh viewport close to Berlin, four streets in Germany | Excellent / Good / Good / Acceptable. Siegen and Wiesbaden are at a similar distance and get the same rating; Geislingen is "significantly farther away". | 5.8, p46 |
| `[american legion]`, Bismarck, ND (rural) | Excellent / Good / Acceptable / Acceptable | 5.9, p47 |
| `[great wolf lodge]`, user inside a large fresh viewport | Excellent / Excellent / Good / Acceptable / Bad / Bad | 5.11, p50 |

## Distance ladder — category queries

Category queries have their own grouping rule ("significant increases in distance", 10.7, p234): "In this example, demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away) due to the high number of possible results. This distance will vary depending on how many or few results are available in a given area." Verbatim ladders:

| Example | Result | Rating | The guideline's words |
|---|---|---|---|
| `[pizza]`, user and fresh viewport in Campbell, CA (10.7.1, p236) | ① Domino's | **Excellent** | "At about 1 km away, this pizza place is among the closest results to the user, who is in an area with many pizza options. Other results in the same general range would also receive this rating." |
| | ② Luigi's | **Good** (Significant Distance) | "significantly further away from the user … as are all other results in this general range" |
| | ③ Pizza My Dear | **Acceptable** (Significant Distance) | "over 4km away from the user, which is significantly further than many other results. It is demoted -2 for distance." |
| `[bicycle path]`, user and fresh viewport in Kennesaw, GA (10.7.3, p239–240) | ① Deerfield Park | **Excellent** | "among the closest results … other possible results that are within 13km" |
| | ② Allatoona Creek | **Good** (Significant Distance) | "about 25km away … significantly more distant than the closest group … demoted by -1" |
| | ③ Iron Hill Trail Head | **Acceptable** (Significant Distance) | "about 30km away … given the smaller number of possible results in the area … a demotion of -2" |
| **Reviewer-decided (Oct 2026):** `[Food]`, stale viewport, user in Garden Grove, CA, 100+ food places nearby | Puesto, 2.388 km | **Acceptable** (Distance/Prominence) | "Since there are plenty of restaurants and cafes that are near the user" (10.7) |

"No results inside the fresh Viewport should be demoted to Bad for distance alone" (p234). More category examples (`[guns]`, `[art]`, `[museum]`, `[Food montgomery tx]`) are in `query-family-playbook.md` → Category Distance Demotion.

## Applying a case to a new task

Match on **shape**, never on the business:

1. Does the guideline have a specific ruling for this shape: bank or ATM, an address query answered by the business at that address, a transit POI at the queried POI, a service-level mismatch between two versions of the **same kind of store**? A department or a different function at the same site is not one; go to step 2. → [Where the guideline rules the other way](#where-the-guideline-rules-the-other-way). That ruling wins.
2. Does the query name entity A while the result is B (inside A, containing A, or a same-brand sibling with a different function), and B doesn't serve what the query asked for? → the lack-of-connection table. **Bad.**
3. Does the query name a business *and* an address, while the result is the bare address? → `[Raging Waters]`, 11.1. **Bad.**
4. Is this a distance call? → count the real-world candidates from the recon's Phase 3 table first, then pick the ladder for the actual configuration: user inside or outside, fresh or stale viewport, explicit location, many or few results, category or chain. Use the guideline's figures where it gives them (500 m, ~1 km, 4 km+, 13/25/30 km); they set the scale, the candidate count sets where the steps fall.
5. Only when no case matches do you reason from the general rules in `relevance.md`.

State which case you applied in the chat output's evidence line. When the task differs from a case in a way the guideline treats as relevant (a different viewport configuration, a bank/ATM pair, a transit POI), say which ruling you used instead and cite its page.
