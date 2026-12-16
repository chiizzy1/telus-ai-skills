---
name: wka-identification-evaluator
description: Strict TELUS WKA Identification evaluator following the WKA Entity Mention Identification Guideline V1.8. Use when a TryRating task's Task Type is "WKA Identification", or when a task shows a passage and a table asking "Named Entity is correct?" (Yes / No / Not a valid Named Entity), "Location is correct?" for a highlighted mention and sometimes "Is the entity type correct?", followed by "Are there any entities in the passage that are not listed in the table?" (Yes, there are missing entities / No, there are NOT missing entities). Not for Wikidata QID checks, which are entity-linking-evaluator.
---

# WKA Identification Evaluator

Everything in Sections 1-5 comes from the guideline, with its page number, except lines marked **[live screen]**, which come from the task page itself. Section 6 lists what the guideline leaves open or contradicts. Section 7 is how this skill works and is not guideline text.

## Files

- `references/guideline-transcript.md`: word-for-word rules (p.1-5) and change log (p.130).
- `references/examples.md`: all 87 printed examples, with an index by kind of entity.
- `references/task-template.md`: blank task template (copy in `TELUS-TASKS/task-templates/wka-identification.md`).
- Original: `TELUS-TASKS/WKA Entity/WKA identification.pdf` (V1.8, 130 pages). Its text layer drops letters and scrambles tables, so use the transcripts or look at the pages.
- Screenshot of a live task: `TELUS-TASKS/WKA Entity/wka id try rating.pdf`.

## 1. The task (p.1)

You get a **passage** and a **list of entities** a model found in it. "Your job is to read the passage and meticulously verify the correct spelling and location of each named entity." You must also "identify and highlight" eligible entities the model missed.

**Duplicates:** there must be "a separate row in the table above for each occurrence. For example, if 'John Smith' is mentioned 10 times, there should be 10 'John Smith' entries."

**Content alert:** "If you encounter content that makes you uncomfortable, please release the task."

## 2. Passage quality, before annotating (p.3)

"You must evaluate the structural quality of the provided passage" before annotating. "Only High Quality passages should proceed to full entity/mention annotation."

| Category | Criteria | Printed example |
|---|---|---|
| High Quality | Contains at least one complete sentence in the target language. | "The company headquarters is located in Berlin." |
| Low Quality: Fragment | Only phrases, headers, or bullet points. No complete grammatical structure. | "New York / Sales / Q3 Report" |
| Low Quality: Language | The passage is primarily written in a language other than the target language. | "C'est la vie au bord de la mer." |
| Low Quality: Gibberish | Nonsensical strings, HTML code, or random character clusters. | "adjkll-123-###-ERR" |

## 3. What is a named entity (p.1-3)

"A specific, real-world object or concept identified by a proper name, belonging to categories like people, locations, organizations, products, or specific events." Think of "a unique instance, such as 'Eiffel Tower,' 'Elon Musk,' 'Microsoft,' 'World War II,' or 'iPhone.'"

**Prefix (p.1):** "The prefix 'The' is valid and should be considered correct. If any other prefix is encountered, it should be categorized as 'Not a valid Entity.'"

**It is NOT (p.1):**
- a general concept ("mountain," "car," "city")
- a common noun ("human," "company," "building")
- a temporal expression ("February 15, 2019," "last year," "tomorrow")
- a numerical expression ("$100," "fifty percent," "ten")
- a descriptive phrase that does not refer to a specific, named instance ("a famous painter," "the tallest building")

**Inclusions (p.2):**

| Kind | Rule | Type named |
|---|---|---|
| Nicknames/Aliases | "The King" for Elvis Presley: named entity | |
| Animal breeds | Specific breeds ("German Shepherd," "Siamese cat"): named entity | |
| Awards | The award as an event ("the Oscars") | EVENT |
| Awards | The physical trophy ("an Oscar statue") | MISCELLANEOUS |
| Fictional places | "Hogwarts" can be considered: | LOCATION |
| Fictional companies | "Acme Corporation" can be considered: | ORGANIZATION |
| Websites | A website that is "the primary online presence of a company" ("https://www.google.com/") can be considered: | ORGANIZATION |
| Professional credentials | "M.D.," "Ph.D.": named entity | |
| Games | Specific titles ("World of Warcraft," "Minecraft") | PRODUCT |
| Acronyms/Short versions | "NASA" "can only be considered an entity if the full name ... is also an entity" | |
| Deities | "God," "Jesus": named entity | |
| Technology/Protocols | Specific ones ("USB," "WIFI," "Ethernet"): named entity | |
| Video game elements | "Master Sword," "Mushroom Kingdom" | CREATIVE_WORK |
| Branded foods | Specific foods from famous franchises ("Big Mac," "Subway Sandwich") | FOOD |

