# WKA Entity Mention Identification Guideline V1.8: transcript of the rules

Word-for-word copy of pages 1-5 (all rules, with both sets of screenshots) and the change log on page 130. Text in [square brackets] describes the page and is not guideline text. The 87 examples from pages 5-130 are in `examples.md`.

---

# WKA Entity Mention Identification Guideline V1.8 (p.1)

**CONTENT ALERT:** This project contains raw data that may include sensitive or distressing topics. If you encounter content that makes you uncomfortable, please release the task.

# 1. Introduction (p.1)

## 1.1 Overview (p.1)

This task focuses on the precise identification and highlighting of named entities within a provided passage. Your primary responsibility is to review the passage and identify every single eligible named entity as defined below.

In this task, you will be presented with the following:
- **Passage:** A text from which you will extract named entities.
- **List of Entities:** A list of named entities that are present in the passage as determined by a model.

Your job is to read the passage and meticulously **verify** the correct spelling and location of each named entity. Additionally, if there are eligible entities present in the passage which have been missed by the model so they are not on the list, you must identify and highlight these missing entities within the passage.

[Printed on a pink background; "Important:" is underlined]
Important: It's **crucial that you account for duplicate entities**. If a person's name is mentioned multiple times, ensure there's a separate row in the table above for each occurrence. For example, if 'John Smith' is mentioned 10 times, there should be 10 'John Smith' entries.

## 1.2 Named Entity (p.1)

A **named entity** is a specific, real-world object or concept identified by a proper name, belonging to categories like people, locations, organizations, products, or specific events. Think of it as a unique instance, such as "Eiffel Tower," "Elon Musk," "Microsoft," "World War II," or "iPhone."
The prefix "The" is valid and should be considered correct. If any other prefix is encountered, it should be categorized as **"Not a valid Entity."**
**It is NOT:**
- A general concept (e.g., "mountain," "car," "city").
- A common noun (e.g., "human," "company," "building").
- A temporal expression (e.g., "February 15, 2019," "last year," "tomorrow").
- A numerical expression (e.g., "$100," "fifty percent," "ten").
- A descriptive phrase that does not refer to a specific, named instance (e.g., "a famous painter," "the tallest building").

## Edge Cases and Special Considerations (p.2)

This section addresses specific scenarios and provides additional guidance for entity identification.

### Inclusions: (p.2)

[The type labels in capitals are printed on a grey background]
- **Nicknames/Aliases:** Nicknames or aliases (e.g., "The King" for Elvis Presley) are considered named entities.
- **Animal Breeds:** Specific animal breeds (e.g., "German Shepherd," "Siamese cat") are considered named entities.
- **Awards:** Awards are classified based on their context. The award as an event (e.g., "the Oscars") is an EVENT. The physical trophy itself (e.g., "an Oscar statue") is MISCELLANEOUS.
- **Fictional Entities:** Fictional places (e.g., "Hogwarts") and companies (e.g., "Acme Corporation") can be considered LOCATION and ORGANIZATION respectively.
- **Websites:** A website that is the primary online presence of a company (e.g., "https://www.google.com/") can be considered an ORGANIZATION.
- **Professional Credentials:** Professional credentials (e.g., "M.D.," "Ph.D.") are considered named entities.
- **Games:** Specific game titles (e.g., "World of Warcraft," "Minecraft") are classified as a PRODUCT.
- **Acronyms/Short Versions:** Acronyms or short versions of a name (e.g., "NASA") can only be considered an entity if the full name (e.g., "National Aeronautics and Space Administration") is also an entity.
- **Deities:** Named deities such as "God" or "Jesus" are considered named entities.
- **Technology/Protocols:** Specific technologies and protocols (e.g., "USB," "WIFI," "Ethernet") are considered named entities.
- **Video Game Elements:** Specific items and elements within video games (e.g., "Master Sword," "Mushroom Kingdom") are considered a CREATIVE_WORK.
- **Branded Foods:** Specific foods from famous franchises (e.g., "Big Mac," "Subway Sandwich") are considered FOOD.

### Exclusions: (p.2-3)

- **Addresses:** Addresses are not suitable for named entities. These also include web addresses (URLs) that does not serve as the primary online presence of a company it is representing.
- **Hashtags:** Hashtags should be excluded.
- **Generic Terms:** A general word like "sandwich" on its own is not an entity; it needs to be specific. Similarly, common fruits like "apples," "bananas," or "durian" are not named entities.
- **Religious Affiliations:** Terms like "Buddhist," "Catholic," or "Jewish" are not considered named entities.
- **Measurements:** Generic measurements (e.g., "yards," "miles") are not named entities.
- **Job Titles:** Job titles (e.g., "CEO," "professor") are not named entities.
- **Currencies as Units:** Currency symbols used as units (e.g., "$100") are not considered named entities.
- **General Concepts:** General terms for technologies or protocols (e.g., "cellular data," "settings") are too broad to be considered named entities. (this bullet is on p.3)

