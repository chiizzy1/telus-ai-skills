---
name: alternate-categories-evaluator
description: Strict TELUS Alternate Categories evaluator following the Alternate Categories Guidelines and the Category section (9) of the POI Evaluation Guidelines (October 2026). Use when a TryRating task's Task Type is "Alternate Categories", or when a POI card (Name, Alternate name, Address, Pin, URL, Primary category) comes with "Tick every category that is a valid alternate category for this POI", a tick-box list of raw categories such as travel_and_leisure.health_club.fitness_center.gym, an "Other" box, "None - No alternate categories found", "Cannot Verify - No sources available" and a mandatory Comments/Evidence box. Also use to look up a POI category, its description or its children in the Category Reference List (bundled), or for questions about secondary or alternate categories, parent and child categories, store item counts, ordering by relevance, or evidence comments in this task. Not the POI Evaluation task, which rates the primary category as Correct / Approximate / Incorrect / Missing (use poi-evaluation-evaluator).
---

# Alternate Categories Evaluator

The task: a POI's **primary category** is given. Find every **other product or service the POI itself offers** to the public, as a real, lasting part of its business, prove each one with evidence, map each one to the best category in the Category Reference List, and give them **most relevant first** (at most 10). If there are none, pick **None**. If there are no sources at all, pick **Cannot Verify**.

## Files in this skill

Everything this skill needs is inside its folder, so it works when shared.

| File | What it is |
|---|---|
| `references/category_reference_list.tsv` | The Category Reference List: 3,676 categories with raw name, display name, description and a note column. OCR'd from screenshots of the live list (13 Dec 2026). |
| `scripts/catlist.py` | Search the list, show a category and its children, and **check a planned answer** against the mechanical rules. Python 3, standard library only. |
| `references/examples.md` | The guideline's worked examples, the related Category-section examples, and analysed live tasks. Read it before your first task and whenever a case feels unusual. |
| `references/guideline-transcript.md` | Full verbatim transcript of the guideline, the task screen, and the relevant parts of the 213-page POI Evaluation guideline. Use it to quote a rule or settle a doubt. |

In the original workspace there is also a blank task template at `TELUS-TASKS/task-templates/alternate-categories.md` and the live task in `TELUS-TASKS/task.md`. They are optional.

### Using `catlist.py`

Run it from the skill folder (or give its full path):

```
python3 scripts/catlist.py search climbing                # words in raw name, display name or description
python3 scripts/catlist.py search yoga --names            # raw names only, no descriptions
python3 scripts/catlist.py show travel_and_leisure.summer_camp --children
python3 scripts/catlist.py show travel_and_leisure.health_club --depth 1 --names   # direct children only
python3 scripts/catlist.py check --primary "travel and leisure -> rock climbing" \
    travel_and_leisure.climbing_gym travel_and_leisure.health_club.fitness_center.gym
```

`check` prints each category's description and flags: not in the list, a row with an OCR note, a category whose description says "DO NOT USE", the primary category or one of its ancestors, a parent listed together with its child, and more than 10 categories. `search` and `show` mark rows with `(NOTE)` and `!! DO NOT USE`. It does **not** judge evidence or relevance; you do.

**About the list.** About 140 rows carry a note: the raw string was cut off in the screenshot (some end in `…`), the display name differs from the raw leaf, or a parent was inferred from its children. Descriptions keep small OCR slips (for example "bow!" for "bowl"). Before you type a noted category into **Other**, confirm it in the live Category Reference List (the link in the task). Tick-box values shown on the task screen are always exact.

## Absolute rules

1. **Never answer from memory.** Open the POI's own website (and its sub-pages) every time, unless the user already pasted that content. Quote what you found.
2. **The POI itself must offer it.** Not a partner, sponsor, funder, tenant brand, other branch, the brand in general, a linked agency, a past event, a one-off item or a news story.
3. **Every category must have evidence** you can point to: a short quote or paraphrase plus where it is (URL, menu name, page section). No evidence, no category. Do not guess.
4. **Every category must exist in the Category Reference List** and its description must fit. Read the description, not just the name. A description that starts "[DO NOT USE]" (for example `travel_and_leisure.sports_and_activities`) rules the category out, even when the task suggests it.
5. **Never list the primary category or any ancestor of it.** A child of the primary is allowed.
6. **Never list a parent together with its child.** Keep the most specific one the evidence supports.
7. **At most 10**, ordered most relevant first.
8. **Run `catlist.py check`** on your final list before you answer.

## The task screen

