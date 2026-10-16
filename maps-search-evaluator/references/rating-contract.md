# Maps Rating Contract

The single authority for **what the UI offers, what each label is called, and which fields disappear when**. Every label here is transcribed from the official guideline. If a label does not appear in this file, do not use it in a rating or an output template.

Other references explain *how to decide* a rating. This file defines *what you are allowed to say*.

## Contents

- [Task types](#task-types)
- [Query level](#query-level)
- [Result level: the two gate checkboxes](#result-level-the-two-gate-checkboxes)
- [Field availability matrix](#field-availability-matrix)
- [Relevance](#relevance)
- [Name and Category Accuracy](#name-and-category-accuracy)
- [Address Accuracy](#address-accuracy)
- [Pin Accuracy](#pin-accuracy)
- [Comment triggers](#comment-triggers)
- [Release Survey](#release-survey)
- [Labels that do not exist](#labels-that-do-not-exist)

## Task types

| Task type | Rates relevance | Rates Name/Category, Address, Pin |
|---|---|---|
| Search Relevance | Yes | No — stop after relevance |
| Search 2.0 | Yes | Yes, for whichever fields the UI presents |

For any result in a Search 2.0 task you may be asked for all ratings, some, one, or none. This is expected and is **not** a reason to escalate or release. Rate only what is shown.

Some results appear normal or greyed out with no rating fields at all. No rating is required. Also expected; also not a technical issue.

## Query level

One top-level question per query, answered **before** rating any result, and answered even when the task returns no results.

**Is there a navigational result for this query?**

| Answer | Meaning |
|---|---|
| `Yes` | Exactly one real-world result could completely satisfy the user intent |
| `No` | More than one real-world result could satisfy it |

The question is about the real world, not about the results shown. You do not need to see the results to answer it.

## Result level: the two gate checkboxes

Checked in this order, before any rating.

**1. `Result name/title is in unexpected language or script`**

Judges the result **name/title only** — not the address details beneath it. Expected when the name is in the language/script of the test locale, the query, the result region, any combination of those, or is an official company/chain/brand name commonly used in that market.

Not an unexpected-language issue: missing or added diacritics (`e` for `é`), and other minor spelling differences. Use this box only for problems that interfere with understanding the name/title.

Address details in an unexpected language are a different thing entirely — those go to `Incorrect – Language/Script Issue` under Address Accuracy.

> Checking this box **completes the result**. Every other field becomes unavailable (p14). The checkbox itself still needs a comment (p18): say what language or script the name is in and what was expected.

**2. `Business/POI is closed or does not exist`**

Applies to business/POI results only — **never** to address-type results. Use it when research shows the result is closed or never existed, is randomly moving (a food truck with no fixed schedule), or is a non-recurring past event with no remaining maps intent.

Requires evidence that the business is no longer operational (p31). The skill does not treat any of these as that evidence on its own: a 404 on a URL you guessed, a branch missing from a chain locator, aggregator or directory listings, search snippets. When resources cannot settle it, assume the business could exist and rate Name, Address, and Pin as `Can't Verify` — unless there is an obvious data error such as a missing mandatory address component or a pin in the ocean, which stays rateable (p31).

When the result's data points to a real business at that spot under a different name, that is a data fault, Name `Incorrect`, not a closure (§4.2.1, p31; The Lot Bar, p268). When the evidence is tied, when you are rating Search Relevance only, or when the result's data points at two different businesses with no clear consensus, tick the box and rate relevance as if the entity existed (§10.10, p266, p271).

Treat a temporary closure as open when the business announces it on its own webpage or managed social account. There is no limit on how long that closure may last.

> Checking this box leaves **only relevance** rateable (p15). Rate relevance as if the place were open and did exist (p30). The exception is an unexpected `PERMANENT_CLOSURE` status, which is demoted by 2 (§5.19.2, p69). Never invent Name, Address, or Pin ratings for a gated result. The checkbox needs a comment even when relevance is `Excellent` or `Navigational` (p18).

## Field availability matrix

| Condition | Navigational Q | Relevance | Name/Category | Address | Pin | Comment |
|---|---|---|---|---|---|---|
| Search Relevance task | Yes | Yes | — | — | — | When relevance is `Good` or below |
| Search 2.0, no gate triggered | Yes | Yes | Yes | Yes | Yes | Per the triggers below |
| `Unexpected language or script` checked | Yes | **Hidden** | **Hidden** | **Hidden** | **Hidden** | **Required** |
| `Closed or does not exist` checked | Yes | Yes | **Hidden** | **Hidden** | **Hidden** | **Required**, whatever the relevance |
| Result shown with no rating fields | Yes | — | — | — | — | — |
| UI simply omits a dimension | Yes | as shown | as shown | as shown | as shown | Per the triggers below |

A hidden field gets no rating. Say it was gated; do not guess what it would have been. The checkbox that hid it still needs its comment (p18).

## Relevance

Rated independently of every data inaccuracy. Always assume the result exists and its displayed data is correct — even when your research proved the opposite.

| Label | Definition |
|---|---|
| `Navigational` | The most likely result implied by the query, location, and/or viewport that completely satisfies a distinct user intent — via extreme prominence, uniqueness, or proximity |
| `Excellent` | A high-quality result that clearly satisfies user intent. Multiple results can be Excellent, and it is the highest initial rating for ambiguous queries and any query not eligible for Navigational |
| `Good` | Only partially satisfies intent, due to relevance, prominence, or distance |
| `Acceptable` | Technically satisfies intent but does so poorly, due to relevance or distance |
| `Bad` | Does not satisfy intent, due to lack of relevance or great distance when closer satisfying results exist |

Rating one result `Navigational` does not stop other results from satisfying the query to a lesser degree.

**Demotion checkboxes — mandatory at `Good` or below:**

| Checkbox | When |
|---|---|
| `User Intent issue` | The result only partially fulfils the query intent |
| `Distance/Prominence issue` | Too far based on user or viewport location; or less prominent than the initial query intent implies; or the query asked for something at a specific location and the result is not at or near it |

Select both when both drove the rating. A `Good`-or-below rating also requires a comment.

## Name and Category Accuracy

Also written as "Name Accuracy" in the guideline. One rating covering **both** the business/POI name and its category — a fault in either demotes the combined rating.

| Label | When |
|---|---|
| `n/a` | All address-type results — residential addresses, streets, localities, regions, countries. They have no name or category to rate |
| `Correct` | The name is one the location actually uses for itself on official sources, and the category is right |
| `Partially Correct` | The name is recognisable but flawed — misspelling, missing punctuation, extra words, a misspelled location modifier |
| `Incorrect` | The name is unrecognisable, **or** the category is wrong, misleading, misspelled, or in an unexpected language |
| `Can't Verify` | The name cannot be confirmed or denied with available resources and nothing is objectively wrong with it |

**An incorrect category forces `Incorrect` regardless of how accurate the name is.**

**Issue checkboxes — presented at `Partially Correct` or `Incorrect`:** `Name Issue`, `Category Issue`. Use one or both.

## Address Accuracy

A **parent rating** plus, when the parent is `Incorrect`, checkboxes naming what is wrong. Do not present the checkboxes as if they were top-level ratings.

**Parent rating:**

| Label | When |
|---|---|
| `Correct` | All required components present and accurate |
| `Correct with Formatting Issue` | Everything correct and present but not in the expected format — component order, extra spacing, double comma, non-required but correct components |
| `Incorrect` | One or more components wrong or missing, or one of the issue types below applies |
| `Can't Verify` | Cannot be confirmed either way — no official page, no official address listed, no street imagery, or the official source uses an unexpected format such as an intersection or exit address |

**Component checkboxes, available under `Incorrect`:** `Street Number`, `Unit/Apt`, `Street Name`, `Sub-Locality`, `Locality`, `Region/State`, `Postal Code`, `Country`.

**Issue checkboxes, available under `Incorrect`:**

| Checkbox | When |
|---|---|
| `Incorrect – Address does not exist` | No building and no officially assigned plot at that address. **Address-type results only** — never for POI addresses |
| `Incorrect – Language/Script Issue` | Any address **component** in an unexpected language or script. Not for the name/title, which uses the result-level gate |
| `Incorrect – Country-Specific Issue` | An address problem no other checkbox covers, or additional components beyond the country's normal format that are very unusual or wrong |
| `Incorrect – Other Issue` | Anything not covered above: duplicate components, the POI name repeated in the address, natural features carrying street-address elements, P.O. Box addresses |

**Three gating rules that are easy to get wrong:**

1. Never select an issue **and** a component to report the *same* problem. Do not mark `Language/Script Issue` for the whole address *and* `Street Name` because the street name is in the wrong language.
2. You may select both when the faults are genuinely separate — a language issue across the address *plus* `Street Number` for a numeric error unrelated to language.
3. Once any component is marked `Incorrect`, `Correct with Formatting Issue` is no longer selectable. Report formatting problems you still want to flag via `Incorrect – Other Issue`.

A missing **required** component is `Incorrect`, not `Correct with Formatting Issue`.

## Pin Accuracy

Rated on its own evidence. Pin ratings are "evaluated individually and not influenced by address or other data", so a pin can be correct while the address is wrong (p115). When satellite/hybrid and the vector map disagree, rate on whichever TryRating layer is more generous to the pin (§9.3.3.1, p125).

| Label | When |
|---|---|
| `Perfect` | Directly on the listed result's rooftop, or on the listed feature where the entity has no rooftop |
| `Approximate` | Inside the result's property boundaries but outside the Perfect area — same property, same side of the street, same block |
| `Next Door` | Anywhere on the property immediately adjacent — same street, same street name, same side, first property to either side, same block |
| `Wrong` | Outside the property boundaries of both the result and its neighbouring properties |
| `Can't Verify` | Placement cannot be confirmed or denied with available resources |

**Follow-up, presented after `Perfect` — `Does the available evidence indicate the result's precise location?`**

| Answer | When |
|---|---|
| `Yes` | The best available evidence pins down the precise location |
| `No` | A shared rooftop is identified, but there is no strong evidence of where under it the result sits; or the result is one business across several buildings and it isn't clear which rooftop it is under (p116) |

p116 gives two `No` scenarios: a parcel with multiple rooftops where it isn't clear which rooftop the result is under, and a shared rooftop with several POIs where it isn't clear where under it the result is. **Which rating a multi-rooftop parcel gets depends on what the parcel is:**

| What the parcel is, and what the evidence establishes | Rating |
|---|---|
| A shared rooftop; the result's specific spot under it | That spot `Perfect`, follow-up `Yes`. The rest of the connected rooftop and the parcel is `Approximate`, including the same roof over a different unit (§9.2.2, p119; p223) |
| A shared rooftop; the right rooftop, but not the position under it | The whole rooftop `Perfect`, follow-up `No` (§9.2.2, p119) |
| **One business across several buildings**: a factory, gas station, apartment complex, company headquarters, lumberyard or brewery (§9.5.1) | Every primary rooftop `Perfect`, follow-up `No` when it's unclear which one the result is under (p116). The rest of the parcel and auxiliary buildings `Approximate`, the next-door property `Next Door` (p144–145) |
| **Several rooftops share the address with different occupants**, and nothing shows which one the result is under | Those rooftops **`Can't Verify`** (§9.2.2, p119). The rest of the parcel `Approximate` (p136). Outside the shared space `Wrong` (§9.3.2.1, p124) |
| A campus: a university, or a medical, retail or other complex containing other public-facing POIs | The whole parcel, every rooftop included, `Perfect`. No `Approximate`, no `Next Door` (§9.5, p144) |

The apartment complex queried as `12112 Sugarloaf Key St`, where every building carries that address, is the §9.5.1 case. A pin on any of its rooftops is `Perfect` (§10.1, p179).

**Two hard rules:**

- A missing pin is `Wrong`. If pins are missing **five or more times in a row**, release the task for technical reasons and explain in the comment.
- There is no `Next Door` inside a shared space. Two buildings sharing a parcel or parking lot can never be `Next Door` to each other. For a shared space, nothing outside the Approximate area gets `Next Door` either — it is `Wrong` (§9.3.2.1, p124).

## Comment triggers

A comment is mandatory for (§1.3.6, p17; the table on p18):

- Any relevance rating of `Good`, `Acceptable`, or `Bad`.
- Any data rating that is not `Correct` (Name/Category, Address) or `Perfect` (Pin).
- The `Business/POI is closed or does not exist` checkbox, even when relevance is `Excellent` or `Navigational`.
- The `Result name/title is in unexpected language or script` checkbox, even though every other field is hidden.
- `Incorrect – Other Issue`, which additionally requires links to the resources used (§7.5, p97).
- A release for `Technical Issue` or `Other` (p277–278).

Every required comment:

1. **States the user intent** (p17).
2. **States the demotion and its size**, as on p18: "Demoted -1 for a few closer real world locations in the Middletown/Anchorage area". See also p226.
3. **Names the guideline section** behind any demotion or any data rating that is not `Correct`/`Perfect`, written `(Guideline 5.5)` (p17: "note the guideline section you used to make your decision").
4. **For incorrect information, gives the correct value and its source**, with a link that leads directly to it, or the link plus how to get to the value from that page (p17). The p18 model: "Correct street number is: 332 W El Camino Real, Sunnyvale, CA 94087 as found on the official site: https://www.patelco.org/locations/sunnyvale".
5. **For any pin that is not `Perfect`, gives the correct coordinates**: "Wrong pin: correct location is: 52.368067, 4.895389" (p18). When the pin was hard to determine or could not be verified, it also gives links to the resources used (p119).
6. **Says so when closure is part of the reason**: an unexpected `PERMANENT_CLOSURE` demoted by 2 (§5.19.2), or the evidence behind a ticked closure checkbox. Closure alone never makes a result `Bad` (§4.2.2, p31).
7. **Handles long links properly.** Strip tracking parameters first. If the link is still long, p17 says to use a URL shortener, which the rater does. Never trim a link so far that it stops landing on the evidence.
8. **Is concise, and in English** whatever the test locale (p17). Leaving out personal data is working practice.

`comment-examples.md` has a worked example for each trigger.

## Release Survey

`Adult Content` · `Technical Issue` · `Not Enough Time Allocated` · `Other`

Never release because the call is hard, because the query looks unrelated to maps (rate every result `Bad`), because the query or results sit outside your market, because the query returned no results (answer the navigational question and submit), or because the query is in a foreign language (research or translate it).

## An unknown label means the wrong rubric — stop

This file is the complete list of labels the Maps Search UI offers. So the inverse is a
**detector**, and it is mechanical:

> **If the task UI offers an option that is not in this file, you are not on a Maps Search
> task.** Stop and get the right guideline. It is not a distractor, not a trick question,
> and not a UI quirk.

Worked case. A task headed *"POI Evaluation Assessment (en_US)"* offered Category ratings of
`Correct | Approximate | Incorrect`. `Approximate` is a **Pin** label here and appears
nowhere under Category. The right reading was "this is a different rubric". The wrong
reading — taken, and wrong — was "`Approximate` must be a distractor", which produced a
confidently argued answer from the wrong book. POI Evaluation §9.1 rates an overly broad
category **Approximate**, where Maps Search §6.3.1 rates it **Correct**.

Noticing the anomaly is not enough. Explaining it away is the failure.

**And hedging is not enough either.** On a later question in the same assessment the wrong
rubric was applied *again*, this time with an explicit caveat naming the exact risk —
"if POI states a flat precedence here, my answer is wrong, I put it at 75/25". It did, and
it was. A confidence estimate does not substitute for the governing document.

> Once you know you may be on the wrong rubric, **stop and ask for the right one.** Do not
> answer with a disclaimer attached. Two wrong answers in one assessment came from treating
> "stop" as advice rather than an instruction.

## Labels that do not exist

Guard against these. Each is a plausible-sounding invention, not a UI option:

| Not a label | Use instead |
|---|---|
| Pin Accuracy `Acceptable` | `Approximate` or `Next Door` |
| Address Accuracy `Address Does Not Exist` as a top-level rating | `Incorrect` + `Incorrect – Address does not exist` |
| Address Accuracy `Language/Script Issue` as a top-level rating | `Incorrect` + `Incorrect – Language/Script Issue` |
| Address Accuracy `Country-Specific Issue` / `Other Issue` as top-level ratings | `Incorrect` + the matching issue checkbox |
| Relevance `HS` / `S` / `SS` / `NS` | That is Search SBS. Maps uses Navigational–Bad |
| Name Accuracy `Partially Incorrect` | `Partially Correct` |
