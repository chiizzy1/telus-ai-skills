# Comment Examples

Task-facing comments get pasted verbatim into the rating tool's "Comment and Link" box, where a reviewer reads them. `rating-contract.md` says **when** a comment is mandatory. This file says **what it must contain and how it reads**. The content rules come from the guideline (§1.3.6, p17, and the example table on p18). The plain-sentence style is working practice.

The examples are modelled on real tasks and on the guideline's own examples. Copy the shape, not the words.

## Contents

- [What every comment contains](#what-every-comment-contains)
- [Worked examples by trigger](#worked-examples-by-trigger)
- [Anti-patterns](#anti-patterns)
- [Links](#links)

---

## What every comment contains

Two sentences, occasionally three. Plain words.

1. **The user intent.** Open with `The query is for …` and say what the user wanted, not what the result is. When the viewport carries the intent, say "the area the user is viewing". When the query names a place, name it.
2. **The demotion and its size**, in the form p18 uses: "Demoted -1 for a few closer real world locations in the Middletown/Anchorage area". Count steps from the highest possible initial rating. From Excellent, Good is -1, Acceptable -2 and Bad -3 (p41). From Navigational, count one more step: "demoted -2 for distance from the highest possible initial rating of Navigational and rated Good" (p226), and "demoted -3 from the highest possible initial rating of Navigational to Acceptable" (p227). Fixed sizes: secondary intent -1, unlikely intent -2 (p234); unexpected `PERMANENT_CLOSURE` -2 (p69). A result that doesn't meet the intent at all is "rated Bad", not demoted.
3. **The guideline section** behind every demotion and every data rating that is not `Correct`/`Perfect`, written `(Guideline 5.6)` at the end of the sentence it supports. p17 says: "If the demotion is due to a guideline instruction, note the guideline section you used to make your decision." Cite the section that holds the rule you actually applied, numbered as in the March 2025 guideline.
4. **Corrections with their source.** For incorrect information, give the correct value and a link that leads directly to it. If the link doesn't lead directly to it, say how to get there from the linked page (p17). The p18 model: `Correct street number is: 332 W El Camino Real, Sunnyvale, CA 94087 as found on the official site: https://www.patelco.org/locations/sunnyvale`
5. **Coordinates for any pin that is not `Perfect`.** The p18 model: `Wrong pin: correct location is: 52.368067, 4.895389`. If the pin was hard to determine or couldn't be verified, add the coordinates and links to the resources you used (p119).
6. **Closure, when it is the reason.** If you tick the closure checkbox, say what showed the business is no longer operational, with the link. If an unexpected `PERMANENT_CLOSURE` status caused a -2 demotion, say so (5.19.2). Closure alone never makes a result Bad (4.2.2).
7. **Short, specific, and in English**, whatever the test locale (p17). Leave personal data out (working practice).

House style (working practice): name a competing result by its name or street, not by a distance figure. A reviewer can check "the Front Street branch is closer" at a glance, but has to decode "3.8 km versus 0.4 km". Distances go in the chat output's Evidence line.

## Worked examples by trigger

Each heading names the rating the comment defends.

**Distance demotion, a closer option was returned.** Relevance `Good` (Distance/Prominence)

> `The query is for a Chase Bank near the user. Demoted -1 because the Front Street branch is closer than this Montague Street branch (Guideline 5.6).`

**Distance demotion, the better option was NOT returned.** Relevance `Acceptable` (Distance/Prominence)

> `The query is for a Cheesecake Factory near the user. Demoted -2 because the user is already in the Natick Mall, which has its own Cheesecake Factory, and this Peabody result is the farthest of the three returned (Guideline 10.6.2).`

**Viewport is the location intent, result sits outside it.** Relevance `Acceptable` (Distance/Prominence)

> `The query is for a Safeway near the area the user is viewing. Demoted -2 because this result sits outside that area and the Norbeck Rd Safeway is inside it (Guideline 5.11).`

Note the opener. When the viewport carries the intent, say "the area the user is viewing", not "near the user". The wording tells the reviewer which rule you applied.

**Category query, a significant step in distance.** Relevance `Good` (Distance/Prominence)

> `The query is for a pizza place near the user in Campbell. Demoted -1 because Luigi's is a significant step farther than the group of pizza places closest to the user, such as Domino's on W Hamilton Ave (Guideline 10.7.1).`

Category queries are not demoted just because something closer exists. Results are grouped by significant increases in distance (p234), so the comment names the group, not the single nearest place.

**Partial category fit.** Relevance `Good` (User Intent)

> `The query is for a bubble tea shop near the user. This is a Thai restaurant that also serves boba, so it is a secondary intent and demoted -1 (Guideline 10.7).`

**Category miss, plus a wrong category.** Relevance `Bad` (User Intent), Name and Category `Incorrect` (Category Issue)

> `The query is for a zoo near the user. This is a county boat launch and picnic park with no animals, so it does not meet the intent and is rated Bad (Guideline 10.7.4). The Wildlife Park category is wrong for a boat launch and picnic park, as the county's page for it shows: <link to that page> (Guideline 6.3.2).`

**Wrong service type at the right address, plus a pin off the building.** Relevance `Bad` (User Intent), Pin `Approximate`

> `The query is for the Love's travel stop in Boise. This result is the Love's truck repair shop at the same address, not the travel stop, so it is rated Bad (Guideline 5.1.8). Approximate pin: it sits in the truck parking area, and the correct location is: <lat>, <lng> on the service building (Guideline 9.1.2).`

**Query named a business AND an address; result is the address alone.** Relevance `Bad` (User Intent)

> `The query is for the Chevron at 225 Langley Dr in Lawrenceville. This result is only the address, so the user cannot tell whether it is the gas station they asked for, and it is rated Bad (Guideline 11.1).`

**Result is a different street from the one queried.** Relevance `Bad` (User Intent, Distance/Prominence)

> `The query is for 615 East Ave N with no town given, so the user's area decides where it is expected. This result is 615 North Ave in Hartland, a different street a long way from the user, so it is rated Bad (Guideline 5.1.8). The nearest real 615 East Ave N is in La Crosse.`

**Closed business, demoted on distance.** Closed/Does not exist ticked, no status shown, Relevance `Acceptable` (Distance/Prominence)

> `The query is for a Safeway near the area the user is viewing. Demoted -2 because this result sits outside that area and the Norbeck Rd Safeway is inside it (Guideline 5.11). Closed/Does not exist is ticked because local news reported the store closed permanently in April 2025: <link to the article> (Guideline 4.2).`

With no `PERMANENT_CLOSURE` status shown, relevance is rated as if the store were open (4.3.1), so the closure is not part of the -2. It still gets its own sentence, because the ticked checkbox needs a comment (p18) and evidence that the business is no longer operational (p31).

**Unexpected PERMANENT_CLOSURE.** Closed/Does not exist ticked, Relevance `Acceptable` (User Intent)

> `The query is for a vintage store near the user in Washington DC. Demoted -2 because this result shows PERMANENT_CLOSURE while open vintage stores such as Meeps Vintage and Miss Pixie's are close to the user (Guideline 5.19.2). Closed/Does not exist is ticked because <source> confirms it has closed: <link>.`

Here the closure is the guideline's reason for the demotion, so the comment says so. p70 allows Bad or Acceptable for this result. Bad needs a reason other than closure (4.2.2).

**PERMANENT_CLOSURE shown, but the business is open.** Box **not** ticked, Relevance `Acceptable` (User Intent), data rated as usual

> `The query is for a McDonald's near the user in Sunnyvale. This result shows PERMANENT_CLOSURE although the restaurant is open, and with many open McDonald's nearby it is unexpected, so it is demoted -2 (Guideline 10.8.2).`

The guideline's own case (McDonald's 556 E El Camino Real, p260): "Its relevance is rated independent of whether it is really open or closed … Do not mark this result as Business/POI closed/does not exist, and continue rating the result for relevance plus name, address, and pin details."

**Expected PERMANENT_CLOSURE.** Box ticked, Relevance `Navigational`

> `The query is for Gaslight Grill in the Kansas City area. Closed/Does not exist is ticked because <source> confirms it has closed: <link>. It is the only result that matches, so the PERMANENT_CLOSURE status is expected and it is rated as if open (Guideline 10.8.1).`

p258 rates this Navigational with the box ticked and no data ratings. No demotion, but the ticked box still needs its comment (p18).

**Not on a specific location modifier.** Relevance `Bad` (User Intent)

> `The query is for the Tacodeli on Burnet Rd in Austin. This branch is on N Lamar Blvd, not Burnet Rd, so it doesn't meet the specific location in the query and is rated Bad (Guideline 10.6.3.2).`

p230 labels this `Bad (User Intent Issue)`. When there is no branch on the named street at all, treat the street as a general modifier and demote by distance to it instead (p230).

**Less prominent at the queried address.** Relevance `Acceptable` (Distance/Prominence)

> `The query is for 220 Yonge St in Toronto, the Eaton Centre. This shoe repair counter shares the address but is much less prominent than the mall, so it is demoted -2 (Guideline 10.1).`

The guideline's own outcome for Moneysworth & Best (p183). Indigo, a large bookstore at the same address, is demoted to Good (p182).

**Closed/Does not exist with no demotion.** Closed/Does not exist ticked, Relevance `Excellent`

> `The query is for a gas station near the user in Wildwood. Closed/Does not exist is ticked because the name and URL point to the Shell at 1001 S Main St while the address and phone point to the Mobil at 1221 S Main St, so there is no clear consensus on what this result is (Guideline 10.10). Relevance is rated as if it existed, and it sits inside the fresh viewport.`

The checkbox needs a comment even when relevance is `Excellent` or `Navigational` (p18).

**Unexpected language.** Unexpected language box ticked, every other field unavailable

> `The query is for a market near the user. The result name is "Market" written in Burmese script, which is not the language of the query, the en_US locale or the California result region, so Unexpected Language is ticked (Guideline 4.1.1).`

**Pin on the property but off the rooftop.** Pin `Approximate`

> `The query is for 403 4th St in Ridgeway. Approximate pin: it sits on the property just off the west edge of the house roof, and the correct location is: <lat>, <lng> (Guideline 9.1.2).`

Rate on the more generous of the satellite/hybrid and vector layers (p125). If the pin is off the roof in satellite/hybrid, ask for the vector frame before writing this.

**Wrong pin.** Pin `Wrong`

> `The query is for the Patelco branch in Sunnyvale. Wrong pin: it falls outside the branch's property and its neighbours, and the correct location is: <lat>, <lng> (Guideline 9.1.4).`

**Pin that cannot be verified.** Pin `Can't Verify`

> `The query is for Samurai Sam's at 4801 Washington St, Suite 5, Phoenix. Can't Verify pin: several buildings share this street number and nothing shows which one holds Suite 5. The parcel is at <lat>, <lng>, per <link to the parcel map> and <link to the street imagery> (Guideline 9.2.2).`

**Pin for an address that does not exist.** Address `Incorrect – Address does not exist`, Pin `Can't Verify`

> `The query is for 2001 Duncan St in San Francisco. Duncan St only goes up to 1099, so this address does not exist: <link to the source that shows it> (Guideline 10.3). Can't Verify pin, because a non-existent address has no location to check (Guideline 9.1.5).`

p203 rates this result Excellent for relevance, `Incorrect – Address does not exist`, pin `Can't Verify`. The navigational question for such a query is always No (p202).

**Release for missing pins.** Release Survey → `Technical Issue`

> `Pins are missing for five results in a row, so the pins cannot be rated.`

p115: "If this happens five or more times in a row, release the task for technical reasons and explain why in the comments box." p277 asks for "a comment describing the issue before releasing the survey."

**Name correction.** Name and Category `Partially Correct` (Name Issue)

> `The query is for a bubble tea shop near the user. This Thai restaurant also serves boba, so it is a secondary intent and demoted -1 (Guideline 10.7). The name is misspelled, as the restaurant's own Facebook page calls it -18 degrees F Tea House: https://www.facebook.com/thaitanickitchen (Guideline 6.2.2.1).`

**Category correction.** Relevance `Good` (Distance/Prominence), Name and Category `Incorrect` (Category Issue)

> `The query is for breakfast near the user in Willard. Demoted -1 because this Bellevue diner is a significant step farther than the breakfast places in Willard (Guideline 10.7). The Sandwich Shop category is wrong for a 24-hour diner, as its Yelp page shows: https://www.yelp.com/biz/track-s-end-bellevue (Guideline 6.3.2).`

Give the corrected value in plain words, then a link that leads directly to it. Cite the page you actually opened. Never cite a search page, and never a domain you did not read.

## Anti-patterns

| Do not write | Write instead | Why |
|---|---|---|
| `Demoted for distance.` | `The query is for a Chase Bank near the user. Demoted -1 because the Front Street branch is closer (Guideline 5.6).` | The intent, the size and the section are all required (p17, p18) |
| A section that doesn't hold the rule you applied, such as `(Guideline 10.4)` for a category-query distance call | `(Guideline 10.7)` | 10.4 is Point of Interest; category distance is 10.7 |
| `Closed, so rated Bad.` | Rate relevance as if the place were open, and give closure its own sentence | Closure is never the sole reason for Bad (4.2.2) |
| `The store has closed, so demoted -2.` when no `PERMANENT_CLOSURE` status is shown | Rate relevance as if open, and say why the closure box is ticked | The -2 belongs only to an unexpected `PERMANENT_CLOSURE` status (4.3.1, 5.19.2) |
| `Status shows PERMANENT_CLOSURE but it is open, so rated Excellent.` when open options are nearby | Demote by 2 and leave the box unticked | The -2 follows expectedness, not the real-world state (p260) |
| A closure comment for a business that exists but is a poor fit, such as a home business | Rate it Bad (User Intent) and leave the box unticked | The box is for businesses "that truly do not exist" (p232) |
| A ticked closure or unexpected-language box with no comment, because relevance was `Excellent` | One sentence saying why the box is ticked | Both checkboxes need a comment (p18) |
| `Wrong pin.` | `Wrong pin: correct location is: 52.368067, 4.895389 (Guideline 9.1.4).` | Pins carry coordinates (p18) |
| `The street number is wrong.` | `Correct street number is: 332 W El Camino Real, Sunnyvale, CA 94087 as found on the official site: https://www.patelco.org/locations/sunnyvale (Guideline 7.1.1).` | Corrections carry the value and its source (p17, p18) |
| A Google or DuckDuckGo results page as the source | The page you opened that shows the value | Links must lead directly to the information (p17) |
| A link cut down until it no longer lands on the evidence | The full link with tracking parameters stripped. If it is still long, the rater shortens it | p17 asks for URL shorteners, not truncation |
| `3.789 km from the user versus 0.383 km` | `the Boba Chai result is much closer` | Working practice. Distances go in the Evidence line |
| `User intent is a bubble tea shop; however, given that the result is a Thai restaurant which also offers boba tea as part of a broader menu, and considering…` | Two short sentences | "Be short and specific" (p17) |
| `Rating: Good. Checkbox: Distance. Comment: far.` | Prose with the intent, the demotion and the section | A field dump explains nothing |
| A comment in the test-locale language | English | p17 |

## Links

The guideline asks for a source whenever you report something as wrong (p17), and requires links for `Incorrect – Other Issue` (7.5).

| Comment type | What it carries |
|---|---|
| Relevance demotion for distance, prominence or user intent | No link, because nothing factual is wrong. It still names the competing result and the section |
| Name, address-component or category correction | The correct value, then a link that leads directly to it, or a link plus how to reach the value from that page. With no official page, link the reliable sources that make up the consensus |
| Pin `Approximate`, `Next Door` or `Wrong` | The correct coordinates: `correct location is: <lat>, <lng>` (p18) |
| Pin `Can't Verify`, or a pin that was hard to judge | The coordinates and links to every resource used (p119) |
| `Incorrect – Other Issue` | Links to every resource used, always (7.5) |
| Closed/Does not exist ticked | The evidence that the business is no longer operational, with its link (p18, p31) |
| Unexpected language ticked | No link. Say what script the name is in and what was expected |

> `The query is for a zoo near the user. This is a county boat launch and picnic park with no animals, so it is rated Bad (Guideline 10.7.4). The park name is repeated in the address line, and Marathon County lists the address as 226300 Bluegill Avenue, Wausau, WI 54401: <link to the county page> (Guideline 7.5).`

**Long links.** Strip tracking parameters first. If the link is still long, p17 says to use a URL shortener. Keep the full link in the comment and say in the chat output that it needs shortening, so the rater can make the short link. Never trim a link so far that it no longer lands on the evidence.

Cite only what you opened. A link you did not read is the fabrication failure in the quality gate, and it is worse than no link at all.
