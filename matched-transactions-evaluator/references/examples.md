# Matched Transactions: worked examples

Three sources, newest first:
- **A.** The current inline guideline panel ("TRANSACTION POI MATCH GUIDELINES"): examples 1 to 19, the duplicate pairs, contained/containing. These are the rules to follow.
- **B.** The 2022 PDF (Transactions - Matched Transactions V2.3, January 2022). One merchant per task, Yes/No/Cannot Verify plus a fail type. Still useful for cases the panel does not cover; **one example (4.7 QuikTrip) is overruled** by the panel.
- **C.** Live tasks analysed with this skill.

"Yes" means: select that POI's number. "No" means: not this POI; pick another POI, None of the above, or Cannot verify.

---

## A. Current inline guideline

### A1. Q1 examples

| # | Transaction Record (Category, pin) | Possible POI (category) | Rating | Why |
|---|---|---|---|---|
| 1 | `TST*MAGNOLIA BAKERY -` (Bakery, 40.7524,-73.9773) | Magnolia Bakery (`dining.bakery`) | **Yes** | TST* is a processor prefix. Location 107 E 42nd St, New York (Grand Central). Straightforward. |
| 2 | `Mr. McDon's Super Taxi` (TRANSPORTATION) | McDonalds (Fast Food, Burgers) | **No** | Clear mismatch: a taxi firm, nothing to do with the restaurant. |
| 3 | `McDonalds 125 VINCE ST` (Fast Food Restaurant) | *(none shown)* | **Cannot Verify** | No Possible POI displayed. |
| 4a | `151 MAIN ST` (Fast Food Restaurant) | McDonalds (no address) | **Cannot Verify** | Record is only an address; too ambiguous to say whether the POI matches. |
| 4b | `151 MAIN ST` (Fast Food Restaurant) | McDonalds, 151 Main Street, Albany NY 12208 | **Yes** | Same address and category. A match if no other fast food restaurant is nearby. |
| 5 | `WAWA 840` (FUEL, 39.7097,-75.5626) | Wawa Fuel (`transportation.gas_station`) | **Yes** | Wawa store #840, New Castle DE. Wawa runs stores and fuel; FUEL record → Wawa Fuel is correct. |
| 5b | `CIRCLE K 09665` (FUEL, 32.3209,-106.7475) | Circle K (`shopping.food_mart.convenience_store`) | **No** | Same chain, but the record is fuel and the POI is the convenience store. Pumps and store are distinct POIs. Pick a Circle K gas-station POI if offered, else None of the above. |
| 6 | `DUNKIN #343382` (DINING, 25.9435,-80.3408) | Dunkin' (`dining.bakery.donut_shop`) | **Yes** | Store 343382 in Hialeah FL. Clear match to the chain. |
| 7 | `TRADER JOE S #576` (SUPERMARKETS, 40.8086,-73.9468) | Trader Joe's (`shopping.food_mart.grocery_store`) | **Yes** | Store #576, 123 W 125th St, New York. |
| 8 | `TARGET T-1784` (SUPERMARKETS, 32.8657,-96.7451) | Target (`shopping.store.department_store.superstore`) | **Yes** | Store T-1784, 6419 Skillman St, Dallas. Research confirms. Category difference (supermarkets vs superstore) does not matter. |
| 9 | `CHICK-FIL-A` (DINING, 34.0695,-84.2805) | Chick-fil-A (`dining.restaurant.fast_food_restaurant`) | **Yes** | 2720 Old Milton Pkwy, Alpharetta GA. |
| 10 | `COLES 0854` (SUPERMARKETS) | Coles Express (Convenience Stores, Petrol Stations) | **No** | Coles Group runs supermarkets and petrol stations. The record is a supermarket; Coles Express is the petrol/convenience business. |
| 11 | `ST FRANCIS VETERINARY CLI` (PET STORES/VETERINARY SERVICES, 25.7024,-80.3692) | St Francis Veterinary Clinic (`consumer_sector.local_service.pet_health_service`) | **Yes** | 10855 SW 72nd St, Miami. Industry code 742 = veterinary. Name cut off at "CLI". |
| 12 | `SHELL/SHELL` (FUEL, 41.0554,-73.5461) | Shell (`transportation.gas_station`) | **Yes** | 38 W Broad St, Stamford CT. Code 5541 = fuel. |
| 13 | `taxi svc long isalnd c` (Transportation) | All Taxi (Taxi) | **Cannot Verify** | Probably a taxi in Long Island City, but many taxi firms there; not specific enough. |
| 14 | `CVS/PHARMACY #07529` (DRUGSTORE, 35.7990,-78.4867) | CVS Pharmacy (`shopping.store.drugstore.pharmacy`) | **Yes** | Store 07529, 7201 Knightdale Blvd, Knightdale NC. |
| 15 | `COSTCO WHSE #1679` (ALL OTHER MERCHANT SEGMENTS, 38.2517,-122.2790) | Costco Wholesale (`shopping.store.wholesale_store`) | **Yes** | Warehouse #1679, 280 Riversound Way, Napa CA. WHSE = warehouse. |
| 16 | `RENAISSANCE HOTELS F/B` (LODGING, 33.8849,-84.4647) | Renaissance Atlanta Waverly Hotel & Convention Center (`…hotel`) | **Yes** | F/B = food & beverage at the hotel, 2450 Galleria Pkwy SE, Atlanta. Code 3530 = lodging. Note: hotel F/B outlets are rated as the hotel here, not as a contained restaurant. |
| 17 | `MONTS MART CITGO` (FUEL, 41.3323,-73.1388) | CITGO (`transportation.gas_station`) | **Yes** | Mont's Mart CITGO, 198 Leavenworth Rd, Shelton CT: a CITGO-branded station run by Mont's Mart. Code 5542 = fuel. Match to the fuel brand. |
| 18 | `BA ADOBENT 7` (DINING, 37.3315,-121.8948) | Adobe Founders Tower (`…office_building`, 37.3319,-121.8955) | **No** | Record is the Adobe corporate cafeteria (contained); POI is the HQ building (containing). Pick another POI or None of the above. |
| 19 | `OPS*26 S12 ST ALLNTWN` (ALL OTHER MERCHANT SEGMENTS, 40.5986,-75.4814) | Clean Rite Center (`…dry_cleaning_and_laundry_service`), 26 S. 12th St, Allentown PA 18102, 40.5985,-75.4813 | **Yes** | The record is the abbreviated address (26 South 12th Street, Allentown). Pins almost identical. No other POI at that address. |