- Header: Task Type "Alternate Categories", Request ID, Estimated Rating Time (about 7 minutes).
- POI card: Name, Alternate name, Address, Pin (lat, lng), URL, Primary category (shown in display form, for example `travel and leisure ➞ rock climbing`; the raw form is `travel_and_leisure.rock_climbing`). The card scrolls; there may be more rows such as an alternate URL.
- Instructions: "Tick every category that is a valid alternate category for this POI." / "Select "None" if no alternate categories could be found" / "Select "Cannot Verify" if no sources are available like broken web pages, no reviews, no online presence" / "Record your evidence in Comments/Evidence section".
- A tick-box list of **suggested** categories (raw form). They are not pre-checked for correctness: they mix good options with unlikely ones and often include parent/child pairs.
- **Other** (one single-line box): "category not in the list, use values ONLY from Category Reference List".
- **None - No alternate categories found** and **Cannot Verify - No sources available**.
- **Comments/Evidence (MANDATORY)**.

The tick boxes cannot hold an order, so **the order goes in the comment** as a numbered list (see Output).

## Workflow

### Step 1: Read the task
Note the name, address, URL (and alternate URL if any) and the primary category. Convert the primary category to raw form and run `catlist.py show <primary> --children` to see its description and children (children of the primary are allowed as alternates; the primary and its ancestors are not).

Watch for a primary category that looks wrong for the POI (for example `rock_climbing`, which is for natural rock outdoors, on an indoor climbing gym). That does not change the rules: the true identity can still be listed as an alternate if it is not the primary or an ancestor of it. Mention it in the comment.

### Step 2: Research the POI's own offerings

Sources, strongest first (section 5 signal 5, section 9.1.1 / 9.1.2 of the POI guideline):
1. **The POI's official website.** Start with the preferred URL, then the alternate URL if there is one, and combine the evidence.
2. **Official social media**, claimed by the POI, updated in the last 12 months, readable without logging in.
3. **User reviews** on crowdsourced review sites, and **local knowledge**.

If the official website and other sources conflict, the official website wins. If two official pages conflict (a general location page says "camps", but the camps page lists only other branches), trust the more specific, more detailed page; if it is still unclear, leave the category out or list it last with a note, and put it in "Uncertain points".

Do not use categories assigned by search engines, maps services or review sites; they do not follow this taxonomy. Use search engines only to find official sources.

**Where to look on the site** (section 3 table):

| Where | What to look for |
|---|---|
| Home page navigation tabs and headline sections | Core offerings; strong signal of top services |
| About / Who we are / Our story | Secondary offerings and facilities (a school, a columbarium, venue rental, a foundation) |
| Services / Treatments / Programs / Specialties / Ministries / Departments | Distinct named offerings |
| Our Work / What we do / Solutions | Portfolio of services |
| Menu (dining) | Cuisines, dish types, drinks, bakery, dessert; **share of the menu** |
| Products / Shop / Collections / Departments | Range for sale and **item count** (a store category needs at least 5 items) |
| Locations page of a brand | **The page for this POI's own location** |
| Events / rentals / facilities | Lasting offerings such as hall rental (not one-off events) |
| Foundations / ministries / community pages | Only if the POI runs the activity itself |
| Links to a sister site | Count it only if it names the same organization |

Open the sub-pages under each heading; one menu group often holds several offerings. Hover menus and dropdowns. **Skip** login, cart, careers, press and news archives, legal pages, donate-only pages and unrelated external sites.

Read pages **in their own language** and map the meaning to the taxonomy ("Pathshala" on an Indian temple site is a religious school class).

**Brand with many locations:** use the page for this POI's own location. Services that belong only to other branches, or to the brand in general, do not count. Check that the location page matches the task's address.

**International access restriction:** if the official website is blocked in your country, the POI guideline says to release the survey with reason "Other" and the note "International Access Restriction". This does not apply to paywalls, social media log-ins, 404 errors or maintenance pages.

### Step 3: List the offerings, then map each to a category

For each offering found:
1. Search the list: `catlist.py search <keyword>` (try several words: the offering, the activity, the product, the customer type).
2. Read the description of each candidate. Apply its qualifiers (customer type, product, setting). **Reject** it if the description rules the POI out or points to a sibling ("For indoor climbing gym facilities, use category Climbing Gym").
3. Pick the **most specific** category the evidence supports. If the evidence only supports the broader one, the broader one is correct. Do not go more specific than the evidence (an "art class" page does not prove "pottery class").
4. Search outside the primary's top-level group too. Better fits often sit elsewhere (classes under `civil_service.educational_institution.specialty_school…`, parties under `consumer_sector.event_service…`, shops under `shopping.store…`).
5. Prefer a suggested tick box when it is accurate. Use **Other** only for a category that is not among the suggestions.
6. If no category in the list is accurate, do not force one. Leave it out and mention the offering with its evidence link in the comment.
7. **One offering, one category.** Do not list the same offering twice under two branches (for example a yoga studio as `…fitness_studio.yoga_studio` and again as `…yoga_school.yoga_classes`). Pick the category whose description fits best. Add a second branch only when the evidence shows a separate offering (for example a facility for independent use and, separately, a structured course or lessons programme).
8. **Parent or child when they cover different things.** You may list only one. Use the child when all the evidence is about that child (only personal training: `…fitness_classes.health_training`). Use the parent when the evidence covers several of its children or the general offering (group classes of several kinds plus personal training: `…fitness_classes`).

