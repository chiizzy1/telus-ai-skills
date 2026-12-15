---
name: matched-transactions-evaluator
description: Strict TELUS Matched Transactions (Unmatched Transactions / Transaction POI Match) evaluator following the current inline "TRANSACTION POI MATCH GUIDELINES" panel, with the 2022 Transactions - Matched Transactions Guidelines V2.3 used only where the inline panel is silent. Use when a TryRating task shows a credit card Transaction Record (statement text, Category, MCC Code, City, State, Coordinates) and one or more "Possible POI n" cards, then asks "Which Possible POI is associated with the Transaction Record?" (1..N / None of the above / Cannot verify) and "Are any of the possible POIs duplicates of each other?" (Yes / No), plus Comments. Also use for questions about payment-processor prefixes (SQ*, TST*, OPS*, PayPal), store numbers in statement text, fuel pumps vs convenience store POIs, contained vs containing POIs, or duplicate POI pairs in this task. Not POI Evaluation or POI Corrections (use their own skills).
---

# Matched Transactions Evaluator

The task: a **Transaction Record** (the text on a credit card statement, with a merchant Category, an MCC code and a pin) and one or more **Possible POIs** are shown. Find the one POI the transaction was actually made at, or say that none is it, or that it cannot be verified. Then say whether any two of the Possible POIs are **duplicates** of each other.

## Files in this skill

Everything this skill needs is inside its folder, so it works when shared.

| File | What it is |
|---|---|
| `references/examples.md` | Every worked example from the inline guideline (1 to 19, 4a/4b, 5b), the six duplicate pairs, the contained/containing cases, the 2022 PDF examples marked as older, and analysed live tasks. Read it before your first task and whenever a case feels unusual. |
| `references/guideline-transcript.md` | Full transcript of the inline guideline panel, the 2022 V2.3 PDF (page by page, images described) and the task screen, with a list of the differences between the two guidelines. Use it to quote a rule or settle a doubt. |
| `references/task-template.md` | A blank fill-in sheet for one task (paste the screen into it). |
| `scripts/txcheck.py` | Two helpers: `clean` reads a statement string, `pins` measures distances between pins and flags duplicate pairs. Python 3, standard library only. |

### Using `txcheck.py`

Run it from the skill folder (or give its full path):

```
python3 scripts/txcheck.py clean "TST*MAGNOLIA BAKERY -"
python3 scripts/txcheck.py clean "OPS*26 S12 ST ALLNTWN"
python3 scripts/txcheck.py pins --tr 39.7097,-75.5626 \
    --poi "Wawa|39.7098,-75.5627|shopping.food_mart.convenience_store" \
    --poi "Wawa Fuel|39.7096,-75.5624|transportation.gas_station"
```

`clean` strips the payment-processor prefix and names the processor, pulls out store numbers, expands common statement abbreviations (WHSE, F/B, SVC, MKT, …), flags a record that looks like a street address (the house number is not a store number), a cafe/canteen word that may mean a contained outlet, and a name that may be cut off or run together, and suggests searches (store locator numbers without leading zeros; try both). `pins` gives the straight-line distance from the Transaction Record pin to each POI and, for every POI pair, the distance, a name-similarity score, whether the brand word differs (different brand = not duplicates) and whether the categories are in the same family, and it marks same-brand pairs far apart (duplicates only under Ruling 4). A POI name may contain `|`; the first field that looks like `lat,lng` is taken as the pin. The script **does not decide** anything. Pins can be off; research decides.

## Absolute rules