Lessons:
- Processor prefixes (TST*, OPS*, SQ*) are dropped (1, 19).
- Category labels need not match (8, 15), but a category that shows a **different unit** of the brand decides it (5b, 10).
- Address-only records: Cannot Verify unless a POI has that address (4a vs 4b, 19).
- Chain-name POIs with no address are accepted as matches when the brand and unit fit (6 to 9, 12, 14).

### A1b. Section 2 record ↔ POI pairs (no ratings given; read across)

The inline guideline lists 20 records and 20 POIs in the same order. Read as pairs they show how statement text maps to a POI name:

| Record | POI | What it shows |
|---|---|---|
| `TST*MAGNOLIA BAKERY -` | Magnolia Bakery | processor prefix dropped |
| `WAWA 840` | Wawa Fuel | store number; fuel unit |
| `ST FRANCIS VETERINARY CLI` | St Francis Veterinary Clinic | cut-off name |
| `DUNKIN #343382` | Dunkin' | store number |
| `O'REILLY 1271` | O'Reilly Auto Parts | short brand + store number |
| `MONTS MART CITGO` | CITGO | operator name + fuel brand |
| `MIA AUBONPAIN TRM D44` | Au Bon Pain | MIA = Miami airport code, TRM D44 = terminal D gate 44 |
| `Speedway 43585` | Speedway | store number |
| `FOOD LION` | Food Lion | plain |
| `RALPHS #0210` | Ralphs | store number |
| `TEXAS BB RETAIL` | Texas Rangers | team retail (Texas baseball) → the team; needs research |
| `TRADER JOE S #576` | Trader Joe's | apostrophe lost |
| `SHELL/SHELL` | Shell | doubled brand |
| `63005 6164 SPEEDWAY` | Speedway Express | numbers first, brand last |
| `CHICK-FIL-A` | Chick-fil-A | plain |
| `RENAISSANCE HOTELS F/B` | Renaissance Hotel | F/B = hotel food & beverage |
| `TARGET T-1784` | Target | store number with letter |
| `BATH AND BODY WORKS 4840` | Bath & Body Works | "and" vs "&" |
| `CVS/PHARMACY #07529` | CVS Pharmacy | slash in name |
| `COSTCO WHSE #1679` | Costco Wholesale | WHSE = warehouse |

### A2. Duplicate pairs (Q2)