# 2. Grading Instructions (p.3)

## 2.1 Task Workflow (p.3)

### Passage Quality Assessment (p.3)

Before beginning the entity annotation process, you must evaluate the structural quality of the provided passage. This step ensures our model is trained only on high-quality, linguistically complete data.
Use the following criteria to categorize the passage. Only **High Quality** passages should proceed to full entity/mention annotation.

| Row | Category | Criteria | Example 1 |
|---|---|---|---|
| 2 | **High Quality** | Contains at least one **complete sentence** in the target language. | "The company headquarters is located in Berlin." |
| 3 | **Low Quality: Fragment** | Only phrases, headers, or bullet points. No complete grammatical structure. | "New York / Sales / Q3 Report" |
| 4 | **Low Quality: Language** | The passage is primarily written in a language other than the target language. | "C'est la vie au bord de la mer." |
| 5 | **Low Quality: Gibberish** | Nonsensical strings, HTML code, or random character clusters. | "adjkll-123-###-ERR" |

[Row 3: the last word, "structure.", is clipped from view in the cell; taken from the text layer.]

### 2.1.1 Missing Entity List (p.3)

In a very small number of cases, the model has not predicted any Named Entities from the passage. In these cases the table will be empty and you will see only the header. We still want to verify that there are no Named Entities in this scenario. If you agree there are no Named Entities in this passage select **“No, there are NOT missing entities.”**. If you believe there are named entities and the model has missed them, please select **“Yes, there are missing entities.”** and proceed to highlight the missing Named Entities.

For Example:

**[Screenshot, p.4]** All text, top to bottom:
- Bold heading: "1. Verify Entities:"
- Bold: "For this part of the task, you'll be presented a list of entities. Your job is to confirm that the entity is named/spelled correctly, and to confirm that the entity location and type is correct."
- Blue box: "Passage: A normal resting heart rate is 60 to 100 beats per minute...."
- Table with a header row only and no data rows. Headers: "Named Entity is correct?" | "Location is correct?" | "Is the entity type correct?" | "Feedback"
- Pink box, bold: "It's crucial that you account for duplicate entities. If a person's name is mentioned multiple times, ensure there's a separate row in the table above for each occurrence. For example, if 'John Smith' is mentioned 10 times, there should be 10 'John Smith' entries."
- Question: "Are there any entities in the passage that are not listed in the table?"
  - (not selected) "Yes, there are missing entities." / "There is one or multiple entities present in the passage that are not present in the list above."
  - (SELECTED) "No, there are NOT missing entities." / "There is not a single entity present in the passage that are not present in the list above."
- Nothing is highlighted in the passage.

## 2.2 Grading Guidelines (p.4)

### Named Entity is Correct (p.4)

**Note:** Entity names are **not case-sensitive**. This means, for example, **Washington = washington**.
- **Yes:** The selected phrase is a **complete and valid named entity**.
- **No:** The selection is **not a named entity**, or it's a **partial word** or a phrase that includes **extra characters** that make the named entity incorrect.

### Location is Correct (p.4)

**Note:** Entity names are **not case-sensitive**. This means, for example, **Washington = washington**.
- This checks if the highlighted entity is in the **correct sequential position** within the list of all entities of the same name.
- **Example:** If the entity "Ford" appears five times in the passage and this is the third time it's mentioned in the table, it must be the third "Ford" in the passage.

### Missing entities (p.4-5)

In the **Missing Entities** step, you'll be presented with a pre-highlighted passage showing **all** the previously provided entities. Please use those highlights as a guide to help you identify the missing entities. Make sure to **highlight every valid named entity not yet referenced.** Grammar is not a factor in this task since your task is to highlight every instance of every named entity. Therefore, **every instance** of every entity must be highlighted.

Example:
Provided passage:

Final highlighted passage:

[Layout: both labels are at the bottom of p.4 with nothing under them. The two images are at the top of p.5, and the final image covers the upper part of the provided image. Both are transcribed below from the full images embedded in the PDF. On the page, the visible part of the provided image starts at "cheese can also cause indigestion and heartburn".]

**[Image 1, "Provided passage", p.5]**
- Question: "Are there any entities in the passage that are not listed in the table?"
  - (SELECTED) "Yes, there are missing entities." / "There is one or multiple entities present in the passage that are not present in the list above."
  - (not selected) "No, there are NOT missing entities." / "There is not a single entity present in the passage that are not present in the list above."
- Bold: "Please identify/highlight ONLY the missing entities by selecting the entity in the passage. (Entity could be composed of more than 1 word)."
- Bold: "The provided highlighted entities are the originally entities in the table above. Please just use them as a reference to help you identifying the missing entities."
- Bar: "12 of 12 selected"; links "Select All", "Deselect All", "Clear All"

