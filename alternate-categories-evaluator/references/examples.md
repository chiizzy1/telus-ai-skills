# Alternate Categories: examples

Three kinds of example, kept apart:
- **G**: worked examples from the Alternate Categories guideline itself (authoritative).
- **C**: examples from the POI Evaluation guideline's Category section 9. They rate a *primary* category, but they show how the taxonomy and "most specific / best fit" reasoning work, which this task reuses.
- **L**: live tasks analysed with this skill. These are our own reasoning, not guideline answers.

All category paths below were checked with `scripts/catlist.py`.

## Index by situation

| Situation | See |
|---|---|
| Dining: side categories from menu sections | G1, C5 |
| Kids business: camps and parties | G2, L1 |
| Church: child care, social services, store | G3 |
| Ordering by navigation prominence | G3 |
| Store category needs 5+ items | G3, L1 (pro shop) |
| Hidden by language | G4 |
| Most specific category / child beats parent | C1, C4, C6, C7 |
| Too specific / misleading category | C1, C2, C5 |
| Category in another top-level group | C3, L1 |
| Gift shop inside a cathedral (side offering) | C8 |
| Brand with many locations | L1 |
| Primary category that looks wrong | L1 |
| Description of a suggested category rules it out (incl. DO NOT USE) | L1 |
| Parent vs child covering different offerings | L1 (fitness_classes) |
| Same offering under two branches | L1 (yoga) |
| Two official pages conflict | L1 (camps) |

---

## G1. Big Apple Bagels (guideline worked example)

- URL: https://bigapplebagels.com
- Primary: `dining.restaurant.sandwich_shop.bagel_shop`
- Guideline answer, in order:
  1. `dining.cafe.deli_cafe`
  2. `dining.cafe.bakery_cafe`
- Guideline reasoning: "This POI has a separate menu section for deli sandwiches which qualifies it for dining.cafe.deli_cafe and a section for muffins and coffee which qualifies it for dining.cafe.bakery_cafe."
- What the screenshots show: the OUR MENU dropdown lists Breakfast Sandwiches, Deli Sandwiches, Bagels, Muffins, Coffee; the hero says "BREAKFAST • LUNCH • MUFFINS • COFFEE"; a Deli Sandwiches page ("SANDWICHES MADE TO ORDER", Turkey Club, BLT). A CATERING tab and a "WE CATER" tile are also visible, but the guideline does not list catering.
- Lessons:
  - A **dedicated menu section** is enough evidence for a dining side category (Dining vertical rule).
  - Deli ranks above bakery: it has its own page and is the larger side line.
  - Bagels themselves are the primary category, so they are not repeated.
  - The guideline's list does not claim to be complete; do not read "catering was not listed" as a rule against catering. Judge catering on its own evidence (a CATERING nav tab is prominent evidence of a lasting service).

## G2. KidStrong Lexington (guideline worked example)

- URL: https://www.kidstrong.com/lexington (the location page of a franchise brand)
- Primary: `travel_and_leisure.activity_center.family_fun_center.kids_fun_center.kids_gym`
- Guideline answer ("some alternate categories would be"):
  1. `travel_and_leisure.summer_camp.day_camp`
  2. `consumer_sector.event_service.event_planning.childrens_party_service`
- Guideline reasoning: "This POI provides summer/day camps and children's birthday parties."
- What the screenshot shows: the Lexington page with nav tabs BABYSTRONG, CAMPS, PARTIES, PARENTS NIGHT OUT, SCHEDULE, WAIVER, OWN A FRANCHISE, FIND A CENTER, SHOP; headline "KIDS' SUMMER & SCHOOL BREAK CAMPS IN LEXINGTON, KY"; camp card "Ages 4-9 … No KidStrong membership required".
- Lessons:
  - **Seasonal camps count** (DO rule 1).
  - Day camp, not summer camp: the camps are daytime programs. `summer_camp` is the parent; its description says "For daytime-only programs, use category Day Camp".
  - Parties are a different top-level group (`consumer_sector.event_service…`).
  - Use the **location page** ("Lexington" pill) of a brand site.
  - OWN A FRANCHISE and FIND A CENTER are brand-level; they are not this POI's offerings.

## G3. First Christian Church, Edmond (guideline prioritization example)

