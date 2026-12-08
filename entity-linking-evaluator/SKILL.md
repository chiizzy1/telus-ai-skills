---
name: entity-linking-evaluator
description: Strict TELUS Entity Linking (QID verification) evaluator following the WKA Offline Model Entity Linking Verification Guidelines V1.9 (International Locales, 10 Oct 2026). Use when a TryRating task's Task Type is "Entity ID Collection Online Model" or "WKA Offline Model Entity Linking", or when a task shows a passage with highlighted mentions and repeated rows of Named Entity / QID / "Is the provided QID correct?" (Yes, correct / No, incorrect, sometimes Cannot be determined) with a box for the correct QID, Q0 for no valid item, NA for a missing QID, and a Wikidata home page link. Also use for questions about Wikidata QIDs, aliases, given-name items, "No label defined" items, or the foreign-language Task 1 question in this task. Not a relevance or ads task.
---

# Entity Linking (QID Verification) Evaluator

## File Locations

- `references/...` and `scripts/...` paths are inside this skill's folder.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (`<workspace>/train-ai/TELUS-TASKS/`).
- Blank task template: `TELUS-TASKS/task-templates/entity-linking.md`. The live task is `TELUS-TASKS/task.md`.
- Source of truth: `TELUS-TASKS/Entity ID Collection Online Model/WKA Offline Model Entity Linking.pdf` (36 pages, V1.9).
- Full verified transcript of that PDF (all prose, all 4 screenshots, all 80 locale rows, change log, derived rules, known contradictions): `TELUS-TASKS/Entity ID Collection Online Model/wka_full_transcript.md`. The PDF's text layer drops ligatures and scrambles the tables, so use the transcript, not `pdftotext`.
- Example of a live Online-model task page: `TELUS-TASKS/Entity ID Collection Online Model/Entity ID Collection Online Model.pdf` (image only).
- Examples lookup: `references/examples.md`.
- If an external file is missing, use this skill and `references/examples.md` as the rubric and say the source was unavailable.

> **Context**: You verify, for every highlighted mention in a passage, whether the provided Wikidata QID is the item that mention refers to **in this passage**. The central question for every row is: **"Is this QID the Wikidata item this mention means here, and if not, which item is, or is there none?"**

---

## 0. ABSOLUTE RULES

