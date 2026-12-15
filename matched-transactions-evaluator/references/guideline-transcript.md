# Matched Transactions / Unmatched Transactions: full transcript

Sources (folder `TELUS-TASKS/matched transaction/`):

1. `page.html`: the current inline guideline, saved from the task page (Transaction POI Match Guidelines).
2. `Matched Transactions.pdf`: older guideline, "Transactions - Matched Transactions V2.3 Guidelines, January 2022", 26 pages.
3. `matched transaction try rating.pdf`: screenshot of the live task, guideline panel collapsed.
4. `TryRating-12-15-2026_03_23_PM.pdf`: screenshot of the same live task, guideline panel expanded.

Transcriber notes are in square brackets, e.g. `[NOTE: ...]`. Everything else is verbatim, typos included.

---

## File 1 page.html (full)

### Raw HTML structure and hidden content

- The whole guideline sits in a collapsible block: `<div class="wrap-collabsible">` with a hidden checkbox (`<input id="collapsible" class="toggle" type="checkbox">`) and a label.
- **Hidden content:**
  - `input[type='checkbox'] { display: none; }` hides the toggle checkbox. This is the only `display:none` in the file.
  - `.collapsible-content { max-height: 0px; overflow: auto; }` keeps the whole guideline hidden until the label is clicked. When it is open, the height is capped at `max-height: 850px`, so the panel scrolls on the live page. File 4 shows the scrollbar.
  - HTML comments: `<!-- Begin Guidelines -->` and `<!--- End Guidelines ---->`. They hold no other text.
  - No `<img>`, no `alt` text, no `<a>` links, no `<details>`, no `aria-hidden`, no scripts. The text has no hidden words or hidden rows.
- Markup quirks that affect reading:
  - Both "Examples" tables in Section 2 have a header row with 3 `<th>` cells (the first says "Examples"), but every body row has 4 `<td>` cells. So a 4th column has no header.
  - Example 18 and 19 numbers use a misspelled tag `<stong>` instead of `<strong>`, so those numbers are not bold, unlike the others.
  - In the Section 5 duplicates table, every cell (data included) is a `<th>`, so it all shows bold. Pairs are separated by spacer rows that contain one empty `<th>`.
  - Example 4b has no `<br><br>` before the address; the address lines sit right under the name.
  - Answer colours: answer labels and ratings are in `font color="337FFF"` (blue).
  - The file ends with a stray `</font>` (closing tag with no matching open tag) after `<!--- End Guidelines ---->` and many empty `<font color="#606060">` wrappers. These have no visible effect.
  - The CSS class is misspelled `wrap-collabsible`, and `margin-bottom: 1.2rem 0;` is invalid CSS. Neither has a visible effect.

### Collapsible label

> Transaction POI Match Guidelines (Click here to show)

[NOTE: The CSS `text-transform: uppercase` displays this as "TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)". There is a triangle before it that rotates 90° when the panel is open.]

### 1. Introduction

Welcome to Transactions - Unmatched POI rating. Each task presents a credit card **Transaction Record** and a set of several **Possible POIs** that may be associated with the transaction. The goal is to confirm the match between the Transaction Record and one POI in terms of the POI associations. In some cases, the Transaction Record may not match to any of the Possible POIs and it will be necessary to search for the correct one.

Notes
- The Transaction Record and the Possible POI may not indicate an obvious match.
- Research is required if the Transaction Record is ambiguous to identify the merchant.

### 2. Transaction Records and Possible POIs

##### Transaction Records

A Transaction Record is the text that appears on the credit card statement - this is often a business/store name which may be accompanied by a Category. Category indicates the type of the business and may be used as reference, but it may not be always correct. Many Transaction Records clearly state the business name while others may require research to determine the business.

Transaction Records may display:

- Parent company/headquarter names
- Addresses
- Store numbers
- SQ* - This appears as a part of a Transaction Record when merchants use Square Inc service to accept credit card payments. Other payment-processor prefixes (e.g. TST*, OPS*) appear similarly; see examples 1 and 19 in Section 4.

(blockquote, table width 900)

| Examples | | | *(no header)* |
|---|---|---|---|
| TST*MAGNOLIA BAKERY - | WAWA 840 | ST FRANCIS VETERINARY CLI | DUNKIN #343382 |
| O'REILLY 1271 | MONTS MART CITGO | MIA AUBONPAIN TRM D44 | Speedway 43585 |
| FOOD LION | RALPHS #0210 | TEXAS BB RETAIL | TRADER JOE S #576 |
| SHELL/SHELL | 63005 6164 SPEEDWAY | CHICK-FIL-A | RENAISSANCE HOTELS F/B |
| TARGET T-1784 | BATH AND BODY WORKS 4840 | CVS/PHARMACY #07529 | COSTCO WHSE #1679 |

##### Possible POIs

Possible POIs are mostly the names of stores or corporations that are associated with the Transaction Records.

| Examples | | | *(no header)* |
|---|---|---|---|
| Magnolia Bakery | Wawa Fuel | St Francis Veterinary Clinic | Dunkin' |
| O'Reilly Auto Parts | CITGO | Au Bon Pain | Speedway |
| Food Lion | Ralphs | Texas Rangers | Trader Joe's |
| Shell | Speedway Express | Chick-fil-A | Renaissance Hotel |
| Target | Bath & Body Works | CVS Pharmacy | Costco Wholesale |

[NOTE: The two tables line up cell by cell, so each Transaction Record maps to the Possible POI in the same cell. For example: TEXAS BB RETAIL → Texas Rangers, MIA AUBONPAIN TRM D44 → Au Bon Pain, 63005 6164 SPEEDWAY → Speedway Express, MONTS MART CITGO → CITGO, WAWA 840 → Wawa Fuel, RENAISSANCE HOTELS F/B → Renaissance Hotel. The guideline never says this pairing out loud.]

### 3. Task - Which Possible POI is associated with the Transaction Record?

| Answer | Descriptions |
|---|---|
| **1 - 3** | • Possible POIs associated with the Transaction Record. If more than one Possible POI is a match, select the best match. |
| **None of the above** | • None of the Possible POIs is associated with the Transaction Record. |
| **Cannot Verify** | • Transaction Record is too ambiguous to determine what it is.<br>• No Possible POI suggestion is displayed. |

- Categories between the Transaction Record and selected Possible Merchant don't have to match as long as they have matching POI association.
- Payment Service transactions such as paypal or CCBill.com should be matched to the actual retailers, not to the payment service companies.

### 4. Examples

*In the following examples, only one Possible POI is shown.*
*- When the rating is "Yes", it means that the Possible POI is a match and the corresponding number should be selected.*
*- When the rating is "No", it means that the Possible POI is not a match (select either a different <u>Possible POI</u> or <u>None Of The Above</u> or <u>Cannot Verify</u>)*