- URL: http://www.fccedmond.org
- Primary: `association_or_organization.religious_organization.church.christian_church`
- Guideline answer, built up step by step:
  1. `consumer_sector.local_service.day_care_service.child_care_service`: "We can see "Child Care Center" in the top navigation tab so that would be top alternate category."
  2. `association_or_organization.social_services.food_bank`
  3. `association_or_organization.social_services.soup_kitchen`: "hovering over Serve gives us "Breakfast on Boulevard" which is a food bank/soup kitchen kind of service so this gives us 2 more alternates."
  4. `shopping.store.gift_shop`: "Clicking on Resources shows us a Store offering which has more than 5 items."
- What the screenshots show: header with a highlighted "Child Care Center" button, then About, Age Groups, Serve, Resources, Give, "Church Online". Serve menu: "Serve", "Breakfast on Boulevard". Resources menu: "Store", "News", "Next Steps". Store page: Fisherman beanie $18, Adult Hoodie from $32, Adult Sweatshirt from $30, Youth sweatshirt $25, Medium Sherpa blanket $35, Large Sherpa blanket $45, and more below (at least 6 items, all with the church logo).
- Lessons:
  - **Ordering:** a main-navigation button outranks items inside a dropdown, which outrank items found on a deeper page.
  - **A named program the POI runs counts** ("Breakfast on Boulevard" is run by the church). One clear offering can support two categories when it fits both.
  - **Store with 5+ items:** branded merchandise became `gift_shop`. With fewer than 5 items, no store category at all.
  - Generic labels ("Serve", "Resources", "News", "Next Steps") are not offerings on their own; only what is under them.
  - Worship itself is the primary category, so it is not listed.

## G4. "Pathshala" (guideline common mistake 3)

A temple's page says "Pathshala" (Hindi: school) for its religious classes. Reading only English keywords misses it. Read the page in its own language and map the meaning: `civil_service.educational_institution.specialty_school.religious_school`. Also common mistake 1: pick "religious school", not the broader "school".

---

## C1. Shizen, San Francisco (POI guideline 9.4)

A vegan sushi restaurant that also serves ramen and izakaya dishes. The best primary is `…japanese_cuisine.sushi_restaurant`; `…japanese_cuisine` alone is "Approximate" (accurate but less specific); `ramen_restaurant` is a small part of the menu ("it is something they do, and someone might want to visit Shizen for"); `gyudon_restaurant` is wrong (no beef bowls; all vegan).
- For this task: if sushi were the primary, ramen could be an alternate only if the ramen section has real weight (Dining rule); gyudon never.

## C2. Old Navy (POI guideline 9.4)

`clothing_store` is right; `womens_clothing_store` and `mens_clothing_store` are "potentially misleading": true of part of the store but too specific for its identity.
- For this task: if the primary is `clothing_store`, do not add `womens_clothing_store` as an alternate unless the evidence shows a distinct women's range or section; even then it is a child of the primary and must be clearly supported.

## C3. McDonald's headquarters (POI guideline 9.2)

The Chicago address is the corporate headquarters, not a restaurant. The right category, `commercial_sector.real_estate.corporate_campus.corporate_headquarters`, is in a different top-level group. Lesson: search outside the primary's top-level group.

## C4. St. Theresa School (POI guideline 9.4)

`civil_service.educational_institution.school` is too broad for a Catholic school; `…specialty_school.religious_school` is the specific fit.

## C5. Panera Bread (POI guideline 9.4)

Best fit "bakery cafe" (current path `dining.cafe.bakery_cafe`). `soup_restaurant`: soup is on the menu but not dominant. `dining.restaurant`: true but too broad.
- For this task: soup could be an alternate only if it has its own menu section with real weight.

## C6. Shiva-Vishnu Temple and C7. St. Patrick's Cathedral (POI guideline 9.4)

`temple.hindu_temple` beats `temple`; `church.cathedral` beats `church`. A wrong sibling (`buddhist_temple`, `kingdom_hall_of_jehovahs_witnesses`) is Incorrect. Lesson: use the child the evidence supports, and never a sibling of another faith.

## C8. St. Patrick's Cathedral gift store (POI guideline 9.4)

The guideline's `shopping ➡ store ➡ bookstore ➡ religious goods store` (old path; the current list has `shopping.store.religious_goods_store`) is Incorrect as the *primary*: "St. Patrick's Cathedral may contain a gift store, but is primarily not a shopping POI." For this task the same store is a candidate *alternate* category, if it is run by the cathedral and sells at least 5 items.

## C9. Paris Las Vegas Hotel & Casino (POI guideline 9.4)

Primary `travel_and_leisure.travel_accommodation.hotel`; `casino` is "an important part of the hotel". For this task, `travel_and_leisure.casino` is a strong alternate (prominent, lasting, in the name).

