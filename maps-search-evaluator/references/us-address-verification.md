# US Address Verification

Source: **Country Specific Guidelines – en_US** (March 2022). It says it is "supplemental to
the Global Search and Autocomplete Guidelines" (en_US p2), and the global guideline is
dated March 2025. This file adds the US-specific rules: the component table, the USPS
check, the two validation flowcharts and the US addressing systems. Read it together with
`address-accuracy.md`, not instead of it. Where the global guideline's own US worked
examples rule on a case, follow them; each conflict with the en_US document is written
down where it occurs (see [Street results](#street-results-the-two-guidelines-disagree)).

## Contents

- [Essential components by result type](#essential-components-by-result-type)
- [The USPS gate — when to check at all](#the-usps-gate--when-to-check-at-all)
- [City, postal code, cardinal direction, street type](#city-postal-code-cardinal-direction-street-type)
- [Reading USPS output](#reading-usps-output)
- [Business/POI validation flow](#businesspoi-validation-flow)
- [Address-type validation flow](#address-type-validation-flow)
- [Locale-specific addressing systems](#locale-specific-addressing-systems)

---

## Essential components by result type

Mandatory components for **Maps Search** (en_US p3, with the Street row taken from the
global guideline's US examples). Missing a mandatory component is `Incorrect`, never
`Correct with Formatting Issue`.

| Result type | POI name | Street # | Unit # | Street name | Locality | State | Postal code | Country |
|---|---|---|---|---|---|---|---|---|
| **Business / POI** | Yes | Yes | if applicable | Yes | Yes | Yes | Yes | see note |
| **Full address** | n/a | Yes | if applicable | Yes | Yes | Yes | Yes | see note |
| **Street** | n/a | n/a | n/a | Yes | Local road: Yes. Highway: optional, accurate if present | Local road: Yes. Highway: optional, accurate if present | Optional; if present, part of the street must lie in it | see note |
| **Locality** | n/a | n/a | n/a | n/a | Yes | Yes | No | see note |
| **Postal code** | n/a | n/a | n/a | n/a | Yes | Yes | Yes | see note |
| **State** | n/a | n/a | n/a | n/a | n/a | Yes | No | see note |
| **Country** | n/a | n/a | n/a | n/a | n/a | n/a | n/a | Yes |

> **Country rule.** Optional when the result is **inside** the test locale; **mandatory**
> when the result is outside it. So a US result on an en_US task does not need "United
> States" — but a Canadian result on that same task does.

Global worked examples of the US table, all on US results: a Business/POI or full address
with no postal code is `Incorrect – Postal Code` ("12112 Sugarloaf Key St, Tampa, FL", p180;
ALDI "3623 W State Highway 31, Corsicana, TX", p227; Pizza Shack "20821 Eva St, Montgomery,
TX", p243); a missing state is `Incorrect – Region/State` ("1384 Navarro Dr, Sunnyvale,
94087, USA", p94); a postal-code result "Santa Clara, CA, 95051" carries locality, state and
postal code (p193); a highway may carry only a locality, e.g. "Route 66, Seligman, AZ 86337,
United States" → Correct (p206). A state written out in full ("Pennsylvania", "California",
"Texas") is Correct in the examples (p197, p213, p252).

Features and POIs with no expected address (parks, natural features, transit POIs and
the rest of the p110 list) follow the global guideline, as en_US p3 says ("See Global
Guidelines"). See `address-accuracy.md`.

### Street results: the two guidelines disagree

- **en_US p3 (March 2022)** marks Street name, Locality and State "Yes" for every street
  result, and Postal code "MS: Yes".
- **The global guideline (March 2025)** rules on US streets directly:
  - p186 rates "Stevens Creek Blvd, Cupertino, CA" (no postal code) `Correct`: "The postal
    code is optional for such results, but if the postal code is returned, any portion of
    the street has to belong to that postal code area."
  - p107: highways and interstates "don't require a locality or state component. If such
    components are present, they must be accurate." For U.S. Route 395 it lists "U.S.
    Route 395 or US 395", "U.S. Route 395, California" and "US 395, Big Pine, California,
    United States" as appropriate. For a short local road the only expected form is "N
    Main St, Big Pine, CA United States", with locality and state and no postal code.
  - p107: local roads that stay within a locality or county "should carry the appropriate
    locality and state name."

This file follows the global examples, because they are the newer source and rule on
these exact cases. So: don't demote a US street result for a missing postal code; don't
demote a highway for a missing locality or state; do demote a local road that is missing
its locality or state; and demote any postal code, locality or state that is present but
wrong.

---

## The USPS gate — when to check at all

**You are only required to check USPS when the result address differs from the official
website** on city, postal code, or street direction/type (en_US 4.1, p4). "If the result
address is identical to the official website, then no further research is expected."

**Exception: the official address must be where the POI is.** Addresses that point to a
different location or building, "such as management offices, P.O. Boxes, mailing
addresses, or shared office spaces, are not valid and are rated Incorrect – Other Issue"
(global 8.1.2.3, p104). John F. Kennedy International Airport listed at the Port
Authority's office, 4 World Trade Center, 150 Greenwich St., New York, NY 10007, is
`Incorrect – Other Issue`: "Even though the result address matches the address listed on
the official site, it is a different location and does not refer to the location of the
result POI" (p105). Before you call a match `Correct`, check that the official address is
the POI's physical location.

This is a gate, not a habit. It exists because a discrepancy between the result and the
official site is *not by itself* a fault — USPS frequently recognises both forms.

| Result vs official website | Action |
|---|---|
| Identical, and the official address is the POI's physical location | No USPS check. Rate on the official source |
| Identical, but the official address is a management office, P.O. Box, mailing address or shared office | `Incorrect – Other Issue` (p104–105) |
| Differs on **locality** | Check USPS |
| Differs on **postal code** | Check USPS |
| Differs on **cardinal direction** (E/W/N/S), either direction | Check USPS |
| Differs on **street type** (Blvd/St, Rd/Dr) | Check USPS |
| Differs on anything else | `Incorrect` + the component(s) — no USPS check needed |

A result that matches another official address for the same location, or uses a valid
alternate street or locality name, counts as a match (global 8.1, p100–101).

Tool: USPS **Look Up a ZIP Code™** — by address, cities by ZIP, or find by business.

---

## City, postal code, cardinal direction, street type

**The controlling question is always: what does USPS return for the RESULT address?**
If USPS returns the result's form, the result is `Correct` even though the official
website says something else.

### City

Multiple localities are often valid for one address — an unincorporated community or
neighbourhood alongside the official postal city. en_US 4.1.1 (p4): "It is imperative to
verify that the alternate locality returned is not an accepted alternative address prior to
applying the rating of 'Incorrect - Locality'." Input the full result address with its
locality: "If the address is validated by USPS rate the address we list as 'Correct'. If it
is not validated by USPS we can assume the official website is correct and rate our address
as 'Incorrect – Locality'."

The global guideline applies the same rule in a worked example: Klein High School, "16715
Stuebner Airline Rd, Spring, TX 77379" → Address **Correct**: "While the city on the
official website is 'Klein', because USPS validates the full address, as returned, in the
city as 'Spring', we can rate the address as correct" (global p212).

| Result | Official site | USPS returns | Rating |
|---|---|---|---|
| 2828 Colorado Blvd, **Los Angeles**, CA 90041 | Eagle Rock, CA 90041 | **both** Los Angeles and Eagle Rock | **Correct** |
| 6833 Main St, **Hialeah**, FL 33014 | Miami Lakes, FL 33014 | only Miami Lakes | **Incorrect – Locality** |

### Postal code

Input the full result address. If the postal code USPS returns matches the result's,
`Correct`. If USPS returns the official website's code, `Incorrect – Postal Code`
(en_US 4.1.2, p5). Several ZIPs can be valid for one address, so check before demoting.

| Result | Official site | USPS returns | Rating |
|---|---|---|---|
| 2455 State Road 16, Saint Augustine, FL **32092** | 32084 | 32092 | **Correct** |
| 5433 Park Pl, Rosemont, IL **60126** | 60018 | 60018 | **Incorrect – Postal Code** |

### Cardinal directions and street types

| Result | Official site | USPS returns | Rating |
|---|---|---|---|
| 757 **E** Lewis and Clark Pkwy | *(no direction)* | 757 E Lewis and Clark Pkwy | **Correct** |
| 13801 Independence Blvd | 13801 **E** Independence Blvd | 13801 E Independence Blvd | **Incorrect – Street Name** |
| 142 **S** Chesterfield St | 142 **SE** Chesterfield St | 142 S Chesterfield St | **Correct** |
| 1855 S Stapley **Rd** | 1855 S Stapley **Dr** | 1855 S Stapley Dr | **Incorrect – Street Name** |
| 2823 E MLK **Blvd** | 2823 E MLK **St** | 2823 E MLK Blvd | **Correct** |

The en_US list of when to check (4.1.3, p5): the result lists a direction and the official
address does not; the result lists none and the official does; the result lists a different
direction; "Result Address matches the Official website → NO Check Needed".

One global worked example demotes a missing direction without mentioning USPS: Route 66
Indian buffet, "397 Las Colinas Blvd, Irving, TX 75039" against official "397 East Las
Colinas Blvd" with unit 180 → **Incorrect – Unit/Apt, Street Name** (global p206). Working practice, not in the guideline: the en_US gate
still makes a missing direction a USPS check, so check USPS and state what it returned.

Note that three of these five rate **Correct** despite disagreeing with the official
website. Demoting on the website alone would have been wrong in the majority of cases.
Cardinal-direction and street-type faults are `Incorrect – Street Name`, not a separate
component.

---

## Reading USPS output

**DPV Confirmation Indicator** — expand the returned address to see it:

| Indicator | Meaning |
|---|---|
| `Y` | Deliverable. The address exists |
| `N` | Not deliverable. The address likely does not exist |

**ZIP+4.** The four-digit extension is used only to judge whether the address exists.
**Never demote for a missing +4**, and ignore it if the result includes one. An address
returned *without* a +4 designation likely does not exist.

**Error message.** USPS returning an error means non-existent — but check first for
misspellings and mismatched street types, which produce false negatives.

**USPS is not the only word** (en_US 6.2.1 and 6.2.3, p10–12). Homes without mailboxes
(P.O. Box holders) and POIs without expected mailing addresses (parks, etc.) may not be
deliverable via USPS. "Always perform research via web sources and street level imagery to
ensure that the entity does not have a physical address." For cabins, rural homes and
gated communities without mail service, search the number and street in quotes followed
by locality and state (`"11413 N Lake Rd" Espyville, PA`) and look for direct matches. The
guideline's example validates the property through "a combination of 3 trustworthy
realtor websites with pictures of the homes exterior."

---

## Business/POI validation flow

The en_US p8 flowchart ("Address Validation Process - Business/ POI"), in full. Start at
step 1.

1. **POI has official website?**
   - **Yes** → go to step 4 (result address & source match?).
   - **No** → step 2.
2. **POI has recent, claimed social media?** (an official resource — see `research-evidence.md`)
   - **Yes** → go to step 4.
   - **No** → step 3.
3. **Name & address visible in recent street imagery?**
   - **Yes** → go to step 4.
   - **No** → **research for consensus among unofficial sources (3)**, then step 6.
4. **Result address & source match?**
   - **Yes** → **Correct**
   - **No** → step 5.
5. **Mismatch is locality, postal code, cardinal direction, or street type?**
   - **Yes** → **check/verify all result components on USPS** → **USPS confirmed address?**
     - **Yes** → **Correct**
     - **No** → **Incorrect + Component(s)**
   - **No** → **Incorrect + Component(s)**
6. **Result address & 3 unofficial sources match?**
   - **Yes** → **Correct**
   - **No** → go to step 5 (the same locality / postal code / cardinal direction / street type check, then USPS).
   - **Conflicting information** → **Can't Verify**

The chart's note: "The workflow chart above is only meant for Business/POIs where we would
expect a full address. The chart is not meant to be used for section 8.3. Features Without
an Expected Address & 8.3.2. POIs Without an Expected Address."

The chart has no branch for an official address that is a management office or mailing
address. The global rule applies on top of it: that is `Incorrect – Other Issue` even
when it matches (p104–105, JFK above). Unofficial sources only count when they are
reliable ones; consensus among data aggregators and spammy directories is disregarded
(global 8.1.1, p101).

## Address-type validation flow

The en_US p8 flowchart ("Address Validation Process - Address"), in full.

1. **Address is a P.O. Box?**
   - **Yes** → **Incorrect + Other** (`Incorrect – Other Issue`). The global guideline
     agrees: "P.O. boxes are not valid addresses in the map context. Rate such addresses
     as Incorrect – Other Issue" (8.2.1, p106).
   - **No** → step 2.
2. **Check address on USPS.** **USPS validates address?**
   - **Yes** → **Correct**
   - **No** → **research other map providers & sources**, then step 3.
3. **Address associated to any entity?**
   - **Yes** → **Correct**
   - **No** → **Incorrect + Address Does Not Exist** (`Incorrect – Address does not exist`)

The chart's note: "If USPS does not recognize the address and you cannot confirm that the
address belongs to an entity, this means the address most likely does not exist."

The global guideline adds (7.2, p96): when there are not enough resources for an informed
decision, rate `Can't Verify`; when you rate `Address does not exist`, leave a detailed
comment with links.

---

## Locale-specific addressing systems

Four US systems that look wrong to an outsider and are not.

### Coordinate address system — Utah, Indiana, Idaho, Illinois

Grid-based, with a central `(0,0)` point; streets increment by 100 and are named by
direction from centre.

`1675 S 900 W, Salt Lake City, UT 84104` → street **number** is `1675 S`, street **name**
is `900 W`. Treat the whole thing as number-plus-name when checking USPS.

### Cross-street system — Queens, NYC

Two numbers, a hyphen, then the street. The first is the lower cross street, the second
the position on the block. **The hyphen is optional and must be removed for USPS.**

| Result | Official | Rating |
|---|---|---|
| 6925 49th Ave | 69-25 49th Ave | **Correct** — hyphen optional |
| 3601 31st St | 36-01 31st St | **Correct** |
| **36-1** 31st St | 36-01 31st St | **Incorrect – Street Number** — dropping the `0` changes the address |
| **361** 31st St | 36-01 31st St | **Incorrect – Street Number** — `361` ≠ `3601` |

### County grid — Milwaukee, WI area

`W156N7356 Pilgrim Rd, Menomonee Falls, WI 53051`. The coordinate block `W156N7356` **is
the street number**.

### Counties

Counties are **address-type** results and must carry the word "County".

`Pope, AR` where the expectation is `Pope County, AR` → **Incorrect – Locality**. There is
no city named Pope, AR.