### Step 4: Apply the inclusion rules

**DO** (section "3. Alternate category rating rules")
1. Add a category only if the POI itself offers it as a real, lasting part of what it offers, with evidence. Evidence can come from official pages, user reviews and local knowledge. Some temporary offerings, such as summer or winter camps, are valid.
2. Entities operating inside or under the POI count (a school run by a church, a cafe inside a museum). An external site counts only if it clearly belongs to the same business (names the same organization).
3. Most specific category the evidence supports; no more specific than that.
4. Never list both a parent and its child.
5. Read the description and apply its qualifiers; reject it if it rules the POI out or a sibling fits better.
6. List a supported category even if it is minor; it goes lower in the order. At most 10; if more are supported, keep the 10 most relevant.
7. Prefer the official webpage over social media or reviews.

**DON'T**
1. Do not add a category from a link to another organisation, a past event, a one-off item, an aspiration, a generic navigation label, or a word used in another sense ("bar" in "bar mitzvah", "school" in "school of thought", "park" in "parking"). One clear statement that the POI itself offers it (a menu section, or a service listed on its own page) is enough; it need not repeat or have its own page.
2. Do not add a category because of a partner, sponsor, donation request or news item.
3. Do not repeat the primary category or list any ancestor of it. (Primary `dining.restaurant.asian_cuisine.japanese_cuisine.sushi_restaurant`: none of `…japanese_cuisine`, `…asian_cuisine`, `dining.restaurant`, `dining` may be listed; a more specific child would be allowed.)
4. Do not guess. If evidence is weak or unclear, leave it out.

**Vertical rules**

| Situation | Rule |
|---|---|
| Civil services (government, public administration) | Only if the POI itself provides the service, not because it links to, lists or refers people to other agencies. |
| Stores and retail | A store category needs a real range: **at least 5 items in total**. Fewer than 5: do not list it. One item is not a store. If the store sells several kinds of goods, list those categories in order of item count, highest first (up to 10). A shop that is only named ("a pro shop") with no items you can count: leave it out and mention it in the comment. |
| Hospitals | Pick the most relevant department or specialty categories. Departments that list more services rank higher. |
| Brand page listing many locations | Use this POI's own location page. Ignore services of other locations or of the brand in general. |
| Link to another website | Counts only if the linked site clearly belongs to the same POI. A partner, funder, directory, vendor or agency referral does not count. |
| Several URLs (preferred and alternate) | Check the preferred URL first, then the alternate URL, and combine the evidence. |
| Dining | The menu can show secondary categories, but the POI must give the side category real weight: its own menu section and/or enough items. (A breakfast restaurant with a deli needs a deli section or enough deli items.) |

**Common mistakes to avoid**
1. Broader parent when a child fits ("school" when the pages support "religious school").
2. Facility or community categories (event venue, volunteer organization, catering) from an unrelated reference: a link to another organisation, a past event, or a word in another sense.
3. Missing offerings hidden by language.
4. Listing the primary category, or both a parent and its child.
5. Counting links and referrals (other agencies, partners, funders) as the POI's own service.
6. A store category from one or two items.

### Step 5: Order the list

No scores or tiers; weigh these signals, strongest first:
1. **Prominence:** page title, heading or main navigation tab > About / Services menu items > one-line mention in body text > deep sub-pages.
2. **Breadth and depth:** a dedicated page with details beats a one-line mention. Hospitals: more listed services ranks higher. Dining: larger share of the menu ranks higher.
3. **Frequency:** repeated across pages ranks higher than appearing once.
4. **Core versus side:** the main business line ranks above a side line.
5. **Source:** official web page > social media > reviews and local knowledge.

The POI's own name is a strong prominence signal (a category named in "X Climbing **And Fitness**").

### Step 6: Choose the final answer type

| Situation | Answer |
|---|---|
| One or more categories have evidence | Tick them (and/or enter Other). Do not tick None or Cannot Verify. |
| Sources load, and the POI offers nothing beyond its primary category (or nothing is supported by evidence) | **None** |
| No source at all: official site broken or missing, no official social media, no reviews, no online presence | **Cannot Verify** |
| The site does not load, but official social media shows offerings | Use the social media evidence. |
| Site blocked only in your country | Release the survey: Other, "International Access Restriction" (see Step 2). |

Never tick a category together with None or Cannot Verify.

### Step 7: Check, then write the answer
Run `catlist.py check --primary <primary> <your ordered list>` and fix every PROBLEM. Then give the output below.