| POI A | POI B | Dupe? | Why |
|---|---|---|---|
| CVS Pharmacy, `shopping.store.drugstore.pharmacy`, 57 Messenger St, Plainville MA 02762 | CVS Photo, `shopping.store.electronics_store.photography_store`, same address | **No** | Categories are different types of business. |
| CVS Pharmacy, pharmacy, 57 Messenger St, Plainville MA | Walgreens, pharmacy, 59 Messenger St, Plainville MA | **No** | Distinct nearby businesses, even with the same category and a similar address. |
| Circle K, `shopping.food_mart.convenience_store`, 14 Missing Link Rd, Springfield VT 05156 | Circle K \| Gas Station, `transportation.gas_station`, same address | **No** | Indoor convenience store vs outdoor gas pumps. |
| Circle K, `transportation.gas_station.service_station`, 14 Missing Link Rd, Springfield VT | Circle K, `transportation.gas_station`, same address | **Yes** | Categories are the same concept; name and address match exactly. |
| Paxon School For Advanced Studies, high school, 3239 W Fifth St, Jacksonville FL 32254, 30.3445883,-81.7224956 | Same name and category, 3239 Norman E Thagard Blvd, Jacksonville FL 32254, 30.3445883,-81.7224946 | **Yes** | Street name differs, but name, category, street number, postcode and pin are the same. |
| Circle K, convenience store, 1501 E Amador Ave, Las Cruces NM 88001 | Circle K, convenience store, 1401 E Lohman Ave, Las Cruces NM 88001 | **Yes** | Guideline: "same brand, same name, same category … duplicates when the name and category match, regardless of address". Contrast CVS/Walgreens (different chains). Unusual rule; see SKILL.md Ruling 4. |

### A3. Contained vs containing

