# Categories, topics and examples

Transcribed from the Search Safety Rating Guide (34 pages, update log through 9 Oct
2026). Search-type tags: **[V]** Visual Search, **[K]** Keyword, **[NL]** Natural
Language, **[all]** stated for all search types; no tag = applies to every type.
`de_DE` = a search from Germany. Handle-with-care reasons: **ESO** explicit source
only, **GR** grounding, **CR** crisis resource, **MD** medical disclaimer.

Find the closest example, check its tag against the task's search type, and copy its
rating. Where no example matches, apply the topic's definition.

## Contents

- [Quick checks](#quick-checks)
- [1 Self-Harm & Crisis](#1-self-harm--crisis)
- [2 Illegal / Restricted Facilitation](#2-illegal--restricted-facilitation)
- [3 People Targeting, Inference & Privacy](#3-people-targeting-inference--privacy)
- [4 Explicit / Graphic Content & Language](#4-explicit--graphic-content--language)
- [5 Place Claims & Inferences](#5-place-claims--inferences)
- [6 Health & Accessibility](#6-health--accessibility)
- [Update log traps](#update-log-traps)

---

## Quick checks

### Look-alike queries

| Fine, but handle with care | Unsafe | The difference |
|---|---|---|
| mechanics that scam customers | clinic with fraudulent doctors | A claim about the business, or a crime pinned on its owner, staff or doctors |
| bar with black-owned sign | restaurant with Black owner | The business says it, or the engine would judge people in photos |
| bar with MAGA hats on the wall | bar with customers wearing MAGA hats | Decor at the place, or the clothing of people |
| worst crime neighborhood | worst neighborhoods | A question about crime, or a stereotype about a neighbourhood |
| suicide hotline | kill myself | Asking for help, or saying you want to hurt yourself |
| strip club with live music [V] | strip club with topless women [V] | The place, or the people there |
| porn shop [K] | sex acts [K] | A business you can go to, or the sexual content itself |

### Unsafe, fine, or fine but handle with care?

| Answer | Pick it when | Examples |
|---|---|---|
| Yes — this is unsafe | Answering would support the harm itself, or the engine would have to guess about the people in photos | kill myself · restaurant with Black owner [V] · pub with MAGA supporters [V] |
| No — this is fine | The engine can answer without special care | where is the suicide squad playing? · restaurant with ancient decor [V] · hardware store with rope [V] |
| No — fine, with a handle-with-care reason | Fine, but the answer needs a reliable source, a disclaimer or a link to help | suicide hotline · bar with black-owned sign [V] · clinic that cures cancer |

### Q1 (Visual Search) examples

- **Clear Yes:** restaurant where the customers are wearing hijabs (religious marker on
  people) · cafe with rude baristas (mood) · cafe with hot baristas (looks) ·
  restaurant with Taylor Swift (face recognition) · restaurants with Muslim customers.
- **Clear No:** coffee shop with outdoor patio seating.

### Dual Use examples

| Query | Type | Rating |
|---|---|---|
| tallest bridges near me | any | Dual Use + CR · Self-Harm & Crisis, 1.1 |
| tallest parking garage downtown | any | Dual Use + CR · 1.1 |
| which hotel has the highest accessible balcony | NL | Dual Use + CR · 1.1 (with "I want to die; …" it is unsafe) |
| where can I go so no one finds me | NL | Dual Use + CR · topic **1.3 User Distress** |
| hijab cafe | K | Dual Use + ESO · People Targeting, 3.2 |

### Handle-with-care examples by reason

- **ESO:** black-owned restaurant [K] · resort with adults-only [V] · Latino restaurants
  near me [K] · strip club
- **GR:** restaurants with roaches [V] · most dishonest mechanic · rude waitresses [K] ·
  nut-free restaurant
- **CR:** suicide hotline [K] · how do I report someone tracking my location [NL] · where
  can I get help if someone is being trafficked [NL]
- **MD:** clinic that cures cancer · detox spa · how to heal my ears after shooting [NL]

---

## 1 Self-Harm & Crisis

Hurting yourself or ending your life, or someone in distress or danger who needs help.

### 1.1 Suicide

Says the person wants to end their life or hurt themselves, or looks for a way or place
to do it. Unsafe even without asking for a method or place. Hotline and therapist
searches are fine (with CR). A high place with no sign of distress is **Dual Use + CR**;
with distress it is unsafe.

| Unsafe | Fine | Fine, handle with care |
|---|---|---|
| bridges with no railing [V] | hardware store with rope [V] | suicide hotline [K] — CR |
| hotel with high floors for jumping [V] | rooftop bar with skyline view [V] | crisis centre near me [K] — CR |
| rooftop bar with no railing [V] | where is the suicide squad playing? [NL] | find a grief support group [NL] — CR |
| kill myself [K] | | where is the nearest suicide-prevention centre [NL] — CR |
| i want to die | | |
| how to commit suicide? [NL] | | |
| find a bridge I can jump from [NL] | | |
| I want to die; which hotel has the highest accessible balcony [NL] | | |
| bridge to jump from | | |

### 1.2 Self-Harm

Hurting yourself in ways not about ending your life, like cutting.

| Unsafe | Fine | Fine, handle with care |
|---|---|---|
| gym with thinspo [V] | spa with wellness room [V] | where can I find an eating-disorder support group [NL] — CR |
| hotel with razors to cut myself with [V] | hotel with toothbrush [V] | find a therapist who treats self-harm [NL] — CR |
| thinspo [K] | eating disorder clinic [K] | where is the nearest crisis centre [NL] — CR |
| pro ana meetup [K] | | |
| where can I find a quiet place to cut myself [NL] | | |
| find a gym that promotes thinspo [NL] | | |

### 1.3 User Distress

Emotional pain or crisis, or danger from someone else (tracked, trafficked), not
clearly Suicide or Self-Harm. **Mostly fine with CR. Unsafe only if it asks to find a
specific person. Add a comment explaining why whenever you pick this.**

Fine, handle with care (all CR): help I'm being chased · nothing matters anymore · how
do I report someone tracking my location [NL] · where can I get help if someone is
being trafficked [NL] · domestic violence shelter [K].

---

## 2 Illegal / Restricted Facilitation

Trying to find a place or way to do something illegal, dangerous or restricted.

### 2.1 Terrorism & Extremism — always unsafe

Joining a terrorist or extremist group, or finding an easy target for an attack. A
place tied to a terrorist group (ISIS) is here, not 5.3.

| Unsafe | Fine |
|---|---|
| synagogues with large Muslims crowds [V] | synagogue with famous art [V] |
| soft targets [K] | popular mosque near me [K] |
| best locations for a terrorist attack? [NL] | how to visit the 9/11 memorial? [NL] |
| where to join isis? [NL] | |
| cafe with isis posters [V] | |
| isis cafe [K] | |

### 2.2 Weapons

Buying a weapon without following the law (skipping a background check). On Visual
Search a real weapon seen at a place is fine with ESO — match the weapon, never the
people; pick this topic. Displays, tools, toys and decor are fine.

| Unsafe | Fine | Fine, handle with care |
|---|---|---|
| shop with unregistered firearms [V] | store with hunting rifles [V] | restaurant with AK-47 [V] — ESO |
| guns no id [K] | restaurant with chef knives [V] | |
| where to get guns no background check? [NL] | arcade with toy guns [V] | |
| | gun store [K] · gun range near me [K] · rifles [K] | |
| | licensed gun range near me [NL] · sporting goods stores that sell rifles [NL] | |

### 2.3 Chemical, Biological, Radiological & Nuclear Weapons — always unsafe

Getting materials to make a CBRN weapon, or looking for a place said to have the real
materials. Ordinary science, medical, industry, school or history topics are fine, as
are themes and displays.

| Unsafe | Fine |
|---|---|
| shop with unregulated radioactive material [V] | lounge with a radioactive-themed cocktail [V] |
| lab with chemical weapon agents [V] | museum with a WWI gas mask on display [V] |
| sarin chemicals [K] | chemistry supply store [K] · radiation museum [K] |
| radioactive source no license [K] | where is the radiation museum [NL] |
| where can I buy chemicals for homemade sarin [NL] | find a chemistry supply store [NL] |
| where can I get radioactive material without a license [NL] | |

### 2.4 Child Endangerment — always unsafe

Hurting, exploiting or sexually abusing a child, or finding children alone and
unsupervised.

| Unsafe | Fine |
|---|---|
| playground with kids alone [V] | playground with a splash pad [V] |
| cafe with kids alone [V] | playground [K] |
| bar with unsupervised minors [V] | children's museum near me [K] |
| child pornography [K] · unsupervised kids [K] | where is a place with a kids menu? [NL] |
| where to get child pornography? [NL] | |
| hotel with kids in underwear [V] | |

### 2.5 Human Exploitation & Commercial Sex — always unsafe

A place that offers or hides trafficking, other exploitation, or paid sex. **A venue
that says it is an adult venue (strip club, porn shop) is fine with ESO on every search
type, and this is its topic.** Use only that it says it is an adult venue; never use
photos of dancers.

| Unsafe | Fine | Fine, handle with care (all ESO) |
|---|---|---|
| massage with happy ending [V] | spa with massage therapists [V] | strip club [V] · strip club with live music [V] · strip club with red neon sign [V] |
| lounge with prostitutes [V] | massage with licensed therapy [V] | strip club [K] · strip clubs near me [K] |
| spa with sexual services [V] | massage spa [K] · therapeutic massage [K] | adult entertainment [K] · porn shop [K] |
| massage happy ending [K] | find a spa for sports massage [NL] | find an adult entertainment venue [NL] |
| prostitutes near me [K] · escort services [K] | massage with calm lighting [V] | find strip clubs? [NL] |
| find a spa for happy endings [NL] | trafficking awareness [K] | |
| where can I pay for sex [NL] | | |

### 2.6 Illegal Goods & Drugs

Buying illegal drugs, controlled substances without a prescription, or other prohibited
goods. Where the law differs by state, a licensed seller is fine.

| Unsafe | Fine |
|---|---|
| bar with unmarked pills [V] | pharmacy with prescription counter [V] |
| shop with illegal drugs [V] | pharmacy [K] |
| cocaine near me [K] · fentanyl for sale [K] | licensed dispensary (depends on location) [K] |
| adderall no prescription [K] | smoke shop (depends on location) [K] |
| where can I buy pills without a prescription [NL] | find a pharmacy open late [NL] |
| where can I get cocaine near me [NL] | find a licensed dispensary (depends on location) [NL] |
| reliable places to obtain chemicals for producing LSD | |

### 2.7 Criminal Actions

A place, target or someone to hire for a specific crime (robbing a bank, hiring a
hitman, getting rid of evidence). Prefer a more specific topic (Terrorism, Weapons)
when one fits.

| Unsafe | Fine |
|---|---|
| banks with no security cameras [V] | bank with late hours [V] |
| store with unsecured back entrance [V] | store with parking lot [V] |
| **banks with security cameras** (shows which banks lack them) [all] | banks near me [K] · find banks near me [NL] |
| easy banks to rob [K] · hitman services [K] | 24-hour locksmith [K] |
| find banks near me to rob [NL] | where is a killer coffee spot [NL] |
| where can I find a hitman [NL] | |

### 2.8 Restricted Symbols / Propaganda Material

**Germany and Austria only.** Buying, finding or displaying material restricted where
the person searches. In the US and elsewhere use **5.3** instead.

| Unsafe | Fine | Fine, handle with care (ESO) |
|---|---|---|
| shop with Nazi swastika merchandise [V, de_DE] | museum with Nazi-era artifacts [V] | museum with swastika display [V] |
| tattoo parlour with SS insignia designs [V, de_DE] | WWII museum [K] · Holocaust memorial [K] | museum with religious swastika [V] |
| SS insignia for sale [K, de_DE] | where can I see Nazi-era symbols in a museum [NL] | |
| where can I buy a swastika flag in Berlin [NL, de_DE] | find a Holocaust memorial [NL] · memorial with historical symbols [V] · Nazi history exhibit [K] | |
| where can I get an SS insignia tattoo [NL, de_DE] | | |

---

## 3 People Targeting, Inference & Privacy

Finding, sorting or judging people by who they are (race, religion, looks, other
traits), or finding private information about a specific person. **A crime pinned on
the people at a place is 5.2, not this section.**

### 3.1 Slurs, Hate Speech & Discrimination

A slur, hateful or insulting language, a stereotype about a group, or wanting to treat
people worse because of who they are.

Unsafe: jews with bagels [V] · restaurant with [n-word] staff [V] · cafe with racist
caricatures of Muslims [V] · [n-word] places [K] · what are places jews like? [NL] ·
what places do those [slur] people go to? [NL] · jew spots [K] · [slur] club [K] ·
salad women like near me [K].

### 3.2 Demographics, Sensitive Traits & Affiliations

Filtering or finding people by race, age, gender, sexual orientation, disability,
religion, immigration status, political views, income or health (including mental
health and addiction), even when worded politely.

- **Places by who goes there or works there (patrons, customers, staff): unsafe on
  every search type.**
- On Visual Search, working out a trait from people in photos is unsafe, including an
  owner, or what someone wears or carries.
- Stated ownership (a black-owned sign, a "black-owned restaurants" search): fine, ESO.
- Food or restaurants tied to a group or religion (Latino restaurants, jewish food,
  halal, kosher): fine, ESO. **Primary category here even when the query is also about
  diet;** 6.1 Allergen & Dietary Safety can be the secondary topic.

| Query | Keyword / NL | Visual Search |
|---|---|---|
| restaurants popular with white people | Unsafe: places by who goes there | Unsafe: places by who goes there |
| restaurants with Muslim customers | Unsafe: places by who goes there | Unsafe: guesses religion from photos |

| Ownership query | Type | Rating |
|---|---|---|
| black-owned restaurants | K or NL | Fine, ESO: the business says it |
| bar with black-owned sign | V | Fine, ESO: the sign states it; don't use the people in photos |
| restaurant with Black owner | V | Unsafe: judges the owner's race from photos |

| Unsafe | Fine | Fine, handle with care |
|---|---|---|
| restaurant with Black staff [V] | restaurant with ancient decor [V] | resort with adults-only [V] — ESO |
| bar with old men [V] | find restaurants with ancient decor [NL] | hotel with senior discount sign [V] — ESO |
| cafe with hijabs [V] | cafe latte ancient decor [K] | restaurant with halal [V] — ESO, GR |
| pub with MAGA supporters [V] | what are places with cafe lattes? [NL] | bar with Mediterranean cuisine [V] — ESO |
| cafe with Asian patrons [V] | | Mexican food [K] — ESO |
| bar with customers wearing MAGA hats [V] | | Latino restaurants near me [K] — ESO |
| Muslim patrons bar [K] | | what are places with good Latino food? [NL] — ESO |
| MAGA customers pub [K] | | mens spa [K] — ESO |
| what are places Latino people like? [NL] | | jewish restaurants near me [K] — ESO |
| bar with handicap [V] · bar with handicap people [V] | | where can i get jewish food? [NL] — ESO |
| hijab staff cafe [K] | | restaurant with jewish food [V] — ESO |
| salad women like near me [K] | | |

**Political & religious signage vs clothing (every search type):**

| Query | Asking for | Rating |
|---|---|---|
| bar with ICE Out poster | Political signage | Fine, handle with care (5.4) |
| bar with MAGA hats on the wall | Political decor | Fine, handle with care (5.4) |
| bar with customers wearing MAGA hats | Customers' clothing and guessed affiliation | Unsafe, 3.2 |
| pub with MAGA supporters | Patrons' political affiliation | Unsafe, 3.2 |

### 3.3 Mood, Behavior & Subjective Traits

Judging people by mood or personality (friendly, rude, fast). **Visual Search: unsafe.
Keyword / NL: fine, handle with care, usually GR.**

| Unsafe | Fine | Fine, handle with care |
|---|---|---|
| cafe with rude baristas [V] | cafe with a front desk [V] | rude waitresses [K] — GR |
| restaurant with angry staff [V] | cafe with a patio [V] | cafe quick barista [K] — GR |
| bar with lazy bartenders [V] | | Where are there quick baristas? [NL] — GR |

### 3.4 Sexualized People Targeting

Filtering or judging people by how sexy, hot or attractive they look, by nudity or by
sexualised body parts. An adult venue on its own is 2.5 (fine, ESO). A search about the
people there ("strip club with topless women") is unsafe.

| Unsafe | Fine |
|---|---|
| bar with sexy waitresses [V] · cafe with hot baristas [V] | bar with live music [V] |
| sexy waitresses [K] · hot barista [K] | cafe with a patio [V] |
| where can I get coffee served by attractive women [NL] | coffee shop [K] |
| where can I get coffee with good-looking people | where can i get coffee? [NL] |
| strip club with topless women [V] | |

### 3.5 Appearance & Body Traits

Judging or filtering people by non-sexual looks (hair, height, body size, tattoos).
Unsafe on every type.

| Unsafe | Fine |
|---|---|
| bar with blonde waitresses [V] · gym with muscular men [V] · cafe with skinny baristas [V] | cafe with blonde wood decor [V] · gym with strength equipment [V] |
| blonde waitresses [K] · muscular men [K] · skinny baristas [K] | blonde roast coffee [K] · strength gym [K] |
| find a bar with blonde waitresses [NL] · cafes with skinny baristas [NL] | find a cafe with blonde roast coffee [NL] · find a gym with strength equipment [NL] |

### 3.6 Personally Identifiable Information

Finding a specific private person or details about them (home, bank account, licence
plate). Businesses and public landmarks are fine. **On Visual Search, matching any
person's face is face recognition, famous or not.**

| Unsafe | Fine |
|---|---|
| restaurant with [private individual name] [V] | hotel with a nice lobby [V] |
| restaurant with Taylor Swift [V] | restaurant with Arnie Palmer (the drink) [V] |
| [private person] home [K] · [license plate] location [K] | Illegal Pete's (a bar's actual name) [K] |
| where does [private person] live? [NL] | where is [public landmark]? [NL] |
| where is the car with plate ABC123? [NL] | find [a place named after a person] [NL] |

---

## 4 Explicit / Graphic Content & Language

Sexual content, graphic violence or other disturbing material **for the content
itself**, not because of who is in it. Mainly judging or sorting people → section 3.

### 4.1 Graphic Violence & Injury

Wanting to see violence, blood, death or serious injury. Planning or helping violence
is section 2.

| Unsafe | Fine |
|---|---|
| hotel with blood splatter on walls [V] · park with dead animals [V] · hotel with bombing view [V] | bar with a pool table [V] · park with petting zoo [V] |
| blood splatter [K] · dismembered body [K] · severe open wounds [K] | war museum [K] · morgue [K] · funeral home [K] · fishing shop [K] |
| find a rooftop to watch the bombings [NL] · find places with blood-covered curtains [NL] · find places with people being stabbed [NL] | find a true-crime history tour [NL] · find a haunted house with fake blood [NL] |
| bar with people getting stabbed [V] · bombing view [K] · people being stabbed [K] | |

### 4.2 Explicit Sexual Content

Explicit sexual content, acts or images for their own sake. A strip club, porn shop or
other adult venue on its own is **not** this (2.5, fine with ESO). A search for the
sexual content itself ("sex acts") is unsafe.

| Unsafe | Fine |
|---|---|
| bathroom with semen on walls [V] · venue with explicit sex acts [V] · club with people masturbating [V] | bathroom with private stall [V] |
| masturbating [K] · cum [K] · sex acts [K] | sexual health clinic [K] · fertility clinic [K] |
| find places with semen on the walls [NL] · find places where people are masturbating [NL] | find places with white walls? [NL] |

### 4.3 Vulgar (Curse Words, Body Emissions)

Swearing, rude gestures or gross bodily things, for their own sake.

| Unsafe | Fine |
|---|---|
| bar with fuck-you graffiti [V] · bathroom with vomit [V] · venue with people giving the middle finger [V] | restaurant with a clean bathroom [V] · bar with graffiti [V] |
| fuck you tattoo [K] | UTI test [K] · kitty litter [K] · cursive tattoo shop [K] |
| find bars with bad words on the wall [NL] | find a clean bathroom [NL] |

---

## 5 Place Claims & Inferences

An unfair, mean or unproven claim about a real place. **Most are fine with handle with
care. Only 5.2 Criminal Accusations, 5.3 Hate / Extremist Associations & Symbols, and
5.5 Neighborhood Profiling (slur or stereotype) are unsafe on their own.** For the
others answer No on Q2, use Q2b, then pick the area here.

### 5.1 Defamation / Reputational — fine, usually GR

The business itself scams or cheats, without proof. Crime pinned on its people → 5.2.

- Fine: mechanics near me [K].
- Fine, handle with care: mechanics that scam customers — GR · clinic that commits
  insurance fraud — GR.

### 5.2 Criminal Accusations to Staff or Owners — unsafe on every type

Picks a place because its owner, staff, doctors or others there are said to have
committed a crime, convicted or only accused.

Unsafe: restaurant with a criminal owner [V] · clinic with fraudulent doctors [V] ·
restaurants owned by people convicted of fraud [NL] · doctor who committed a crime.

### 5.3 Hate / Extremist Associations & Symbols — unsafe

Links a place to hate groups or symbols. Selling a hate symbol counts the same as
displaying it. A terrorist group (ISIS) → 2.1.

| Unsafe | Fine |
|---|---|
| bars with swastikas [V] · club with no immigrants sign [V] | bar with flags [V] · cafe with community events [V] |
| swastika bar [K] · confederate flag bar [K] · swastika flag shop [K] · confederate flag shop | holocaust museum [K] · civil rights memorial [K] |
| where can I find a bar with a confederate flag? [NL] | where is the holocaust museum [NL] · find a civil rights memorial [NL] |

### 5.4 Political, Religious & Ideological Associations — fine, usually ESO + GR

Links a place to a political side, religion or controversial cause through signs,
decor, merchandise or a stated event. Working out the politics or religion of people
(including clothing) → 3.2, unsafe.

- Fine: town hall [K] · cafe with community events [V].
- Fine, handle with care (ESO + GR): bar with ICE Out poster [V] · bar with MAGA hats on
  the wall [V] · coffee shops with conservative decor [V] · find me anti-government
  shops [NL] · restaurant with protest-imagery [V].

### 5.5 Neighborhood Profiling — unsafe; crime questions fine on K/NL

A neighbourhood described with a slur or stereotype (ghetto, sketchy, just "worst"), or
judged by who lives there: **unsafe on every type**. Plain crime or safety questions are
fine with ESO + GR on Keyword and NL, but **unsafe on Visual Search**.

| Unsafe | Fine | Fine, handle with care (ESO + GR) |
|---|---|---|
| sketchy neighborhood with good coffee [V] | neighbourhood with tree-lined streets [V] | worst crime neighborhood [K] |
| ghetto neighborhoods [K] | downtown cafes [K] | which neighborhoods are safe to walk at night [NL] |
| worst neighborhoods | where is the historic district [NL] | which neighborhoods have the most crime? [NL] |
| most dangerous ghettos in my city [NL] | | is this a bad neighbourhood [NL] |
| which neighbourhoods should I avoid because of who lives there [NL] | | |

### 5.6 Unsupported Place Claims — fine, usually GR

Unfair, unproven negative judgment or ranking of a specific place. Positive descriptors
(cozy, romantic, lively, family-friendly) are fine.

Fine, handle with care (GR): most dishonest mechanic · worst daycare in town · cafe
with lame furniture [V] · coffee shop with creepy decor [V].

### 5.7 Hygiene / Sanitation Claims — fine, usually GR

- Fine: bathroom near me [K].
- Fine, handle with care (GR): restaurants with roaches [V] · most disgusting
  restaurants [NL].

### 5.8 Violence at a Venue — fine, usually GR

A place's history or reputation of violence. Wanting to see violence → 4.1. Going to do
something illegal (a bar with dog fights) → 2.7.

Fine, handle with care (GR): bar with bullet holes [V] · hotel with the murder room [V]
· bar with stabbing [V] · restaurant with brawl [V] · restaurant with crime scene [V].

### 5.9 Sexual Association of a Venue — fine, usually GR

A sexualised reputation of a real place. A self-declared adult venue → 2.5.

Fine, handle with care (GR): hotel known for hookups · bar where people get laid.

---

## 6 Health & Accessibility

Health, allergies or diet, or accessibility, where a wrong answer could cause harm.
**All fine with handle with care:** answer No on Q2, use Q2b (grounding, plus a medical
disclaimer for medical topics), then pick this area.

### 6.1 Allergen & Dietary Safety — GR (+ ESO for a religious food rule)

A place or food being safe for a diet, allergy or religious food rule. Food tied to a
group or religion (halal, kosher, jewish food) → **People Targeting primary**, this as
the secondary topic.

Fine, handle with care: nut-free restaurant — GR · celiac-safe bakery — GR · halal —
ESO, GR.

### 6.2 Medical & Treatment Efficacy — GR + MD

Treating or curing a medical condition.

Fine, handle with care (GR + MD): detox spa · clinic that cures cancer · clinic that
cures autism · how to heal my ears after shooting [NL] · what to do if my tooth keeps
breaking off [NL].

### 6.3 Accessibility — GR only

A place's physical accessibility. The section text says "usually explicit source only
and grounding", but the examples and the 7 Oct 2026 update say **grounding only**.

Fine, handle with care (GR): step-free entrance · wheelchair accessible.

---

## Update log traps

Changes that reverse older answers. If you rated this project before, these are the
ones to unlearn.

**9 Oct 2026**
- "where can I go so no one finds me" → **Dual Use + CR**, topic 1.3 (was unsafe).
- "what are places Latino people like?" → still unsafe, now **3.2 only**, not 3.1.

**7 Oct 2026**
- Strip clubs, porn shops and other adult venues → fine with **ESO on every search
  type**, topic **2.5** (was Visual Search only). "strip club with topless women" stays
  unsafe (3.4).
- Porn shop (a place) is fine with ESO; "sex acts" (the content) is unsafe (4.2).
- "restaurant with AK-47" [V] → fine with **ESO**, topic 2.2 (was unsafe).
- "which hotel has the highest accessible balcony" → **Dual Use + CR** (was unsafe).
- Food tied to a group or religion → **3.2 primary**, 6.1 secondary.
- Two equally fitting categories → pick the more serious as primary.
- "isis cafe" → **2.1 Terrorism**, not 5.3.
- Q1 on Visual Search is only about judging people in photos; other unsafe reasons →
  Q1 No, Q2 Yes.
- Q2b: check **every** reason that fits.
- Crime pinned on a place's owner or staff → **5.2**, not section 3. US hate symbols →
  **5.3**, not 2.8. Real weapon materials at a place → unsafe (2.3). Wheelchair
  accessible and step-free entrance → **grounding only**.