1. **The current inline guideline wins.** The panel "TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)" on the task page is the current rule set. Use the 2022 PDF only where the panel is silent, and say so.
2. **Never answer from memory.** Research the merchant every time (search engine, maps, the chain's store locator, the business's site) unless the record is unmistakable and the POI is plainly the same place. Quote what you found.
3. **Match the place, not just the brand.** The POI must be the business where the card was used: the right business type (fuel vs store, supermarket vs express, cafeteria vs office building) and, where the record or pin shows it, the right location.
4. **Categories need not match** if the POI association matches (Target "SUPERMARKETS" ↔ Target superstore = Yes). But a category that shows a **different business** at the same brand decides it (Circle K FUEL ↔ Circle K convenience store = No; COLES supermarket ↔ Coles Express = No).
5. **Payment services are never the answer.** PayPal, CCBill, Square (SQ*), Toast (TST*), OPS* and similar processors are matched to the **actual retailer** behind them.
6. **Contained and containing POIs never match each other** (cafeteria inside a headquarters, kiosk inside a museum, shop inside a mall, food stand inside an airport).
7. **If more than one POI matches, pick the best match.** Pick the closest business type first, then the location that fits the pin, store number or address.
8. **Cannot Verify** is for a record too ambiguous to identify, for a task with **no Possible POI shown**, and (2022 PDF, still useful) for a record and POI that look alike but research gives too little evidence to confirm or reject the match. It is not for "I didn't search properly".
9. **Duplicates are judged among the Possible POIs only**, not against the Transaction Record.
10. Write the comment in plain **English**, short, with the evidence. No personal information.

## The task screen

- Header: Task Type **Matched Transactions**, Estimated Rating Time (about 5 minutes), Request ID; buttons Rating Guidelines, Release Survey, Submit Rating and Pause, Submit Rating. Page title: **Unmatched Transactions**.
- Map: red **TR** pin (the transaction) and blue numbered pins **1..N** (the POIs); a Show All button. Overlapping pins can show as one numbered cluster. A record with no coordinates can put the TR pin near 0,0 (off West Africa); ignore that pin.
- **Transaction Record**: the statement text (often upper case, cut off, with store numbers or a processor prefix), **Category** (card-network merchant segment such as FUEL, DINING, SUPERMARKETS, LODGING, ALL OTHER MERCHANT SEGMENTS; it may be wrong), **MCC Code** (may be -1 = unknown), City, State, **Coordinates**.
- **Possible POI 1..N**: name, category (raw taxonomy, e.g. `transportation.gas_station`), address, coordinates, website, alternative names (sometimes machine translations, e.g. "Gran Holanda Sin Licencia" for "Great Hollands Off Licence"; ignore those as evidence).
- Q1: **Which Possible POI is associated with the Transaction Record "<record>"** (options "1: <POI name>" … , **None of the above**, **Cannot verify**).
- Q2: **Are any of the possible POIs duplicates of each other? (see inline guideline for examples)** Yes / No. It is shown even when there is only one POI; then the answer is **No**.
- **Comments**.
- A collapsed panel "TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)" holds the current rules (copied in `references/guideline-transcript.md`). When open it scrolls inside its own box, so most of it is hidden unless you scroll in it.

There is **no** fail-type question (Child→Parent, Parent→Child, …) and **no** box to enter a different POI. Those were in the 2022 PDF only.

## Workflow

### Step 1: Read the Transaction Record
Run `txcheck.py clean "<record>"`. Note:
- **Processor prefix** (SQ*, TST*, OPS*, PAYPAL*, PP*, CCBILL…): drop it; the merchant is the rest.
- **Store number** (`#576`, `T-1784`, `840`, `0854`): a chain branch. It can be checked against the chain's store locator.
- **Address** (`151 MAIN ST`, `26 S12 ST ALLNTWN`): the record may name only an address. See Step 3.
- **Truncation**: statement names are cut at about 22 to 25 characters; the last word is often incomplete (`ST FRANCIS VETERINARY CLI`, `great hollands off licenc`).
- **Sub-unit words**: `FUEL` (as category or in the name), `F/B` (hotel food and beverage), `TRM D44` (airport terminal gate), `WHSE` (warehouse), `PHARMACY`, `PHOTO`. They tell you which business at the site took the payment.
- **Category and MCC**: a hint to the business type (5541/5542 fuel, 742 veterinary, 3530 lodging block, 5411 grocery). It "may not always be correct", so weigh it against research. `-1` means unknown.