---

## L1. High Point Climbing And Fitness, Orlando (live task, Request 730178343, 13 Dec 2026)

Our analysis, not a guideline answer. Two research passes: the brand homepage and the Orlando page, then (blind test of this skill) the Orlando sub-pages /offerings, /youth, /parties-groups, /rates, /classes, /yoga. The brand has several gyms in TN, AL and FL; only Orlando pages count. The class schedules load in a widget that a plain fetch cannot read.

- Primary shown: `travel and leisure ➞ rock climbing` = `travel_and_leisure.rock_climbing`. Its description is for **natural** rock ("For indoor artificial climbing walls, use category Climbing Gym"), so the primary looks wrong. Rules still apply as given: `travel_and_leisure` is an ancestor and cannot be listed; `climbing_gym` is not an ancestor, so it can be.
- Suggested tick boxes (15): gym; outdoor_sports_store; pickleball_club; yoga_studio; fitness_center; challenge_course; climbing_club; sports_and_activities; fitness_classes.health_training; yoga_school.yoga_classes; climbing_gym.bouldering_gym; climbing_gym; social_club.sports_club; zip_lining; fitness_classes.

Proposed answer, in order:
1. `travel_and_leisure.climbing_gym`: "Bouldering, top rope, lead, Kid Zone…"; "a 52-foot-tall rope climbing area … along with a large bouldering and training area"; a competition speed wall (Orlando page). Not `bouldering_gym`: its description is for bouldering-only gyms.
2. `travel_and_leisure.health_club.fitness_center.gym`: "a fitness area with weights, strength and aerobic machines"; "our full fitness and cardio gym"; "Fitness" in the POI name. Description ("exercise machines and free weights for independent use") fits.
3. `travel_and_leisure.health_club.fitness_center.fitness_studio.yoga_studio`: "a yoga studio"; gentle or power flow classes; /yoga: "All classes are FREE with access to the gym!"
4. `travel_and_leisure.social_club.sports_club.climbing_club`: "Join our climbing Clubs and Teams" (Orlando page); /youth shows a Clubs & Teams roster and an Interscholastic Climbing League; /rates lists ropes and boulder leagues. The description's line "For indoor climbing gym facilities, use category Climbing Gym" is about the facility, not the clubs it runs, so the club can be listed as well. Borderline; put the evidence in the comment.
5. `civil_service.educational_institution.specialty_school.sports_school.fitness_classes`: "yoga and fitness classes of all kinds" (core class, power flow) plus "personal training offerings". Several kinds of classes plus personal training, so the parent, not `health_training` (SKILL.md Step 3 rule 8).
6. `civil_service.educational_institution.specialty_school.sports_school.sports_coaching` (Other, optional): climbing classes "Top rope, lead, technique, training, multi-pitch, anchor building", weekly technique clinics. Description: "coaching of athletes to learn or improve … a specific sport". A judgment call; no suggested box covers climbing instruction.

Unclear, check on the live site before adding:
- `travel_and_leisure.summer_camp.day_camp` (Other): the Orlando page says "High Point camps teach kids 5-14 years old about rock climbing" and "enroll in a seasonal camp", but the camp list on /youth named only other branches when tested. Two official pages conflict: trust the camp list unless Orlando dates appear.
- `consumer_sector.event_service.event_planning.childrens_party_service` (Other): the Orlando page has a "Groups" main tab, "Book your child's next birthday party with us" and a Multi-Purpose Room for 30 guests; the blind test read the party copy as booking at the Downtown gym. Confirm that the Orlando booking link books Orlando.

Left out:
- `fitness_center`: parent of gym and yoga_studio. `social_club.sports_club`: parent of climbing_club.
- `bouldering_gym`: too narrow; parent `climbing_gym` listed.
- `health_training`: child of the listed `fitness_classes`.
- `yoga_classes`: the same yoga offering as `yoga_studio` (one offering, one category).
- `sports_and_activities`: description says "[DO NOT USE]".
- `outdoor_sports_store`: "a pro shop" with no items to count, and the description (camping, fishing, biking) fits poorly.
- `zip_lining`: the "High Point Zip Adventure" is a separate Ruby Falls attraction in Tennessee.
- `pickleball_club`, `challenge_course`: no evidence.
- Child care, massage: a bare "Child Care" heading on /youth and one word "massages" on /rates. Too thin.

Lesson from the blind test: a first pass over the main location page missed the leagues and the climbing classes, and took camps and parties at face value. Open every sub-page under the location's navigation before deciding.
