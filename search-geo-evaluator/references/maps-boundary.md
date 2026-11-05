# Search Geo and Maps Search: the boundary

Search Geo (May 2021) is short because it leans on the Maps Search guideline for relevance (p3). The Maps Search skill reflects the March 2025 edition. p3 calls for "the most current" one. This file says what carries over, what doesn't, and what to do when they disagree.

## Contents

- [Precedence](#precedence)
- [What carries over](#what-carries-over)
- [What does not carry over](#what-does-not-carry-over)
- [Where the rules differ](#where-the-rules-differ)
- [Not ruled](#not-ruled)
- [Oddities in the PDF](#oddities-in-the-pdf)

## Precedence

The task UI sets the order: "Please use the dedicated Search Geo Guidelines as first resource" and "In case of further questions, consult the Maps Search Guidelines."

| Question | Decided by |
|---|---|
| Does the query have maps location intent? | Search Geo |
| Is this specific product or service query in scope? | Search Geo |
| Feature and restaurant-type research | Search Geo |
| Location modifiers, "I couldn't find" | Search Geo |
| Any shape with a Search Geo worked example | Search Geo |
| Distance, prominence, connection types, chains, transit, parking and service level that Search Geo doesn't settle | Maps Search |
| Navigational question for shapes Search Geo doesn't show | Maps Search |

**If a Search Geo example seems to clash with a Maps Search ruling, follow Search Geo and flag the clash in the output.** This is this skill's reading of the UI instruction, not a rule either guideline states: the UI sets a reading order, and p3 says Search Geo won't "take the place of, or override" Maps Search guidance. Mark the rating as judgment when a clash decides it. The product exception is the one clash p3 itself permits ("may extend the ratings for cases like product searches").

## What carries over

From `../../maps-search-evaluator/references/`:

- `relevance.md`: scale definitions, intent types, connection types, prominence, chain and category distance scale, service level, transit, parking.
- `decided-cases.md`: lack of connection (`[costco]` → Costco Gasoline is `Bad`), and the distance ladders, for scale.
- `rating-contract.md`: the query-level table and the demotion-label table.
- `query-family-playbook.md`: coordinate and "my location" queries (50 m rule, no `Navigational` rating, navigational `No` as the Maps skill's reading), multiple query interpretations, routing with one place, businesses named after a place, chains with few or no branches inside a modifier.
- `user-intent.md`: its rows for a stale viewport and for a viewport missing entirely with the user present, where the user sets location intent. Its fresh-viewport rows apply only if the task shows a fresh viewport.
- `result-level-issues.md`: only if the UI shows a closure or language checkbox, or a `PERMANENT_CLOSURE` status.

When you rate relevance, assume the result exists and its displayed data is correct (Maps Search). Ignore result order and don't demote duplicates (Maps Search).

## What does not carry over

**Everything that depends on a fresh viewport, unless one shows.** p3 says no viewport appears, but live tasks can show one, such as `Viewport Age: STALE`. A stale viewport changes nothing, because Maps Search ignores it in favour of the user. The table below holds for a stale viewport or none. If a fresh viewport shows, Maps Search's rules do apply: see SKILL.md → *A Viewport on a Search Geo Task*.

| Maps rule | Here |
|---|---|
| Location-intent table using fresh/stale viewport | Not applicable. Modifier, otherwise the user |
| Measuring distance from the viewport's outer edge | Measure from the user, or from the modifier |
| "Cannot be demoted to Bad for distance alone" inside a fresh viewport | Not applicable. There's no fresh viewport to protect a result |
| No distance demotion inside a fresh viewport with the user outside | Not applicable |
| Ladder step "significantly farther **and** outside viewport → Bad" | Drop the viewport half. `Bad` is "great distance when closer satisfying results exist" (`rating-contract.md`) |
| Query-level rows that turn on the viewport (`[1600 pennsylvania ave]`) | Read the user's location for the viewport |
| `Show All` screenshot to settle user vs viewport | Not needed |

Using the user as the intent when no modifier exists follows from the examples: `[Italian restaurants]` is "near the user's location" (p26), and `[give me directions to McDonald's]` is "closest to the user" (p23). It's also Maps' own row for no viewport and for a stale one, which is why the recon runs as `STALE`. Worked ladders that assume a fresh viewport (`[pizza]`, `[whole foods]`) still give the **scale**, measured from the user.

**Data accuracy.** No Name, Address or Pin ratings (p3). Skip the Maps skill's USPS gate, pin rules, Search 2.0 state, and the comment rules for pins and corrections.

## Where the rules differ

| Case | Maps Search skill | Search Geo |
|---|---|---|
| Bare specific product | Rated as a product query; demote a partial fit (`[vanilla latte]`) | **No intent, all `Bad`** (`[creamed corn]`, `[love seats]`, p41–43). Bare `[salads]` is *Not ruled* item 2 |
| Restaurant that barely offers the requested food | Partial fit, demote on User Intent | **`Bad` with a comment** (p39) |
| Can't tell whether a restaurant offers the food | Use the next best evidence | **Assume it does and rate accordingly** (p39) |
| No evidence on a feature | No equivalent rule | **Assume it has it, and leave a comment** (p27) |
| Feature proven absent | No equivalent rule | **`Bad`** (p32–38) |
| Comment citation | `(Guideline 5.5)` | Name the book: `(Search Geo 2.3.1.2)` or `(Maps Search 5.7)`, since section numbers collide |

## Not ruled

The guideline doesn't decide these. State the call as judgment in the output. Don't present it as a rule. Each suggested call is this skill's own.

1. **`[where to buy love seats]`, "shop for", "store that sells".** §3 says the bare product has no intent, and p42 tells you to compare `[Reviews on PROTELUS insoles]` with "Request for Places to Shop or Buy, above". **That section isn't in this edition**; the link has no target, and the Maps Search skill has no such section. The cross-reference implies that asking for a place to buy something has intent, so treat it as a category request for a store that sells it. A general store that research shows sells the item rates like a specialist. Ask the user whether a newer edition exists.
2. **Bare food words: `[salads]`, `[pizza]`, `[vegetarian]`, `[barbecue]`, `[sushi]`, `[seafood]`, `[breakfast]`.** §2.11 names salads, pizza, vegetarian and barbecue as "a specific type or style of food", and Maps Search rates `[pizza]` and `[sushi]` as category queries. `[creamed corn]` and "spaghetti carbonara" are no-intent. Treat a word that names a kind of restaurant or style of food as restaurant + type, under the §2.11 bars, and a dish or grocery item as a product.
3. **Many vs very few.** There's no number. The anchors are San Francisco Starbucks (many) and the Waco Aldi (very few, one inside). State the count you found.
4. **"Downtown" and neighbourhoods as modifiers.** p6 lists only locality or postal code as general. Maps Search treats a neighbourhood as a stated location. Rate it as general, with its real boundary. With no city named, it's the one nearest the user.
5. **"I couldn't find" when the POI or category exists, but not at the named specific modifier.** p21–22 cover only a place that exists at the modifier and one that doesn't exist at all. p18 makes the closest results the expected ones, so lean `Bad`.
6. **"I couldn't find" for a place that has permanently closed.** p21–22 ask whether it "actually exists". Lean: closed counts as no longer existing, so `Excellent` and navigational `No`, unless another branch is close enough that a user at the modifier would plausibly go there (item 5); say how far the nearest one is. Maps Search's navigational `Yes` for `[gaslight grill]` applies when the closed place is returned with an expected `PERMANENT_CLOSURE`. That's the one case where the returned result changes the navigational answer, so say so in the output.
7. **A query with one part that has intent and one that doesn't,** such as `[weather in Chicago and the nearest Starbucks]`. It has intent; rate against the part with intent.
8. **Attributes not in the feature table,** such as `[dentist that takes medicaid]`. p27 says "a specific POI feature, like a pool, outdoor seating, or wifi", which isn't a closed list. Use the ladder and read the query's own words.
9. **Demotion labels the guideline doesn't print:** no-intent `Bad`, "couldn't find" `Bad`, feature and restaurant-type `Bad`. See SKILL.md → *Rating Key*.
10. **Mid-level goods words, such as `[mattress]` or `[tires]`.** p43 gives only "furniture" and `[love seats]`. Lean: one type of item within a broader department is a specific product.

A no-intent result that shows no rating field isn't a question at all: rate only what's shown.

## Oddities in the PDF

Worth knowing when you cite it. The imagery mismatch and the booking-site entries can affect a rating; see `feature-research.md`.

- **The live tool differs from p3.** p3 says "you will not see a viewport or viewport age", and a live Search Geo task showed `Viewport Age: STALE` (November 2026). Trust the screen.
- **Numbering repeats.** Two sections are numbered 2.10.1.2: claimed social pages (p28) and claimed review sites (p29). Cite the page too.
- **Research order.** p31 says "If official sources are not available, look for claimed crowdsourced user review pages" and doesn't name social pages separately. p27's order governs.
- **Imagery lists differ** between p31 and the worked tables.
- **Booking-site entries differ by row.** None on p32 (drive-thru), "for hotels" on the p33 cafe row, "for cafes" on p35, "for restaurants" on p36 and p38. Use the booking sites that fit the query's category (judgment).
- **Some maps don't match their tables.** On p14 the table puts the user in San Francisco, and the map icon sits in Central Park. On p18 the table says El Dorado, and the icon sits well west of town. On p16 pin 3 plots far from its N Lamar address. This skill cites the table value.
- **`[Reviews on PROTELUS insoles]`** is spelled "Protalus" in the explanation on p42. The product is the same.
- **Age.** The edition is May 2021. If TELUS has issued a newer one, it replaces this file's page references. Don't assume the old copy still governs.