| Example # | Transaction Record | Possible POI | Rating | Descriptions |
|---|---|---|---|---|
| **1** | **TST*MAGNOLIA BAKERY -**<br>*Category: Bakery*<br>Coordinates: 40.7524, -73.9773 | **Magnolia Bakery**<br>*Category: dining.bakery* | Yes | Transaction record clearly shows Magnolia Bakery. The location is at 107 E 42nd St, New York (Grand Central Terminal). This is a straightforward match. |
| **2** | **Mr. McDon's Super Taxi**<br>*Category: TRANSPORTATION* | **McDonalds**<br>*Category: Fast Food, Burgers* | No | This is an example of a clear mismatch. 'Mr. McDon' provides a taxi service and has nothing to do with the fast food restaurant, McDonalds. |
| **3** | **McDonalds 125 VINCE ST**<br>*Category: Fast Food Restaurant* | *(empty cell)* | Cannot Verify | Select Cannot Verify if Possible POI is not displayed. |
| **4a** | **151 MAIN ST**<br>*Category: Fast Food Restaurant* | **McDonalds**<br>*Category: Fast Food, Burgers* | Cannot Verify | Transaction Record is too ambiguous to verify what the transaction is about, and to determine if the Possible POI matches to the Transaction Record. |
| **4b** | **151 MAIN ST**<br>*Category: Fast Food Restaurant* | **McDonalds**<br>151 Main Street<br>Albany NY 12208<br>*Category: Fast Food, Burgers* | Yes | The Possible POI has the same address and category as the Transaction Record. If there are no other fast food restaurants nearby, this is a match. |
| **5** | **WAWA 840**<br>*Category: FUEL*<br>Coordinates: 39.7097, -75.5626 | **Wawa Fuel**<br>*Category: transportation.gas_station* | Yes | Transaction shows Wawa store #840 in New Castle, DE. Wawa operates both convenience stores and gas stations. The match to Wawa Fuel is correct. |
| **5b** | **CIRCLE K 09665**<br>*Category: FUEL*<br>Coordinates: 32.3209, -106.7475 | **Circle K**<br>*Category: shopping.food_mart.convenience_store* | No | Contrast with example 5: same chain (Circle K), but the Transaction Record's category is fuel while the Possible POI's category is convenience store. At the same Circle K location, the fuel pumps and the convenience store are distinct POIs (see Section 5 duplicate examples). Select a Circle K gas-station POI if one is available; otherwise None of the Above. |
| **6** | **DUNKIN #343382**<br>*Category: DINING*<br>Coordinates: 25.9435, -80.3408 | **Dunkin'**<br>*Category: dining.bakery.donut_shop* | Yes | Transaction record shows Dunkin' with store number 343382 in Hialeah, FL. This is a clear match to the coffee and donut chain Dunkin'. |
| **7** | **TRADER JOE S #576**<br>*Category: SUPERMARKETS*<br>Coordinates: 40.8086, -73.9468 | **Trader Joe's**<br>*Category: shopping.food_mart.grocery_store* | Yes | Transaction record indicates Trader Joe's store #576 at 123 W 125th St, New York. This is a clear match to the grocery chain Trader Joe's. |
| **8** | **TARGET T-1784**<br>*Category: SUPERMARKETS*<br>Coordinates: 32.8657, -96.7451 | **Target**<br>*Category: shopping.store.department_store.superstore* | Yes | Transaction shows Target store T-1784 at 6419 Skillman St, Dallas, TX. Research confirms this is the Target location in Northeast Dallas. This is a good match. |
| **9** | **CHICK-FIL-A**<br>*Category: DINING*<br>Coordinates: 34.0695, -84.2805 | **Chick-fil-A**<br>*Category: dining.restaurant.fast_food_restaurant* | Yes | Transaction clearly shows Chick-fil-A at 2720 Old Milton Pkwy, Alpharetta, GA. This is a straightforward match to the fast food restaurant chain. |
| **10** | **COLES 0854**<br>*Category: SUPERMARKETS* | **Coles Express**<br>*Category: Convenience Stores, Petrol Stations* | No | Coles Group (Australia) runs multiple businesses such as supermarkets and gasoline stations. Transaction Record indicates this is a supermarket transaction, and research shows Coles Express is a gas station/convenience store. Therefore Coles Express is not a match. |
| **11** | **ST FRANCIS VETERINARY CLI**<br>*Category: PET STORES/VETERINARY SERVICES*<br>Coordinates: 25.7024, -80.3692 | **St Francis Veterinary Clinic**<br>*Category: consumer_sector.local_service.pet_health_service* | Yes | Transaction record clearly shows St Francis Veterinary Clinic at 10855 SW 72nd St, Miami, FL. The industry code 742 confirms veterinary services. This is a straightforward match. |
| **12** | **SHELL/SHELL**<br>*Category: FUEL*<br>Coordinates: 41.0554, -73.5461 | **Shell**<br>*Category: transportation.gas_station* | Yes | Transaction record indicates a Shell gas station at 38 W Broad St, Stamford, CT. Industry code 5541 confirms fuel category. This is a good match to Shell, the major fuel chain. |
| **13** | **taxi svc long isalnd c**<br>*Category: Transportation* | **All Taxi**<br>*Category: Taxi* | Cannot Verify | This is most likely a taxi transaction and the Transaction Record indicates a location, however it is not specific enough to confirm the match as there are multiple taxi services exit in the area. |
| **14** | **CVS/PHARMACY #07529**<br>*Category: DRUGSTORE*<br>Coordinates: 35.7990, -78.4867 | **CVS Pharmacy**<br>*Category: shopping.store.drugstore.pharmacy* | Yes | Transaction shows CVS Pharmacy with store number 07529 at 7201 Knightdale Blvd, Knightdale, NC. This is a good match to CVS Pharmacy, the pharmacy and retail chain. |
| **15** | **COSTCO WHSE #1679**<br>*Category: ALL OTHER MERCHANT SEGMENTS*<br>Coordinates: 38.2517, -122.2790 | **Costco Wholesale**<br>*Category: shopping.store.wholesale_store* | Yes | Transaction shows Costco warehouse #1679 at 280 Riversound Way, Napa, CA. "WHSE" indicates warehouse. This is a good match to Costco Wholesale. |
| **16** | **RENAISSANCE HOTELS F/B**<br>*Category: LODGING*<br>Coordinates: 33.8849, -84.4647 | **Renaissance Atlanta Waverly Hotel & Convention Center**<br>*Category: travel_and_leisure.travel_accommodation.hotel* | Yes | Transaction shows Renaissance Hotels F/B (Food & Beverage) at 2450 Galleria Pkwy SE, Atlanta, GA. Industry code 3530 confirms lodging. This matches the Renaissance Atlanta Waverly Hotel. This is a good match. |
| **17** | **MONTS MART CITGO**<br>*Category: FUEL*<br>Coordinates: 41.3323, -73.1388 | **CITGO**<br>*Category: transportation.gas_station* | Yes | Transaction shows "Mont's Mart CITGO" at 198 Leavenworth Rd, Shelton, CT. This is a CITGO branded gas station operated by Mont's Mart. Industry code 5542 confirms fuel. The match to CITGO is correct as it represents the fuel brand. |
| 18 *(not bold: `<stong>` typo)* | **BA ADOBENT 7**<br>*Category: DINING*<br>Coordinates: 37.3315,-121.8948 | **Adobe Founders Tower**<br>*Category: commercial_sector.real_estate.building.office_building*<br>Coordinates 37.3319,-121.8955 | No | The Transaction Record is associated with the Adobe corporate cafeteria. However, the proposed POI is the Adobe headquarters building. Therefore, this Proposed POI does not match. Select a different Possible POI, or None of the Above. |
| 19 *(not bold: `<stong>` typo)* | **OPS*26 S12 ST ALLNTWN**<br>*Category: ALL OTHER MERCHANT SEGMENTS*<br>Coordinates: 40.5986,-75.4814 | **Clean Rite Center**<br>*Category: consumer_sector.local_service.dry_cleaning_and_laundry_service*<br>26 S. 12th St<br>Allentown, PA 18102<br>40.5985, -75.4813 | Yes | The transaction record contains an abbreviated form of the POI's address (26 South 12th Street, Allentown). The transaction coordinates very closely match the POI's coordinates. Because no other POIs exist as this address, this is a correct match. |

