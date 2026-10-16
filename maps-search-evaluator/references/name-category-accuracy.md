# Name and Category Accuracy

This rating evaluates the accuracy of both the Business/POI **name** and its **category** together. The final rating reflects the combined accuracy of both elements.

## Contents

- [Rating Scale](#rating-scale)
- [Name Evaluation](#name-evaluation)
- [Category Evaluation](#category-evaluation)
- [Final Rating Summary Table](#final-rating-summary-table)
- [Transit Names](#transit-names)
- [Parking Names](#parking-names)

---

## Rating Scale

| Rating | When to Use |
|--------|------------|
| **n/a** | All **address-type results** (residential addresses, streets, localities, postal codes, states, countries). These have no name or category to rate — the first line of the address appears as the title. |
| **Correct** | Name matches official sources AND category is correct (or missing/listed as N/A). |
| **Partially Correct** | Name is recognizable but has minor issues AND category is correct (or missing). |
| **Incorrect** | Name is unrecognizable OR category is wrong. **An incorrect category always makes the final rating Incorrect**, regardless of name accuracy. |
| **Can't Verify** | Name cannot be confirmed or denied with available resources, and nothing is objectively wrong. |

**Demotion checkboxes** (for Partially Correct or Incorrect): "If they appear, use one or both to select the reason(s) for your rating" (6.7, p88). Tick **Name Issue** when the name is the fault, **Category Issue** when the category is, and **both** when both are wrong. The guideline's own example: "Macys" categorised as "Bar" (expected Department Store) is **Incorrect (Name Issue, Category Issue)**, because the missing apostrophe makes the name Partially Correct and the category is wrong (p85–86).

---

## Name Evaluation

### Step 1: Determine the Official Name

Research the official name using these sources (in order of reliability):

**Primary sources:**
- Chain business locator page on the official website
- About/About Us section on the entity's official website
- Signs and storefronts seen on official sites or social media pages
- Claimed social media pages

**Secondary sources** (when primary sources are unavailable):
- Signs and storefronts seen on recent street/online imagery or crowdsourced review pages
- Recent articles in primary publications (newspapers doing their own reporting)
- Official restaurant menus (user photos or scanned images)

**If the name cannot be confirmed** with these resources and nothing is objectively wrong → **Can't Verify**.

### Step 2: Rate the Name

#### Correct Name ✅

A name is correct when it is used on the POI's official website or other official resources. Even if the official website doesn't use the name, if other official sources do, the name is correct. **The name must refer to the particular POI** — a corporate name alone is not automatically the correct name for a specific location.

**Correct name scenarios:**

| Scenario | Example | Rating |
|----------|---------|--------|
| **Exact match** | Result: "McDonald's", Official: "McDonald's" | ✅ Correct |
| **Storefront name** | Result: "Peet's Coffee", Official: "Peet's – Polk Street" (name on storefront) | ✅ Correct |
| **Corporate brand on signage** | Result: "Best Buy", Official: "Best Buy San Jose" (but sign shows just "Best Buy") | ✅ Correct |
| **Microsoft stores** | Result: "Microsoft", Official: "Microsoft Store" (storefront shows only logo) | ✅ Correct |
| **Location modifier present but missing** | Result: "Apple", Official: "Apple Valley Fair" (modifier missing but store is identifiable) | ✅ Correct |
| **Location modifier added** | Result: "Old Navy – Belle Isle Station", Official: "Old Navy" (modifier not official but correct) | ✅ Correct |
| **Affiliation added** | Result: "Delgado Community College – Charity School of Nursing", Official: "Charity School of Nursing" | ✅ Correct |
| **Stylized characters** | Result: "Toys 'R' Us", Official: "Toys Я Us" (special character in logo) | ✅ Correct |
| **"The" missing** | Result: "Home Depot", Official: "The Home Depot" (commonly referred to without "The") | ✅ Correct |

**Location modifier rules:**
- A modifier (city name, mall name, etc.) can be included even if not officially used, as long as it is correct. If the modifier is **misspelled**, the name becomes **Partially Correct**.
- A missing modifier is OK as long as the business is identifiable without it.
- Some modifiers are essential for differentiation (e.g., "University of California **Irvine**" — "Irvine" differentiates from other UC campuses). If the essential modifier is missing → **Partially Correct**.

**International/bilingual names:**
- Some official websites have local and international (English) versions. Only consider the English version if English is the language of the test locale, query, or result region, or if the English brand name is commonly used in the market. If it is not, tick the result-level **Result name/title is in unexpected language or script** checkbox; "No further rating is required" (p73).

#### Partially Correct Name ⚠️

A partially correct name differs from the official version but **can still be recognized by the user**.

**Partially correct scenarios:**

| Issue Type | Example | Rating |
|------------|---------|--------|
| **Incorrect or missing punctuation or special characters** (6.2.2.1, p76) | Result: "Macys", Official: "Macy's" (missing apostrophe); Result: "Walgreen's", Official: "Walgreens" (added apostrophe) | ⚠️ Partially Correct |
| **Missing special character** | Result: "HM", Official: "H&M" (missing ampersand) | ⚠️ Partially Correct |
| **Duplicated name** | Result: "uhaul uhaul", Official: "U-Haul" | ⚠️ Partially Correct |
| **Unexpected form** | Result: "Seven Eleven", Official: "7-Eleven" | ⚠️ Partially Correct |
| **ALL CAPS** | Result: "GAMESTOP", Official: "GameStop" | ⚠️ Partially Correct (unless ALL CAPS is the business's style) |
| **Minor/moderate misspelling** | Result: "Mosjaw", Official: "Moosejaw" (2 missing letters, still identifiable) | ⚠️ Partially Correct |
| **Multiple minor issues** | Result: "Ecofuture Buildng Co", Official: "Ecofutures Building Inc" | ⚠️ Partially Correct |
| **Extra descriptive words** | Result: "Napoli Coffeehouse & Pastries", Official: "Napoli Coffee" (extra parts match the business) | ⚠️ Partially Correct |
| **Extra non-misleading word** | Result: "GAP Superstore", Official: "GAP" | ⚠️ Partially Correct |
| **Mix of expected languages** | Result: "BerkeleyLaw Univerzitní of California" (Czech locale, mix of English and Czech) | ⚠️ Partially Correct |
| **URL-based name** | Result: "att", Official: "AT&T" (URL lacks formatting) | ⚠️ Partially Correct |
| **Essential modifier missing** | Result: "University of California", Official: "University of California Irvine" | ⚠️ Partially Correct |
| **General brand where the location uses its own store name** | Result: "Nike", Official: "NIKELAB 21M NYC" (name on the store sign and website, p78) | ⚠️ Partially Correct |
| **"The" added** | Result: "The Sears", Official: "Sears" (business never uses "The") | ⚠️ Partially Correct |
| **Corporate structure addendum** | Result: "IT'SUGAR LLC", Official: "IT'SUGAR" | ⚠️ Partially Correct |
| **Corporate structure** | Result: "Nordstrom, Inc.", Official: "Nordstrom" | ⚠️ Partially Correct |

**Service-level mismatch in name:**
When a chain name includes the wrong service level:
- Result: "Patagonia Outlet", Official: "Patagonia" (not an outlet) → ⚠️ **Partially Correct**
- Result: "Delhaize", Official: "Delhaize Supermarkt" (missing service indicator) → ⚠️ **Partially Correct**
- Result: "Best Buy", Official: "Best Buy Express" (vending machine vs. store) → ⚠️ **Partially Correct**

**Acronyms**: ALL CAPS is expected for acronyms (e.g., "YMCA", "TGIF").

#### Incorrect Name ❌

An incorrect name **cannot be recognized** because of severe misspelling, ambiguity, or fundamentally wrong information.

**Incorrect scenarios:**

| Issue Type | Example | Rating |
|------------|---------|--------|
| **Severe misspelling — meaning change** | Result: "Taco Bull", Official: "Taco Bell" (could be a different business) | ❌ Incorrect |
| **Short name, small error** | Result: "IEA", Official: "IKEA" (short names are very sensitive to errors) | ❌ Incorrect |
| **Severe misspelling — unidentifiable** | Result: "Zatas Tacos + Tequila", Official: "Zacatecas Tacos + Tequila" | ❌ Incorrect |
| **Holding company name** | Result: "JAB Holding Company", Official: "Peet's Coffee" (completely different) | ❌ Incorrect |
| **Ambiguous extra word** | Result: "Walgreens Pizza", Official: "Walgreens" (user can't tell if it's a pizzeria or pharmacy) | ❌ Incorrect |
| **Missing critical word** | Result: "Cheesecake", Official: "The Cheesecake Factory" (can't identify the chain) | ❌ Incorrect |
| **Similar but different company** | Result: "UPS", Official: "USPS" (entirely different companies) | ❌ Incorrect |
| **Swapped word** | Result: "Starbucks & Spencer", Official: "Marks & Spencer" | ❌ Incorrect |
| **Slang** | Result: "Mickey D's", Official: "McDonald's" (slang, not official) | ❌ Incorrect |
| **Former name** | Result: "Sommet Center", Official: "Bridgestone Arena" (former name no longer shown officially) | ❌ Incorrect |

**Key rule**: If the name is incorrect, the **final Name & Category Accuracy rating is always Incorrect**, even if the category is correct.

#### A real business there under a different name

When everything in the result except the name points to a real business at that spot, the name is **Incorrect (Name Issue)** and the rest is rated as usual. It is not a closure. The Lot Bar, "2333 S St, Sacramento, CA 95816", query [bar] (p267–268): the address and phone number belong to Round Corner Tavern, the pin is on that address, and there is no Lot Bar nearby. "Because all result information except for the name listed points to the Round Corner Tavern, we will consider the name incorrect." Ratings: Relevance Excellent, Name Accuracy Incorrect (Name Issue), Address Correct, Pin Perfect.

Compare the Holiday Inn on p268: the address belongs to a Sonesta, the phone number belongs to no business, the URL points to no particular Holiday Inn, and there is no Holiday Inn in Redondo Beach. "Because the result information does not overwhelmingly point to a Holiday Inn at this location," it is rated Closed/Does not exist. That checkbox needs "evidence to prove the business indicated in the result is no longer operational" (4.3, p31).

---

## Category Evaluation

The category appears below the address details. Not every result has a category — if missing or listed as N/A, do **not** demote (6.3, p83).

### Correct Category ✅
"The category accurately reflects the business, service, or function of the entity. This includes broad or alternate categorizations that are not the preferred choice but are not misleading" (6.3.1, p83).

- The boundary is narrow: "Some categories may seem slightly too specific or too general. As long as the categorization is not misleading, consider it correct" (p83). Only *slightly* off and *not misleading* is Correct.
- Categories can vary for similar POIs and by market. Take localization into account.

The guideline's own Correct examples (p83–84):

| Result name | Category | Rating and reason |
|---|---|---|
| Restaurant Toqué | French Cuisine | Correct. Restaurants are commonly classified by cuisine |
| Jocko's World Famous Chicken and Seafood | Seafood Restaurant | Correct. "This categorization may seem a bit too specific but it is not misleading" |
| Walmart | Grocery Store | Correct, as long as research shows that location sells groceries, a major department |
| Walmart | Discount Store | Correct. Walmart is known to offer merchandise at low prices |

### Incorrect Category ❌
Consider the category incorrect when it is wrong, misleading, misspelled, incomplete (missing parts or uncommon/odd abbreviations), or in an unexpected language/script. It must match the language/script of the query, test locale, or result region (6.3.2, p84).

**When the category is incorrect, the final Name & Category Accuracy rating is ALWAYS Incorrect**, whether the result name is Correct, Partially Correct, or Incorrect (p84).

The guideline's own Incorrect examples (p85–86):

| Result name | Category | Expected | Final rating and reason |
|---|---|---|---|
| Denver Zoo | Active Life | Zoo | Incorrect (Category Issue). "This category does not represent the nature of the result" |
| Macy's | Bar | Department Store | Incorrect (Category Issue). Wrong category |
| Macy's | Shoe Store | Department Store | Incorrect (Category Issue). "Category is misleading": the store sells shoes, but the category doesn't reflect the wide variety of other merchandise |
| Fry's Electronics | Electrnics | Electronics Store | Incorrect (Category Issue). Any misspelling in the category is wrong |
| Macy's | Depart Store | Department Store | Incorrect (Category Issue). Not a common abbreviation; incomplete |
| Aral | Gas Station | Tankstelle | Incorrect (Category Issue). Test locale Germany: English is an unexpected language there "even if it could be understood by a user there" |
| Macys | Bar | Department Store | **Incorrect (Name Issue, Category Issue)**. Name Partially Correct (missing apostrophe) and category wrong |

---

## Final Rating Summary Table

From 6.7 (p88). The checkboxes in brackets come from the worked examples (p85–86, p254, p267):

| Name Rating | Category Rating | Final Rating |
|-------------|----------------|-------------|
| Correct | Correct (or N/A) | **Correct** |
| Correct | Incorrect | **Incorrect** (Category Issue) |
| Partially Correct | Correct (or N/A) | **Partially Correct** (Name Issue) |
| Partially Correct | Incorrect | **Incorrect** (Name Issue, Category Issue) |
| Incorrect | Correct (or N/A) | **Incorrect** (Name Issue) |
| Incorrect | Incorrect | **Incorrect** (Name Issue, Category Issue) |

Not in the p88 table:
- **Can't Verify**: when the name can't be confirmed for lack of data online and nothing is objectively wrong, rate Can't Verify (6.4, p86; p73).
- **Can't Verify name + wrong category**: working practice, not in the guideline. A wrong category is objectively wrong, and p84 says a wrong category makes the final rating Incorrect, so rate Incorrect (Category Issue).
- **n/a**: all address-type results (6.1, p71–72).

---

## Transit Names

6.5 (p86). Transit stations and other transit results (airports, shipping ports) are often named after the locality or street they're on.

- **The transit indication is optional.** "Station" or "Subway" can be missing and the name is still Correct. For [san mateo station], "San Mateo Station" and "San Mateo" are both Correct. The category helps you read the result, since transit POI categories should refer to transit.
- **An intersection name as the title is also Correct** for a transit POI on a street intersection, e.g. "Lincoln Way & 19th Avenue".
- **Any of the station's transit systems may be named.** If several systems operate out of the same station, naming any of them is Correct.
- If two stations are close but users have to walk outside to get from one building to the other, treat them as two separate POIs.

The guideline's examples, query [Millbrae station], user and viewport in Palo Alto, CA, category Train Station:

| Result name | Rating and reason |
|---|---|
| Millbrae | Correct. No transit indication, but the category shows it's a train station |
| Millbrae BART | Correct. It carries a transit indication for BART, one of the systems at the station |
| Millbrae Amtrak | **Incorrect (Category Issue)**. "Only BART and Caltrain operate from Millbrae station" |

## Parking Names

6.6 (p87). A parking lot may or may not have a name. Confirm it on the lot's official webpage.

- **Generic name, no official name**: "Parking," "Garage," "Lot" (or other words showing you can park there) are **Correct** when no official name can be found.
- **Generic name, official name exists**: the generic name is **Partially Correct**.
- **Standalone brand**: if the official website gives a name that differs from the standalone brand name in the result, the brand name (e.g. "Impark", "Qpark") is **Partially Correct**.
- **Specialised lot**: if the lot is specialised (e.g. motorcycle-only parking) and the result's name doesn't show that, the name is **Incorrect**.

When no official name is found, these names are Correct:
- (Business name / plaza name / shopping area name) + (parking / garage / lot)
- Parking / Garage / Lot (or other words showing you can park there)

Without the added parking/garage/lot, a business name alone is **Incorrect**.

The guideline's examples, query [Parking], user and viewport in San Francisco (p87, p254):

| Result name | What the result is | Rating and reason |
|---|---|---|
| Union Square Garage | Union Square Garage | Correct. The official website confirms the name |
| Parking | Union Square Garage | Partially Correct. An official name exists |
| Safeway Parking | Lot attached to a Safeway store, no official website or name | Correct. Associated with the Safeway store |
| Parking | The same Safeway lot | Correct. No official website or name |
| Safeway | The same Safeway lot | **Incorrect**. "Without the words 'Parking,' 'Garage,' or 'Lot,' users will have no way to know they can park at this Safeway" |
| Parking | Ellis-O'Farrell Garage, 123 O'Farrell St (p254) | Partially Correct (Name Issue). An official name exists |
| Parking | Rincon Center garage, 121 Spear St, no specific name (p254) | Correct |
