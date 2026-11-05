# Category + Feature and Restaurant + Type

## Contents

- [Category + feature (§2.10)](#category--feature-210)
- [The research ladder](#the-research-ladder)
- [Telling official and claimed from unclaimed](#telling-official-and-claimed-from-unclaimed)
- [What proves absence](#what-proves-absence)
- [Banned sources](#banned-sources)
- [Satellite and street imagery](#satellite-and-street-imagery)
- [What counts as having each feature](#what-counts-as-having-each-feature)
- [Restaurant + type (§2.11)](#restaurant--type-211)

## Category + feature (§2.10)

The query has no POI name. It asks for "a type of business, service, or other POI (in a named location or in the user's location) plus a request for a specific POI feature" (p27). The wording varies, and the intent doesn't: `[hotels with a pool]` and `[hotels - pool]` are the same (p27). A dash isn't a modifier. "Always research real-world results to see what actually exists in the location."

Three outcomes per result:

| Research finds | Rating |
|---|---|
| Has the feature | Rate as a normal category result, from the user or the named place |
| Doesn't have it | `Bad` (p32–38), with a comment (p45) |
| Nothing either way, ladder exhausted | **Assume it has it, rate accordingly, and always leave a comment** (p27) |

The guideline prints no demotion label for these `Bad` ratings. `User Intent` follows the Maps Search table, where a result that doesn't satisfy the intent takes that label.

The third row is the one to be careful with. It applies only after the whole ladder comes up empty. A fetch that failed isn't "no evidence": say what couldn't be opened and ask the user to read it.

## The research ladder

"Always begin your research at the top of this list of resources and **stop** as soon as you have found evidence from **one** resource that shows the POI either has this feature (like a satellite image of the pool) or does not have this feature (like a notice on a hotel's official page saying 'Dogs not allowed')" (p27).

Search by POI name and locality (town, city or village) for an official web page or claimed social page. "If a POI is a chain or has many branches, the official web page should be for the specific location or branch" (p27).

**A rung you could not open is not cleared.** Don't stop on evidence from a lower rung while a higher one is unread. Unclaimed sources come "only then", after official and claimed sources (p31). Ask the user to read the blocked page first.

| # | Source | What you may use | Limit |
|---|---|---|---|
| 1 | **Official website** | The whole site, and "user reviews and photos can be used as evidence, as well, if present" | "should be the first resource" (p28). No date limit is stated |
| 2 | **Claimed social media page** | "All information", including user reviews and images | User reviews and images within the past 12 months (p28) |
| 3 | **Claimed crowdsourced review site** | Scroll the site and open sections **like** Services and Amenities; also user reviews and images | User reviews and images within the past 12 months (p29) |
| 4 | **Unclaimed review sites, third-party aggregator booking sites (hotels, restaurants), unofficial social pages** | **Only** user reviews and images. **Ignore Services and Amenities sections**, which "cannot be used as evidence for any feature" (p30) | Within the past 12 months. No more than **one minute** of reading; no evidence in that time means the source can't confirm or deny (p30). p30's sentences name review sites and social pages, and its callout covers unclaimed sites generally, so applying the limits to booking sites is this skill's reading |
| 5 | **Satellite or street imagery** | Certain features only, below | Taken within the past three years (p31) |

"Always verify that the social media page or claimed crowdsourced user review page is the correct, official site and is claimed by the correct POI" (p31). "User photos and reviews from all sources, official, unofficial, claimed, or unclaimed, can be used to verify features" (p31), within the limits above.

A review has to state the feature itself rather than imply it: "great swim" isn't a pool on the property (this skill's reading).

p27 also allows "any additional resources described in the relevant examples". The only one is for `[restaurants that deliver]`: "official pages of third-party food delivery services, which list the restaurants they deliver for", listed last, after unofficial social pages (p38). A source that's neither on the ladder nor named in an example isn't on the list.

## Telling official and claimed from unclaimed

Official websites (p28) are "owned and maintained by the POI". They usually have a distinct address, corporate design and logo, and typically contact information, history or background, and a list of services or products. Examples: www.gamestop.com, www.flysfo.com, and a branch page such as www.locations.in-n-out.com/203-Yuma.

Official social pages (p28–29):

- **Have** updates and pictures posted by the business. Unofficial pages only have material added by members.
- **Are** verified or claimed; look for a badge.
- **Often have** a custom URL: `facebook.com/LaTaqSF`, not `facebook.com/pages/Equine-Calculator/857469375913?ref=ts`.
- **Do not have** "Is this your business?" or "Claim this Page".

Review sites (p29–30):

- A badge confirming the owner claimed it means claimed. No "badges or other indications" of a claim means unclaimed.
- **A review site linked from the POI's official website counts as claimed**, badge or not (p30). This applies to review sites, not social pages.

## What proves absence

Absence means `Bad`, so know what counts. A listed negative on an official or claimed page is evidence: a notice saying "Dogs not allowed" on an official page (p27), "Dogs Not Allowed" or an X beside Outdoor seating on a claimed site (p29–30). The p29 screenshot also shows "No Drive-Thru" and X marks on Delivery. On a claimed site, the Services and Amenities information "could be used to confirm, for example, that a POI offers takeout, is wheelchair accessible and kid friendly, but is not pet-friendly" (p30).

## Banned sources

Never use these to verify a feature (p31):

- **Data aggregators and spammy directories.** The PDF treats aggregator **booking** sites at rung 4 differently: only their user reviews and images count (this skill's reconciliation of p30 and p31).
- **Crowdsourced user reviews from search engines or mapping providers.**
- **Automated responses on search results pages**, "as these may be outdated or inaccurate".

## Satellite and street imagery

§2.10.1.4 (p31) names four features. Only imagery from the last three years counts, so check the capture date. Its wording differs by feature:

- **Drive-thru** and **outdoor seating:** imagery "can show whether or not" the POI has it, so it can support absence.
- **Kid-friendly** (a play area or other child-friendly features on the property) and **wheelchair access** (handicapped parking, a ramp): imagery "may show" them. Treat it as evidence of presence; not seeing them leaves the feature at "no evidence". This consequence is this skill's reading, so flag it when it decides a rating.

The worked tables on p32–38 don't fully match that list:

| Feature | §2.10.1.4 names it | Worked table lists imagery |
|---|---|---|
| Drive-thru | Yes | Yes, p32 |
| Outdoor seating | Yes | Yes, p35 |
| Wheelchair access | Yes | Yes, p37 |
| Kid-friendly | Yes | **No**, p38 |
| Pool | **No** | **Yes**, p33; p27 also gives "a satellite image of the pool" as an example |

Judgment, not a guideline ruling: use imagery for all five, and flag it in the output when a kid-friendly or pool call rests on it. No other feature in the tables lists it: free parking, wifi, pets, fitness, free breakfast, bar, takeout, delivery.

Not seeing a pool proves nothing if it could be indoors (`[hotels — pool]` accepts "an indoor or outdoor pool").

## What counts as having each feature

Each row is the guideline's definition. Those without the feature are `Bad`. The list isn't closed: for anything else, use the ladder and read the query's own words (`maps-boundary.md` → *Not ruled*).

| Query | Counts | Doesn't count | Page |
|---|---|---|---|
| `[hotels with free parking]`, New York | Hotels "that give every customer free parking" | Parking that isn't free for every customer | p32 |
| `[fast food - drive thru]`, Charlottesville | Fast food with a drive-thru | No drive-thru | p32 |
| `[cafes with wifi]`, Chicago | "free or paid wifi" | No wifi | p33 |
| `[hotels — pool]`, Cleburne | Indoor or outdoor pool | No pool | p33 |
| `[pets allowed hotels in Santa Cruz]`, user in San Francisco | Pet-friendly hotels **in the named city** | "Hotels that allow only service animals are not considered pet friendly" | p34 |
| `[hotels with a fitness center]`, Total, Montana | "a fitness center, gym, or workout room" | None of these | p34 |
| `[cafes - outdoor seating]`, Bend | Seating outside but clearly part of the business or meant for its customers: open-air, tent, canopy, covered patio, or on a public sidewalk, street, plaza, square or other public area next to it when clearly for its customers | No outdoor seating | p35 |
| `[hotel - free breakfast]`, Providence | "a free breakfast to every customer" | Breakfast not free to every customer | p35 |
| `[hotel near me with a bar]`, Ames | Has a bar | No bar | p36 |
| `[restaurants - takeout]`, Gallup | Offers takeout | No takeout | p36 |
| `[wheelchair accessible hotels]`, Wenatchee | Wheelchair accessible | Not accessible | p37 |
| `[restaurants that deliver]`, Colorado Springs | Delivers itself **or** through a food delivery service | No delivery | p38 |
| `[kid-friendly restaurants]`, Carolina Beach | Child friendly. Begin with the home page, which may show a kid's menu or words like "Kids welcome" or "Kids Eat Free" | Not kid-friendly | p38 |

"Free" is strict: a hotel with paid parking fails `[hotels with free parking]`, and a café with paid wifi passes `[cafes with wifi]`. Read the query's own word.

## Restaurant + type (§2.11)

Cuisine (Mexican, Japanese) or "a specific type or style of food" (salads, pizza, vegetarian, barbecue). "Check the restaurant's online menu whenever possible" and ask whether a user in the testing locale would be satisfied (p39). The feature ladder isn't this section's method. The menu is.

| Research finds | Rating |
|---|---|
| Fits | Rate as a normal category result |
| "very little or none of the requested food" | `Bad`, and explain why in the comment |
| Can't tell | **Assume it does and rate accordingly.** p39 requires no comment unless the rating is `Good` or below. A blocked menu isn't "can't tell": ask the user for it first |

p39 names no label for that `Bad`. `User Intent` follows the Maps Search table.

The bar depends on what's asked:

| Query | Passes | `Bad` | Page |
|---|---|---|---|
| `[Restaurants-Mexican]`, Pittsburgh | Mexican restaurants | Those that "do not specialize in Mexican food" | p39 |
| `[Restaurants - Korean]` | Korean | An Italian restaurant | p39 |
| `[Restaurants - Sandwiches]` | Sandwiches | "a single sandwich on its menu" | p39 |
| `[Restaurants - Vegetarian]`, Lawton | Specializes, or "several vegetarian dishes" | "few or no vegetarian dishes" | p39 |
| `[Restaurants - Salads]`, Biddeford | Specializes, or "several kinds of salad" | "only one salad" | p39 |
| `[Restaurants - Seafood]`, Big Sky | Specializes, or "several kinds of seafood" | "only one fish or seafood dish" | p39 |
| `[Restaurants - Breakfast & Brunch]`, Keene | Specializes, or "several breakfast and brunch dishes" | "only one … dish" **or "not open in the morning"** | p40 |

Only the Mexican row sets a specialization bar. Applying it to other cuisines is an inference, so flag it when it decides a rating. Where a restaurant has a real section of the cuisine but doesn't specialize, p39's general rule ("very little or none") and that row point different ways: treat it as judgment, lean `Bad` since the Mexican row is the only worked example on point and it tests specialization, and say what the menu showed. For the food types, the guideline gives no count between "few" and "several".