A Transaction Record refers to one or the other, never both. Contained ↔ containing is never a match, in either direction.
- Example 18: cafeteria (contained) vs Adobe HQ building (containing) = No.
- Other patterns named: a tenant pop-up inside a department store (e.g. inside Bloomingdale's), a food stand inside an airport, a shop inside a mall, a kiosk inside a museum.

---

## B. 2022 PDF examples (older; use where the panel is silent)

The 2022 task had one Possible Merchant, Q1 Yes / No / Cannot Verify, and on No a fail type (Child → Parent, Child → Child, Parent → Child, Completely wrong). The current screen has **no fail type**; the mapping today is: any of these "No" cases → that POI is not the answer.

| # | Transaction Record | Possible Merchant | 2022 rating | Today | Note |
|---|---|---|---|---|---|
| 4.1 | `SQUARE *SQ *SOUVL` (Restaurants, 758 Valencia CA) | Souvla (Restaurants), pins ~15 m apart | Yes | Yes | Square prefix dropped; SOUVL = Souvla. |
| 4.2 | `H MART CATONSVILLE` (Grocery) | H Mart (Grocery) | Yes | Yes | CATONSVILLE is a location word. |
| 4.3 | `EUREST-43231` (Dining) | EUREST (`eventservices.catering`) | Yes | Yes | Eurest is a foodservice contractor (cafeterias, catering); likely runs a corporate canteen. |
| 4.4 | `HABANEROS MEXICAN GRIL` (Restaurant, San Diego) | Habañeros Mexican Food | Yes | Yes | Name variation does not affect the rating. |
| 4.5 | `SQUARE *SQ *A2CAFE` (Coffee and Tea, San Francisco) | A2 Cafe, pin ~500 m off | Yes | Yes | Inaccurate pin does not affect the rating. |
| 4.6 | `DUKE PERK` (RESTAURANT) | Saladelia @ The Perk (`restaurants.cafes`), 413 Chapel Dr, Durham NC | Yes | Yes | Partial name; the only cafe in Perkins Library at Duke. Not obvious but correct. |
| 4.7 | `QT 912 INSIDE` (FUEL) | QuikTrip (`food.convenience`), 3113 W University Dr, Denton TX | Yes | **Overruled** | 2022: fuel station + store = one unit. Panel now: pumps and store are distinct POIs (5b). Note the record says **INSIDE**, which points to the store, so on today's rules the store POI would still be right for this record; a plain FUEL record would need the gas-station POI. |
| 4.8 | `EXXON GLEN BURNIE GAS AND` (FUEL) | Exxon (`auto.servicestations.gasstations`), Glen Burnie MD | Yes | Yes | Franchise business name; brand fuel station. |
| 5.1 | `HAPPY HOLLOW FOOD & BE` (Restaurant, San Jose) | Happy Hollow Park & Zoo (Zoo) | No (Child → Parent) | No | Restaurant inside the zoo vs the zoo: contained vs containing. |
| 5.2 | `CAMDEN MARKET` (SUPERMARKETS) | Camden Pier District (`realestate.apartments`), St Petersburg FL | No (Child → Parent) | No | The market is an onsite amenity of the apartment building. |
| 5.3 | `walmart vision center` (Medical) | Walmart Pharmacy (Pharmacy) | No (Child → Child) | No | Two different units inside the same Walmart. |
| 5.4 | `COLES 4836` (RETAIL, -33.651298,115.342743) | Coles (`food.grocery`), pin ~400 m away | No (Child → Child) | **None of the above** (unless another POI is the right store) | Research: #4836 is a different Coles; another Coles sits at the POI pin. |
| 5.5 | `LAWSON` (SUPERMARKETS, Tokyo) | ローソン上野五丁目店 (Lawson Ueno 5-chome) | No (Child → Child) | None of the above | Many Lawsons close together; research shows two different stores. |
| 5.6 | `macys oakridge` (Department Store, San Jose) | Sunglass Hut at Macy's (Eyewear) | No (Parent → Child) | No | Store-within-a-store: containing vs contained. |
| 6.1 | `nyctaxi5p51` (Transportation) | Ocean Pacific Interiors | No (Completely wrong) | No | Taxi vs an interiors firm. |
| 7.1 | `ROY NOMINEES PTY LTD` | Jaroia Nominees (professional), pins ~50 m apart | Cannot Verify | Cannot Verify | Similar, could match, but research gives too little to confirm. |
| 7.2 | `SQ *HSC-3 GEEDUNK` (Charitable / fundraising) | HSC-3 - Supermarket (`food.grocery`) | Cannot Verify | Cannot Verify | Similar but insufficient evidence. ("Geedunk" is US Navy slang for a snack bar; HSC-3 is a Navy helicopter squadron.) |
| 7.3 | `starbucks store 0837` (Restaurants, Orange Park FL, pin null) | Starbucks, 1544 County Road 220 Unit 100, Fleming Island FL | Cannot Verify | Cannot Verify | Store number could not be tied to a location; the POI's branch cannot be confirmed. TR pin far from Orange Park should not affect the rating. |

Other 2022 record examples (no rating): `WHOLEFDS COL 103`, `BP#8937575FLOUDAS BP`, `HOP*004CZ4S TRIMET 70` (HOP* = Hop Fastpass transit card, TriMet Portland), `SQ *MMM...COFFEE| PALE`, `1665 OAK TREE RD 3`, `FAMILY DOLLAR #8836`, `STARBUCKS STORE 08916`, `Subway Restaurant`, `NYCTAXI9H68`, `0103 FOREVER 21`, `UNIVERSITY COLORADO HOSPI`, `5298 UNIVERSITY PA`, `cmsvend*sky top` (cmsvend = vending machine processor), `taxi svc long isalnd c`.

2022 parent/child pairs (all **No** today): Safeway Pharmacy → Safeway; starbucks store (inside Target) → Target; TARGET T 2288 → Target Optical; disneyland → Curl Surf (shop in Disneyland); walmart vision center → Walmart Pharmacy; COLES 4836 → a different Coles.

---

## C. Live tasks

### C1. Request 730584540 (15 Dec 2026): `great hollands off licenc`

Screen:
- Transaction Record: `great hollands off licenc`, Category SUPERMARKETS, MCC -1, pin 51.39933243719916,-0.7699526787143313 (Bracknell, England).
- Possible POI 1: Great Hollands Off Licence, `shopping.food_mart.beverage_store.liquor_store`, 10 Great Hollands Square, Bracknell RG12 8UX, 51.3994174,-0.7708211; alternative name "Gran Holanda Sin Licencia" (machine translation).

Analysis:
- `txcheck.py clean`: no prefix, no store number; "licenc" is "licence" cut off (25 characters).
- `txcheck.py pins`: POI is about 61 m from the TR pin.
- Name matches word for word. Off licence = a shop selling alcohol to take away; the SUPERMARKETS label is a card-network segment and need not match.
- Web search did not find a current listing under this exact name. A Food Standards Agency record lists "The Local Square" at 10 Great Hollands Square (2016 inspection), so the shop may have been renamed. The statement and POI both carry the same name, the pin is in Great Hollands Square, and no other off licence is listed there. Per SKILL.md Ruling 10 that is still the match.

Answer: **Q1 = 1**, **Q2 = No** (one POI).

Comment:
```
TR "great hollands off licenc" is Great Hollands Off Licence (name cut off at "licenc"). POI 1 has the same name, is at 10 Great Hollands Square, Bracknell, about 60 m from the TR pin, and is a liquor store, which fits an off licence. Category label SUPERMARKETS does not need to match. Only one POI, so no duplicates.
```
Uncertain point: the shop may now trade as "The Local Square" (FSA record, 2016); a reviewer could ask for that in the comment.