[NOTE: Example numbering runs 1, 2, 3, 4a, 4b, 5, 5b, 6 … 19. There is no "5a". Examples 2, 3, 4a, 4b, 10 and 13 have no coordinates. Example 18 writes "Coordinates" with no colon for the POI. Example 19 gives the POI coordinates with no label. All ratings are in blue. Example 3's Possible POI cell is empty on purpose.]

### 5. Duplicate POIs

When two or more possible POIs represent the *same place*, we call them duplicates. Duplicate POIs have similar names, addresses, lat/lng (pin), and category. The attributes do not need to exactly match for a pair to be considered a duplicate, but should be similar.

#### Duplicate Examples

Table columns: Name | Category | Address | Is it a dupe? | Comment. Each pair is two rows. The verdict and comment sit on the second row. Pairs are separated by an empty spacer row.

| Pair | Name | Category | Address | Is it a dupe? | Comment |
|---|---|---|---|---|---|
| A-1 | CVS Pharmacy | shopping.store.drugstore.pharmacy | 57 Messenger St,Plainville, MA 02762,United States | | |
| A-2 | CVS Photo | shopping.store.electronics_store.photography_store | 57 Messenger St,Plainville, MA 02762,United States | No | CVS Photo is not the same POI as CVS Pharmacy because the categories do not represent the same type of business |
| B-1 | CVS Pharmacy | shopping.store.drugstore.pharmacy | 57 Messenger St,Plainville, MA 02762,United States | | |
| B-2 | Walgreens | shopping.store.drugstore.pharmacy | 59 Messenger St,Plainville, MA 02762,United States | No | Walgreens and CSV Pharmacy are distinct nearby businesses, even though they have the same category and similar address. |
| C-1 | Circle K | shopping.food_mart.convenience_store | 14 Missing Link Rd,Springfield, VT 05156,United States | | |
| C-2 | Circle K \| Gas Station | transportation.gas_station | 14 Missing Link Rd,Springfield, VT 05156,United States | No | Circle K and Circle K Gas Station are different POIs because one represents an indoor convenience store while the other represents the outdoor gas pumps. |
| D-1 | Circle K | transportation.gas_station.service_station | 14 Missing Link Rd,Springfield, VT 05156,United States | | |
| D-2 | Circle K | transportation.gas_station | 14 Missing Link Rd,Springfield, VT 05156,United States | Yes | Circle K and Circle K Gas Station are the duplicates because the category represents the same concept and the name and address exactly match. |
| E-1 | Paxon School For Advanced Studies | civil_service.educational_institution.school.secondary_school.high_school | 3239 W Fifth St,Jacksonville, FL 32254,United States<br>30.3445883,-81.7224956 | | |
| E-2 | Paxon School For Advanced Studies | civil_service.educational_institution.school.secondary_school.high_school | 3239 Norman E Thagard Blvd,Jacksonville, FL 32254,United States<br>30.3445883,-81.7224946 | Yes | Even though the street *name* is different, the name, category, street *number* and post code are identical and the lat/lng is nearly the same. |
| F-1 | Circle K | shopping.food_mart.convenience_store | 1501 E Amador Ave,Las Cruces, NM 88001,United States | | |
| F-2 | Circle K | shopping.food_mart.convenience_store | 1401 E Lohman Ave,Las Cruces, NM 88001,United States | Yes | Same brand, same name, same category - these represent the same chain even though the street addresses are different. Same-chain candidates are duplicates when the name and category match, regardless of address. Contrast with the CVS Pharmacy / Walgreens example above: those are different chains, so different addresses make them distinct POIs. |

[NOTE: The "Pair" column was added by the transcriber; the HTML table has no such column. Pair D's comment says "Circle K Gas Station", but both names in pair D are just "Circle K". The comment was copied from pair C. "CSV Pharmacy" in B-2 is a typo for CVS.]

### 6. Contained vs Containing POIs

Some POIs exist *inside* other POIs. We call the inner POI **contained** and the outer POI **containing**. For example, a pop-up shop (contained) inside a Bloomingdale's department store (containing), or a cafeteria (contained) inside a corporate headquarters building (containing).

When rating a transaction, the contained and containing POIs are *different*. A Transaction Record refers to one or the other, never both. If the Transaction Record refers to the contained POI but only the containing POI is offered as a Possible POI, that is **not** a match. Similarly, if the Transaction Record refers to the containing POI but only a contained POI is offered, that is **not** a match.

Examples of this pattern in Section 4:
- **Example 18** (BA ADOBENT 7): Transaction refers to the Adobe cafeteria (*contained*), Possible POI is the Adobe headquarters building (*containing*) - **No match**.
- Other common scenarios: a tenant pop-up inside a department store, a food stand inside an airport, a shop inside a mall, a kiosk inside a museum.

[End of guideline. The HTML ends with the CSS block described above.]

---

## File 2 2022 PDF (page by page)

Metadata: Title "Transactions - Matched Transactions Guidelines V2.3 Jan_11_2022", created with Pages, 11 Jan 2022. Letter size, 26 pages. The text layer drops "ff", "fi" and "ffi" ligatures; they are restored below and the restored words are not marked. There are 88 embedded image objects. Most are a map or screenshot for one example, a plain background with an alpha mask, plus small reused pin icons (red TR teardrop 59×70, purple PM pin 54×64) and a 248×99 black name-popup overlay. The rendered pages were checked against the text.

Example table colours: the Transaction Record block is pink with its name in red. The Possible Merchant block is lavender. Answers ("Yes", "n/a", fail types) are in blue.

### Page 1: Title and contents

**Transactions - Matched Transactions V2.3 Guidelines**
January 2022

1. Overview ........ 3
2. Transaction Records, Possible Merchants and Pins ........ 4
   2.1. Transaction Records ........ 4
   2.2. Possible Merchants ........ 4
   2.3. Pins ........ 5
   2.4. Parent/Child & Brand associations ........ 5
3. Task ........ 7
   Rating Steps ........ 7
   ① Does the Transaction Record match the Possible Merchant? ........ 7
   ② Select the fail type: ........ 7
4. Examples - Matching Merchant (Yes) ........ 8
   Please note the pin graphics in the examples look different from the ones in the actual testing UI. ........ 8
   4.1. Matching Merchant (Yes) ........ 8
   4.2. Matching Merchant (Yes) ........ 9
   4.3. Matching Merchant (Yes) ........ 10
   4.4. Matching Merchant (Yes) ........ 11
   4.5. Matching Merchant (Yes - inaccurate pin location) ........ 12
   4.6. Matching Merchant (Yes - not obvious) ........ 13
   4.7. Matching Merchant (Yes - Fuel station/Category mismatch) ........ 14
   4.8. Matching Merchant (Yes - Franchise name) ........ 15
5. Examples - Non-matching Merchant (Parent/Child cases) ........ 16
   5.1. No (Child → Parent) ........ 16
   5.2. No (Child → Parent) ........ 17
   5.3. No (Child → Child - same brand) ........ 18
   5.4. No (Child → Child - same brand but wrong store) ........ 19
   5.5. No (Child → Child - same brand but wrong store) ........ 20
   5.6. No (Parent → Child - store within a store, no brand association) ........ 21
6. Examples - Non-matching Merchant (No) ........ 22
   6.1. No (Completely Wrong) ........ 22

### Page 2: Contents (continued)

7. Examples - Cannot Verify ........ 23
   7.1. Cannot Verify (Similar but insufficient evidence) ........ 23
   7.2. Cannot Verify (Similar but insufficient evidence) ........ 24
   7.3. Cannot Verify (same brand with unknown store location) ........ 25

### Page 3: 1. Overview

Welcome to Transactions - Matched Transactions project! Each task presents a credit card **Transaction Record** and a **Possible Merchant** where the transaction may have taken place. The goal is to confirm the match between the Transaction Record and the Possible Merchant.

[IMAGE: screenshot of the old rating UI. Left: an Apple Maps panel with a "Standard ▾" map-type menu at top left and 3 tool icons at top right (pin, ruler, polygon/flag). There is no binoculars icon and no "Show All" button. A blue **PM** pin is labelled "El Super". Below it, a red **TR** pin is labelled "EL SUPER #17". Next to the TR pin is a yellow Apple Maps POI icon also labelled "El Super". The basemap POI "Coinme at Coinstar - Bitcoin Kiosk" is at the upper left. There is a scale bar (0, 12.5, 25, 37.5 ft), a coordinate box at the bottom left "33.988638,-118.293198 : 20.3", a compass ("N"), "Legal", and zoom −/+.
Right panel text:
**Transaction Record: EL SUPER #17** (red)
• Category: SUPERMARKETS • City: • State: • Coordinates: 33.98861404977179,-118.29316453087915
**Possible Merchant: El Super** (blue)
• Category: food.grocery • Address: 1100 W Slauson Ave Los Angeles, CA 90044 United States • Coordinates: 33.98874946399462,-118.29326033592224 • Website (link) • Alternative names: El Super, El Super
**Does the Transaction Record match the Possible Merchant?** ○ Yes ○ No ○ Cannot Verify
What this shows that the text does not: the old UI had one Possible Merchant, labelled "PM", and a single 3-option question. The pins are labelled TR and PM, not red and blue as the text describes. No rating is given for this example.]

### Page 4: 2. Transaction Records, Possible Merchants and Pins

**2.1. Transaction Records**
- Transaction Record is a text that appears on credit card transaction statements - this is often a business/store name.
- Many Transaction Records clearly indicate the business names while others may require research to determine the business.
- Transaction Records usually accompany categories and location information which may not be always correct, but they may be used to identify the business.
- Transaction Record may be shown as or include:
  - ‣ Parent company/headquarter names
  - ‣ Addresses
  - ‣ Store numbers
  - ‣ Payment services such as SQ*, PayPal, Venmo or Cash App.

**Examples** (boxed, two columns)

| Left column | Right column |
|---|---|
| WHOLEFDS COL 103 | BP#8937575FLOUDAS BP |
| HOP*004CZ4S TRIMET 70 | SQ *MMM...COFFEE\| PALE |
| 1665 OAK TREE RD 3 | FAMILY DOLLAR #8836 |
| STARBUCKS STORE 08916 | Subway Restaurant |
| NYCTAXI9H68 | 0103 FOREVER 21 |
| UNIVERSITY COLORADO HOSPI | 5298 UNIVERSITY PA |
| cmsvend*sky top | taxi svc long isalnd c |

[NOTE: The right column sits slightly lower than the left; the rows are not truly paired.]

**2.2. Possible Merchants**
- Possible Merchants are where the credit card transactions (Transaction Records) possibly took place.
- Possible Merchants usually accompany categories, location information, website links and alternative names of the Possible Merchants.

**Example**

[IMAGE: this "Possible Merchants" example has no text in the text layer; the content is image-only. It is a cropped UI card:
**Possible Merchant: Nike Factory Store** (blue)
• Category: shopping.outlet_stores
• Address: 5209 International Dr Unit A-C Orlando, FL 32819 United States
• Coordinates: 28.468520711426077,-81.45102695361881
• Website (blue link)
There is no "Alternative names" line, even though the bullet above says Possible Merchants usually have them. There is no Transaction Record, map or rating.]

### Page 5: 2.3 Pins, 2.4 Parent/Child & Brand associations

**2.3. Pins**
Pins indicate the Transaction Record (red) and the Possible Merchant location (blue).
- The pin locations (especially for the Transaction Record) may be imprecise, but they should give an approximate location where the transactions may have taken place.
- Inaccurate pin locations should not affect ratings.

[IMAGE: map crop with "Standard ▾" and 3 tool icons (pin, ruler, polygon). A red **TR** pin is labelled "THE BUREN" on the left. A blue **PM** pin is labelled "The Buren" on the right, a little higher. Between them are a blue Citi Bike POI ("Citi Bike") and an orange Apple Maps POI "The Buren" with a cocktail-glass (bar) icon, below the PM pin. This shows that the TR pin, the PM pin and the real basemap business can all be in different spots.]

**2.4. Parent/Child & Brand associations**
Transaction record may be paired with a Possible Merchant that has either child or parent associations to the Transaction Record. Business or service located within a business or facility is considered a child. Some parent/child pairs have the same brand associations (Safeway Pharmacy → Safeway) while others do not (Target → Starbucks).

**Examples** (grey boxes. Transaction Record names are in magenta italics; Possible Merchant names are in blue italics; ↪ is a green arrow)

> **Child → Parent**
> Transaction Record: *Safeway Pharmacy* (pharmacy located within Safeway - child)
> ↪ Possible Merchant: *Safeway* (supermarket - parent)
>
> Transaction Record: *starbucks store* (coffee shop inside Target - child)
> ↪ Possible Merchant: *Target* (parent)

> **Parent → Child**
> Transaction Record: *TARGET T 2288* (department store - parent)
> ↪ Possible Merchant: *Target Optical* (optometry located within Target store - child)
>
> Transaction Record: *disneyland* (parent)
> ↪ Possible Merchant: *Curl Surf* (apparel store located in Disneyland - child)

[NOTE: The intro writes the no-brand example as "Target → Starbucks", in parent → child order, but the box uses it as Child → Parent (starbucks store → Target).]

### Page 6: 2.4 (continued)

> **Child → Child**
> Transaction Record: *walmart vision center* (optometry located within Walmart - child)
> ↪ Possible Merchant: *Walmart Pharmacy* (pharmacy located within Walmart - child)

> **Child → Child** (special case)
> Select 'Child → Child' if the same brand business with two different locations are paired.
>
> Transaction Record: *COLES 4836* (grocery store)
> ↪ Possible Merchant: Coles (same grocery store chain but at different location)

> **Completely Wrong**
> - This option is used for obviously mismatched pairs with no child/parent or brand associations.
> - Select 'Cannot Verify' instead for a pair that may or may not be a mismatch but research does not provide enough evidence to verify the mismatch.

[NOTE: "Coles" in the special-case box is blue but not italic, unlike the other Possible Merchant names. The rest of the page is blank.]

### Page 7: 3. Task

**Rating Steps**

**① Does the Transaction Record match the Possible Merchant?**
Determine if the transaction took place at the Possible Merchant based on the Transaction Record, the Possible Merchant name and the category. 2nd question appears when answered No in this question.

| Answer | Description |
|---|---|
| **Yes** | • Transaction Record matches the Possible Merchant. |
| **No** | • Transaction Record does not match the Possible Merchant. |
| **Cannot Verify** | • Transaction Record or Possible Merchant is too ambiguous to determine what it is or is incomprehensible.<br>• Transaction Record and Possible Merchant have similarities but research does not yield enough evidence to confirm the match between them.<br>• Both Transaction Record and Possible Merchant are the same brand/chain/franchise stores (i.e. Starbucks) but the locations are unverifiable to confirm the match. **[shown in RED in the PDF, probably marking a V2.3 change]** |

**② Select the fail type:**
If the Transaction Record and the Possible Merchant do not match, select the type of failure.

| Fail type | Description |
|---|---|
| **Child → Parent** | • Transaction Record is a Child and paired with its Parent. |
| **Child → Child** | • Transaction Record is a Child and paired with another Child which has the same Parent.<br>• Both Transaction Record and Possible Merchant are the same chain/franchise stores (i.e. Starbucks) but they are at two different locations. |
| **Parent → Child** | • Transaction Record is a Parent and paired with its Child. |
| **Completely wrong** | • Transaction Record clearly does not match the Possible Merchant at all.<br>• This option is used for verified mismatched pairs with no brand or parent/child associations or similarities.<br>• Select '*Cannot Verify*' instead if research does not provide enough evidence to identify the Transaction Record and/or Possible Merchant. |

[NOTE: Answer labels are in blue. The first Cannot Verify bullet marker is blue and the other markers are black, a small formatting glitch. "i.e." is used where "e.g." is meant. The options are written "Completely wrong" here and "Completely Wrong" in 6.1.]

### Page 8: 4. Examples - Matching Merchant (Yes); 4.1

Please note the pin graphics in the examples look different from the ones in the actual testing UI.

**4.1. Matching Merchant (Yes)**

| Field | Value |
|---|---|
| **Transaction Record** | **SQUARE *SQ *SOUVL** |
| Industry Category | Restaurants |
| City | 758 Valencia |
| State | CA |
| Coordinates | 37.76087,-122.42156 |
| **Possible Merchant** | **Souvla** |
| Industry Category | Restaurants |
| Coordinates | 37.76082,-122.42173 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | Transaction Record and the Possible Merchant match. |

[NOTE: "City" holds a street address ("758 Valencia"). This shows that the TR's City field can hold other data.]

[IMAGE: old-style map with a large red/orange teardrop TR pin in the middle of a street, under a black popup "SQUARE *SQ *SOUVL" / "Lat, Lng 37.760867,-122.421564". A purple PM pin is down and to the left. Basemap POIs: Mission Cheese, Dandelion Chocolate, Tacolicious, Mosto, "Appliance" (cut off). The basemap does not show a Souvla label. There are 2 tool icons at top right. The popup coordinates are rounded differently from the table (37.760867 vs 37.76087).]

### Page 9: 4.2

**4.2. Matching Merchant (Yes)**

| Field | Value |
|---|---|
| **Transaction Record** | **H MART CATONSVILLE** |
| Industry Category | Grocery |
| City | Castonsville |
| State | MD |
| Coordinates | 39.282463, -76.754612 |
| **Possible Merchant** | **H Mart** |
| Industry Category | Grocery |
| Coordinates | 39.282404, -76.755423 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | H Mart (Possible Merchant) is a good match to this Transaction Record. 'CATONSVILLE' in Transaction Record is a location indicator. |

[NOTE: "Castonsville" in the City row is a typo for Catonsville.]

[IMAGE: red TR pin to the right, near a road, with popup "H MART CATONSVILLE / Lat, Lng 39.282463, -76.754612". A purple PM pin is to the left. The basemap shows an orange "H Mart" store icon above and to the right of the PM pin, plus Beseto Asian Food Court, Booddumak, Manna Rang, 40 West Barber & Style Shop, "The Grape…" (cut off). The PM pin is close to the real H Mart; the TR pin is about 70 m east.]

### Page 10: 4.3

**4.3. Matching Merchant (Yes)**

| Field | Value |
|---|---|
| **Transaction Record** | **EUREST-43231** |
| Industry Category | Dining |
| City | not available |
| State | not available |
| Coordinates | 45.489313, -73.674658 |
| **Possible Merchant** | **EUREST** |
| Industry Category | eventservices.catering |
| Coordinates | 45.488887, -73.674501 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | EUREST (Possible Merchant) matches this Transaction Record. Eurest is a foodservice company that provides cafeteria, catering and vending services. In this case, it is likely Eurest provides foodservice in a corporation. |

[IMAGE: popup "EUREST-43231 / Lat, Lng 45.489313,-73.674658" over a red TR pin on a large building. A purple PM pin is just below it, inside the same building. The basemap labels the building "Pharmascience". Nearby: Alouette, Quality Goods Imd Inc, Ad N Art, "Av Royalmount". So the context is a corporate building with Eurest as the in-house cafeteria operator. Under the current Section 6 this is a contained POI, but here it is rated Yes because the PM is Eurest itself, not the building.]

### Page 11: 4.4

**4.4. Matching Merchant (Yes)**

| Field | Value |
|---|---|
| **Transaction Record** | **HABANEROS MEXICAN GRIL** |
| Industry Category | Restaurant |
| City | San Diego |
| State | CA |
| Coordinates | 32.906770, -117.171494 |
| **Possible Merchant** | **Habañeros Mexican Food** |
| Industry Category | Restaurant |
| Coordinates | 32.906625, -117.171497 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | Habañeros Mexican Food (Possible Merchant) is a good match. Correct merchant name should be Habañeros Mexican Grill, but the name variation should not affect the rating. |

[IMAGE: the red TR pin and purple PM pin almost touch, right above the basemap POI "Habañeros Mexican Food" (orange restaurant icon). Popup "HABANEROS MEXICAN GRIL / Lat, Lng 32.906770, -117.171494". Nearby: Urbane Cafe, KFC.]

### Page 12: 4.5

**4.5. Matching Merchant (Yes - inaccurate pin location)**

| Field | Value |
|---|---|
| **Transaction Record** | **SQUARE *SQ *A2CAFE** |
| Industry Category | Coffee and Tea |
| City | San Francisco |
| State | CA |
| Coordinates | 37.767474, -122.399647 |
| **Possible Merchant** | **A2 Cafe** |
| Industry Category | Coffee and Tea |
| Coordinates | 37.769915, -122.404381 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | Possible Merchant, A2 Cafe, matches the Transaction Record. Possible Merchant pin location is inaccurate but this should not affect the rating. 'SQUARE *SQ' in the Transaction Record indicates this business used the payment processing service company, Square Inc. |

[IMAGE: a wider street map of SoMa / Potrero, San Francisco (Hooper St, Irwin St, Eighth St, Seventh St, Hubbell St, Henry Adams St, De Haro St, Carolina St, Mission Bay Dr, I-280). The red pin is at Hooper / Irwin St. The purple PM pin is far to the upper left, at the "San Francisco Design Center - Showplace" label, about 500 m away. Other POIs: Dumpling Time, Skool, The Galleria, Design Within Reach, Oda, Boba Guys. QUIRK: the popup title says "A2 Cafe" (the PM name), but its Lat/Lng is 37.767474, -122.399647, which are the TR coordinates, and it sits over the red pin. The comment says the *Possible Merchant* pin is the inaccurate one. The image suggests the red pin is at the real A2 Cafe location, but the guideline does not say so.]

### Page 13: 4.6

**4.6. Matching Merchant (Yes - not obvious)**

| Field | Value |
|---|---|
| **Transaction Record** | **DUKE PERK** |
| Industry Category | RESTAURANT |
| City | null |
| State | null |
| Coordinates | 36.00220964237453,-78.93828275649827 |
| **Possible Merchant** | **Saladelia @ The Perk** |
| Industry Category | restaurants.cafes |
| Address | 413 Chapel Dr Durham, NC 27708 United States |
| Coordinates | 36.00224899716901,-78.93828540850764 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | 'Saladelia @ The Perk' is a cafe located at Perkins library in Duke University. Although the Transaction Record 'DUKE PERK' only partially matches the Possible Merchant name, this is considered a good match as the category matches and 'Saladelia @ The Perk' is the only cafe at Perkins library. |

[IMAGE: new-style Apple map. There are no separate TR/PM pins; instead one red cluster pin with the number "2" is labelled ", DUKE PERK +1 more". The TR and PM pins overlap and merge into a cluster. Nearby: Perkins Library, Duke University - Languages Building, Duke Divinity Library. This shows that overlapping pins appear as a numbered cluster.]

### Page 14: 4.7

**4.7. Matching Merchant (Yes - Fuel station/Category mismatch)**

| Field | Value |
|---|---|
| **Transaction Record** | **QT 912 INSIDE** |
| Industry Category | FUEL |
| City | null |
| State | null |
| Coordinates | 33.23070110058029,-97.1755749373442 |
| **Possible Merchant** | **QuikTrip** |
| Industry Category | food.convenience |
| Address | 3113 W University Dr Denton, TX 76207 United States |
| Coordinates | 33.22924236835523,-97.17615365982056 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | QT = QuickTrip. Research confirms QuickTrip store #912 exists at the Possible Merchant pin location. Fuel stations usually have stores and this combination is considered a single unit rather than a parent/child association. Thus this pair is considered a good match and the category difference (FUEL vs food.convenience) can be disregarded. |

[NOTE: "QuickTrip" in the comment is misspelled; the brand is QuikTrip, as in the PM name.]

[IMAGE: the red **TR** pin labelled ", QT 912 INSIDE" is north of W University Dr (US 380). The blue **PM** pin labelled "QuikTrip" is south of the road, about 170 m away, on the actual QuikTrip lot. Also visible: I-35 and its frontage/service roads, Westgate Veterinary Hospital, North Texas Tarp & Awning, Golden Express, Cracker Barrel Old Country Store, Subway, Texas OnSite CPR, Braum's Ice Cream & Dairy Stores. This shows that the TR pin can be across a highway from the true store and the rating is still Yes.]

### Page 15: 4.8

**4.8. Matching Merchant (Yes - Franchise name)**

| Field | Value |
|---|---|
| **Transaction Record** | **EXXON GLEN BURNIE GAS AND** |
| Industry Category | FUEL |
| City | null |
| State | null |
| Coordinates | 39.192853459064196,-76.61313782802603 |
| **Possible Merchant** | **Exxon** |
| Industry Category | auto.servicestations.gasstations |
| Address | 6701 Governor Ritchie Hwy Glen Burnie, MD 21061 United States |
| Coordinates | 39.19331,-76.612918 |
| ① Transaction match | Yes |
| ② Fail type | n/a |
| Comments | 'EXXON GLEN BURNIE GAS AND' is likely to be part of the franchise business name. This pair is considered a good match. |

[IMAGE: the blue **PM** pin "Exxon" is at the top. The red **TR** pin ", EXXON GLEN BURNIE GAS AND" is about 50 m south, east of Governor Ritchie Hwy. Also visible: Wells Fargo, SunTrust, Ledo Pizza, a parking "P", and "…greens" (Walgreens, cut off).]

### Page 16: 5. Examples - Non-matching Merchant (Parent/Child cases); 5.1

**5.1. No (Child → Parent)**

| Field | Value |
|---|---|
| **Transaction Record** | **HAPPY HOLLOW FOOD & BE** |
| Industry Category | Restaurant |
| City | San Jose |
| State | CA |
| Coordinates | 37.325241, -121.861802 |
| **Possible Merchant** | **Happy Hollow Park & Zoo** |
| Industry Category | Zoo |
| Coordinates | 37.325554, -121.862593 |
| ① Transaction match | No |
| ② Fail type | Child → Parent |
| Comments | This is a restaurant transaction at Happy Hollow Park & Zoo. Restaurant transaction (Child) is paired with the Zoo (Parent). |

[IMAGE: popup "HAPPY HOLLOW FOOD & BE / Lat, Lng 37.325241, -121.861802". The red TR pin and purple PM pin sit side by side over the green "Happy Hollow Park & Zoo" basemap POI (elephant icon) in a park. Streets: Bellhurst Ave, Roberts Ave, Vintage Way, Saraband Way, Lucretia.]

### Page 17: 5.2

**5.2. No (Child → Parent)**

| Field | Value |
|---|---|
| **Transaction Record** | **CAMDEN MARKET** |
| Industry Category | SUPERMARKETS |
| City | null |
| State | null |
| Coordinates | 27.767363651217394,-82.63691998710866 |
| **Possible Merchant** | **Camden Pier District** |
| Industry Category | realestate.apartments |
| Address | 330 Third St S Saint Petersburg, FL 33701 United States |
| Coordinates | 27.767449410593876,-82.63647258281708 |
| ① Transaction match | No |
| ② Fail type | Child → Parent |
| Comments | Camden Pier District (apartment building) website lists CAMDEN MARKET as one of their onsite amenities. Thus Transaction Record has a child relation ship to the Possible Merchant (parent). |

[NOTE: "relation ship" is a typo for "relationship".]

[IMAGE: the red **TR** pin ", CAMDEN MARKET" is on the west side, next to a north-south street (the label is cut off: "…t S", i.e. Third St S). The blue **PM** pin "Camden Pier District" is about 45 m east, on a large building. Also visible: Charles Ct S, Fourth Ave S, ChargePoint, "Suttell R Kirk, DDS", "Sushi" (cut off).]

### Page 18: 5.3

**5.3. No (Child → Child - same brand)**

| Field | Value |
|---|---|
| **Transaction Record** | **walmart vision center** |
| Industry Category | Medical |
| City | Peachtree City |
| State | GA |
| Coordinates | 33.401096, -84.600078 |
| **Possible Merchant** | **Walmart Pharmacy** |
| Industry Category | Pharmacy |
| Coordinates | 33.401226, -84.599962 |
| ① Transaction match | No |
| ② Fail type | Child → Child |
| Comments | Transaction Record (walmart vision center) and Possible Merchant (Walmart pharmacy) have a brand relationship and are located within Walmart. They both have child associations to Walmart (parent). |

[IMAGE: popup "walmart vision center / Lat, Lng 33.401096, -84.600078". The red TR pin and purple PM pin are close together. The basemap shows "Walmart Supercenter" below them, plus Regal Nails, Redbox, SmartStyle.]

### Page 19: 5.4

**5.4. No (Child → Child - same brand but wrong store)**

| Field | Value |
|---|---|
| **Transaction Record** | **COLES 4836** |
| Industry Category | RETAIL |
| City | *(blank)* |
| State | *(blank)* |
| Coordinates | -33.651298, 115.342743 |
| **Possible Merchant** | **Coles** |
| Industry Category | food.grocery |
| Coordinates | -33.650271, 115.346543 |
| ① Transaction match | No |
| ② Fail type | Child → Child |
| Comments | #4836' in Transaction Record indicates the store location. This pair may appear to be a good match, but research reveals these are two different Coles stores. Another Coles store does exists at the Possible Merchant pin location. Thus, this Possible Merchant is incorrectly matched. As the brand matches, Child → Child should be selected. |

[NOTE: The comment is missing its opening quote ("#4836'") and has a grammar error ("does exists").]

[IMAGE: Busselton, Western Australia. Popup "COLES 4836 / Lat, Lng -33.651298,115.342743" over the red TR pin, west of the main road. The purple PM pin is about 370 m east, near Cammilleri St / Prince St. Also visible: Geographe Bay Rd, Marine Terrace, Signal Park, Churchill Park Trotting Track and Oval, Morrison St, Thomas St, Gale St, West St, Albert St, Bussell Hwy, Peel Terrace, Brown St, Fairbairn, The Good Egg.]

### Page 20: 5.5

**5.5. No (Child → Child - same brand but wrong store)**

| Field | Value |
|---|---|
| **Transaction Record** | **LAWSON** |
| Industry Category | SUPERMARKETS |
| City | *(blank)* |
| State | *(blank)* |
| Coordinates | 35.703303, 139.771817 |
| **Possible Merchant** | **ローソン上野五丁目店** (*Lawson Ueno 5chome store*) |
| Industry Category | food.convenience |
| Coordinates | 35.704815, 139.774345 |
| ① Transaction match | No |
| ② Fail type | Child → Child |
| Comments | Lawson is a large convenience store chain, and it is common to have multiple Lawson stores in close proximity. Research confirms two different Lawson stores are indicated by the Transaction Record and the Possible Merchant. Rated Child → Child as the brand matches. |

[IMAGE: Tokyo (Ueno / Kanda area). Popup "LAWSON / Lat, Lng 35.703303,139.771817" over the red TR pin, near the intersection signs 外神田五丁目 (Sotokanda 5-chome) and 妻恋坂. The purple PM pin is about 280 m to the north-east, near "Diamond Avenue", the 上野三丁目 sign, and "Moko Tanmen Nakamoto". Also visible: 三組坂上, 三組坂下, HOTEL Linden, Tohto Bunkyo Hospital, クラーク記念国際高等学校 秋葉原ITキャンパス, 2k540 アキ・オカ アルチザン, Ruby Street, 神田明神下 (and the place-name 嘉川, partly cut off), a green rail line and route shield "4".]

### Page 21: 5.6

**5.6. No (Parent → Child - store within a store, no brand association)**

| Field | Value |
|---|---|
| **Transaction Record** | **macys oakridge** |
| Industry Category | Department Store |
| City | San Jose |
| State | CA |
| Coordinates | 37.253297, -121.83793 |
| **Possible Merchant** | **Sunglass Hut at Macy's** |
| Industry Category | Eyewear |
| Coordinates | 37.253372, -121.862786 |
| ① Transaction match | No |
| ② Fail type | Parent → Child |
| Comments | Sunglass Hut at Macy's (Possible Merchant) is located within Macy's Oakridge (Transaction Record) but it is not a good match. 'macys oakridge' is considered a parent and 'Sunglass Hut at Macy's' is considered a child in this case. |

[IMAGE: popup "macys oakridge / Lat, Lng 37.253297, -121.863793". The red TR pin and purple PM pin are a few metres apart inside one building. The basemap shows a "Macy's" POI below them. QUIRK: the table says TR longitude -121.83793, but the map popup says -121.863793. The table value is missing a digit; -121.83793 would be about 2.2 km east of the PM.]

### Page 22: 6. Examples - Non-matching Merchant (No); 6.1

**6.1. No (Completely Wrong)**

| Field | Value |
|---|---|
| **Transaction Record** | **nyctaxi5p51** |
| Industry Category | Transportation |
| City | Long Island City |
| State | NY |
| Coordinates | 40.704810,-74.011532 |
| **Possible Merchant** | **Ocean Pacific Interiors** |
| Industry Category | *(blank)* |
| Coordinates | 40.704756, -74.011711 |
| ① Transaction match | No |
| ② Fail type | Completely Wrong |
| Comments | Transaction Record indicates this is a taxi transaction. Possible Merchant does not match the Transaction Record at all. |

[IMAGE: Lower Manhattan (Beaver St, Marketfield St). Popup "nyctaxi5p51 / Lat, Lng 40.704810, -74.011532" over the red TR pin on a street. The purple PM pin is next to the "Lynch Foundation" POI. Also visible: Transcendental Meditation, UBS, Western Union, Lava Trading, an ATM, FedEx Office Print & Ship (cut off), "…ne Reade" (Duane Reade, cut off), "The Moth…" (cut off). QUIRK: City says Long Island City, but the coordinates are in Lower Manhattan, so the City field is unreliable.]

### Page 23: 7. Examples - Cannot Verify; 7.1

**7.1. Cannot Verify (Similar but insufficient evidence)**

| Field | Value |
|---|---|
| **Transaction Record** | **ROY NOMINEES PTY LTD** |
| Industry Category | *(blank)* |
| City | *(blank)* |
| State | *(blank)* |
| Coordinates | -37.914778, 144.994921 |
| **Possible Merchant** | **Jaroia Nominees** |
| Industry Category | professional |
| Address | *(blank)* |
| Coordinates | -37.914750, 144.995570 |
| ① Transaction match | Cannot Verify |
| ② Fail type | n/a |
| Comments | Transaction Record and Possible Merchant have the similarity and this could be a match, however research does not provide much information to confirm the match. Case like this should be rated Cannot Verify. |

[IMAGE: Brighton, Melbourne. Popup "ROY NOMINEES PTY LTD / Lat, Lng -37.914778,144.994921" above a tiny red dot (the TR, drawn as a dot, not a pin). The purple PM pin is about 60 m east and shows a "!"-type glyph. Also visible: Specsavers Optometrists, Halloway Diamonds (Brighton), Date Scribe Australia, Mecca, Bakery, Isolect, Church Street, Lifestyle Smiles Dental Clinic, Katherine Cross, Sheahan John MDR, Brighton Medical Clinic, Westpac, Heaven Salons, Tangele Fine Foods, a roundabout, "Carpenter St". The names share only the word "Nominees".]

### Page 24: 7.2

**7.2. Cannot Verify (Similar but insufficient evidence)**

| Field | Value |
|---|---|
| **Transaction Record** | **SQ *HSC-3 GEEDUNK** |
| Industry Category | Charitable and Social Service Organizations - Fundraising |
| City | *(blank)* |
| State | *(blank)* |
| Coordinates | 32.713958, -117.200388 |
| **Possible Merchant** | **HSC-3 - Supermarket** |
| Industry Category | food.grocery |
| Address | *(blank)* |
| Coordinates | 32.713148, -117.200958 |
| ① Transaction match | Cannot Verify |
| ② Fail type | n/a |
| Comments | Transaction Record and Possible Merchant have the similarity and this could be a match, however research does not provide much information to confirm the match. Case like this should be rated Cannot Verify. |

[NOTE: The comment is word-for-word the same as 7.1.]

[IMAGE: popup "SQ *HSC-3 GEEDUNK / Lat, Lng 32.713958,-117.200388" over a small red dot at the water's edge. The purple PM pin is about 100 m south-west, inside a large grey area (San Diego naval base). There is shoreline and water to the north, a road labelled "…oway Rd" (cut off), and a sports track to the east. There are no named POIs. "Geedunk" is a US Navy word for a snack bar, and HSC-3 is a Navy helicopter squadron; the guideline does not explain either.]

### Page 25: 7.3

**7.3. Cannot Verify (same brand with unknown store location)** **[the heading text is highlighted in red/orange in the PDF, probably marking a V2.3 change]**

| Field | Value |
|---|---|
| **Transaction Record** | **starbucks store 0837** |
| Industry Category | Restaurants |
| City | Orange Park |
| State | FL |
| Coordinates | null |
| **Possible Merchant** | **Starbucks** |
| Industry Category | food.coffee |
| Address | 1544 County Road 220 Unit 100 Fleming Island, FL 32003 United States |
| Coordinates | 30.102843710304224,-81.71113193035126 |
| ① Transaction match | Cannot Verify |
| ② Fail type | n/a |
| Comments | Transaction Record indicates a possible store number '0837', however research doesn't yield enough evidence to verify its location and the match between Transaction Record and Possible Merchant.<br><br>Note: Transaction Record (TR) pin is completely away from Orange Park FL but it should not affect the rating. |

[IMAGE: a zoomed-out map of the Atlantic. The blue **PM** pin "Starbucks" is in north-east Florida. The red **TR** pin "starbucks store 0837 , Starbucks" is in the Gulf of Guinea off West Africa, near 0°, 0°, below Lagos. Countries visible: United States, Mexico, Cuba, Dominican Republic, Honduras, Nicaragua, Panama, Venezuela, Colombia, Guyana, Ecuador, Morocco, Algeria, Western Sahara, Mauritania, Mali, Senegal, Burkina Faso, Togo, Côte d'Ivoire, Nigeria, Tunisia. This shows what happens when TR coordinates are null: the pin is drawn at about 0,0 ("Null Island"). The TR pin label also carries a merged ", Starbucks", which suggests that in the new-style UI the PM label is added when pins share a spot.]

### Page 26: End

*** End of Guidelines ***

### PDF numbering quirks and typos (summary)

- The ligature loss in the text layer (di erent, con rm, insu cient, a ect, co ee, Paci c, veri ed) is a text-layer artefact, not an error in the guideline.
- Typos: "Castonsville" (4.2 City), "QuickTrip" (4.7 comment; brand is QuikTrip), "relation ship" (5.2), "does exists" and a missing opening quote ("#4836'") (5.4), "isalnd" (2.1 example, a real TR string), "i.e." for "e.g." (Section 3).
- 5.6 table longitude -121.83793 does not match the map popup -121.863793.
- 4.5 map popup title is "A2 Cafe" with the TR's coordinates.
- 6.1 City "Long Island City" does not match coordinates in Lower Manhattan.
- 2.4 intro writes "Target → Starbucks" but uses that pair as Child → Parent.
- The contents list puts "Please note the pin graphics…" as if it were a numbered entry.
- Fail-type label case differs: "Completely wrong" (Section 3) vs "Completely Wrong" (6.1).
- Pin descriptions differ: Section 2.3 says red TR / blue PM, but the examples use a red/orange TR teardrop and a purple PM pin (old style), and 4.7, 4.8, 5.2 and 7.3 use the new labelled TR/PM pins. The PDF admits the pin graphics differ from the live UI.
- Red-highlighted text (the third Cannot Verify bullet in Section 3, and the 7.3 heading) is the visible V2.3 change marking.

---

## File 3/4 task screens

Both files are image-only screenshots of the same task, Request ID **730584540**. File 4's PDF says it uses Helvetica fonts, but `pdftotext` returns no text. Both were rendered at 90 dpi in 760-px slices and read in full.

### File 3: `matched transaction try rating.pdf` (guideline panel collapsed)

**Left sidebar** (dark): a panel-toggle icon at the top, then home, clock (history), document (active, blue), and "!" (report) icons. Lower down is a round avatar "AA".

**Header**
- Task Type: **Matched Transactions** (the text is highlighted grey, as if selected with the mouse)
- Estimated Rating Time: **5 minutes**
- Buttons (top right): **Rating Guidelines** (blue), **Release Survey** (grey), **Submit Rating and Pause** (green), **Submit Rating** (green)
- Request ID: **730584540**

**Collapsible guideline panel**: a grey bar "▸ TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)" with a right-pointing triangle (collapsed).

**Page title**: **Unmatched Transactions**

**Map** (left half)
- A **Show All** button (blue outline) above the map's top-right corner.
- "Standard ▾" map-type menu at top left. **4 tool icons** at top right: pin, ruler, polygon/flag, binoculars.
- A red **TR** pin labelled "great hollands / off licenc" in the middle right.
- A blue pin numbered **1** labelled "Great Hollands / Off Licence" to the west, about 60 m away. It is a numbered pin, not "PM".
- Basemap POIs: "…Academy" (cut off, top), EV Fast Charging Station, CrossFit Bracknell, The Willows and Maples family hub, Kids Parties, Anne Maries Bakery, The William Twigg, R&M Windows & Conservatories, Sultan Balti House, Great Hollands Mot & Service Centre, Londis, Classic & Modern Engine Services, Post Office, a parking "P", two grey unlabelled POI icons, a blue bus-stop icon "…at Hollands Square" (cut off; likely Great Hollands Square).
- Coordinate/zoom box at the bottom left: **51.399375,-0.770387 : 18.67**

**Transaction Record block** (right half)
- **Transaction Record: great hollands off licenc** (red heading; the name is bold)
- • Category: SUPERMARKETS
  - ◦ **MCC Code** (blue link) : -1
- • City: *(blank)*
- • State: *(blank)*
- • Coordinates: 51.39933243719916,-0.7699526787143313

[NOTE: The MCC Code link's target cannot be seen in a screenshot. [UNREADABLE: link URL not captured]. MCC -1 means no code was supplied.]

**Possible POI block**
- **Possible POI 1: Great Hollands Off Licence** (large blue heading)
- • Category: shopping.food_mart.beverage_store.liquor_store
- • Address: 10 Great Hollands Square Bracknell, England RG12 8UX
- • Coordinates: 51.3994174,-0.7708211
- • Website: *(blank)*
- • Alternative names: ["Gran Holanda Sin Licencia"]

[NOTE: Only one Possible POI is shown in this task. The alternative name is a machine translation into Spanish, shown as a raw JSON array.]

**Question 1** (bold):
**Which Possible POI is associated with the Transaction Record "great hollands off licenc"**
- ○ 1: Great Hollands Off Licence
- ○ None of the above
- ○ Cannot verify

[NOTE: There is no question mark. The live UI writes "Cannot verify" with a lower-case v; the guideline writes "Cannot Verify".]

**Question 2** (normal weight):
Are any of the possible POIs duplicates of each other? (see inline guideline for examples)
- ○ Yes
- ○ No

[NOTE: This question is shown even when there is only one Possible POI.]

**Comments**: a label "Comments" and an empty resizable textarea.

**Footer** (bottom right): **Release Survey**, **Submit Rating and Pause**, **Submit Rating**. There is no Rating Guidelines button in the footer.

### File 4: `TryRating-12-15-2026_03_23_PM.pdf` (guideline panel expanded)

The header, sidebar, Request ID and buttons are the same as File 3. Task Type "Matched Transactions" is not highlighted here.

**Guideline panel**: "▾ TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)" with a down-pointing triangle (expanded). The label still says "CLICK HERE TO SHOW" when open. The panel is a scroll box with its own scrollbar (▲ at the top, ▼ at the bottom, thumb near the top), so only the start of the guideline shows without scrolling:

- **1. Introduction**: the same text as page.html Section 1 ("Welcome to Transactions - Unmatched POI rating. …"), Notes, and both bullets.
- **2. Transaction Records and Possible POIs**: the "Transaction Records" sub-heading, the paragraph, "Transaction Records may display:", the 4 bullets (including the SQ*/TST*/OPS* line), and the **Examples** table with all 5 rows: TST*MAGNOLIA BAKERY - / WAWA 840 / ST FRANCIS VETERINARY CLI / DUNKIN #343382; O'REILLY 1271 / MONTS MART CITGO / MIA AUBONPAIN TRM D44 / Speedway 43585; FOOD LION / RALPHS #0210 / TEXAS BB RETAIL / TRADER JOE S #576; SHELL/SHELL / 63005 6164 SPEEDWAY / CHICK-FIL-A / RENAISSANCE HOTELS F/B; TARGET T-1784 / BATH AND BODY WORKS 4840 / CVS/PHARMACY #07529 / COSTCO WHSE #1679.
- The screenshot cuts off there; the rest of the guideline is inside the scroll box and not shown. The visible text matches page.html word for word, so page.html is the same version as the live panel.

Below the panel are the same task elements as File 3: **Unmatched Transactions**, Show All, the map (same pins, labels and coordinate box 51.399375,-0.770387 : 18.67), the Transaction Record block (great hollands off licenc; SUPERMARKETS; MCC Code : -1; City/State blank; 51.39933243719916,-0.7699526787143313), **Possible POI 1: Great Hollands Off Licence** with the same 5 bullets, the same two questions and options, Comments, and the footer buttons.

---

## Differences between the 2022 PDF and the current inline guideline

Each item quotes both sides. "PDF" = 2022 V2.3. "Inline" = page.html / live panel.

### Task framing and terminology
1. **Task name.** PDF: "Welcome to Transactions - Matched Transactions project!" Inline: "Welcome to Transactions - Unmatched POI rating." The screen title is "Unmatched Transactions"; the Task Type is still "Matched Transactions".
2. **Number of candidates.** PDF: "a credit card Transaction Record and a Possible Merchant". Inline: "a set of several Possible POIs … confirm the match between the Transaction Record and one POI". The live task showed only 1 POI.
3. **Searching for the correct POI (added).** Inline: "In some cases, the Transaction Record may not match to any of the Possible POIs and it will be necessary to search for the correct one." The PDF has nothing like this. The inline guideline also never says what to do with the POI once you find it; the only options are 1–3 / None / Cannot verify.
4. **"Possible Merchant" renamed "Possible POI".** The inline guideline still says "selected Possible Merchant" once (Section 3 note), and Example 18 says "Proposed POI". Inline definition: "Possible POIs are mostly the names of stores or corporations that are associated with the Transaction Records." PDF definition: "Possible Merchants are where the credit card transactions … possibly took place" and they "usually accompany categories, location information, website links and alternative names". The inline guideline does not describe the POI fields at all.
5. **Notes (added).** Inline: "The Transaction Record and the Possible POI may not indicate an obvious match." and "Research is required if the Transaction Record is ambiguous to identify the merchant." The PDF has no notes section; it covers research inside its Cannot Verify rules.

### Answer options
6. **Question 1 changed.** PDF ①: "Does the Transaction Record match the Possible Merchant?" with Yes / No / Cannot Verify. Inline: "Which Possible POI is associated with the Transaction Record?" with **1 - 3** / **None of the above** / **Cannot Verify**. Live: "Which Possible POI is associated with the Transaction Record "…"" with "1: <name>", "None of the above", "Cannot verify".
7. **Best-match rule (added).** Inline: "If more than one Possible POI is a match, select the best match." Not in the PDF.
8. **Fail types (dropped).** PDF ②: "Select the fail type": Child → Parent, Child → Child, Parent → Child, Completely wrong ("2nd question appears when answered No"). Inline: there is no fail-type question. The live 2nd question is a duplicates question. All four fail types collapse into "not this POI" (choose another POI or None of the above).
9. **Duplicates question (added).** Live: "Are any of the possible POIs duplicates of each other? (see inline guideline for examples)" Yes/No. Inline Section 5 defines duplicates. The PDF has nothing on duplicates.
10. **"Yes"/"No" survive only as example labels.** Inline Section 4: "When the rating is "Yes", … the corresponding number should be selected"; "When the rating is "No", … (select either a different Possible POI or None Of The Above or Cannot Verify)".

### Cannot Verify cases
11. **Ambiguity.** PDF: "Transaction Record **or Possible Merchant** is too ambiguous to determine what it is or is incomprehensible." Inline: "Transaction Record is too ambiguous to determine what it is." An ambiguous POI and "incomprehensible" were dropped.
12. **"Similar but insufficient evidence" (dropped as a written rule).** PDF: "Transaction Record and Possible Merchant have similarities but research does not yield enough evidence to confirm the match between them." (7.1, 7.2). Inline: no such bullet. Only Example 13 (taxi, "not specific enough … multiple taxi services") carries the idea.
13. **Same brand, location unverifiable (dropped).** PDF (in red): "Both Transaction Record and Possible Merchant are the same brand/chain/franchise stores (i.e. Starbucks) but the locations are unverifiable to confirm the match." (7.3 starbucks store 0837 → Cannot Verify). Inline: no such rule. The inline examples instead rate chain matches Yes based on TR coordinates or a researched store number (Examples 5–9, 12, 14, 15).
14. **No POI displayed (added).** Inline: "No Possible POI suggestion is displayed." → Cannot Verify (Example 3). Not in the PDF.
15. **Bare address TR (added).** Inline Example 4a: "151 MAIN ST" against McDonalds with no POI address → Cannot Verify. Example 4b: the same TR against McDonalds at 151 Main Street → Yes "If there are no other fast food restaurants nearby". Not in the PDF.
16. **Cannot Verify vs Completely Wrong (dropped).** PDF: "Select 'Cannot Verify' instead if research does not provide enough evidence to identify the Transaction Record and/or Possible Merchant." The inline guideline has no equivalent, because there is no fail type.

### Same chain, different branch
17. **PDF:** a same-brand store at a different location is a mismatch, rated No + "Child → Child (special case)": "Both Transaction Record and Possible Merchant are the same chain/franchise stores (i.e. Starbucks) but they are at two different locations." (5.4 COLES 4836, 5.5 LAWSON). **Inline:** there is no written rule for rating a wrong branch. The examples simply check location: Examples 5–9, 12, 14 and 15 name a researched address for the store number and rate Yes. By implication a wrong branch is "No" (pick another POI or None of the above), but the inline guideline never says so.
18. **Conflict in the inline duplicates rule.** Inline Section 5, pair F: two Circle K convenience stores at *different addresses* (1501 E Amador Ave vs 1401 E Lohman Ave) are "Yes" duplicates: "Same-chain candidates are duplicates when the name and category match, regardless of address." This contradicts the Section 5 definition ("represent the *same place*", "similar … addresses, lat/lng") and contradicts the PDF's view that two branches are two different stores. It also means that if two branches of one chain are offered, the rater must answer duplicates = Yes even though only one branch can be the TR's store.

### Fuel station / store handling
19. **PDF 4.7:** "Fuel stations usually have stores and this combination is considered a single unit rather than a parent/child association. Thus this pair is considered a good match and the category difference (FUEL vs food.convenience) can be disregarded." (QT 912 INSIDE, FUEL → QuikTrip, food.convenience = **Yes**). **Inline Example 5b:** "CIRCLE K 09665", FUEL → Circle K, shopping.food_mart.convenience_store = **No**: "At the same Circle K location, the fuel pumps and the convenience store are distinct POIs … Select a Circle K gas-station POI if one is available; otherwise None of the Above." Inline Section 5 pair C agrees: "one represents an indoor convenience store while the other represents the outdoor gas pumps", not duplicates. **This is a direct reversal.**
20. **Inline Example 5** (WAWA 840, FUEL → Wawa Fuel, gas_station = Yes) and Example 17 (MONTS MART CITGO, FUEL → CITGO, gas_station = Yes, "represents the fuel brand"). So the inline rule is: a FUEL TR matches the gas-station POI, not the convenience-store POI.
21. **Inline Example 10** (COLES 0854, SUPERMARKETS → Coles Express, petrol/convenience = No). The same brand group with a different business line is a mismatch. In the PDF this would have been Child → Child or Completely Wrong; the PDF does not cover it directly.

### Parent/child vs contained/containing
22. **PDF Section 2.4:** "Business or service located within a business or facility is considered a child." Three directional fail types, with brand associations ("Safeway Pharmacy → Safeway") and without ("Target → Starbucks"). **Inline Section 6:** "We call the inner POI contained and the outer POI containing … the contained and containing POIs are *different*. A Transaction Record refers to one or the other, never both." There is no direction label and no brand distinction; any contained↔containing pairing is simply "not a match". The outcome is the same (PDF No, inline not a match), but the label set is gone.
23. **Child ↔ child of the same parent.** PDF 5.3: walmart vision center → Walmart Pharmacy = No, Child → Child. Inline: not covered. Section 6 covers only inner↔outer. Two sibling tenants are not mentioned; the general rule (different POI → not a match) still applies.
24. **Corporate cafeteria.** PDF 4.3: EUREST-43231 → EUREST (the caterer, inside a corporate building) = Yes. Inline Example 18: BA ADOBENT 7 (Adobe cafeteria) → Adobe Founders Tower (building) = No; "Select a different Possible POI, or None of the Above." These are consistent: matching the operator is fine, matching the building is not.

### Pins and coordinates
25. **PDF Section 2.3:** "Pins indicate the Transaction Record (red) and the Possible Merchant location (blue)… The pin locations (especially for the Transaction Record) may be imprecise… Inaccurate pin locations should not affect ratings." Examples 4.5 and 7.3 repeat this. **Inline:** no pin section and no statement that pins may be wrong. The inline guideline instead *uses* coordinates as evidence: Example 19 says "The transaction coordinates very closely match the POI's coordinates", and Section 5 lists "lat/lng (pin)" as a duplicate signal. Examples 1, 5–9, 11, 12 and 14–17 give TR coordinates and a researched street address.
26. **Live UI pins:** red "TR" plus blue numbered pins ("1", "2", "3"), not "PM". The live UI also adds a **Show All** button and a binoculars tool. The PDF shows "PM" pins or old teardrop/purple pins.

### Categories
27. **PDF ①:** decide "based on the Transaction Record, the Possible Merchant name and the category"; categories "may not be always correct, but they may be used to identify the business"; 4.7 says to disregard a FUEL vs convenience difference. **Inline Section 3:** "Categories between the Transaction Record and selected Possible Merchant don't have to match as long as they have matching POI association." In practice the inline guideline does use category to separate POIs (5b fuel vs convenience; 10 supermarket vs petrol; Section 5 pair A CVS Photo vs CVS Pharmacy; Example 4b "same address and category"). So "don't have to match" holds for mislabelled categories (e.g. Example 8, Target labelled SUPERMARKETS; Example 15, Costco labelled ALL OTHER MERCHANT SEGMENTS) but not when the category shows a different business at the same site.
28. **Industry / MCC codes (added).** The inline guideline cites "industry code" 742 (vet), 5541 and 5542 (fuel), 3530 (Renaissance Hotels) as confirming evidence. The live UI shows an "MCC Code" link under Category (value -1 in the sample). The PDF never mentions MCC or industry codes, only "Industry Category".
29. **Category taxonomy.** PDF POI categories use the old dotted style ("food.grocery", "restaurants.cafes", "auto.servicestations.gasstations"). Inline and live POIs use the longer taxonomy ("shopping.food_mart.convenience_store", "transportation.gas_station", "consumer_sector.local_service.…"). Inline Examples 2, 4a/4b, 10 and 13 still use plain-English POI categories ("Fast Food, Burgers", "Taxi").

### Payment processors
30. **PDF:** "Payment services such as SQ*, PayPal, Venmo or Cash App" can appear in a Transaction Record. 4.1 and 4.5 (SQUARE *SQ …) say this means the business used Square. **Inline:** "SQ* - This appears as a part of a Transaction Record when merchants use Square Inc service… Other payment-processor prefixes (e.g. TST*, OPS*) appear similarly". Plus the added rule: "Payment Service transactions such as paypal or CCBill.com should be matched to the actual retailers, not to the payment service companies." Venmo and Cash App are dropped; TST*, OPS* and CCBill.com are added. The match-to-retailer rule is new as an explicit rule.

### Duplicates
31. **Entirely new in the inline guideline** (Section 5 + live Question 2). Rules from the examples: different category type at the same address = not a dupe (CVS Photo vs CVS Pharmacy; Circle K store vs Circle K gas pumps). A different brand next door = not a dupe (Walgreens vs CVS). The same concept category with the same name and address = dupe (gas_station.service_station vs gas_station). Same name, category, street number and postcode with near-identical lat/lng but a different street name = dupe (Paxon School). Same chain, name and category at different addresses = dupe (Circle K Las Cruces), which contradicts the definition (see item 18).

### Dropped from the inline guideline (present only in the PDF)
32. Fail types and the "Completely Wrong" definition. Pin colours and the pin-tolerance rule. The "name variation should not affect the rating" example (4.4 Habañeros). Partial-name match with a unique-category argument (4.6 DUKE PERK). The franchise-name example (4.8 EXXON GLEN BURNIE GAS AND). Location indicators in the TR (4.2 'CATONSVILLE'). The Child → Parent amenity case (5.2 CAMDEN MARKET). The 2.1 TR example list (WHOLEFDS, HOP*, cmsvend*, NYCTAXI…). The PDF's description of the POI block (website, alternative names).

### Added in the inline guideline (absent from the PDF)
33. Multi-POI selection with best match. None of the above. Cannot Verify when no POI is shown. Address-only TR examples (4a/4b, 19). Payment-service → retailer rule. Duplicates section. Contained/containing section. Fuel-vs-convenience split (5b). Industry-code evidence. Section 2 TR ↔ POI example pairs (e.g. TEXAS BB RETAIL → Texas Rangers, MIA AUBONPAIN TRM D44 → Au Bon Pain).
