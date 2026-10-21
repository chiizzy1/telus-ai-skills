# Result-Level Issues

Before rating relevance or data accuracy, check each result for two high-level issues. Exact labels and field-hiding rules live in `rating-contract.md`; this file explains how to decide.

## Contents

- [1. Result Name/Title in Unexpected Language or Script](#1-result-nametitle-in-unexpected-language-or-script)
- [2. Business/POI Is Closed or Does Not Exist](#2-businesspoi-is-closed-or-does-not-exist)
  - [The two decisions are independent](#the-two-decisions-are-independent)
  - [Closed/non-existent vs. merely wrong data](#closednon-existent-vs-merely-wrong-data)
  - [When evidence cannot settle it](#when-evidence-cannot-settle-it)
- [3. PERMANENT_CLOSURE Status](#3-permanent_closure-status)
  - [Step 2: Set the checkbox from reality](#step-2-set-the-checkbox-from-reality-not-from-the-status)
  - [Step 3: Set the relevance starting point](#step-3-set-the-relevance-starting-point-from-expectedness)
  - [Combining the two steps](#combining-the-two-steps)
  - [Worked Examples](#worked-examples)

---

## 1. Result Name/Title in Unexpected Language or Script

A result name or title is in an **expected** language or script when it is in:
- The language/script of the **test locale**
- The language/script of the **query**
- A language/script of the **result region**
- Any combination of the above
- An **official company, chain, or brand name** commonly used in the market, even if it's not in any of the above languages

If the result name/title is in an **unexpected** language or script → check the **"Result name/title is in unexpected language or script"** checkbox. **No further rating is required** — all other fields become unavailable.

### Language/Script Decision Rules

| Source | Expected? | Example |
|--------|-----------|---------|
| **Query language** | ✅ Yes | Test locale: en_US, query: `[mystery]`, result: "Mystery Spot" → English matches query. |
| **Test locale language** | ✅ Yes | Test locale: es_ES, query: `[college]`, result: "Colegio Skyline" → Spanish matches test locale. |
| **Result region language** | ✅ Yes | Test locale: en_US, result in Rio de Janeiro, query: `[beach]`, result: "Praia de Copacabana" → Portuguese is the language of Brazil. |
| **Official brand name** | ✅ Yes | Test locale: ar_SA, query: `[ماكدونالدز]`, result: "McDonald's" → Official brand name is always expected. |
| **None of the above** | ❌ No | Test locale: en_US, result in California, query: `[market]`, result: "ေစျးကွက်" (Burmese) → Unexpected. |
| **Wrong regional language** | ❌ No | Test locale: en_US, result in Rio (Portuguese-speaking), result: "Playa de Copacabana" (Spanish) → Spanish is not the language of Brazil. |
| **Wrong brand language** | ❌ No | Test locale: ar_SA, result in Riyadh, query: `[ماكدونالدز]`, result: "マクドナルド" (Japanese) → Not the brand's official name, query language, locale, or region. |

### Short Queries
If the query is so short that the language cannot be identified, assume the query language is that of the test locale.

### Query Locale vs. Test Locale
When the test locale and query locale differ, consider the **query locale** the expected language (it provides more detailed information). Example: Query Locale en_ID, Test Locale id_ID → English is expected.

### Minor Spelling Differences
Do NOT flag as unexpected language/script:
- Missing or added diacritics (e.g., "e" instead of "é")
- Minor spelling differences in unnecessary or less relevant parts of a name

Only flag issues that **interfere with understanding the name/title**.

### Address Title (Address Results)
Address results don't have a name — the first line of the address appears as the title. Flag when this title is in an unexpected language/script.

Some address components are **localized** (city, state, country — may be translated to the test locale language). Others are **not typically localized** (feature types like "square," "bridge," street names, building names).

### Bilingual Areas
In bilingual areas, official names in **any** of the area's languages are expected, unless your Country-Specific Guidelines say otherwise.

---

## 2. Business/POI Is Closed or Does Not Exist

### The two decisions are independent

Almost every mistake in this area comes from merging two separate questions. Keep them apart:

| Decision | Driven by | Never driven by |
|---|---|---|
| **Do I check the closed/non-existent box?** | The **real-world state** your research established | The `status` field in the tool |
| **What relevance rating do I start from?** | Whether a `PERMANENT_CLOSURE` result is **expected or unexpected** | Whether the business is closed |

The status field never decides the checkbox. The checkbox never decides relevance. Research decides the checkbox; expectedness decides the relevance starting point.

### What the checkbox means

Check it when research shows the result is (4.2, p30):

- **Closed** — permanently shut down, no longer operating
- **Non-existent** — no such business at the listed address, or never existed. **Not** when all the result's information except the name (address, phone, pin, URL) points to a real business at that address: that is a wrong name, so rate Name `Incorrect` (Name Issue) and rate address and pin as usual (The Lot Bar p267–268; Paula's Professional Dog Grooming p269–270). See [Closed/non-existent vs. merely wrong data](#closednon-existent-vs-merely-wrong-data).
- **Randomly moving** — e.g. a food truck with no fixed schedule
- **A non-recurring past event** with no remaining significance and no maps intent

Requirements and consequences:

- Applies to **business/POI results only** — never to address-type results.
- Requires **evidence**: "Use this checkbox to indicate a POI has closed only if there is evidence to prove the business indicated in the result is no longer operational" (4.3, p31). Working practice (not in the guideline): a 404 on a guessed URL proves nothing, and neither does a branch missing from a chain locator, an aggregator listing, or a search snippet on its own.
- **Checking it leaves only relevance rateable.** Name, Address, and Pin are hidden. Do not produce those ratings, and do not describe what they would have been.
- You must still give a relevance rating, made **as if the place were open and did exist**.

### Never demote to Bad for closure alone

Closure is never by itself grounds for `Bad`. You may find independent reasons to rate `Bad`, but closure cannot be the sole one.

### Closed/non-existent vs. merely wrong data

If the entity actually exists nearby but the result's name or address is wrong, that is a **data-accuracy problem**, not non-existence. Use the data drop-downs and leave the closure box unchecked (4.2.1, p31; 10.10, p265–272).

Worked cases from the guideline:

- **Wrong address.** A `Caribou Coffee` result carries the chain's official URL and a phone number matching a real nearby Caribou, but the street address belongs to a Nike store in the same shopping centre. The business plainly exists — so the box stays unchecked and the fault is recorded as `Address Accuracy: Incorrect – Street Number, Street Name`, with Name `Correct` and Pin `Perfect` (p266). Pottery Barn, with its address belonging to a nearby Wells Fargo, is the same (p267).
- **Wrong name.** `[bar]` → "The Lot Bar": the address, phone and pin all belong to Round Corner Tavern and there is no Lot Bar nearby. "Because all result information except for the name listed points to the Round Corner Tavern, we will consider the name incorrect for this result." Name `Incorrect` (Name Issue), Address `Correct`, Pin `Perfect`, relevance `Excellent` (p267–268). `[santa's dog grooming]` → "Santa's Professional Dog Grooming": address, URL and phone belong to Paula's Professional Dog Grooming, so the name is `Incorrect` and the box stays unchecked (p269–270).
- **A home business is not closed.** `[flower shop]` → Wendy's Flower Affair, run from a residential home: relevance **Bad** (User Intent), name/address/pin rated, and the box stays unchecked "because we want to reserve that option for businesses and POIs that truly do not exist" (p232).
- **Effect on the other results.** For the wrong-name case: "When rating other results, treat this one as closed/does not exist and don't demote the relevance of other, more distant, results. This is so that a valid result that's farther away won't be demoted solely due to this naming error." (p270)

### Temporarily closed

Treat a temporarily closed business **as open** when the closure is announced on the business's own webpage or managed social account — construction, remodelling, vacation, any reason. There is **no limit** on how long that closure may last.

### When evidence cannot settle it

Two different situations, with different outcomes.

**You can't decide for lack of resources** (4.3, p31): "assume the business could exist and rate the name, address, and pin accuracy as Can't Verify (unless there is an obvious data issue like a missing mandatory address component or a pin in the ocean)." Leave the box unchecked.

**You researched it and the result's information conflicts** (10.10, p266–272). Check the closed/does not exist box and rate relevance as if the entity existed when:

- the result information "does not overwhelmingly point" to that business at that location (`[holiday inn]`: address is a Sonesta, the phone belongs to no business, the URL points to no particular Holiday Inn, and there's no Holiday Inn nearby, p268);
- "no clear consensus of what the result is pointing to can be made" (`[gas station]`: Shell name and URL, Mobil address and phone, p270–271);
- the data belongs to other entities and there is no evidence the business exists, or the data is ambiguous and doesn't represent a single POI (`[dinosaur]` → Dinosaur Inc; a job-opening result, p272);
- there is "a tie in the evidence", or you are rating **Search Relevance only** (p266).

Before any of these, rule out the data-fault cases above: a same-name business close by means a wrong address, and all data except the name pointing to a real business means a wrong name.

---

## 3. PERMANENT_CLOSURE Status

`PERMANENT_CLOSURE` changes **where the relevance rating starts**. It never decides the checkbox, and it is never trusted on its own.

### Step 1: Always research

Whatever the status says, research the real-world state. The status may be wrong in either direction.

### Step 2: Set the checkbox from reality, not from the status

| Real-world state (researched) | Status shown | Closed box | Data fields |
|---|---|---|---|
| Open / exists | none | No | Rateable |
| Closed / does not exist | none | **Yes** | Hidden |
| Open / exists | `PERMANENT_CLOSURE` | No — it is open | Rateable |
| Closed / does not exist | `PERMANENT_CLOSURE` | **Yes** | Hidden |
| Cannot determine, for lack of resources | either | No | `Can't Verify` (p31) |
| Researched, information conflicts with no clear consensus | either | **Yes** | Hidden (p266–272) |

The third row is the one people get wrong: a business that research shows is **open** does not get the closed box just because the tool displays `PERMANENT_CLOSURE`. Its data fields stay rateable.

### Step 3: Set the relevance starting point from expectedness

Expectedness is a property of **the query and the surrounding options**, not of the business's condition.

**Expected** — the closed result is the best or only thing that could ever be returned. Both must hold:

- The permanently closed result satisfies the user intent completely, **and**
- No other result satisfies the actual user intent within the area of location intent.

Typical cases: a navigational query that can only return this one closed result; a chain query where every chain location in the area is closed and the nearest open one is significantly farther away.

> **Rate as if open.** In most cases that lands on `Navigational` or `Excellent`.

**Unexpected** — open results exist in the area of location intent that would fully satisfy the intent without altering the query.

Typical cases: category queries, which always have many candidates; queries with several possible interpretations; most chain queries, where open locations remain nearby.

> **Demote by 2.** The highest available rating becomes `Acceptable`.

**Rare exception:** if a category query has only one match in a large area and it is `PERMANENT_CLOSURE`, treat it as *expected* and rate as if open. The guideline calls this extremely rare.

### Combining the two steps

| Situation | Closed box | Relevance | Data fields |
|---|---|---|---|
| Expected `PERMANENT_CLOSURE`, research confirms closed | Yes | As if open — usually `Navigational` / `Excellent` | Hidden |
| Expected `PERMANENT_CLOSURE`, research shows open | No | As if open — usually `Navigational` / `Excellent` | Rateable |
| Unexpected `PERMANENT_CLOSURE`, research confirms closed | Yes | Demote by 2 — max `Acceptable` | Hidden |
| Unexpected `PERMANENT_CLOSURE`, research shows open | No | Demote by 2 — max `Acceptable` | Rateable |
| No status, research confirms closed | Yes | As if open, no demotion for closure | Hidden |
| No status, research shows open | No | Rate normally | Rateable |

Whenever the closed box is checked, "Hidden" means exactly that: report the gate in your output and produce no data ratings.

### Worked Examples

**Expected — Navigational Query:**
- Query: `[99 bottles santa cruz]`, Result: "99 Bottles of Beer on the Wall, PERMANENT_CLOSURE, Santa Cruz, CA"
- This is the specific business the user asked for. Even though it's permanently closed, there's no other "99 Bottles" in Santa Cruz. → Check closed box, rate relevance as if open → **Navigational**.

**Expected — All Chains Closed in Area:**
- Query: `[chico's]`, User in Hamilton ON, Viewport in Toronto ON
- Result ①: "Chico's, PERMANENT_CLOSURE, 100 City Centre Dr, Mississauga, ON" → In center of viewport, no open locations anywhere nearby → Check closed box, rate **Excellent** (as if open).
- Result ②: "Chico's, 5151 Main St, Williamsville, NY" → Closest open location just across the border → rate **Excellent**.
- Result ③: "Chico's, 3349 Monroe Ave Ste 45, Rochester, NY" → "As the second-closest open location, the Chico's in Rochester is demoted to Good" → **Good** (Distance/Prominence) (p69).

**Expected — Navigational query, no other result possible** (10.8.1, p258):
- Query: `[gaslight grill]`, fresh viewport in Kansas City, KS. Result: "Gaslight Grill, PERMANENT_CLOSURE, 5020 W 137th St, Overland Park, KS", closed per research → "no other result can be returned in the area of location intent" → check the box, **Navigational**, no data ratings.

**Unexpected — chain with many branches nearby** (10.8.2, p259–261). `[mcdonalds]`, user and fresh viewport in Sunnyvale, CA: "When many branches of a chain are available in the area of intent, we would not expect to see any locations with a status of PERMANENT_CLOSURE, whether that status is correct or not."

| Result | Status | Research | Closed box | Relevance |
|---|---|---|---|---|
| ① 615 N Mathilda Ave | `PERMANENT_CLOSURE` | closed | Yes | **Acceptable** ("the highest rating it can get") |
| ② 550 Lawrence Expy | none | open | No | **Excellent** ("among the closest to the user") |
| ③ 556 E El Camino Real | `PERMANENT_CLOSURE` | open | No | **Acceptable** ("Its relevance is rated independent of whether it is really open or closed") |
| ④ 1082 E El Camino Real | none | does not exist | Yes | **Good** (Distance): "rated as if it were open, which is Good given the distance" |

**Unexpected — Open Options Nearby:**
- Query: `[vintage store]`, User in Washington DC
- Result ①: "Meeps Vintage" (open, close to user) → **Excellent**
- Result ②: "Miss Pixie's" (open, close to user) → **Excellent**
- Result ③: "Buffalo Exchange, PERMANENT_CLOSURE" → Open vintage stores exist nearby, so this closed result is unexpected. Check closed box, highest rating is **Acceptable**. Given abundance of nearby results, **Bad** is also defensible.
