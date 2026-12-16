# Address (§6, pp67–80)

> **US listings:** the US country guidelines (§1.5.1 says they can override this PDF)
> govern how to check city, postal code, street direction and street type against
> USPS. They're distilled in `../../maps-search-evaluator/references/us-address-verification.md`.
> Source: `TELUS-TASKS/Country Specific Guidelines- en_US.pdf`.

Six bands, and the two extra ones — `Correct - Formatting Issue` and the
`OK Without` / `Missing` split — are where Maps habits go wrong.

| Option | Meaning (p67) |
|---|---|
| **Correct** | Complete, accurate, and formatted as the locale expects |
| **Correct - Formatting Issue** | Complete and **correct**, but not in the country's default format, or carrying unnecessary tokens, repetitions, or incorrect labels |
| **Incorrect** | The listed address has incorrect **or missing** information. Component checkboxes appear — tick every one |
| **OK Without** | No address listed, and the business has no official address |
| **Missing** | No address listed, but the business does have one that should be present |
| **Can't Verify** | Cannot be verified from insufficient, outdated, or unreliable information |

**Incorrect component checkboxes (p67):** Street Number · Unit/Apt · Street Name ·
Sub-Locality · Locality · Region/State · Postal Code · Country · Language/Script Issue ·
Market Specific Issue · Other. *"Check all components that are either incorrect or
missing."*

## Research (§6.2, p69)

- An address is `Correct` when it points to the same physical location as official
  sources — *"including social media sites claimed by the business and updated within
  that last year"* — or other authoritative sources, and all mandatory components for
  the market are present.
- **Authoritative sources** (use when official sources lack a full address or
  conflict): *postal authorities* (postal codes, locality names) and *government
  property registries*.
- No official or authoritative source → consensus of reliable sources: primary
  publications, claimed crowdsourced review sites. Aggregators and spammy directories
  don't count, even in agreement.
- **Street imagery** *"may be used as a supplementary research tool … but is not itself
  an authoritative source."* Official or authoritative sources win a conflict.
- **Alternate names:** valid alternate street or locality names used interchangeably →
  *"consider all versions Correct."* Valid alternate addresses found on the official
  website or confirmed by official sources → all `Correct`.
- **Several official addresses** for the same location → *"accept any of them as
  Correct."*
- **Unattended POIs (§6.2.1)** — transit stop, EV charger, bike sharing rack: no
  address listed → `OK Without`. If an address **is** listed, it *"must be confirmed
  through official and authoritative sources."*
- Never confirm an address from a SERP's automated result (p70; Mount Rushmore: SERP
  says "Pennington County" or "Keystone", the official site says `13000 S Dakota 244,
  Keystone, SD 57751`).

## Added components the official source doesn't show

> **§6.1 (p67):** *"If more information is shown in the listing than what is shown on
> the POI's official sources, the additional information must be verified through other
> authoritative sources."*

The guideline states the verification duty but, for an ordinary business, does not say
which band an *unverifiable* extra component gets. What it does say:

- **POIs without an expected address (§6.3, pp72–73)** — the only place the guideline
  rules on this. When the listing is more specific than the official address, *"it can
  be rated as Can't Verify or Incorrect, unless another official source can be found
  to confirm the returned address"* (p72). `Can't Verify` when the full address does
  not belong to another POI/entity **and** its street matches the official street;
  `Incorrect` when it belongs to another building. `St. Nicholas' Church,
  Nikolaikirchplatz 3` against official `Nikolaikirchplatz, 10178 Berlin` →
  **`Can't Verify`** (p73). Same church at `Nikolaikirchplatz 5` (another building) →
  `Incorrect - Street Number`.
- **A wrong suite is Incorrect (§6.6, p80):** 85°C Bakery Cafe listed `Ste 121` against
  an actual `Ste 123` → `Incorrect` (Unit/Apt). A missing suite → `Incorrect`
  (Unit/Apt).

**Skill inference, not guideline text:** for an ordinary business (not a §6.3 POI),
this skill treats a suite, unit or floor that no official or authoritative source
confirms as `Incorrect` (tick Unit/Apt), reasoning from the 85°C wrong-suite example
that a non-existent suite is no better than a wrong one. Use `Can't Verify` instead
where the §6.3 conditions above apply. `Correct - Formatting Issue` stays for material
that is **superfluous but true** — a duplicated label, a redundant country, a
non-default order — never for a component you could not confirm.

