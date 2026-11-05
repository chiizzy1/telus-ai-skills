---
name: search-geo-evaluator
description: Evaluate TELUS Search Geo tasks (Maps Search Geo rating, Search Geo Guidelines, May 2021). Use when the task header gives Search Geo as the Task Type or the panel says "Please use the dedicated Search Geo Guidelines as first resource", even if a viewport age such as STALE also shows; when a task names neither but shows a query and a user location with no viewport and has only "Is there a Navigational Result for this Query?" and Relevance, after you decide maps location intent; or when a result reads "I couldn't find any places matching". Queries are often spoken-style ("call", "directions to", "on my route") or a category plus feature ([hotels - pool]). NOT Maps Search Evaluation, whose Task Type is Search 2.0 or Search Relevance, and NOT Related Results, which has one query-result pair and no navigational question.
---

# TELUS Search Geo Evaluator

## What this task is

Search Geo needs three decisions. You make the first, and the UI asks the last two:

1. Does the query have **maps location intent**?
2. **Is there a Navigational Result for this Query?** `Yes` or `No`, once per query.
3. **Relevance** of each result: `Navigational` · `Excellent` · `Good` · `Acceptable` · `Bad`.

You do not rate Name, Address or Pin Accuracy (p3). The map shows the user's location at the time the query was issued. The guideline says you won't see a viewport or viewport age (p3), but live tasks can show one: see *A Viewport on a Search Geo Task*.

No intent ends the task quickly: answer `No`, rate every result `Bad`, write the comment, move on (p3, p41, p45).

## File Locations

- `references/...` paths are inside this skill's folder.
- Sibling TELUS skills are reached with `../<skill>/SKILL.md`.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root.
- Blank task template: `TELUS-TASKS/task-templates/search-geo.md`. The live task is `TELUS-TASKS/task.md`.
- If a referenced external file cannot be found, use this skill's reference files as the operative rubric and say plainly that the official source was unavailable.

## Source Hierarchy

1. The rendered official PDF page: `TELUS-TASKS/search geo/search geo pdf.pdf` (May 2021, 45 pages; PDF page numbers equal printed page numbers).
2. The current task UI and any visible task-specific instructions.
3. The most current Maps Search guideline, and any Country Specific guideline for the locale, reached through `../maps-search-evaluator/`. See below.
4. `TELUS-TASKS/search-geo-extracted/text.md` as a search aid only. It has one `## Page N` per PDF page, and it scrambles table columns.
5. This skill's reference files.
6. User memory, previous chat or general judgment.

If the user or a prior answer conflicts with the guideline, follow the guideline.

### How this guideline sits on top of Maps Search

The task UI sets the order: "Please use the dedicated Search Geo Guidelines as first resource" and "In case of further questions, consult the Maps Search Guidelines."

**So check Search Geo first, including its worked examples. Go to Maps Search only when Search Geo doesn't answer the question.** Say in the output when a call came from Maps Search.

The PDF also says the query-level Navigational result and relevance ratings are "based on the relevance rating rules in the Maps Search Guidelines", and that it won't "take the place of, or override, the result rating guidance in the most current Maps Search and Country Specific guidelines (though they may extend the ratings for cases like product searches)" (p3). That is why the two mostly agree and why Maps Search can fill the gaps.

`references/maps-boundary.md` lists what carries over, what does not, what to do where the two differ, and what neither rules on. **Read it before your first task.**

## Platform Separation

| The task shows | Task | Skill |
|---|---|---|
| **`Task Type: Search Geo`** in the header, or a panel naming the Search Geo Guidelines. Query, user location, results, the navigational question and Relevance only | **Search Geo** | this one |
| **`Task Type: Search 2.0` or `Search Relevance`**. Query, user location and viewport, often Name, Address and Pin fields | Maps Search Evaluation | `../maps-search-evaluator/SKILL.md` |
| One query, one POI result, no navigational question | Related Results | `../related-results-evaluation-evaluator/SKILL.md` |
| One listing, no query | POI Evaluation | `../poi-evaluation-evaluator/SKILL.md` |

**The header or panel decides, not the viewport.** `Task Type: Search Geo` or a panel naming the Search Geo Guidelines means this skill, even when a viewport or viewport age also shows. p3 says you won't see one, but the live tool can show `Viewport Age: STALE` on a Search Geo task (seen November 2026). That isn't a rubric conflict, so don't stop to ask about it.

