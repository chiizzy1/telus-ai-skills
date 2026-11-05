# Decided Cases

Every worked example in the Search Geo guideline, by query family. Look the shape up here **before** forming a view, and apply a case when the shape truly matches. Explanations are the guideline's, condensed; quoted text is verbatim. Feature and restaurant-type examples are in `feature-research.md`.

"Expected" is the kind of result the guideline says should generally be expected, sometimes with the real-world fact. Check the same thing for your own query, since its facts may not transfer.

## Contents

- [Rated examples: location modifiers](#rated-examples-location-modifiers)
- [Navigational question examples](#navigational-question-examples)
- [Intent examples by family](#intent-examples-by-family)
- [Intro examples, not ruled on](#intro-examples-not-ruled-on)
- [No maps location intent](#no-maps-location-intent)

## Rated examples: location modifiers

These are the only examples with rated result cards. `[macy's st louis]` (p6) also states a rating in its row, below.

**`[Find me a starbucks in San Francisco]`**, user in San Francisco. Navigational: **No** (p7–10). General modifier, many options. Expected: "Any Starbucks within the city of San Francisco". Being nearby doesn't rescue a result: Daly City is next to San Francisco (real-world fact, not in the explanation) and is still `Bad`.

| Result | Rating | Why |
|---|---|---|
| Starbucks, 2165 Polk St, San Francisco | `Excellent` | One of many in the specified location |
| Starbucks, 1231 Market St, San Francisco | `Excellent` | Same |
| Starbucks, 1555 40th St, Emeryville | `Bad` (Distance/Prominence) | "outside of the boundaries of the specified location", "so many Starbucks to choose from in San Francisco" |
| Starbucks, 601 Westlake Center, Daly City | `Bad` (Distance/Prominence) | Same |

**`[Open hours for Aldi waco tx]`**, user in Houston. Navigational: **Yes** (p11–13). General modifier, few options. Expected: "Any Aldi within the city of Waco, Texas". The `Yes` comes from research narrowing the chain to one branch (p12), not from the query's wording.

| Result | Rating | Why |
|---|---|---|
| ALDI, 1220 N Valley Mills Dr, Waco | `Navigational` | The modifier narrows the chain to one location |
| ALDI, 3310 S 31st St, Temple | `Good` (Distance/Prominence) | Not in Waco, very few Aldi in the area: "demoted -2 for distance from the highest possible initial rating of Navigational" |
| ALDI, 3623 W State Highway 31, Corsicana | `Acceptable` (Distance/Prominence) | "demoted -3 … because it is significantly farther from the area of expected results" |

**`[Call Kate Spade on Madison Ave]`**, user in San Francisco. Navigational: **Yes** (p14–15). Specific modifier, one result. Expected: "The Kate Spade on Madison Ave."

| Result | Rating | Why |
|---|---|---|
| Kate Spade New York, 789 Madison Ave, New York | `Navigational` | The only one on Madison Ave |
| Kate Spade New York, 205 Columbus Ave, New York | `Bad` (User Intent) | A Kate Spade in New York, but "does not satisfy the specific location modifier" |

**`[reviews of Taco Deli on Burnet]`**, user in Austin. Navigational: **No** (p16–18). Specific modifier, more than one. Expected: "Any branch of Tacodeli found on Burnet Road in Austin". A chain plus a street "may suggest the user is looking for a unique location" (p17); only research shows whether it is, so don't answer `Yes` from the wording.

| Result | Rating | Why |
|---|---|---|
| Tacodeli, 12001 Burnet Rd, Austin | `Excellent` | "two branches of this restaurant on the same road. Both will receive a rating of Excellent" |
| Tacodeli, 7301 Burnet Rd, Austin | `Excellent` | Same |
| Tacodeli, 4200 N. Lamar Blvd, Austin | `Bad` (User Intent Issue) | Not useful to a user "searching only for locations along Burnet Road" |

**`[Phone number for dollar store on Crotty Rd]`**, user in El Dorado, Arkansas. Navigational: **No** (p18–20). Specific modifier, none there: "consider the specific location modifier to be a general one and demote results based on distance to the modifier". Expected: "Since no Dollar General is found on that road, rate closest to road." Only Dollar General is considered; the road is E Crotty Rd, Norphlet (map).

| Result | Rating | Why |
|---|---|---|
| Dollar General, 6010 N West Ave, El Dorado | `Excellent` | "one of the closest to the modifier when no store could be found on the named street" |
| Dollar General, 107 E 7th St, Smackover | `Excellent` | Same |
| Dollar General, 2207 N West Ave, El Dorado | `Good` (the page names no label; the reason is Distance/Prominence) | "not amongst the closest to the modifier and is demoted for distance" |

**`[I need directions to green Tara yoga studio on Fairmont]`**, user in Cleveland (p21). Result "I couldn't find any places matching 'green tara yoga studio'": `Bad` (the page names no label). The studio exists on Fairmount Blvd. No pins were placed; the image shows the user's position, not a result. This page has no navigational row.

**`[find occasions on route 59]`**, user in Rochester Hills, Michigan (p22). Result "I couldn't find any places matching 'occasions' near Route 59, Rochester Hills, MI": `Excellent`. The business does not exist. No pins were placed; the image shows the user's position, not a result. This page has no navigational row.

## Navigational question examples

From p44. Each is "based on the expected maps result(s), found (or not found) within each query, not the entire query" (p43).

| Query | User location | Expected | Answer | Why |
|---|---|---|---|---|
| `[What is the telephone number of Hott nails on Darlington Road beaver Falls Pennsylvania]` | Beaver Falls | Hot Nail, Darlington Road, Beaver Falls | **Yes** | "only one real-world result that could completely satisfy the user intent: Hot Nail at 2652 Darlington Road #70 in Beaver Falls, PA" |
| `[Is Olive Garden open on December 25 Christmas Day]` | Gary, Indiana | Olive Garden | **No** | "not a reference to a specific Olive Garden but to all Olive Gardens" |
| `[Call Burger King on Florida Avenue]` | Tampa | Burger King on Florida Ave | **No** | "more than one Burger King on Florida Ave in Tampa" |
| `[Reviews on PROTELUS insoles]` | Yardley, Pennsylvania | None | **No** | Doesn't refer to a physical location |
| `[how far is the drive from paris charles de gaulle airport to beaune france]` | Nashville | CDG, or the city of Beaune | **No** | Multiple locations; "any of them can be rated Excellent" |

## Intent examples by family

All have maps location intent. The expected result is in the last column. These types "include, but are not limited to" those below (p4).

**POI name (§2.1, p5).** A unique POI's intent may be clear wherever the user is. Otherwise consider the user's location.

| Query | User | Expected |
|---|---|---|
| `[empire state building]` | New York | The building in New York City |
| `[mcdonalds]` | Chico, California | McDonald's near the user. "Chains are considered POIs" |
| `[san francisco zoo]` | Las Vegas | The zoo; the intent is clear from another city |
| `[hunstville string shop]` | Section, Alabama | Single music store in Huntsville, about an hour away. The store's name "is missing an 's' after 'String,' but the intent of the query is clear" |

**Address (§2.2, p5–6).** Full or partial, no POI name. Research that it exists. May be coordinates, "mostly returned as address or a corresponding POI where appropriate". Rate those under `../../maps-search-evaluator/references/query-family-playbook.md`.

| Query | User | Expected |
|---|---|---|
| `[16844 Normandy St]` | Detroit | Partial; research around the user. It exists in Detroit |
| `[548 Bastogne Dr Akron, Ohio]` | Akron | The specific address |
| `[917 S 87th St Omaha, NE]` | Fort Collins, Colorado | Explicit, so the user's state doesn't matter |
| `[childress tx]` | Alhambra, California | Explicit, so the user's state doesn't matter |

**POI + location (§2.3, p6).** Always research that the POI exists there.

| Query | User | Expected |
|---|---|---|
| `[Tim Hortons on Vanborn Road]` | Detroit | The one on Van Born Drive in Taylor, a short distance away |
| `[Tods on Oakstreet]` | Chicago | Tod's on Oak Street; odd spelling, understandable |
| `[Sports clips haircuts 3900 Sisk Rd.]` | Modesto | Sport Clips at this address; name slightly wrong, clear intent |
| `[macy's st louis]` | St Louis | "Any Macy's within the city of St. Louis would be considered Excellent" |

**Directions (§2.4, p23).** To an address, named POI or named POI at a location. "Note that users do not always get the POI names or address details right, so you must do research to understand whether or not the locations exist where the users think they do."

| Query | User | Expected |
|---|---|---|
| `[give me directions to McDonald's on David Ward Drive in Conway Arkansas please]` | Conway | 1440 Dave Ward Drive; street slightly wrong |
| `[give me directions to McDonald's]` | Conway | More than one; "the one closest to the user is the most likely intent" |
| `[Directions to Jeremiah's on Monroe Avenue]` | Rochester, New York | Jeremiah's Tavern on Monroe Ave |
| `[Directions to Walgreens on Clarksville highway]` | Nashville | Walgreens on Clarksville Pike |

**On my route (§2.5, p23–24).** A specific POI or category "on the route or on the way". Route and destination are unknown, so any instance near the user.

| Query | User | Expected |
|---|---|---|
| `[Find a Starbucks on my route]` | Oceanside, California | Any Starbucks near the user |
| `[give me a Bank of America on my route]` | Sarasota | Any Bank of America near the user |
| `[Find me a giant eagle on the way]` | Cleveland | Any Giant Eagle near the user |
| `[find gas on my route]` | Pahrump, Nevada | Any gas station near the user |

**Hours (§2.6, p24).** Opening or closing times, or hours on specific days. If the POI isn't unique, check whether a specific location is asked or the query is general, about any location.

| Query | User | Expected |
|---|---|---|
| `[what time does Office Depot on College Parkway open]` | Cape Coral | The one on College Parkway in Fort Myers, though one exists in the user's town |
| `[is the Erie county courthouse open on Saturday the eighth]` | Erie | The courthouse |
| `[What time does Rite Aid on Governor Drive close]` | San Diego | The Rite Aid on Governor Drive |
| `[Is Best Buy open on Christmas]` | Washington, DC | Any Best Buy close to the user |

**Phone or address (§2.7, p25).** Often very specific.

| Query | User | Expected |
|---|---|---|
| `[Give me the address for big lots on S. Cobb Dr.]` | Marietta | Big Lots, 3791 S Cobb Drive, Smyrna |
| `[What is the number of PNC Bank on Michigan Road]` | Indianapolis | PNC Bank, 7910 Michigan Road |
| `[what is the address of KeyBank on eight and state]` | Erie | KeyBank at Eighth and State |
| `[find the phone number for Trader Joe's on Willow Avenue in Clovis California]` | Fresno | The Clovis one, though one exists in Fresno |
| `[Find the number for meals on wheels]` | Dallas | More than one; those closest to the user |

**Call (§2.8, p25–26).** Has intent "because the user may wish to locate the POI in the present or future".

| Query | User | Expected |
|---|---|---|
| `[call Walmart on Matthews Pineville Road]` | Charlotte | Walmart Supercenter on Pineville Matthews Road; street mixed up |
| `[call Publix on 23rd St., Panama City, FL]` | Panama City | The Panama City one, though another is on 23rd in Lynn Haven |
| `[call wax on wheels]` | Ocean City, Maryland | The only Wax on Wheels in Ocean City, though no location was given |

**Category (§2.9, p26).** A type of business, service or other POI, in a named place or near the user.

| Query | User | Expected |
|---|---|---|
| `[Hairstylist on Park Avenue]` | New York | Any hairstylist on Park Avenue |
| `[Find a boutique on Barricks Road in Charlottesville Virginia]` | Charlottesville | A boutique on Barracks Road, or in a shopping center by that name |
| `[Italian restaurants]` | Chicago | Near the user |
| `[grocery store]` | Total, Montana | In the user's location |

**Menu or review (§2.12, p40).** Chains or unique locations.

| Query | User | Expected |
|---|---|---|
| `[Reviews on Bella Santé Med Spa]` | Boston | Three locations; rate relative to the user under Maps Search rules |
| `[Does McDonald's have soup on their menus]` | Bay City, Michigan | Any McDonald's close to the user |
| `[Look up the menu for Santucci's pizza on Broad Street]` | Philadelphia | Three locations, but clear which one |
| `[Menu for Sinbad restaurant and Café on Lyons Road in Boca Raton Florida]` | Boca Raton | A single location |

**Other (§2.13, p41).**

| Query | User | Expected |
|---|---|---|
| `[where is the nearest business supply store that is not on the base Luke Air Force Base I cannot get on there]` | Glendale, Arizona | Stores **not** on the base, though it's the only named location |
| `[direct me to the cell phone lot on the international airport in Calgary]` | Louisville | A specific parking lot at Calgary airport |
| `[How do I get from Phoenix to Flagstaff]` | Phoenix | Routing; "either of the named locations could be the intent" |

## Intro examples, not ruled on

p3 offers these as queries that "may contain a reference to a physical location", and says some queries will have no intent. It doesn't rule on any of them: `[Discount Tire on Camelback Road]`, `[Take me to Hertz on Hamilton Street]`, `[Call State Farm Insurance on 101 W. 5th St. in El Dorado]`, `[Fast food near me]`, `[Calam rv resorts Arizona]`, `[Sweden]`, `[Best Western]`. All read as having intent, which is this skill's inference.

## No maps location intent

All rated `Bad` (p3, p41), navigational `No` (p3), with a comment (p45).

| Query | User | Why |
|---|---|---|
| `[Bears were on Polasky highway]` | Baltimore | "impossible to determine the intent of this poorly transcribed query" |
| `[Reviews on the Bradford exchange]` | Yakima | "an online-only business that has no physical locations" |
| `[Reviews on PROTELUS insoles]` | Yardley | A shoe insert, not a physical location |
| `[where is the routing number on a check]` | New York | About a number on a check |
| `[i'm hungry]` | Boise | "about how the user feels" |
| `[dinner is at six]` | Kailua, Hawaii | Doesn't refer to a physical location |
| `[what does the hotel]` | Elkhorn, Wisconsin | "refers to a physical location (a hotel), but has no maps intent" |
| `[do you want to do quick dinner]` | Scottsdale | Doesn't refer to a physical location |
| `[it's not like that you've had's pizza menu]` | Pasadena | Contains "pizza menu" but has no intent |
| `[they wanna go to eat]` | Ho Chi Minh City | Contains "eat" but has no intent |
| `[eureka temperature]` | Eureka, California | Weather |
| `[time in new york city]` | Las Vegas | A "time in" query |
| `[nokona left handed baseball gloves]` | Mill Creek, Washington | "a very specific product request that will not be reflected in maps results" |
| `[facebook]` | Cranston, Rhode Island | "a company that users primarily interact with online" |
| `[creamed corn]` | Hilo, Hawaii | "a specific product, not a category of products, like 'food'" |
| `[love seats]` | Omaha | A specific product that "would not be reflected in maps results". "A query about a high-level category like 'furniture' has maps location intent" |

Named without a row: Groupon and LinkedIn (online brands), and "spaghetti carbonara", "jimmy choo pumps" and "deep gum cleaning" (products and services), against "restaurants", "shoe store" and "dentist", which have intent (p41).
