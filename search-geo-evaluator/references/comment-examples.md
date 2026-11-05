# Comment Examples

Comments are pasted verbatim into the rating tool. Search Geo §5 (p45) says **when** one is required but not how it should read. So the form below follows `../../maps-search-evaluator/references/comment-examples.md`, the guideline the task sends you to for further questions. The explanations in the Search Geo worked examples supply the reasoning.

## What every comment contains

Two sentences, occasionally three. Plain words, in English.

1. **The intent.** Open with `The query is for …`, or say what the query is doing when it has no maps intent.
2. **The demotion and its size**, or why it is `Bad`. Name a competing result by name or street rather than a distance figure.
3. **The section**, naming the book because numbers collide: `(Search Geo 2.10)`, `(Maps Search 5.7)`.
4. **A link** when a fact decided it, leading directly to the evidence. A feature comment always says which source settled it.

Copy the shape, not the words. The businesses and details in these examples are illustrative unless they come from the guideline.

## No maps location intent

Required for every no-intent query, whether or not it refers to a physical location (p45).

- `The query is about the location of a number on a check, not a physical place, so it has no maps location intent and all results are Bad (Search Geo 3).`
- `The query names a specific product, not a high-level category, so it has no maps location intent and all results are Bad. A category such as furniture would have intent (Search Geo 3).`
- `The query names a company users primarily interact with online, so it has no maps location intent and all results are Bad (Search Geo 3).`
- `The query names a business that operates online only with no physical locations, so it has no maps location intent and all results are Bad (Search Geo 3).`
- `The query asks for the weather in Eureka, which is information and not a request to locate a place, so it has no maps location intent and all results are Bad (Search Geo 3).`
- `The query mentions a hotel but shows no interest in locating one, so it has no maps location intent and all results are Bad (Search Geo 3).`
- `The query is too poorly transcribed to determine an intent, including when read aloud, so it has no maps location intent and all results are Bad (Search Geo 3).`

## General modifier

- Many options, outside: `The query is for a Starbucks in San Francisco. This one is in Emeryville, outside the named city, and there are many Starbucks inside it, so it is Bad (Search Geo 2.3.1.1).`
- Few options, near: `The query is for the Aldi in Waco. This one is in Temple, and with very few Aldi stores in the Waco area it is demoted -2 for distance from Navigational (Search Geo 2.3.1.2).`
- Few options, far: `The query is for the Aldi in Waco. This one is in Corsicana, significantly farther from Waco than the Temple store, so it is demoted -3 from Navigational (Search Geo 2.3.1.2).`

## Specific modifier

- Off the modifier: `The query is for the Kate Spade on Madison Ave. This is a Kate Spade store in New York, but on Columbus Ave, so it does not satisfy the specific location modifier and is Bad (Search Geo 2.3.1.3).`
- Nothing on the modifier: `The query is for a dollar store on Crotty Rd. No store exists on that road, so results are rated by distance to it, and the 6010 N West Ave and Smackover stores are closer. Demoted -1 (Search Geo 2.3.1.5).`

## "I couldn't find"

- Place exists: `The query is for the Green Tara Yoga studio on Fairmount Blvd in Cleveland. The studio exists <link>, but no result was returned, so this is Bad (Search Geo 2.3.1.6).`
- Place doesn't exist, rated `Excellent`, so no comment is required. Leave one anyway, since a reviewer needs to see the check: `The query is for a business called Occasions on Route 59. Research found no such business, so the no-results message is correct (Search Geo 2.3.1.6).`

## No modifier, distance from the user

- Chain: `The query is for a McDonald's near the user in Conway. Demoted -1 because the <street> location is closer (Maps Search 5.4).`
- Category, where something being closer isn't the reason on its own: `The query is for hotels near the user in Dallas. This one is significantly farther than the many hotels close to the user, such as <name>, so it is Bad (Maps Search 10.7).`

## Category + feature

- Proven absent: `The query is for a hotel with free parking near the user. The hotel's official parking page charges guests per night <link>, so it does not offer free parking to every customer and is Bad (Search Geo 2.10).`
- No evidence: `The query is for a café with outdoor seating near the user. No evidence for or against outdoor seating was found on its site, its claimed pages, recent reviews or recent imagery, so it is assumed to have it per guidelines (Search Geo 2.10.1).`

This comment is required even at `Excellent` (p27).

## Restaurant + type

- `The query is for a seafood restaurant near the user. The menu has only one fish dish <link>, so it is Bad (Search Geo 2.11).`
- `The query is for breakfast and brunch restaurants near the user. This one opens at 4 pm <link>, so it is Bad (Search Geo 2.11).`
- `The query is for a Mexican restaurant near the user. This restaurant does not specialize in Mexican food <link>, so it is Bad (Search Geo 2.11).`

## Closure or language checkbox

Only if the UI shows one. It needs a comment whatever the rating (Maps Search p18). Use the closure and language examples in `../../maps-search-evaluator/references/comment-examples.md`, and cite `(Maps Search …)`.

## Anti-patterns

- `Not relevant.` Says nothing about the intent.
- `Far away.` Name what's closer.
- `Feature not found, so Bad.` No evidence means **assume it has it**. `Bad` requires evidence the feature is absent.
- `Yelp says Amenities: no outdoor seating.` On an unclaimed page, that section can't be used.
- `Google reviews mention a pool.` Reviews from search engines and mapping providers are banned.
- Mentioning a viewport, unless a fresh one shaped the rating. A stale viewport plays no part.