## Output format

```
## Alternate Categories: <POI name> (Request <ID>)

Primary category: <raw>  [<description in a few words>]
Sources read: <URLs actually opened>

### Answer
Tick:
- [x] <suggested category>        (rank n)
Other: <category or blank>          (rank n)
None / Cannot Verify: <ticked or not>

### Ordered list with evidence
1. <raw category>: <short quote or paraphrase> (<where: URL / nav tab / menu section>)
2. ...

### Considered and left out
- <category>: <why: no evidence / parent of X / description rules it out / fewer than 5 items / other branch only / link to another organisation>

### Comments/Evidence (paste)
<see below>

### Uncertain points
- <anything the rater should check before submitting>
```

**Comments/Evidence box.** Mandatory. Write it in plain **English**, short, no personal information (no staff names, phone numbers or emails). Include:
- The numbered list, most relevant first, so the order is recorded (the tick boxes cannot show it).
- For each category: a short quote or paraphrase and where it is (URL or page section).
- Any category in Other, and why it was needed.
- For None: what was checked and that nothing beyond the primary was found. For Cannot Verify: what failed (site down, no social media, no reviews).
- Optional: one line on anything unusual (wrong-looking primary category, a likely offering left out for lack of evidence, an offering with no category in the list).

Example (an invented bakery):
```
Ordered by relevance:
1. dining.cafe.coffee_shop - "Coffee & Espresso" menu section, 14 drinks (example-bakery.com/menu)
2. dining.restaurant.sandwich_shop - "Lunch Sandwiches" menu section, 8 items (example-bakery.com/menu)
3. consumer_sector.event_service.catering_service - "Catering" main nav tab with order form (example-bakery.com/catering)
Sources: example-bakery.com (home, menu, catering). Shop page lists 3 jars of jam only, so no store category.
```

**Other box with several values.** The box is one line, and the guideline does not say how to enter more than one value. Enter the highest-ranked category that is not among the suggestions. If more than one is needed, put them in rank order separated by commas, keep the full ordered list in the comment, and tell the user the box format is unconfirmed.

## Rulings where the guideline is unclear or contradicts itself

1. **None vs Cannot Verify.** Section 2 and the task screen make them separate options; section 8 says "return none and flag it 'cannot verify'". Ruling: follow the screen. Pick **Cannot Verify** when no source is available; pick **None** when sources were read and nothing qualifies. Never both.
2. **Unsure offerings.** Section 8 allows "list it last and add a note"; DON'T rule 4 says leave it out. Ruling: leave it out by default. List it last only when there is one clear but thin piece of official evidence (for example a single nav label whose page you could not open), and say so in the comment and in "Uncertain points".
3. **Generic navigation labels.** The church example takes food bank and soup kitchen from the menu label "Breakfast on Boulevard". Ruling: a label counts when it names a specific program the POI runs; open its page to confirm what it is whenever possible. A generic label (Serve, Resources, Get Involved) never counts on its own.
4. **Store categories from merchandise.** The church store (logo hoodies, beanies, blankets, 6+ items) became `shopping.store.gift_shop`. Ruling: branded merchandise of 5+ items can be listed as the closest store category; check the description.
5. **Order.** The tick boxes cannot hold an order; record it in the comment.
6. **Independent brand inside the POI** (for example a Starbucks inside a store). The guideline counts entities that "operate inside or under the POI" but does not say whether an independently branded tenant counts. Ruling: count it only if the POI's own site presents it as part of its offer (for example "our in-store cafe"); note the doubt in the comment.
7. **Old category paths in the POI guideline.** Some examples use old paths ("dining ➡ bakery cafe"; the current list has `dining.cafe.bakery_cafe`). Always take the path from the current list.
8. **Primary category that looks wrong.** Do not "fix" it here. Apply the rules to it as given, and you may list the POI's true main identity as an alternate if the rules allow, with a comment.

## Self-check before answering

- [ ] I opened the POI's own website (this location's page) and its sub-pages, or said clearly that it failed.
- [ ] Every category has a quote or paraphrase and a location.
- [ ] Every category exists in the list, and I read its description; none is ruled out by its description.
- [ ] No category is the primary or an ancestor of it.
- [ ] No parent is listed with its child.
- [ ] Store categories have at least 5 items I could count; dining side categories have their own section or enough items.
- [ ] No category whose description says "DO NOT USE"; no offering counted twice under two branches.
- [ ] Nothing comes from a partner, link, past event, one-off item, generic label or word in another sense.
- [ ] Nothing comes from another branch or the brand in general.
- [ ] At most 10, in order, and the order is written in the comment.
- [ ] `catlist.py check` shows 0 problems (or I explained each one).
- [ ] The comment is in English and has no personal information.