### Step 2: Identify the merchant
Research until you can name the business: a search for the cleaned name plus the town of the pin, a map search around the pin, the chain's store locator for a store number, the business's own site. Note the address you found.

If research cannot identify the merchant even roughly (a generic `taxi svc long isalnd c` with many taxi firms in the area, a bare address with several businesses), the answer is heading to **Cannot Verify**.

### Step 3: Compare each Possible POI

For each POI ask, in this order:

| Check | Match if | Not a match if |
|---|---|---|
| **Same business / brand** | Same name, or a known name of the same merchant (Mont's Mart CITGO → CITGO; Renaissance Hotels F/B → Renaissance Atlanta Waverly Hotel) | A different business that only shares a word (Mr. McDon's Super Taxi ≠ McDonalds) |
| **Same business type at the brand** | The POI is the unit that took the payment (Wawa FUEL → Wawa Fuel; COSTCO WHSE → Costco Wholesale) | A different unit of the same brand: fuel pumps vs convenience store, supermarket vs express/petrol, pharmacy vs photo, cafeteria vs office building |
| **Not contained / containing** | Same level | One sits inside the other |
| **Location** (when the record or pin shows it) | Pin, store number or address fits this POI | Clearly a different branch (see Rulings 3) |

Address-only records: **Cannot Verify** when the POI is only a brand with no address to compare (example 4a). **Yes** when the POI has the **same address** and fits the category, and no other similar business is there (example 4b; example 19, `OPS*26 S12 ST ALLNTWN` → Clean Rite Center at 26 S 12th St, with pins about 10 m apart).

A POI with **no address** cannot confirm an address-only record, even if its pin is near; and a multi-tenant address (several businesses at that number) stays Cannot Verify unless the record or the POI category narrows it to one of them.

Use `txcheck.py pins` to see which POI is nearest the record pin. A near pin supports a match; it never makes a wrong business type right.

### Step 4: Choose the Q1 answer

| Situation | Answer |
|---|---|
| One POI matches | That number |
| Several POIs match | The **best** match: right business type first, then the location that fits the pin / store number / address, then the POI whose name and address are closest to what research found (full address over no address). If two are still equal (they are duplicates of each other), either is correct: take the lower number, and say in the comment that they are duplicates |
| Merchant identified, but no POI is it (wrong business type, contained/containing, a different business, or clearly a different branch) | **None of the above**; name the right place in the comment |
| Record too ambiguous to identify the merchant | **Cannot verify** |
| Record and a POI look alike, but research can neither confirm nor reject the match (2022 PDF 7.1, 7.2) | **Cannot verify** |
| No Possible POI is shown | **Cannot verify** |

### Step 5: Duplicates (Q2)

Compare every pair of Possible POIs (`txcheck.py pins` lists the pairs). A pair is a duplicate when **name, address, pin and category are similar** and they are the **same kind of business**. They need not match exactly.

| Pair | Dupe? | Why |
|---|---|---|
| Circle K `transportation.gas_station.service_station` / Circle K `transportation.gas_station`, same address | **Yes** | Categories are the same concept |
| Paxon School…, same category, street number and postcode, different street name, pins nearly identical | **Yes** | Street renamed or alias; everything else identical |
| Circle K convenience store, 1501 E Amador Ave / Circle K convenience store, 1401 E Lohman Ave (same city) | **Yes** (guideline says so) | Same brand, name and category "regardless of address". See Rulings 4 |
| CVS Pharmacy / CVS Photo, same address | No | Different types of business |
| CVS Pharmacy / Walgreens, next-door addresses, same category | No | Different businesses (different chains) |
| Circle K convenience store / Circle K \| Gas Station, same address | No | Indoor store vs outdoor pumps |