Passage (highlights in **bold**):

> What Happens If You Eat Bad **Mozzarella Cheese**? The Risks and Dangers
> If you eat bad **mozzarella cheese**, you could get **food poisoning**. This is because **mozzarella cheese** is a dairy product with high lactose levels....
> In severe cases, it can also lead to dehydration and even death. Another risk of eating bad **mozzarella cheese** is that it can contain harmful bacteria such as **E. coli** and **Salmonella**. These bacteria can cause **food poisoning**, which can lead to serious health complications. In addition to the risks mentioned above, eating bad **mozzarella cheese** can also cause indigestion and heartburn. This is because cheese is high in fat and cholesterol. Eating too much fat can increase your risk of developing **heart disease**, **stroke**, and other health problems....
> If you’re not sure whether the cheese is still good, it’s always better to err on the side of caution and throw it away. If you’re wondering how long **mozzarella cheese** will last, it’s generally best to keep it in the fridge and consume it within a week of opening.

Highlighted phrases, in order (12, all green, labelled "attribute: provided"; the label is cut short on the narrow ones):
1. Mozzarella Cheese (title)
2. mozzarella cheese ("If you eat bad ...")
3. food poisoning ("you could get ...")
4. mozzarella cheese ("This is because ...")
5. mozzarella cheese ("Another risk of eating bad ...")
6. E. coli
7. Salmonella
8. food poisoning ("These bacteria can cause ...")
9. mozzarella cheese ("mentioned above, eating bad ...")
10. heart disease
11. stroke
12. mozzarella cheese ("wondering how long ...")

**[Image 2, "Final highlighted passage", p.5]**
- Bar: "1 of 14 selected"; links "Select All", "Deselect All", "Clear All"

Passage (highlights in **bold**):

> What Happens If You Eat Bad **Mozzarella Cheese**? The Risks and Dangers
> If you eat bad **mozzarella cheese**, you could get **food poisoning**. This is because **mozzarella cheese** is a dairy product with high lactose levels....
> In severe cases, it can also lead to dehydration and even death. Another risk of eating bad **mozzarella cheese** is that it can contain harmful bacteria such as **E. coli** and **Salmonella**. These bacteria can cause **food poisoning**, which can lead to serious health complications. In addition to the risks mentioned above, eating bad **mozzarella cheese** can also cause **indigestion** and **heartburn**. This is because cheese is high in fat and cholesterol. Eating too much fat can increase your risk of developing **heart disease**, **stroke**, and other health problems....
> If you’re not sure whether the cheese is still good, it’s always better to err on the side of caution and throw it away. If you’re wondering how long **mozzarella cheese** will last, it’s generally best to keep it in the fridge and consume it within a week of opening.

Highlighted phrases, in order (14; all blue except heartburn, which is green):
1. Mozzarella Cheese (title)
2. mozzarella cheese ("If you eat bad ...")
3. food poisoning ("you could get ...")
4. mozzarella cheese ("This is because ...")
5. mozzarella cheese ("Another risk of eating bad ...")
6. E. coli
7. Salmonella
8. food poisoning ("These bacteria can cause ...")
9. mozzarella cheese ("mentioned above, eating bad ...")
10. indigestion (blue, no "attribute: provided" label)
11. heartburn (green, no "attribute: provided" label)
12. heart disease
13. stroke
14. mozzarella cheese ("wondering how long ...")

Text after the images (p.5):

Note how every instance of every named entity was highlighted. In the example above the added named entities were:
- indigestion
- heartburn

---

# Document Change Log (p.130)

**Version 1.0 - 7/08/2025**
- **Creation of document:** Creation of V1.0 in guidelines, with overview, definitions, workflow.

**Version 1.2 - 9/08/2025**
- Edge Cases and Special Considerations, changes in category list.

**Version 1.3 - 9/22/2025**
- Added: Grading Guidelines section to clarify table labels.

**Version 1.4 - 9/22/2025**
- Remove Entity Type Mention

**Version 1.5 - 10/23/2025**
- Modified workflow to include input of location in table.
- Modified valid named entity answer, now there are only 2 options. Yes and No for a valid named entity
- Added Missing entities section and example and examples
- Modified UI to reflect all of these changes.

**Version 1.6 - 10/23/2025**
- Added examples in different languages: de,es,fr,it,ko,pt,zh

**Version 1.7 - 12/09/2025**
- Added examples in different languages: da, nb, sv, tr, vi
- Added passage quality section
- Removed Example 4 under Language-Specific examples

**Version 1.8 - 10/12/2026**
- Added examples in different languages: ar, fi, he, id, hi, ms, pl, th