**If nothing names the task, ask.** Neither a missing viewport nor a relevance-only UI proves Search Geo: Maps Search has its own missing-viewport case, and its "Search Relevance" type also rates relevance only.

**If the UI offers a label that isn't in the Rating Key below, stop and ask for the right guideline.** Don't explain it away and don't answer with a disclaimer. The one exception is the Maps checkboxes `Business/POI is closed or does not exist` and `Result name/title is in unexpected language or script`, and a `PERMANENT_CLOSURE` status. This guideline doesn't mention them. If they appear, follow `../maps-search-evaluator/references/result-level-issues.md` and say the rule came from Maps Search.

## A Viewport on a Search Geo Task

A viewport is a purple box on the map; purple dots are not a viewport. A modifier in the query overrides any viewport. With no modifier:

| The task shows | Location intent | Effect |
|---|---|---|
| No viewport | The user | As the guideline describes |
| `Viewport Age: STALE` | The user. Maps Search says to consider only the user location, inside or outside the box (p41) | **None. Rate exactly as with no viewport.** If the user location is missing, the stale viewport is the intent |
| `FRESH`, or a viewport with no age | Search Geo is silent, so this is a further question for Maps Search: use `../maps-search-evaluator/references/user-intent.md` → the location-intent table, including its fresh-viewport distance rules | Judgment. Flag it, because the guideline didn't expect this. Ask for the Show All frame if you can't tell whether the user is inside |

## Quality Gate

`../telus-evaluator/references/quality-gate.md` is mandatory for every TELUS task, including this one. Read it before submitting any rating.

> **Output goes in the chat response only.** `TELUS-TASKS/task.md` and every other file in the workspace are READ-ONLY input. Never edit them or write results into them. Save the recon task file in a temp folder outside the workspace. The recon's evidence bundle in `TELUS-TASKS/url_content/` is the one permitted exception. Present the result in chat using the Output Template below.

## The Rating State Machine

Work these in order. Each step says when to stop.

**Query level**