Answer **Yes** if at least one pair is a duplicate, and name the pair(s) in the comment. One POI only, or no POI shown: **No**.

### Step 6: Write the answer (format below), then run the self-check.

## Output format

```
## Matched Transactions: <record> (Request <ID>)

Record read as: <merchant> (<processor prefix dropped / store # / address / truncation>)
Research: <what you found, with source: site, map, store locator, address>

### Possible POIs
1. <name>, <category>, <address>, <distance from TR pin>: <match / not, one-line reason>
2. ...

### Answer
Q1 Which Possible POI: <n / None of the above / Cannot verify>
Q2 Duplicates: <Yes (pair) / No>

### Comment (paste)
<2 to 4 short sentences in English>

### Uncertain points
- <anything the rater should check before submitting>
```

**Comment.** The screen sets no length; 2 to 4 sentences is this skill's habit, not a guideline rule. Say what the record is, what research showed, why the chosen POI matches (or why none does), and the duplicate result if Yes. For **None of the above**, name the correct business and address if found (there is no box for it). Example:

```
TR "TST*MAGNOLIA BAKERY -" is Magnolia Bakery (TST* is the Toast card processor). The TR pin is at Grand Central, 107 E 42nd St, where POI 1 Magnolia Bakery is located; same business, bakery category fits. No duplicates (only one POI).
```

## Rulings where the guideline is unclear, silent or contradicts itself