## Market Specific Issue vs Correct - Formatting Issue (§6.1.2.1, p68)

The line is the **accuracy of the data**, not how odd it looks:

- Data is correct → `Correct - Formatting Issue`
- Data is very unusual, potentially misleading, or wrong →
  `Incorrect – Market Specific Issue`

Use Market Specific Issue for address problems no other checkbox covers — a market
that requires a municipality alongside locality and state, where that component is
missing or wrong.

## Formatting examples (§6.6, p78)

| Listed | Official | Rating |
|---|---|---|
| `1110 Front St., Sacramento, ca, 95814, United States` (Rio City Café) | `1110 Front St, Sacramento, CA 95814-3232, United States` | `Correct` — *"The 4-digit zip code extension for U.S. addresses is ignored"* |
| `3355 Geary Boul, San Francisco, CA 94118` (Mel's Drive-In) | `3355 Geary Blvd, …` | `Correct - Formatting Issue` — "Boul" instead of the traditional "Blvd" |
| `San Francisco, 2101 Mission St, CA, 94110` (ThriftTown) | `2101 Mission St, San Francisco, CA, 94110` | `Correct - Formatting Issue` — city placed in front of the street |
| `Kurmannapalem Visakhapatnam, 530046 …` (Apollo Pharmacy) | `Plot No 15 & 16, Ganesh Nagar, Rajeev Nagar, Kurmannapalem …` | `Incorrect - Unit/Apt; Sub-Locality` |

## Language/Script Issue (§6.1.1, p68)

Address components must be in the test language and script. **Any** combination of
unexpected language or script is `Incorrect`. The single exception is special
characters that are simply not used in the expected language. ICICI Bank, Pune, with
the country as `भारत` instead of `India` → `Incorrect - Language/Script Issue` (p79).

You are not expected to master address formats outside your locale — do the normal
research steps and no more.

## Other (§6.1.3, p68)

Use `Incorrect – Other Issue`, with a comment and links, for:

- **Duplicated components** — `146b 146b Basin Street`
- **The POI's name repeated inside the address**
- **Formatting issues alongside components you have already marked incorrect** —
  because once anything is `Incorrect`, `Correct - Formatting Issue` is no longer
  selectable

## POIs without an official address (§6.3, pp70–74)

Two lists (p70), *"not exhaustive and will vary from locale to locale"*:

| Non-conventionally located | Large or notable |
|---|---|
| Transit POIs (bus stops, light rail stops, subway stations etc.) · EV chargers · Bike share racks · Mailboxes · Vending machines · Rest stops/areas | Transit POIs (metro stations, railway stations, bus depots, etc.) · Airports · Universities · Natural features (mountains, parks, lakes, etc.) · Bridges · Squares · Monuments |

### Minimum component — locality (§6.3.1, p71)

These POIs need not show a street address even when one exists. *"The locality must be
returned whenever a POI is small enough to fit entirely within it. A POI that covers an
area overlapping several localities does not require a locality component."*

- `Tonagariro National Park` (sic), listed `New Zealand` → `Correct` — overlaps several
  localities (p71).
- `Stonehenge`, `Amesbury, Salisbury` → `Correct`; `Quincy Station`, `Chicago, IL` →
  `Correct` (p71).
- `Founders Park`, `Virginia` (official `351 N Union St, Alexandria, VA 22314`) →
  `Incorrect - Locality` — fits within Alexandria (p71).
- `Zurich Airport` with no locality → `Incorrect - Locality` — needs "Kloten" (p74).
- Large/notable POIs with only locality, state, postal code are not vague → `Correct`
  (p79): `Liberty Island, New York, NY`; `Hollywood, Los Angeles, CA 90068`;
  `Knoxville, TN 37996`; `San Francisco, CA 94128` (SFO); `San Francisco, CA` (19th Ave
  & Taraval St Stop).
- SFO with **no** address listed → `Missing` (p79); Embarcadero Station with no
  address → `Missing` (p72).

### TELUS feedback email (16 Dec 2026): missing street direction

> *"When Tryrating result doesn't return the street direction, address accuracy is rated
> **Incorrect - Street Name** per GL. 6.1. Address Rating Options."*

If the POI's real address has a street direction (N, S, E, W, NE, SW, North, East …) and
the listing leaves it out (`13801 Independence Blvd` for `13801 E Independence Blvd`),
rate `Incorrect` and tick **Street Name**. This is a direct instruction from TELUS for
POI Evaluation and overrides any softer reading. A listing that **adds** a direction the
official address lacks is not covered by the email; use the US address rules (USPS check).

### Official address present (§6.3.2, pp71–73)

*"Do not automatically consider any missing street address components as incorrect."*

- **Official address is a full street address** — Embarcadero Station, official
  `298 Market St, San Francisco, CA 94111` (p72):
  - Full address identical → `Correct`. A different number (`388 Market St`) →
    `Incorrect - Street Number`.
  - Street only, same street (`Market St, …`) → `Correct`. A different street
    (`Davis St, …`) → `Incorrect - Street Name`.
- **Official address is a partial street address** — see *Added components* above
  (St. Nicholas' Church, p73). A different street altogether (`Poststraße 1`) →
  `Incorrect - Street Number, Street Name`.

### No official address (§6.3.3, pp73–74)

A listed street address *"can be rated as Can't Verify or Incorrect unless another
approved source, like street imagery, can be found to confirm the returned address."*
It can never be `Correct` unconfirmed.

- **Full address** → `Incorrect` if it belongs to another building not associated with
  the POI (even on the same street). `Can't Verify` if **both**: it belongs to a
  building associated with the POI, **and** the street provides access to the POI.
- **Street only** → `Can't Verify` if the street provides access to the POI; otherwise
  `Incorrect - Street Name`.

**Determining access (p73).** A person must be able to reach the POI directly from the
street by walking or driving: streets following the feature's boundary or leading into
it. **T-intersections:** a street ending at an intersection does not give access to a
POI on the other side; a street that continues through the POI (even as a different
road type) gives access *as long as it keeps its original name on the other side*.
Ignore access restrictions.

| Listed | Rating (p74) |
|---|---|
| Grosvenor Square Garden — `Grosvenor Square, London` | `Can't Verify` — the street in front gives direct access |
| Grosvenor Square Garden — `N Audley St. London` | `Incorrect - Street Name` — T-intersection; it becomes S Audley St. on the other side |
| Charles de Gaulle Airport — `Rue A. Parreux, Mauregard` | `Incorrect - Street Name` — no direct access |
| Charles de Gaulle Airport — `4 Rue de la Fossette, Mauregard` | `Incorrect - Street Number` — street gives access, number belongs to an unassociated building |
| Charles de Gaulle Airport — `64 Rue de Claye, Mauregard` | `Incorrect - Street Number, Street Name` — no access, and the number belongs to another entity |

## POIs within POIs (§6.4, pp75–76)

Malls and their shops, hospitals and departments, universities and their colleges,
train stations and their shops, department stores and the businesses inside (cosmetics
counters are not separate POIs).

- A child with its own official address → that address is `Correct` (Nordstrom,
  `1000 NW Court, Bloomington, MN 55425`, p75).
- The **mall's** address for a child that has its own → `Incorrect`, ticking Street
  Number and Street Name (Nordstrom listed at `60 East Broadway`, p75: *"rated
  Incorrect with Street and Street Number checked"*).
- *"The name of the Parent POI may be used in place of a Street Address for the Child
  POI"*; every other component, including locality, must be present and accurate:
  - `The Cheesecake Factory`, `Westfield Valley Fair, Santa Clara, CA 95050` →
    `Correct` (p76). Without the parent name → `Incorrect`, Street Number and Street
    Name.
  - `Nordstrom`, `Mall of America East Broadway Bloomington, MN 55425` → `Correct`
    (p76). Without the parent name and number → `Incorrect`, Street Number.
  - `Aldo Accessories`, `Westfield Valley Fair, 2855 Stevens Creek Blvd, Santa Clara,
    CA 95050` → `Correct`; `Stevens Creek Blvd, Santa Clara, CA 95050` (no number) →
    `Incorrect - Street Number` (p78).

## Before rating `Can't Verify`

**Forward-geocode the claimed address and measure the pin against it.** A reverse
lookup only tells you what is *nearest* the pin — it will happily name the next door
along. Two unit numbers four metres apart in one building read as different features
and are not. A wrong `Can't Verify` on a live task came from skipping this.