1. **Confirm the task** as above. Otherwise stop and route.
2. **Understand the query** (§1.1, p4). "If you don't understand it, research it using online resources." If it appears to make no sense, say it out loud or speak it into a smart assistant to see how it's interpreted. You can't do the spoken test yourself, so ask the user before calling a query unintelligible. It may be transcribed speech, so obvious errors are normal: "Rice on wireless" means "Verizon Wireless". Users "may add or omit words or letters from street, city, POI, or other names — or even use the wrong names for things" (p4), so search for the likely real name before you decide a place doesn't exist. `[Tods on Oakstreet]`, `[Sports clips haircuts 3900 Sisk Rd.]`, `[give me directions to McDonald's on David Ward Drive in Conway Arkansas please]` and `[call Walmart on Matthews Pineville Road]` are all clear intents despite the errors.
3. **Decide maps location intent** with the lists below. Look the shape up in `references/decided-cases.md` first. The same query can carry a different intent depending on the user's location (p4). Research that intent depends on, such as whether a brand has physical locations, is required.
4. **No intent:** answer `No`, rate every result `Bad`, write the comment (step 9), and stop. No research into the results is needed.
5. **Classify the query family and name the expected result(s)** in the real world, before looking at the results. Families: POI name, address, POI + location, directions, route, hours, phone/address, call, category, category + feature, restaurant + type, menu/review, other.
6. **Run the Research Gate below, then answer the navigational question once** (see below). The answer depends on what research finds (p12, p17, p44), not on the query's wording.

**Result level, each result on its own**

7. **"I couldn't find" results:** `Bad` if the intended location actually exists, `Excellent` if it does not (p4, p21–22). Research first, including misspellings; an empty recon ranking isn't evidence that it doesn't exist. With no intent, step 4 decides instead: `Bad`, because p3 and p41 are unconditional and the p4 rule applies only "if a query has maps location intent". If the POI exists but not at the named place, or the place has closed, see `references/maps-boundary.md` → *Not ruled*.
8. **Rate relevance.** In order:
   - **Closure status or checkbox shown?** Apply `../maps-search-evaluator/references/result-level-issues.md` §2–3 alongside the steps below. An unexpected `PERMANENT_CLOSURE` is demoted by 2 there.
   - **Does it match the intent at all?** A result that isn't what the query asked for is `Bad` (User Intent), whatever it shares with the query. `[costco]` → Costco Gasoline and the other cases in `../maps-search-evaluator/references/decided-cases.md` apply. A business merely named after a queried place follows `../maps-search-evaluator/references/relevance.md` → *Prominence*, where nearness can make it `Good`.
   - **Location modifier?** Apply the modifier table below. The user's position stops mattering for distance.
   - **Feature or food type?** Apply `references/feature-research.md`. A result proven not to have the feature is `Bad`, and so is a restaurant with very little of the food.
   - **Otherwise** apply *No modifier* below.
   - `Navigational` is available **only** when step 6 answered `Yes`, and only for the place that answers it.

**Close**

9. **Write the comments** (`references/comment-examples.md`).
10. **Run the audit** and present the output.

## Maps Location Intent

The query has intent when it refers to a physical location in a way that shows the user "may have some current, or future, interest in locating the intended destination" (p4).

**Has intent (§2). The list "include[s], but [is] not limited to" these (p4), and other queries "can also have" intent (p41):**

- A specific POI or chain: `[empire state building]`, `[mcdonalds]`.
- An address, partial address, locality or coordinates: `[16844 Normandy St]`, `[childress tx]`. Coordinates follow *Navigational Question* below.
- A POI at a location: `[Tim Hortons on Vanborn Road]`.
- Directions, route, hours, phone, address, call, menu or review **of a place**: `[call wax on wheels]`, `[Does McDonald's have soup on their menus]`.
- A high-level category: `[grocery store]`, "restaurants", "shoe store", "dentist", "furniture". "Food" is implied by p43's contrast, not stated.
- Category + feature, or restaurant + type: `[hotels - pool]`, `[Restaurants-Mexican]`.
- Anything else that refers to a physical location with an interest in locating it: `[direct me to the cell phone lot on the international airport in Calgary]`, `[How do I get from Phoenix to Flagstaff]`.
- p3's intro also offers `[Sweden]` and `[Best Western]` as queries that "may contain a reference to a physical location". Intent for those two is inferred. p3 doesn't rule on them.

**No intent (§3, p41–43):**

- Doesn't refer to a physical location: `[where is the routing number on a check]`, `[i'm hungry]`, `[dinner is at six]`, `[do you want to do quick dinner]`.
- Refers to one, but has an information intent, not a location intent: `[what does the hotel]`.
- A brand or company with a predominantly online intent: `[facebook]`, Groupon, LinkedIn, `[Reviews on the Bradford exchange]`.
- Time or weather somewhere: `[time in new york city]`, `[eureka temperature]`.
- A **specific product or service**: `[love seats]`, `[creamed corn]`, `[nokona left handed baseball gloves]`, "spaghetti carbonara", "jimmy choo pumps", "deep gum cleaning".
- A call to a person rather than a place, such as `[call mom]`, after checking no business has that name nearby (this skill's reading).
- Worked rows on p42 that aren't §3 bullets. Intent impossible to determine because it's poorly transcribed: `[Bears were on Polasky highway]`. Food or place words with no request to locate anything: `[they wanna go to eat]`, `[it's not like that you've had's pizza menu]`.

Four traps:

- **Words aren't intent.** "pizza menu", "eat", "dinner", "hotel" and "where" all appear in no-intent examples. Quality gate §3 applies: read what the query is doing.
- **The product line turns on how specific it is, not on whether it names goods.** A high-level category has intent even when it names goods ("furniture"). A specific product doesn't, because it "would not be reflected in maps results" (p43), even if specialist shops exist for it (`[love seats]`). Don't ask "is this a place or a thing a place sells"; "furniture" fails that test and has intent.
- **A place plus a question can go either way.** `[Reviews on Bella Santé Med Spa]` has intent because the spa has locations. `[Reviews on PROTELUS insoles]` doesn't.
- **Having offices doesn't create intent** (this skill's reading of `[facebook]`; the guideline doesn't mention offices). For a brand, ask whether users "primarily interact with" it online (p43). If stores or branches are a normal way to use the brand, it has intent even with a large online business (also this skill's reading). Only `[Reviews on the Bradford exchange]` is described as having no physical locations at all.

The guideline leaves some shapes open, such as `[where to buy love seats]`, bare food words like `[salads]` and `[pizza]`, a mid-level goods word like `[mattress]`, and a query mixing a weather question with a place. See `references/maps-boundary.md` → *Not ruled*. Say so in the output when one of them decides your answer.