1. **`TELUS-TASKS/task.md` is READ-ONLY.** Never edit it. Output goes in chat only.
2. **Never answer from memory.** Every QID you call correct, and every QID you enter, must be looked up on Wikidata in this session: label, description, aliases, and what it is an instance of. Run `scripts/qid_check.py` (Section 2) and, where it is not enough, open the Wikidata/Wikipedia pages. QIDs are easy to misremember by one digit.
3. **Context decides, not the string.** Two items can share a name (AirTag the company vs Apple's AirTag). The passage picks the item. A label match alone is not a pass.
4. **Aliases are valid answers.** A mention that matches a Wikidata alias ("cvs" → CVS Pharmacy, alias "CVS") is linked correctly. Capitals, punctuation, plurals, grammatical case, honorifics and name order do not matter.
5. **Never link a trap item.** These are never correct unless the passage is literally about that thing: given-name or family-name items, disambiguation pages, Wikimedia categories, lists or templates, clinical trials and scholarly articles that share a drug's name, and a TLD such as ".com" for a website.
6. **Q0 means only: the provided QID is wrong and no valid item exists.** Type exactly `Q0`, never `Q0000`, `Q00` or `NA`.
7. **Rate every row**, including repeats. Repeated mentions usually get the same answer, but check that the passage does not use one occurrence differently.
8. **Use the controls the page actually shows.** The Online model shows Yes/No plus a QID box. The Offline/international model adds a Task 1 foreign-language question and may add "Cannot be determined". Never answer with an option the page does not have.
9. **Pass the self-audit (Section 6) before any answer reaches chat.** The shared standard is `../telus-evaluator/references/quality-gate.md`.
10. **Platform isolation.** This is not Search Ads, Close Variants, Broad Match or Maps. Do not import their rubrics.

---

## 1. The Task

### What the page shows
- Header: Task Type (`Entity ID Collection Online Model` or the WKA Offline international version), estimated time (about 9 minutes), Request ID, a **Rating Guidelines** button.
- Instructions, then a **Passage** with mentions highlighted in yellow. Passages are often scraped web text: menus, breadcrumbs, repeated titles, "...." gaps, or text from several unrelated pages joined together. The Online task calls it "a given set of Query and Response".
- One block per row: **Named Entity** | **QID** (a link, `NA` or blank) | **Is the provided QID correct?** with Yes, correct / No, incorrect (and in some versions Cannot be determined), plus a box for the correct QID when you choose No.
- A feedback box: "If you found any of the above questions difficult to answer, or you are unsure of your final selection…, please explain any issues or ambiguity in this task here".
- Offline/international only: **Task 1**: "Does the passage contain content in a foreign language?" Foreign means any language other than the task's assigned locale, which the Task 1 instructions give. Answer it, then do Task 2 whatever the answer.

### Answer mapping (from the task UI instructions)

| Provided QID | Your finding | Select | Box |
|---|---|---|---|
| A real QID | It is the right item, or an acceptable alias or fallback | **Yes, correct** | — |
| A real QID | Wrong item, and the right item exists | **No, incorrect** | the right QID |
| A real QID | Wrong item, and no valid item exists | **No, incorrect** | **Q0** |
| `NA` or blank | No valid item exists (missing is right) | **Yes, correct** | — |
| `NA` or blank | A valid item exists | **No, incorrect** | the QID |
| A deleted QID, or one merged into another | Deleted: treat as wrong. Merged: it redirects to the live item. If that item is right, Yes is defensible, but say so in feedback | see left | |

"Cannot be determined" (only if the page shows it) is for two cases only:
- (a) the passage gives little to no context about the entity; or
- (b) several Wikidata items share the identical name in different forms (novel, musical, film) and the passage gives no clue to choose between them.

The offline guide also allows it when the passage is mostly in a foreign language and would take too long. Do not use it to avoid research.

---

## 2. Mandatory Workflow

### Phase 1: Read
1. Record the Task Type, Request ID and locale (Online English tasks may not show a locale: assume English).
2. Read the whole passage. For each mention, note the words around it that identify the entity: occupation, place, product line, the song or book mentioned, and the topic of the page.
3. Offline tasks: answer Task 1. Is any meaningful part of the passage in a language other than the assigned locale?

### Phase 2: Gather evidence (run it yourself)
```
python3 telus-ai-skills/entity-linking-evaluator/scripts/qid_check.py --task TELUS-TASKS/task.md --lang <locale>
python3 telus-ai-skills/entity-linking-evaluator/scripts/qid_check.py "mention=Q123" "other mention=NA" --lang de_DE
python3 telus-ai-skills/entity-linking-evaluator/scripts/qid_check.py --search "Fabrizio Moro"
```
For each row the script prints:
- the provided item's label, description, aliases, instance-of and linked Wikipedia article;
- whether the item was merged or does not exist;
- **TRAP** flags (given name, disambiguation page, category or list, clinical trial, and so on);
- whether the mention equals the label or an alias;
- candidate items from Wikidata search, the English Wikipedia article title, and Wikipedia search, with `<== provided` marking the provided QID.

It is evidence only. Wikimedia sometimes rate-limits; the script waits and retries. If a lookup still fails, say so and check that item by hand. Never guess.

When the script cannot settle a row, do what the guideline teaches:
- Search Google or Wikipedia for the mention plus a context word. Open the article and confirm its description matches the passage. Then follow **Tools → Wikidata item** to get the QID.
- On Wikidata, read the description and the "also known as" aliases. For a "No label defined" item, open **In more languages** and the **Wikipedia** sitelinks at the bottom.
- For non-English mentions, search in the locale language first. If nothing turns up, search the English translation and link the English item (pipoca de microondas → microwave popcorn Q6840504).

### Phase 3: Decide each row (Section 3 decision tree)

### Phase 4: Self-audit (Section 6), then output (Section 5)

---

## 3. Decision Tree (apply in order for each row)

**Step A: What does the mention refer to here?** Name the real-world thing in a few words, from the passage: "Apple's item tracker", "the Danish football club Silkeborg IF", "a private blogger's daughter", "a news website", "a page headline". If you cannot tell, this is a context problem: go to Step F.

**Step B: Is it something that can have a Wikidata item?**
- Specific people, places, organisations, products and models, software and versions, works, events, storms, diseases, drugs and chemicals, foods, languages, holidays, taxa, months: **yes**. The examples link common-noun-like mentions too (melatonin, choline, grape, Easter, Hindi, boiled egg). Do not reject a highlighted mention just because §2.1 lists "common nouns" as exceptions. If a matching item exists, it is linked.
- A whole headline, question, ranking title, breadcrumb, an unregistered website or brand string, a private person, or a fictional character with no item: usually **no valid item**. Go to Step E.

**Step C: Is the provided QID that thing?**
Check all of these:
- The label or an alias matches the mention, allowing for translation, inflection, honorific and casing.
- The **description fits the passage**: occupation, birthplace, product type, location, as in the Morten Breum example.
- It is **not a trap item** (rule 5).
- It is **not a same-name different thing**. Compare against the candidates: the company AirTag vs Apple's AirTag; another church with the same name; a regional Roma subgroup when the passage gives no region (gitans → Romani people Q8060); the Wikidata item for the country vs a homonym (Szwajcaria → Q39).
- It is **not too broad**: a series, product line, umbrella category or TLD standing in for one product or site. Toyota bZ series, iPhone series, Apple hardware and ".com" are all rejected.
- It is **not over-specific** beyond what the passage supports (gitans).

All pass → **Yes, correct**.

**Step D: Find the right item.**
Try these in order. The first one that fits wins:
1. **Exact item**, through the label, an alias, the native-language label, an inflected or honorific form, or an abbreviation:
   - SIF → Silkeborg IF; eu → European Union
   - Alberta Einsteina → Albert Einstein; गाँधीजी → Gandhi; Moro Fabrizio → Fabrizio Moro
2. **Whole phrase before parts.** For multi-word mentions, search the full phrase first. "Fried Egg" has its own item Q274151, so use it.
3. **Main object.** If the phrase has no item and it is *descriptor + entity*, link the entity:
   - Steamed Broccoli → Broccoli; Bem Casado Tradicional → Bem Casado
   - "Pronunciations 05 - The Letter K" → K
   - 2026 bz4x → bZ4X, through its aliases
4. **Closest item that still names the same thing.** A direct parent of the same kind is accepted:
   - huevo mollet (soft-boiled egg) → boiled egg
   - folkeskolens 9. klasse afgangseksamen → Folkeskolens afgangseksamen
   - list of iOS devices → list of iPhone models

   A series, line or umbrella covering many different things is **rejected** (Toyota bZ series, iPhone series, Apple hardware). So is a merely similar-named different body (Korean Association for Radiation Protection for 대한방사선사협회).
5. **Context-specific item.** When the passage makes a specific variant clear, prefer it over the generic one. In a Korean-food passage, 打糕 → tteok, the Korean rice cake (Q703413), not the generic rice cake. Una familia normal → the Netflix series, because the passage names the book's author.
6. **English item** when the locale language has none (Section 4).

Found → **No, incorrect + that QID** (or **Yes, correct** if it equals the provided one).

**Step E: Nothing valid exists.**
- Provided NA or blank → **Yes, correct**. Examples: Valentinstag Kuchen, Die Bigband, chat paraguay, BambooM!, filippa, merve ünal, Ahmad, the 【2021年最新】 ranking title, "Raksha Bandhan Kyu Manaya Jata hai in Hindi".
- Provided a real QID → **No, incorrect + Q0**. Examples: actusduweb.com with ".com" given; 금화 (a fictional character) with a given-name item; the "2021年…CAGR…" ranking title.

**Step F: Not enough context to choose.**
- If "Cannot be determined" is on the page and the case matches §1 (a) or (b), select it and name the entity in the feedback box.
- If it is not on the page:
  - For a **human name** with no identifying context, the guideline says to mark it missing. Keep NA as correct, or use **Q0** if a QID (often a given-name item) was provided.
  - For **identical-name items**, choose the one the passage best supports. If none is supported, treat it as missing (NA correct / Q0), and always explain in the feedback box.
  - The guideline's TIP: "if you are unsure please leave a comment at the end of the task highlighting the entity you are unsure about."

---

## 4. Special Cases

| Case | Rule |
|---|---|
| **Aliases** | Any Wikidata alias match is valid. "U.S. President" → Q11696. Check the "also known as" line. |
| **Casing / punctuation / spacing** | Irrelevant: iphones vs iPhones, email vs E-mail, "morten breum". |
| **Inflection, plural, case forms** | Link the base entity: Alberta Einsteina (Polish genitive) → Q937; pääsiäisenä (Finnish "at Easter") → Q21196; börekler → börek. |
| **Honorifics, nicknames, name order** | गाँधीजी → Mahatma Gandhi Q1001; "Moro Fabrizio" → Fabrizio Moro Q929235. |
| **Abbreviations** | Link the full entity the passage means: sif → Silkeborg IF Q723489, NHS → Q918396, eu → Q458, JVG → Q881813. |
| **Notable person** | Confirm with the description (occupation, date and place of birth), as Morten Breum is confirmed. |
| **Private / unidentified person** | No person item exists → missing (NA correct / Q0). **Never** link the given-name item (Lucy ✗ Q13365715). |
| **Passage discusses the name itself** | Link the given-name item ("The name 'Lena'…" → Q654581). |
| **Fictional character** | Link its item if one exists (Ipin Q65219430). If not → Q0, and never the given-name item (금화). |
| **Products / models / versions** | Link the exact model or version item: Galaxy A53 5G Q111280037, Android 9 Q50364330, Apple's AirTag Q96371582. A model year inside the mention ("2026 bz4x") still maps to the model. Never use the series or brand-hardware umbrella. |
| **Websites / brands not on Wikidata** | Missing. Never use the TLD (".com") or a generic class. |
| **Headlines, page titles, ranking strings, questions** | Invalid as a whole. If the title is just a label plus one clear entity ("Pronunciations 05 - The Letter K"), link that entity. If it is a full headline or question ("Raksha Bandhan Kyu Manaya Jata hai in Hindi", "【2021年最新】…ランキング"), it has no item: NA stays correct, and a wrong QID → Q0. |
| **Adjective + entity** | Whole phrase if it exists; otherwise the main noun (Steamed Broccoli → Broccoli). |
| **Specific unregistered thing whose generic noun exists** | A school club "Die Bigband" or "Valentinstag Kuchen" stays missing. Do not fall back to "big band" or "cake": a *named specific* thing is not the generic class. |
| **Same-name items** | The passage decides: AirTag company vs Apple AirTag; Szwajcaria → the country Q39, not Q15129619 (a church). Churches, schools and streets often share names: confirm the city. |
| **Region- or culture-specific items** | Use one only when the passage gives that context (Korean dishes in a Korean-food passage). Do not use one when the passage is silent (gitans → general Romani people Q8060). |
| **Non-English mention, no native item** | Link the English item (pipoca de microondas → Q6840504; ação rescisória → Q6917814, a Brazil-specific legal term confirmed through sitelinks and "In more languages"). |
| **"No label defined" items** | Valid targets. Identify them through "In more languages" and the Wikipedia sitelinks before using them. |
| **Merged (redirect) QID** | It resolves to the live item. If that item is right, note the redirect in feedback. |
| **Deleted / non-existent QID** | Wrong. Enter the right QID or Q0. |
| **Mention not visible in the passage text** | The real passage may be longer than shown (the guideline's own examples include such rows). Use the page's context; if there is none, Step F. |
| **Foreign-language content (offline Task 1)** | Mark it in Task 1, then still verify every row. Cannot be determined is allowed only for mostly-foreign passages that would take too long. |
| **Common nouns** | Linked like any entity when an item exists (choline, grape, calcium carbonate, Easter). |
| **Sensitive content** (adult, medical, hateful) | Still rate. Mention it in the feedback box (the task asks for "sensitive content"). |

---

## 5. Output Format

Write everything in chat, in this order.

**A. Header line:** `Task: <type> · Request ID <id> · Locale <locale>`. Offline tasks only: `Task 1 (foreign language): Yes/No — <which part, which language>`.

**B. Evidence table**, one line per unique mention/QID pair:

| # | Mention | Provided | Wikidata says | Passage says |
|---|---|---|---|---|
| 1 | `sildenafil` | Q191521 | sildenafil: medication for ED and PAH; enwiki "Sildenafil" | drug priced at a pharmacy, doses 25/50 mg |

**C. Answers**, one line per row in page order, repeats included:

| Row | Mention | Provided | Select | Enter in box |
|---|---|---|---|---|
| 1 | sildenafil | Q191521 | Yes, correct | — |
| 2 | cvs | Q2078880 | Yes, correct | — |
| 3 | Lucy | Q13365715 | No, incorrect | Q0 |

After the table, one short reason per decision that is not obvious: a fallback, Q0, a same-name swap, a missing item kept, or cannot-determine. Name the rule: alias, main object, closest item, context-specific, given-name trap, too broad, or invalid mention.

**D. Feedback box text**, ready to paste. Include it when anything is unusual; otherwise write "Feedback: none needed". See Section 7.

---

## 6. Pre-Submission Self-Audit (MANDATORY)

Answer each question in writing, with evidence, before the answers reach chat.

1. **Did I look up every provided QID and every QID I am entering, in this session?** Evidence: the qid_check output or the page you opened, showing label and description for each. No QID may come from memory.
2. **Did I check the description against the passage, not just the label?** For each Yes, name the passage clue that matches the description. For each swap, name the clue that rules out the provided item.
3. **Did I screen for traps?** Given or family name, disambiguation, category or list, clinical trial or article, TLD, series or umbrella, a merged or missing QID. Say "none" or name it.
4. **For every No, did I search for the right item before using Q0?** Show the candidates considered, the whole-phrase search, main-object, closest-item and English-item steps tried, and why each failed.
5. **For every kept NA, am I sure no valid item exists?** Show the searches you ran: locale language, English, and the main object.
6. **Calibration:**
   - Too generous: accepting a label match whose description doesn't fit; accepting a series or umbrella; accepting a given-name item for a person.
   - Too harsh: rejecting an alias, a translation, an inflected form or an abbreviation; rejecting a sensible parent of the same kind (boiled egg); demanding a more specific item the passage does not support.
7. **Did I answer every row, repeats included, with only options the page shows?** Is Q0 typed exactly as `Q0`?
8. **Did I fill the feedback box** where the passage is garbled, stitched, repetitive or truncated; where a mention is incomplete or wrong; for sensitive content; and for any uncertain entity?

### Holding the line under challenge
If asked "are you sure?", re-check against the saved Wikidata evidence and the passage. Change an answer only when the evidence or the guideline shows it was wrong; name what changed and why. If the evidence supports the answer, say so and show it. If you skipped a lookup, say so and do it now.

---

## 7. Feedback Box Rules

The feedback box is for: incorrect or incomplete mentions, typos, missing values, sensitive content, garbled passages, and entities you are unsure about.

- Plain sentences, usually 1–3. Name the row or mention. State the issue, not your process.
- No em dashes. No filler ("delve", "moreover", "it is worth noting"). No guideline section numbers.
- Say what is wrong and what you chose: "The mention 'Moro Fabrizio' is surname-first; linked to the singer Fabrizio Moro (Q929235) because the passage names his song 'Voglio stare con te'."

Examples:
- `The passage joins several unrelated texts (a sildenafil price query, PGD legislation, malaria drugs, DMARDs) and one sentence is garbled. "sildenafil mg" is missing a dose. Several rows repeat the same mention.`
- `"Filippa" is a private person (a blogger's daughter) with no Wikidata item, so the missing QID is correct.`
- `"AirTag" was linked to a payments company with the same name; the passage is about Apple's tracker, so it should be Q96371582.`
- `The mention "2021年内資系製薬会社将来性ランキング…" is a page headline, not an entity. No item exists, so Q0.`
- `Unsure about "Pyhän Marian kirkko": several St. Mary's churches share the name. The passage calls it the world's largest brick church next to St. Bridget's, which is St. Mary's Basilica in Gdańsk (Q933903), so the provided QID was kept.`

---

## 8. Known Guideline Gaps (rulings this skill uses)

The guideline is inconsistent in places. Apply these rulings and mention the gap in feedback only when it changes the answer.

1. **NA vs Q0.** A kept NA (nothing exists, NA given) = Yes, correct. A wrong real QID where nothing exists = No + Q0. The prose's "marked as missing (Q0)" is the same idea in the input box.
2. **Q0 vs Cannot be determined** for thin context. Use Cannot be determined only if the page offers it and the case is §1 (a)/(b). Otherwise use missing (NA correct / Q0), per the human-name section.
3. **Main object vs keeping NA.** Use the main object when the mention is *descriptor + entity* or *label + entity*. Keep NA when the mention is a whole headline or question, or the proper name of a specific unregistered thing (a club, website, brand or private person).
4. **Fallback vs too broad.** Accept a direct parent of the same kind of thing. Reject series, lines, umbrella categories, TLDs and similar-named different bodies.
5. **"Common nouns are not entities"** (§2.1) vs the examples linking melatonin, grape, Easter and so on. Follow the examples: a highlighted mention with a matching item is linked.
6. **Reasoning cells are empty or truncated** in many examples. Where the examples give only the answer (for instance الخليج العربي Q2218629 → Q34675), follow the answer pattern and the rules above.
7. **A disputed example: fi_FI #3 Pyhän Marian kirkko.** The guideline changes Q933903 (St. Mary's Basilica, Gdańsk) to Q5405456 (St. Mary's Church, Helsinki). But the passage describes the world's largest brick church beside "Birgitta's church", which fits Gdańsk, not Helsinki. Q5405456 only matches the Finnish label. Do not learn "prefer the item whose label is in the locale language" from it. On a live task, decide by the passage facts, and if the label-matching item and the fact-matching item differ, say so in the feedback box.
8. **Example reasoning that contradicts its own QID: zh_XC #4 五花肉.** The reasoning says "Korean pork belly, samgyeopsal, instead of the generally used term pork belly", but the QID it gives (Q1365868) is the generic item "pork belly". The takeaway is only that NA was wrong because a pork-belly item exists. Do not cite this row as a context-specific precedent.

---

## 9. Key Definitions

| Term | Meaning |
|---|---|
| **Named entity** | A specific real-world item or occurrence that can be denoted with a proper name: person, location, organisation, product, event, phenomenon, technology, creative work, theory, award. Not a general concept, common noun, date or time, number, or descriptive phrase (§2.1), though see Section 8 #5. |
| **QID** | Wikidata's unique ID, starting with Q (tiger = Q19939). Shown in brackets after the label on the item page. |
| **Alias** | An alternative name on the item page ("also known as"). It is accepted as a valid match. |
| **NA / N/A / blank** | The model found no QID. |
| **Q0** | Your entry when the provided QID is wrong and no valid item exists. |
| **Cannot be determined** | Offline/updated UI only. The passage gives too little context, or identical-name items cannot be told apart. |
| **Task 1 (offline)** | Does the passage contain content in a language other than the assigned locale? |
| **Main object entity** | The core noun of a multi-word mention, used when the whole phrase has no item. |

For every guideline example, read `references/examples.md`. For the verbatim guideline, read the transcript named in File Locations.