**Exclusions (p.2-3):**

| Kind | Rule |
|---|---|
| Addresses | Not suitable. Includes URLs that do not serve as the primary online presence of the company they represent |
| Hashtags | "Hashtags should be excluded." |
| Generic terms | "sandwich" on its own; "it needs to be specific." Common fruits: "apples," "bananas," "durian" |
| Religious affiliations | "Buddhist," "Catholic," "Jewish" |
| Measurements | Generic measurements ("yards," "miles") |
| Job titles | "CEO," "professor" |
| Currencies as units | Currency symbols used as units ("$100") |
| General concepts | General terms for technologies or protocols ("cellular data," "settings") |

## 4. Answering each row (p.4)

**Named Entity is correct?** Not case-sensitive: "Washington = washington".
- **Yes:** "a complete and valid named entity."
- **No:** "not a named entity, or it's a partial word or a phrase that includes extra characters that make the named entity incorrect."
- **Not a valid Named Entity:** used for "yards" and "mile" in English Example 4 (p.9). For prefixes other than "The", p.1 says "Not a valid Entity", which is not quite the button's wording. See Section 6.

**Location is correct?** Not case-sensitive. "This checks if the highlighted entity is in the correct sequential position within the list of all entities of the same name." If this is the third "Ford" row, the highlight must be the third "Ford" in the passage.
- **[live screen]** "Verify if the given highlighted location of the entity in the passage matches the text of the named entity."
- The printed examples answer it separately from the entity question. English Example 3 (p.8): valid entity, wrong highlight, so entity Yes and location No. English Example 4 (p.9): "location is correct, but the entity is not a valid named entity."

**Is the entity type correct?** **[live screen]**, and in the p.4 screenshot. The guideline's only type guidance is the "Type named" column in Section 3. The live screen also shows PERSON, which the guideline never names. See Section 6.

## 5. Missing entities (p.3-5)

Question on the page: "Are there any entities in the passage that are not listed in the table?"

- **Yes, there are missing entities.** "There is one or multiple entities present in the passage that are not present in the list above." Then highlight them.
- **No, there are NOT missing entities.**

Rules:
- "Make sure to highlight every valid named entity not yet referenced." "Therefore, every instance of every entity must be highlighted." (p.4)
- "Grammar is not a factor in this task since your task is to highlight every instance of every named entity." (p.4)
- The passage comes pre-highlighted with the entities already in the table. Use those as a guide (p.4). The form says: "Please identify/highlight ONLY the missing entities by selecting the entity in the passage. (Entity could be composed of more than 1 word)." (p.5, first screenshot; the second one covers this text on the page, see the transcript)
- A later mention of a listed entity counts as missing if it has no row: the second "Leonardo" (English Example 3, p.9), the last "Annelore" (English Example 5, p.16-17).
- **Empty table (p.3):** the model found nothing. If you agree, select "No, there are NOT missing entities." If not, select "Yes, there are missing entities." and highlight them. Printed case: "A normal resting heart rate is 60 to 100 beats per minute...." is No (p.4).
- **Walkthrough (p.5):** in the mozzarella cheese passage, the missing entities added were "indigestion" and "heartburn".

## 6. Open points: flag these, never settle them silently