## The Navigational Question

"Yes" when research shows "only one real-world result that could completely satisfy the user intent" (p44). Otherwise "No". The answer is "based on the expected maps result(s), found (or not found) within each query, not the entire query" (p43): `[What is the telephone number of Hott nails on Darlington Road…]` is about Hot Nail, and the phone number doesn't change the answer.

| Shape | Answer | Page |
|---|---|---|
| Chain + modifier that research narrows to one branch: `[Open hours for Aldi waco tx]`, `[Call Kate Spade on Madison Ave]` | Yes | p11, p12, p14 |
| Named business + street + city, research finds only one: `[What is the telephone number of Hott nails on Darlington Road beaver Falls Pennsylvania]` | Yes | p44 |
| Chain + locality with many branches: `[Find me a starbucks in San Francisco]` | No | p7 |
| Chain + street with more than one branch on it: `[reviews of Taco Deli on Burnet]`, `[Call Burger King on Florida Avenue]` | No | p16, p44 |
| Store + street, nothing on that street: `[Phone number for dollar store on Crotty Rd]` | No | p18 |
| Chain with no specific location: `[Is Olive Garden open on December 25 Christmas Day]` | No | p44 |
| Multiple named places: `[how far is the drive from paris charles de gaulle airport to beaune france]` | No | p44 |
| No physical location: `[Reviews on PROTELUS insoles]` | No | p44 |

**Don't answer `Yes` from the query's wording.** A chain plus a street "may suggest the user is looking for a unique location" until research finds two branches on it (p17).