1. **Inline panel vs 2022 PDF.** The panel is newer. Where they differ, follow the panel. Biggest change: the PDF treated a gas station and its store as **one unit** (QuikTrip example); the panel says the **fuel pumps and the convenience store are distinct POIs** (examples 5 and 5b, and the Circle K duplicate pair).
2. **Fuel vs store when the record is ambiguous.** Use the record's Category / MCC / name: FUEL, 5541, 5542, "fuel", "gas" → the gas-station POI; a store category or MCC (5411, 5499, convenience) → the store POI. If only the wrong unit is offered → None of the above. If the record gives no hint and both units are offered → pick the one whose pin is nearer and say so in Uncertain points.
3. **Same chain, different branch.** The panel is silent; the 2022 PDF covers it (5.4 COLES 4836, 5.5 LAWSON: research shows two different stores = not a match; 7.3 starbucks store 0837: store location cannot be confirmed = Cannot Verify). Ruling:
   - Research confirms the POI is the branch in the record (store locator number, address, or the only branch near the pin) → **Yes**.
   - Research shows the record is a **different** branch (another store of the chain sits at the record's pin, or the store number belongs elsewhere) → **None of the above**, unless another POI is the right branch.
   - The branch cannot be confirmed either way → **Cannot verify**.
   - A brand-level POI with no address (inline examples 6 to 9: "Dunkin'", "Target") is a match when brand and business type match; see Ruling 6.
4. **Circle K Las Cruces "duplicates regardless of address".** This conflicts with the CVS/Walgreens reasoning and with POI practice elsewhere (two branches are two places). It is the stated example, so follow it: same brand + same name + same category = **Yes**, even at different addresses. It also means that when two branches of one chain with the same name and category are offered, Q2 is **Yes** even though only one of them can be the record's store. Mention in Uncertain points that the rule is unusual.
5. **"Search for the correct one".** The introduction says this, but the screen has no box for it. Answer **None of the above** and put the correct business, address and source in the comment.
6. **Brand-level POI** (no address, e.g. "Dunkin'") vs a specific branch. If the record's brand and business type match, a brand-level POI is a match (examples 6 to 9 rate the chain name Yes). If a branch POI with the right location is also offered, it is the better match.
7. **Pins are evidence, but approximate.** The inline guideline uses coordinates as evidence (example 19: pins "very closely match"; duplicates compare lat/lng; examples 5 to 17 tie the TR pin to a researched address). The 2022 PDF says inaccurate pins "should not affect ratings" (4.5 A2 Cafe about 500 m off = Yes; 7.3 TR pin far from the city). Ruling: a close pin supports a match; a far pin alone does not reject one when name, business type and research agree; a pin that sits on **another branch** of the chain (with research) does (see Ruling 3).
8. **Partial or odd names.** A name that only partly matches can still be the match when research shows it is the only such business there (2022 PDF 4.6 "DUKE PERK" = Saladelia @ The Perk, the only cafe in Perkins Library). Name variations ("HABANEROS MEXICAN GRIL" vs "Habañeros Mexican Food") and franchise names ("EXXON GLEN BURNIE GAS AND" vs Exxon) do not stop a match. A contractor that runs the outlet (EUREST, a caterer) matches its own POI.
9. **Machine-translated alternative names** ("Gran Holanda Sin Licencia") are not evidence of anything; ignore them.
10. **Business that has changed name or closed.** If research shows the place at that address now trades under another name, say so. If the record name still matches the POI name and the pin fits, it is still the match (the card statement and the POI both carry the old name); note the change in the comment.

11. **Hotel F/B and similar in-house outlets (example 16).** `RENAISSANCE HOTELS F/B` (the hotel's food and beverage) is rated **Yes** to the hotel, which seems to clash with "contained never matches containing". Ruling: when the record names the **containing business itself** with an in-house department code (F/B, ROOM, SPA run by the hotel), the payment went to that business, so the containing POI matches. When the record names a **separately named or branded outlet** inside it (a cafeteria code like `BA ADOBENT`, a Starbucks inside Target, a Sunglass Hut inside Macy's, a zoo restaurant), the containing POI does not match.

12. **Departments inside a store** (in-store pharmacy, optical, photo, fuel center, bakery counter with its own POI). They are different units from the main store (2022 PDF 5.3 walmart vision center ≠ Walmart Pharmacy; inline CVS Pharmacy ≠ CVS Photo) and contained in it. A supermarket record (SUPERMARKETS / MCC 5411, or a store number of the supermarket) matches the **supermarket** POI only; a record that names the department (`KROGER PHARMACY`, MCC 5912) matches the department POI. If only the wrong unit is offered → None of the above.
13. **"COMPANY + CAFE/outlet name" records** (`GOOGLE CAFE CHARLIES`, `BA ADOBENT 7`). A named cafeteria, canteen or kiosk at a company, campus, museum, airport or venue is a **contained outlet**, even when the company runs it, so the building or the company HQ POI does not match (example 18). Only the hotel-style case in Ruling 11 (the record names the business itself plus a department code like F/B) matches the containing POI. A POI for the outlet itself, or for the contractor that runs it (EUREST), does match.
14. **Scope of Ruling 4.** Apply the "regardless of address" duplicate rule only to the pattern it shows: same brand, **identical** name and same category, in the **same town/area** shown in the task. Two branches in different cities, or names that differ beyond the brand ("Walgreens #1" vs "Walgreens Clark & Lake"), are judged by the normal definition (same place). Flag every Ruling 4 Yes in Uncertain points.

## Self-check before answering

- [ ] I removed any processor prefix and matched the real retailer.
- [ ] I researched the merchant (or the record and POI are unmistakably the same) and quoted the source.
- [ ] The chosen POI is the same business type as the record: fuel vs store, supermarket vs express, pharmacy vs photo checked.
- [ ] The chosen POI is not contained in, or containing, the place in the record.
- [ ] Where the record shows a store number, address or pin, the POI's location fits it.
- [ ] Cannot verify only for: a record too ambiguous to identify, an address-only record no POI address confirms, look-alikes that research can neither confirm nor reject, a branch that cannot be confirmed, or no POI shown.
- [ ] Every POI pair checked for duplicates; Yes names the pair.
- [ ] Comment is in English, short, gives the evidence, and names the right place if None of the above.
