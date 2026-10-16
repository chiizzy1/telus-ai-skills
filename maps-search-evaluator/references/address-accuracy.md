# Address Accuracy

Address accuracy evaluates how correctly each address component is displayed for a result. This rating is independent of relevance and name accuracy.

Source: Maps Search Evaluation Guidelines (March 2025), chapter 7 (components and issues, p89–99) and chapter 8 (result expectations, p100–114). Page numbers below are from that PDF. For US tasks, also read `us-address-verification.md`.

## Contents

- [Rating Scale](#rating-scale)
- [Address Components](#address-components)
- [Address Does Not Exist](#address-does-not-exist)
- [Correct with Formatting Issue](#correct-with-formatting-issue)
- [Language/Script Issue in Address](#languagescript-issue-in-address)
- [Can't Verify](#cant-verify)
- [Result Type Expectations](#result-type-expectations)

---

## Rating Scale

Address Accuracy is a **parent rating**. When the parent is `Incorrect`, checkboxes name what is wrong: "It refers to the checkboxes presented in the rating interface when Incorrect is selected. Checkboxes should be selected for incorrect or missing information" (7.1, p89). The issues below are checkboxes, never top-level ratings.

### Parent ratings

| Rating | When to Use |
|--------|------------|
| **Correct** | The address points to the same physical location as the official webpage or other official resources, and every mandatory component for the market is present and accurate (8.1, p100). |
| **Correct with Formatting Issue** | All information is correct and present but not in the expected format. Use only the p98 list in [Correct with Formatting Issue](#correct-with-formatting-issue). Not for misspellings, and never when a required component is missing. |
| **Incorrect** | One or more components are wrong or missing, or one of the issues below applies. Tick the checkbox(es). |
| **Can't Verify** | Cannot be confirmed as Correct or Incorrect: a lack of resources, or an unexpected address format on the official source (7.7, p98). |

### Checkboxes under Incorrect

**Components:** Street Number · Unit/Apt · Street Name · Sub-Locality · Locality · Region/State · Postal Code · Country. Tick every component that is wrong or missing (7.1.1, p89).

**Issues:**

| Issue checkbox | When to Use |
|--------|------------|
| **Address does not exist** | An address-type result with no building and no officially assigned plot of land. Address-type results only, never POI addresses (7.2, p96). |
| **Language/Script Issue** | Address details (not the title) in an unexpected language or script. Expected: test locale, query language, result region (7.3, p96–97). |
| **Country-Specific Issue** | "An address problem that is not covered by the available checkboxes", such as a required municipality that is missing or wrong (7.4, p97). Also extra components beyond the country's regular format that are "very unusual or wrong" (7.4.1, p97). |
| **Other Issue** | Issues not covered elsewhere (7.5, p97): duplicate address components, the POI name reappearing in the address details, natural features with street-address elements, P.O. Box addresses. The guideline also uses it for management offices, mailing addresses and shared office spaces (p104–105), islands and continents given a street address (p109), and a fixed-schedule food truck's other stops (p105). Leave a comment with links to your sources when you tick it (p97). |

**Ticking rules** (7.1.1, p89; 7.5, p98):
- Choose all identified incorrect or missing components. If the problem is an issue pattern, not tied to individual components, choose the issue instead.
- Never tick an issue and a component for the **same** problem. Don't tick Language/Script Issue for the whole address and also Street Name because the street name is in the wrong language.
- You **can** tick a language issue for the address and also Street Number when the number error isn't language related.
- Once a component is marked Incorrect, Correct with Formatting Issue can't be chosen. Report formatting faults that come with it under Other Issue (p98).

---

## Address Components

Address components in order: **Street Number → Unit/Apt → Street Name → Sub-Locality → Locality → Region/State → Postal Code → Country**

### Street Number

p89: "If the result address has an incorrect or missing street number rate Address Accuracy as Incorrect – Street Number." The sentence has no condition about the official address.

| Scenario | Rating |
|----------|--------|
| Street number wrong (7-Eleven "836 E Fremont Ave", official 834, p89) | Incorrect — Street Number |
| Street number missing (Defour "Potgieterstraat, 1053 XS Amsterdam", official Potgieterstraat 47, p90) | Incorrect — Street Number |
| No official resources exist and the street number (or another component) is missing or clearly wrong | Check whether the market requires it, then tick it under Incorrect (8.1.1, p101) |
| Street number extension missing (in markets that use them, e.g., Norway: "8c" vs "8") | Incorrect — Street Number (extensions are part of the street number, not unit numbers) (p90) |
| Street number extension incorrect (e.g., "4A" instead of "4B") | Incorrect — Street Number (p90) |
| Result number falls within official address range (e.g., "39" within "39-41") | ✅ Correct (p91) |
| Result number outside official range or wrong odd/even side | Incorrect — Street Number (p91) |
| Random/fake address range that doesn't exist | Incorrect — Street Number (p91) |

Where the guideline itself expects no street number:
- Features and POIs without an expected address (8.3, p108–114).
- The result is identical to an official address that has no street number, and the locality is correct (8.1.2.2, p103–104).
- The result gives the name of the complex or campus that contains the business, plus the correct locality (p102). See [Complex or campus name in the address](#complex-or-campus-name-in-the-address).

### Unit/Apt

| Scenario | Rating |
|----------|--------|
| Correct unit number matching official address | ✅ Correct |
| Unit number missing but required by official address | Incorrect — Unit/Apt |
| Wrong unit number | Incorrect — Unit/Apt |
| Unit number present but business doesn't list one and it can't be confirmed | Incorrect — Unit/Apt |

### Street Name

| Scenario | Rating |
|----------|--------|
| Correct street name | ✅ Correct |
| Wrong street name | Incorrect — Street Name |
| Missing street name | Incorrect — Street Name |
| Misspelled street name (including missing diacritics per country rules) | Incorrect — Street Name |
| Wrong street direction (missing "E" in "E El Camino Real") | Incorrect — Street Name |
| Extra street direction that doesn't exist ("E El Camino Real" when official is "El Camino Real") | Incorrect — Street Name |
| Wrong street type ("kade" instead of "plein") | Incorrect — Street Name |
| Valid alternate street name still in use | ✅ Correct |
| Former street name no longer in use | Incorrect — Street Name |

### Sub-Locality

7.1.4 (p93): "rate a wrong sub-locality as Incorrect – Sub-Locality. This is also true if the sub-locality is required but missing." Country Specific guidelines say which markets require one.

| Scenario | Rating |
|----------|--------|
| Wrong sub-locality | Incorrect — Sub-Locality |
| Required sub-locality missing | Incorrect — Sub-Locality |

The Unsupported Locales PDF rates one New Zealand case differently; see `unsupported-locales.md`.

### Locality

| Scenario | Rating |
|----------|--------|
| Correct locality | ✅ Correct |
| Wrong locality | Incorrect — Locality |
| Missing locality | Incorrect — Locality |
| Misspelled locality (including missing diacritics per country rules) | Incorrect — Locality |
| Alternate accepted locality name | ✅ Correct |

### Region/State

| Scenario | Rating |
|----------|--------|
| Correct state/region | ✅ Correct |
| Missing state when mandatory (e.g., missing "CA" in USA) | Incorrect — Region/State |
| Wrong state/region | Incorrect — Region/State |
| Redundant but correct region in a market where it's not required | Correct with Formatting Issue |
| Redundant and wrong region | Incorrect — Region/State |

### Postal Code

| Scenario | Rating |
|----------|--------|
| Correct postal code | ✅ Correct |
| Wrong postal code | Incorrect — Postal Code |
| Missing postal code when mandatory | Incorrect — Postal Code |
| Non-mandatory postal code present and correct for at least part of the feature | ✅ Correct |
| US postal code with/without 4-digit extension | Ignore the extension; rate based on the 5-digit code |
| Multiple valid postal codes exist for a locality — any one is acceptable | ✅ Correct |

### Country

| Scenario | Rating |
|----------|--------|
| Result is in the same country as the test locale — country present or absent | ✅ Either is fine |
| Result is in a **different country** than the test locale — country present and correct | ✅ Correct |
| Result is in a **different country** than the test locale — country **missing** | Incorrect — Country |
| Country wrong | Incorrect — Country |

---

## Address Does Not Exist

Tick **Incorrect — Address does not exist** when:
- Strong evidence shows no building exists at the address AND no plot of land is officially assigned that address.
- In markets with street number extensions, the result shows a generic street number (e.g., "163 Main St") but only extension addresses exist (e.g., "163A" and "163B").
- An existing street address appears in a different locality than where it actually exists.

**Rules**:
- This checkbox applies only to **address-type results**, not to POI addresses.
- If you can't make an informed decision, rate **Can't Verify**.
- Leave a detailed comment with links.

---

## Correct with Formatting Issue

"When all the result address information is correct and present, but not in the format expected" (7.6, p98). The p98 list, in full:
- Components are in unexpected order
- Non-required but correct address components
- Extra spacing
- Double comma `[,,]`
- Rate Incorrect if a required component is missing
- Valid but redundant or unnecessary components (see the Country Specific guidelines)

It does **not** cover misspellings; those are rated under the component. A required component that is missing makes the address **Incorrect**.

"If optional components already discussed in this chapter appear in the address, use the guidance provided in the section that applies to those components, not the Correct with formatting issue rating" (p98). So a non-mandatory postal code that is correct is plain **Correct** (7.1.6, p95), while a redundant but correct region is Correct with Formatting Issue because the Region section says so (Van Gogh Museum with "North-Holland", p94).

Extra components beyond a country's regular format (7.4.1, p97): **Correct with Formatting Issue** if correct; **Incorrect — Country-Specific Issue** if very unusual or wrong.

---

## Language/Script Issue in Address

The address details must match the language/script of the test locale, query, or result region. Use this checkbox for language/script issues in address **details** (not the title — title issues use the result-level checkbox).

Exception: Added special characters not used in the expected language are not considered a language/script issue.

---

## Can't Verify

Use when the address cannot be confirmed as Correct or Incorrect:
- No official webpage found
- No official address listed
- Lack of official resources or street imagery
- Official source uses an unexpected format (intersection, exit, descriptive address)

**Key test**: Is the location given by the result address at least not wrong given all the information you've found?

"If an address contains missing or incorrect components, it can be confirmed as Incorrect. Mark the individual incorrect components" (p98). Can't Verify is for addresses with nothing missing or wrong that still can't be confirmed. For address results in an alternate format: "Rate Can't Verify if the address points to the same location using an alternate format and there are no missing or incorrect components" (p107).

### Can't Verify for Street Number
The street number must fall within the possible range of addresses for the street. If confirmed addresses nearby range from 103 to 175 and the result shows 165, it's within range → **Can't Verify**.

### Can't Verify for Street Name
If the official address uses a different format (e.g., intersection) but the result street provides access to the POI and the number is in range → **Can't Verify**.

---

## Result Type Expectations

### Business/POI Results

**Expected components** generally: street number, street name, locality, region, postal code, country (8.1, p100). Correct when the address "points to the same physical location listed on the official webpage or other official resources and all mandatory components for your market are present" (p100).

**Research sources** (8.1.1, p100–101):
1. The official website (including a chain store locator).
2. When the official website has no full address, or conflicts with the result, other official resources: social media claimed by the business and updated within the last 6 months; street imagery; postal authorities (for postal codes and locality names); government property registries.
3. When no official resources can be found, consensus among multiple reliable sources: articles in primary publications that do their own reporting, and crowdsourced user review sites.

**Unreliable sources don't count**: "Some resources, like data aggregators, spammy directory sources, and so on, are unreliable, and consensus between unreliable resources should be disregarded" (p101).

**No official resources and components missing**: "When no official resources are available and address components are missing or clearly incorrect, check to see if those components are required in the market or region of the result and select the appropriate checkboxes under Incorrect" (p101).

**Valid alternates** (p101): valid alternate street and locality names used interchangeably are all Correct; valid alternate street addresses found on the official website or confirmed by official sources are all Correct.

**Multiple official addresses**: If a business has more than one official address for the same physical location, accept any of them as Correct (p100).

**Official source has obvious error**: If the official source misspells a city name and the result has the same error, rate the erroneous component **Incorrect** anyway (p101).

**Different format on the official source**: decide between Incorrect and Can't Verify (p101; see [Can't Verify](#cant-verify)).

### Alternative Official Addresses

#### Department Addresses
When the official webpage gives no complete street address (number and name) for a large entity such as a mall or university (8.1.2.1, p101–102):
- Result matches the address of any department or entity at the same complex or campus → ✅ **Correct**. Dartmouth College "10 N Main St, Hanover, NH 03755" is the Office of Admissions' address → Correct (p102).
- Result lists the correct locality for the entity → ✅ **Correct**. Dartmouth College "Hanover, NH 03755" → Correct (p102). **If the exact locality is unclear because the entity borders multiple localities → Can't Verify** (p101).
- The locality is always expected, even with no complete address. If missing → **Incorrect — Locality**. Dartmouth College "NH 03755" → Incorrect – Locality (p102).
- Region and postal code must also appear in countries where they are mandatory components (p101). For the US, see `us-address-verification.md`.

#### Complex or campus name in the address
p102: "In addition to a street address, a store or department can have the name of the complex or campus that contains it and be rated Correct." The guideline's examples use the complex or campus name **in place of** the street address, even where the business has its own official street address:

| Result | Official address | Rating (p102) |
|---|---|---|
| The Cheesecake Factory, Westfield Valley Fair, Santa Clara, CA 95050 | 3041 Stevens Creek Blvd, Santa Clara, CA 95050 | **Correct**: "the larger entity name and correct locality are listed as the address" |
| Stanford School of Law, Stanford University, Stanford, CA 94305 | 559 Nathan Abbott Way, Stanford, CA 94305 | **Correct**: "the larger entity name and correct locality is listed as the address" |

**The condition p102 gives**: the address names the larger entity (complex or campus) that contains the result, and the locality is correct. Both examples also carry the correct state and postal code, which stay required where mandatory (p101).

**Another entity's street address at the same complex** → **Incorrect** when the entity has its own official address (p103):
- Stanford School of Law "450 Serra Mall" (the university's address) → Incorrect – Street Number & Street Name.
- Stanford University "559 Nathan Abbott Way" (the law school's address) → Incorrect – Street Number & Street Name.
- The Cheesecake Factory "2855 Stevens Creek Blvd" (the mall's address) → Incorrect – Street Number.
- Westfield Valley Fair "3041 Stevens Creek Blvd" (the restaurant's address) → Incorrect – Street Number.

#### Result Missing Street Address
8.1.2.2 (p103–104):
- Result and official website show **identical** incomplete addresses and the locality is correct → ✅ **Correct**. Pilot Thomas Cardlock "State Hwy 115 & Mustang Drive, Andrews, TX 79714" matches the official intersection → Correct (p104).
- Official website lists only an intersection and the result gives a full street address → **Can't Verify**. Strand Central Park Kiosk "789 5th Ave" against official "E. 60th St & 5th Ave" (p104).
- "When the street address is missing from the result but the official webpage has a street address, consider the address Incorrect" (p104). Pilot Thomas Cardlock "Andrews, TX 79714" drops the two streets → Incorrect – Street Name. Stanford University "Serra Mall" drops the number of 450 Serra Mall → Incorrect – Street Number.

The guideline states the p102 complex-name rule and this p104 rule without saying how they fit together. Working practice, not in the guideline: treat the complex or campus name plus correct locality (p102) as the one exception, and rate any other missing street address Incorrect (p104).

#### P.O. Boxes, Mailing Addresses, Management Offices
"Addresses that point to a different location or building, such as management offices, P.O. Boxes, mailing addresses, or shared office spaces, are not valid and are rated Incorrect – Other Issue" (8.1.2.3, p104).

This holds **even when the result matches the official site**. John F. Kennedy International Airport "4 World Trade Center, 150 Greenwich St., New York, NY 10007" is the Port Authority of NY & NJ corporate office → Incorrect – Other Issue: "Even though the result address matches the address listed on the official site, it is a different location and does not refer to the location of the result POI" (p105).

#### Moving Entities
8.1.3 (p105):
- Random location (unpredictable) → tick Business/POI is closed or does not exist.
- Fixed schedule (food trucks with a posted schedule) → the correct address is the stop with the longest stay over a full cycle of the schedule. Any other address → Incorrect — Other Issue. **In a tie, any of the tied locations is Correct.**
- Fixed location (a truck or bus that stays put) → rate like a standard business. The vehicle doesn't need to stay there after closing hours.

#### Events
8.1.4 (p105–106):
- **Regularly recurring (weekly/monthly)**: "Rate events like weekly farmer's markets like any other business."
- **Annual events** (Burning Man, Sziget Festival): users can be interested outside the time they are held. "Depending on its location, an event may not have an official address. This kind of event should be treated like a landmark or natural feature" (p106). Seasonal stores (Spirit Halloween) and seasonally open POIs (California's Great America) are treated the same way as annual events.
- **Singular or non-established events**: a non-recurring past event → Business/POI closed or does not exist, unless the event's location became a POI that carries its name (p106).

### Address Type Results

> **US tasks: also read `us-address-verification.md`.** It adds the en_US component table,
> the country rule (optional inside the test locale, mandatory outside it) and the USPS
> check, under which a result that disagrees with the official website is often still
> `Correct`. Where the global guideline's own US examples rule on a case (US street
> results, p107 and p186), follow them; that file records the conflict.

| Result Type | Mandatory Components |
|-------------|---------------------|
| **Full address** | Street number, street name, locality, state, postal code (country if outside test locale). Must belong to a building or officially assigned plot. A P.O. Box → Incorrect – Other Issue (8.2.1, p106) |
| **Street** | Local roads that stay within a locality or county: the locality and state. Highways/interstates: no locality or state needed, but any that appear must be accurate (8.2.3, p107). US example: "Stevens Creek Blvd, Cupertino, CA" is Correct, "The postal code is optional for such results, but if the postal code is returned, any portion of the street has to belong to that postal code area" (p186) |
| **Locality** | Locality, state (varies by country) |
| **Postal code** | Postal code, locality, state |
| **State/Region** | State/region name (+ country if user is in a different country) |
| **Country** | Country name only |

### Features Without an Expected Address

Two kinds (8.3, p108–114): natural features (8.3.1) and POIs without an expected address (8.3.2). The POI list on p110 "include[s], but [is] not limited to":
- Parks (**golf courses and theme parks not included**). Working practice, not in the guideline: rate golf courses and theme parks as Business/POI results, where a full address is expected.
- Monuments
- National landmarks
- Park-like heritage sites
- Bridges
- Squares
- Parking lots
- Transit POIs: airports (including airport terminals), ferry ports, subways, bike share stations, train and bus stops

An annual event with no official address is treated like a landmark or natural feature (p106).

#### Minimum Component
- **Locality** is required when the POI fits entirely within one locality. Founders Park "Virginia" (fits in Alexandria) → Incorrect – Locality (p111).
- POIs spanning multiple localities do NOT require a locality. Tongariro National Park "New Zealand" → Correct (p111).
- Locality alone is enough for a small POI: Quincy Station "Chicago, IL" → Correct (p110); Stonehenge "Amesbury, Salisbury" → Correct (p111).

#### Natural Features (rivers, mountains, ecosystems)
8.3.1 (p108–109):
- Should NOT have street addresses. If one is returned → **Incorrect — Other Issue**, even if it points to an associated building like a ranger station or visitor center. Mendenhall Glacier "8510 Mendenhall Loop Rd, Juneau" is the Forest Office's address → Incorrect – Other Issue.
- A street name alone is also Other Issue, even one that gives access. Wreck Beach "NW Marine Dr, Vancouver" → Incorrect – Other Issue.
- Locality is acceptable if appropriate for the feature's size (small hot spring → OK; large mountain → not OK → Incorrect — Other Issue). Wreck Beach "Vancouver" → Correct.
- State is acceptable.
- "If a postal code is included, it must be correct." Mendenhall Glacier "Juneau, AK 99801" → Correct.
- If a natural feature spans multiple countries, any one country is Correct. No country at all is also Correct.
- **Islands and continents** are natural features with no expected street address. If one is returned → **Incorrect — Other Issue** (p109).
- Where a feature can be considered a POI, such as Mount Rushmore or a state park beach, the official address can be returned. Mount Rushmore "13000 HWY 244 #31-1, Keystone, SD" matches the National Park Service address → Correct.

#### Official Address Present
When a POI without expected address has an official street address (8.3.2.2, p111–112):
- Full address matching official → ✅ **Correct**
- Street-only matching official street → ✅ **Correct**
- Full address with wrong street number → **Incorrect — Street Number**
- Different street name → **Incorrect — Street Name**
- No address at all (missing locality) → **Incorrect — Locality**

#### Official Address is Partial
When official address is a partial street (no number):
- Result has full address, street matches, number doesn't belong to another POI → **Can't Verify**
- Result has full address, number belongs to another building → **Incorrect**

#### No Official Address
- Result has full address, building is associated with POI, street provides access → **Can't Verify**
- Result has full address, belongs to another unrelated building → **Incorrect**
- Result has street only, street provides access to POI → **Can't Verify**

**"Provides access"** means a person can reach the POI directly from the given street by walking or driving (p113–114). Includes:
- Streets following the feature's boundary or leading into it
- At a T-intersection, a street ending at the intersection does **not** give access to a feature on the other side of it (Grosvenor Square Garden "N Audley St." → Incorrect – Street Name)
- A street that continues through the feature gives access, even as a different road type or under a different name, as long as it keeps its original name on the other side
- Ignore access restrictions