Search Geo gives no answer for other shapes. Use `../maps-search-evaluator/references/rating-contract.md` → *Query level*, and say the answer came from Maps Search. Where a row there turns on the viewport (`[1600 pennsylvania ave]`), read the user's location instead, unless a fresh viewport shows. Coordinate queries are rated by a 50 m rule with no `Navigational` rating. Maps Search gives no worked query-level answer for them, so answer `No` and flag it as the Maps skill's reading: `../maps-search-evaluator/references/query-family-playbook.md` → *Coordinate and "My Location" Queries*. A place name shared by several real places follows *Multiple Query Interpretations* in the same file, and this beats the one-place routing row. If no reading dominates, answer `No`, rate the one closest to the user `Excellent` and the others as secondary: `Good`, User Intent, plus Distance/Prominence if distance also drives it (this skill's reading). A named place that doesn't exist has no possible navigational result, so it's `No`.

Answer from the real world. It follows from p44's "real-world result", though no worked example shows it, that a correct `Yes` stands even when the place wasn't returned or the result was "I couldn't find". p21–22 print no navigational answer.

## Location Modifiers

A modifier is **general** (locality or postal code) or **specific** (street or full address) (p6). For neighbourhoods and "downtown", see `references/maps-boundary.md` → *Not ruled* item 4. Research which row you are in before you rate. It decides everything. There's no number for "many" or "very few": state the count you found, and flag a close call.

| Situation | Inside the modifier | Outside it | Worked case |
|---|---|---|---|
| General, **many** options inside | `Excellent`, with no distance demotion inside | `Bad` (Distance/Prominence) | `[Find me a starbucks in San Francisco]` p7–10 |
| General, **very few** inside | `Navigational` if research finds only one. `Excellent` if several (Maps Search p219–220) | "gradually demoted" (Distance/Prominence). Worked case with one inside: nearby `Good` (-2), significantly farther `Acceptable` (-3). Maps Search: "may range from Good to Bad" | `[Open hours for Aldi waco tx]` p11–13 |
| General, **none** inside | | No Search Geo case. Maps Search: by closeness to it, "may range from Excellent to Bad" (p220–221) | |
| Specific, **one** result there | `Navigational` | `Bad` (User Intent), even in the same city | `[Call Kate Spade on Madison Ave]` p14–15 |
| Specific, **more than one** | All `Excellent` | `Bad` (User Intent) | `[reviews of Taco Deli on Burnet]` p16–18 |
| Specific, **none** there | | Treat the modifier as general and rate by distance **to the modifier**. Results amongst the closest are `Excellent`, and more than one can be, at noticeably different distances. Others are demoted for distance (Distance/Prominence, inferred; the page prints no label). `Good` in the only example. No distance threshold is given, so say why a result is or isn't amongst the closest, and flag a large jump as a close call | `[Phone number for dollar store on Crotty Rd]` p18–20 |
| Result says "I couldn't find" | `Bad` if the place exists, `Excellent` if not | | `[…green Tara yoga studio on Fairmont]` p21, `[find occasions on route 59]` p22 |

Rules around the table:

- **The test for a general modifier is the locality's boundary.** Outside it is outside, however near: Emeryville and Daly City are `Bad` for `[Find me a starbucks in San Francisco]` (p9–10).
- **A modifier beats the user's location.** There's an Office Depot in Cape Coral, but `[what time does Office Depot on College Parkway open]` means the one in Fort Myers (p24). Trader Joe's in Fresno loses to `[find the phone number for Trader Joe's on Willow Avenue in Clovis California]` (p25). `[Call Kate Spade on Madison Ave]` names no city and the user is in San Francisco, and it still resolves to New York (p14).
- **A street with no city is usually read in the user's area.** `[Directions to Jeremiah's on Monroe Avenue]` (Rochester, p23), `[What time does Rite Aid on Governor Drive close]` (San Diego, p24), `[Hairstylist on Park Avenue]` (New York, p26) and `[Call Burger King on Florida Avenue]` (Tampa, p44) all resolve there. `[Call Kate Spade on Madison Ave]` (p14) doesn't, so research where the branch actually is. The general statement is this skill's inference from those rows.
- **Street plus city fixes the store.** `[call Publix on 23rd St., Panama City, FL]` means the Panama City one, even with another Publix on 23rd in Lynn Haven (p26).
- **The queried name can be wrong, sometimes more than slightly (p4).** Check for the real street or business before using the "none there" row. `[Directions to Walgreens on Clarksville highway]` is Clarksville Pike (p23). `[what is the address of KeyBank on eight and state]` is an intersection (p25).
- **A street-like modifier may also name a shopping center.** `[Find a boutique on Barricks Road in Charlottesville Virginia]` covers a boutique on the road or in a center by that name (p26). Check both before rating a result off the modifier.
- **Two or more named places:** any one can be `Excellent` (p44), and either can be the intent of a routing query (p41).
- **Negation counts.** `[where is the nearest business supply store that is not on the base Luke Air Force Base I cannot get on there]` wants stores **off** the base, though the base is the only place named (p41).

## No Modifier

- **Unique POI:** the intent may be clear wherever the user is (`[san francisco zoo]` from Las Vegas, p5), so distance from the user doesn't demote the place itself. `[hunstville string shop]` is about an hour away and still clear.
- **Not unique:** "Be sure to consider user location" (p5). The closest to the user is the most likely intent (`[give me directions to McDonald's]`, p23), "those closest" where there are several (`[Find the number for meals on wheels]`, p25). A query about hours or a menu with no location is "any … close to the user" (`[Is Best Buy open on Christmas]` p24, `[Does McDonald's have soup on their menus]` p40).
- **"On my route" or "on the way"**, for a POI or a category: route and destination are unknown, so any instance near the user (p23–24).
- **How far is too far:** Search Geo gives no scale. Use `../maps-search-evaluator/references/relevance.md` → *Distance*, measuring from the user. Maps has no worked no-viewport ladder, so its viewport ladders set the scale only: the closest group `Excellent`, a bit farther `Good`, even farther `Acceptable`, significantly farther with many closer results `Bad`, all Distance/Prominence. Category queries group by significant increases in distance and aren't demoted just because something is closer. The `[Food]` and `[art]` stale-viewport examples there are the nearest shape, since the user sets the intent in those too. Flag a borderline step as judgment. The viewport protections apply only when a fresh viewport shows (`references/maps-boundary.md`).

## Research Gate

Do not rate a query with intent until you have checked the real world. "Always research real-world results to see what actually exists in the location" (p26, p27, p39), and "you must do research to understand whether or not the locations exist where the users think they do" (p23; also p5 for addresses, p6 for POI + location). Skipped research is invisible in a finished-looking rating. A query decided as no-intent skips this gate.

**Run the Maps Search recon on every query with intent.** Build a task file from the result cards (format: `../maps-search-evaluator/scripts/task.example.json`) and run it from the workspace root, without `--fast`, which loses Facebook and script-rendered official pages:

```bash
python3 telus-ai-skills/maps-search-evaluator/scripts/maps_recon.py <task>.json
```

Set these values:

| Field | Value | Why |
|---|---|---|
| `viewport_age` | The age shown. If none shows, `"STALE"` | `STALE` is the script's route to "the user is the location intent". With no viewport it's a technical stand-in, and you don't report it as a viewport |
| `user` | The user's `lat,lng` | If the task shows only a place name, geocode it and say so in the evidence line. The script needs coordinates to rank candidates |
| `user_in_viewport` | `false`, unless `FRESH` shows: then inside or outside, plus `viewport_coords` if outside | Not used on the `STALE` route. The script refuses `FRESH` without it |
| `explicit_location` + `intent_coords` | The modifier and its coordinates | When the query pairs what it wants with a locality, street or address (`[Aldi waco tx]`, `[Tim Hortons on Vanborn Road]`), or is a full address. Leave null for a bare street or partial address, which is ranked from the user, and for a place the query negates |
| `candidate_terms` | The chain name, or category words | Without it, Phase 3 is empty |
| `results[].url` / `url_unavailable` | The result's page, or a reason | The script refuses a BUSINESS result with neither. The cards may show no URL, so search for the page first. Never guess a host: a wrong one comes back blocked and costs a re-run |
| `results[].coords` | The pin's `lat,lng`, otherwise geocode the address and say so | Never text such as "not available", which crashes the script. `null` leaves the result out of the ranking |
| `results[].type` | `BUSINESS` or `ADDRESS` | Blank counts as BUSINESS |
| An "I couldn't find" result | `"name": "no-results message"`, `"type": "ADDRESS"`, no coords | A blank type counts as BUSINESS, and the script refuses it for having no URL |

Read `recon.md` at the printed REPORT path, because the ranking isn't on the screen. **Quote the RUN ID and the Phase 3 table in your output.** If the script refuses and mentions "Mandatory Recon Gate", it means this gate.

How to read the output for this task:

- **Phase 3 lists a chain's other branches only if OpenStreetMap has them,** and its chain coverage is patchy. A place counts as a returned result only if the name matches and it's within 100 m of that result's pin. For a chain query, take the branch count and the closest branch from the brand's locator, and say so.
- **Ignore the Phase 2 pin data for rating**, because pin accuracy isn't rated here.
- **A closure lead doesn't change the result's own rating**, since relevance assumes it exists. Use it to avoid demoting against a closed competitor (`../maps-search-evaluator/references/relevance.md`, General Rating Rules 4), or if the UI shows the checkbox.
- **The script's location logic and its category note are Maps logic.** `references/maps-boundary.md` overrides any viewport wording in its output.

Four rules the script can't enforce:

1. **Read the saved page, never the status code.** A `200` on a parked domain is evidence of nothing.
2. **A search snippet is not proof.** Automated answers on a results page are banned outright for features (p31).
3. **Cite nothing you did not open.** Claiming a check you didn't perform is the quality gate's critical failure.
4. **Batch your lookups, through the scripts.** Put follow-up pages in `extra_urls` and re-run, or use `../tools/check_urls.py`, rather than one-off fetches. They save what they read, and they get through pages that one-off fetches can't. Send independent checks together in one message.

Feature checks have a ladder and stop rule, and food-type checks go to the menu: `references/feature-research.md`. Many of those sources block the script, so **the template asks the user to read Yelp and similar pages**. Treat what they paste as evidence and say it came from them.

## Rating Key

**Navigational question:** `Yes` · `No`

**Relevance:** `Navigational` · `Excellent` · `Good` · `Acceptable` · `Bad`

**Demotion labels:** `User Intent` · `Distance/Prominence`. Use them at `Good` or below, both if both drove the rating. `../maps-search-evaluator/references/rating-contract.md` explains which applies. The guideline's own choices:

- Outside a general modifier is Distance/Prominence (p9–10, p12–13).
- Off a specific modifier **when something exists on it** is User Intent (p15, p18). When nothing exists there, the demotion is for distance (p20 prints no label).
- The guideline names no label for a no-intent `Bad`, a "couldn't find" `Bad` (p21), a feature `Bad` or a restaurant-type `Bad`. If the UI needs one, `User Intent` follows the Maps Search table. Flag it as judgment.

**Sizes:** count from the highest possible initial rating. From `Navigational`, `Good` is -2 and `Acceptable` is -3 (p12–13). From `Excellent`, `Good` is -1, `Acceptable` is -2 and `Bad` is -3 (Maps Search p41).

## Comments

Required when:

- the query has **no maps location intent**, whether it refers to a physical location or not (§5, p45);
- any result is rated **`Good` or below** (§5, p45);
- you found **no evidence either way** on a feature and assumed the POI has it, whatever the rating (§2.10, p27, not in §5);
- a restaurant has very little or none of the requested food, and the comment must explain why (§2.11, p39; already a `Bad`);
- the UI shows a closure or language checkbox and you tick it, whatever the rating (Maps Search p18).

On a no-intent query, one comment covers every result unless the UI has a per-result field, in which case paste it on each.

Use the form in `references/comment-examples.md`. Re-read it just before writing, not from memory.

## Pre-Submission Audit

State each of these in the output. On a no-intent query, confirm points 1–3, 5, 11–14; the rest don't apply.

1. Task Type or panel names Search Geo, or the user confirmed the task; any viewport shown is handled per *A Viewport on a Search Geo Task*.
2. Query understood, including research, the spoken test or name correction where needed.
3. Intent decided, with the matching example named or "no worked example matches".
4. Query family and expected real-world result(s) stated before looking at the results.
5. Navigational question answered once, from the real world, with its source named if it came from Maps Search.
6. Recon run; RUN ID and Phase 3 table quoted; for a chain, branch count taken from the locator.
7. Location modifier row named, or "no modifier".
8. Feature queries: ladder started at the top, no lower rung used while a higher one was unread, stopped at the first evidence, no banned source, dates checked. Restaurant + type: online menu checked, or why not.
9. Each result rated individually; no viewport protection used unless a fresh viewport shows, and ladders used only for scale.
10. `Navigational` used only if the question was `Yes`, and only for that one place.
11. Every `Good` or lower carries a comment, and a demotion label unless the guideline names none and the UI doesn't ask.
12. No Name, Address or Pin rating produced.
13. Anything the guideline leaves open is flagged as judgment.
14. Quality gate passed.

## Output Template

Put every task-facing comment in backticks so it can be pasted as one block. Drop a line when it doesn't apply: no `Comment: n/a`, no dashes.

```
**Query**: [the query]
**User Location**: [place, lat,lng]
**Query Family**: [family]
**Maps Location Intent**: [Yes / No] — [why, naming the example]
**Expected Result(s)**: [what the real world says, or None]
**Location Modifier**: [general / specific + the table row, or none]
**Viewport**: [none / stale, ignored / fresh, with how it was handled]
**Navigational Result?**: [Yes / No] — [why]
**Research**: [RUN ID and Phase 3 table]
**Evidence Limitations**: [none, or what could not be verified]

**Result 1: Name — Address**
- Relevance: **Excellent**
- Evidence: one or two clauses, with numbers.

**Result 2: Name — Address**
- Relevance: **Good**
- Demotion: **Distance/Prominence**
- Comment: `...`
- Evidence: ...

**Pre-Submission Audit**: [confirm the 14 points]
```

No intent is short:

```
**Query**: [the query]
**User Location**: [place]
**Maps Location Intent**: No — [why, naming the example, and any research that decided it]
**Navigational Result?**: No
**All results**: **Bad**
**Demotion**: **User Intent** [only if the UI asks; the guideline names none]
**Comment**: `...`
**Pre-Submission Audit**: [confirm points 1–3, 5, 11–14]
```

## References

| Reference | Read it when |
|---|---|
| `references/maps-boundary.md` | Before your first task, and whenever you reach for a Maps Search rule |
| `references/decided-cases.md` | Every task. Every worked example in the guideline, by query family. Look the shape up before forming a view |
| `references/feature-research.md` | Category + feature, or restaurant + type |
| `references/comment-examples.md` | Any comment is required |
| `../maps-search-evaluator/references/relevance.md` | Working out a demotion that this guideline doesn't decide |
| `../maps-search-evaluator/references/rating-contract.md` | The query-level table and which demotion label applies |
| `../maps-search-evaluator/references/query-family-playbook.md` | Coordinates, a place name with several readings, routing with one place, a business named after a place, or a chain with few or no branches inside a modifier |
| `../maps-search-evaluator/references/result-level-issues.md` | A closure or language checkbox, or a `PERMANENT_CLOSURE` status |
| `../maps-search-evaluator/references/user-intent.md` | A fresh viewport shows. Otherwise only its stale and missing-viewport rows |

**Tool:** `../tools/maps_distance.py` computes straight-line distance. It informs a rating and never decides one.