| # | Point | What the guideline prints |
|---|---|---|
| 1 | **"No" or "Not a valid Named Entity"** | p.4 puts "not a named entity" under **No**, and V1.5 (p.130) says "now there are only 2 options. Yes and No for a valid named entity". But the live screen shows all three, p.1 uses "Not a valid Entity" for other prefixes, and English Example 4 uses "Not a valid Named Entity". Every other language's examples use **No** for non-entities |
| 2 | **Entity type** | The live screen asks for it. V1.4 (p.130) says "Remove Entity Type Mention", and there is no list of types. The guideline names only the seven types in Section 3. It gives none for people or TV shows |
| 3 | **Low-quality passages** | They should not proceed (p.3), but no button or answer is given. Some printed examples still annotate them: Swedish 3 is a heading and a list of months; the Norwegian 2 passage is in English |
| 4 | **Common nouns** | Excluded on p.1. Yet p.5 highlights mozzarella cheese, indigestion and stroke, and examples mark lice (Spanish 1), alcohol (Italian 2), depression (Indonesian 3) and business plan (Korean 2) as missing |
| 5 | **Food** | Pizza and Kebab are No, "Too common type of food to be considered an entity", but Pirog in the same passage is Yes (Swedish 3). Whole wheat bread is No (Chinese 4). General dish names are Yes (Turkish 3) |
| 6 | **Websites** | tv.nu, 123rf and anlatilaninotesi.com.tr are No. Kapanlagi.com and BLOG.FAIRLING.COM are Yes. No reasons are printed |
| 7 | **Titles and headlines** | No in French 1, Japanese 3 and Vietnamese 2. Yes in Hindi 1 and Chinese 3 |
| 8 | **Currencies** | p.2 excludes currency symbols used as units. Currency names and codes are Yes (Norwegian 5, Swedish 2), and so is "TL" in "5.000 TL" (Turkish 2) |
| 9 | **Months** | p.1 excludes temporal expressions. Two month names are Yes in Hindi 1 |
| 10 | **Nationalities and religion** | p.2 excludes religious affiliations, but "Hindus" is Yes (Hindi 1). Nationality and people words ("European", "holandeses", "caribes") are Yes (English 2, Spanish 5), and no written rule covers them |
| 11 | **Acronyms** | p.2 does not say whether the full name must appear in the passage. GMT's does (English 2); SIF's does not (Danish 2) |
| 12 | **Wrong-location rows** | English 3 does not list Michelangelo or Teenage Mutant Ninja Turtles as missing, though neither is highlighted in its own row. (Michelangelo's mention is highlighted only in the Turtles row.) No rule says whether to add them |
| 13 | **Italian 4 and 5** | They print "There are no valid named entities other than the ones initially highlighted" and also "Yes, there are missing entities." |
| 14 | **Unexplained single answers** | Jerusalem (Hebrew 1) and UK (Vietnamese 3) are No with no comment. On the page, the Jerusalem highlight includes the attached prefix "and" (p.52), and UK is joined to the word before it, "SoftUK" (p.129). The guideline does not say if that is why |
| 15 | **Blank location cells** | Left empty in many non-English rows. Do not read a blank as an answer |
| 16 | **A name inside a longer name** | No written rule. In the examples it is not counted as its own mention: "FIFA" inside "Piala Dunia FIFA" is skipped and the standalone "FIFA" rows are still location Yes (Malay 1, p.83); "Greenwich" inside "Greenwich Mean Time" is skipped the same way (English 2, p.7) |
| 17 | **An earlier mention was skipped** | Read literally, the p.4 sequence rule would make later rows of that name wrong. But in Norwegian 4 (p.90-91) the first "kystnær" is missing, and the row highlighting the second one is still location Yes. No written rule covers it |
| 18 | **A faulty row over a valid name** | If a row is wrong because of extra characters or a prefix, no rule says whether the clean name must also be highlighted as missing |

## 7. How to use this skill (working method, not guideline rules)

1. Work from the screenshot where possible. If the highlights can't be seen, say so and ask for them. Never guess a location.
2. Read the whole passage. Check its quality (Section 2). If it is low quality, say so first, quote the p.3 rule and open point 3, and mark any row answers as provisional.
3. List every entity in the passage in order, numbering repeated names (1st, 2nd...).
4. Go through the rows against that list: entity, then location, then type if shown.
5. Anything left on your list without a row is missing. Give each one with the words around it, so the user can find it.
6. For a doubtful item, look for a written rule that names it, then for the closest printed example in `references/examples.md`. If they conflict, or neither exists, give your best reading, use the same reading for the whole task, mark it **Unclear in the guideline**, and say what each side prints.
7. Never state a reason the guideline doesn't give. Never edit `TELUS-TASKS/task.md`.

**Output:**

| # | Named Entity | Entity correct? | Location correct? | Type correct? | Why (page) |
|---|---|---|---|---|---|

Leave out the type column if the page doesn't show it. Then give:
- **Missing entities:** the exact option text, plus each mention to highlight with its surrounding words.
- **Unclear in the guideline:** only the rows affected, if any.

**Before answering, check:** every row answered; repeated names counted and matched in order; every passage mention either has a row or is listed as missing; every "why" traces to a page or a named example.
