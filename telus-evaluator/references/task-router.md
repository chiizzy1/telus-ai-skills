# TELUS Task Router

Use this before routing any TELUS task.

## Contents

- [Non-Negotiables](#non-negotiables)
- [Strict Routing Protocol](#strict-routing-protocol)
- [Task Families](#task-families)
- [TELUS Families Without A Dedicated Skill](#telus-families-without-a-dedicated-skill)
- [Task Templates](#task-templates)
- [Source Hierarchy](#source-hierarchy)
- [Comment Style](#comment-style)

## Non-Negotiables

- TELUS is its own platform. Do not import Handshake, Outlier, or Data Annotation Tech rules.
- The matching TELUS guideline/PDF is the source of truth.
- The current task UI can add task-specific instructions; follow it unless it conflicts with the guideline.
- Do not be agreeable. If the user guess conflicts with the guideline or evidence, say so.
- Do not rate when required evidence has not been checked.

## Strict Routing Protocol

1. Read the task title and visible instructions.
2. Identify the output controls and rating labels.
3. Match the task to one TELUS family below.
4. Load the matching task-specific skill and reference.
5. Apply that task's hard gates before scoring.
6. Keep the final answer short and practical.

## Task Families

### Search SBS / Search Satisfaction

Use `search-sbs-evaluator` (read `../../search-sbs-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/search-sbs.md`.

Signals:

- Side-by-side search results from two search engines, on TryRating (header shows `Task Type: Search SBS`, Request ID, Release Survey / Submit Rating).
- Overall Preference Rating or OPR, seven-point scale, with a required comment of at least 20 words.
- Satisfaction slider `N/A · Not Satisfying · Somewhat Satisfying · Satisfying · Highly Satisfying`. v2.2.2 spells these out; older material abbreviated them HS / S / SS / NS.
- A Query Context line such as "Please assume that an English (US) speaking user issued this query."
- Search result flags such as Content Unavailable, Inappropriate, or Wrong Language.

Do not route Web Images or Search Ads here unless the task UI is clearly Search SBS. Web Images shares the words `Highly Satisfying` and `Not Satisfying`; its middle grades are `Moderately Satisfying` and `Slightly Satisfying`, where Search SBS has plain `Satisfying` and `Somewhat Satisfying`. Use the middle labels to tell them apart.

Guideline source: `TELUS-TASKS/updated sbs guideline/updated SBS.pdf` (Search Satisfaction v2.2.2, September 1, 2026; extracted: `TELUS-TASKS/updated sbs guideline/extracted/text.md`). `TELUS-TASKS/SBS-GUIDELINES/telus-SBS.pdf` is the superseded v2.2.

### Bot Reply Validation / AI Assistant Human Evaluation

Use `telus-bot-reply-validator` (read `../../telus-bot-reply-validator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/ai-assistant-human-evaluation.md`.

Signals:

- Apple assistant response validation.
- Metrics: Accuracy, Relevancy, Compliance, Fluency, Safety, Overall Quality.
- Cited Apple resources or region-specific Apple claims.

Do not use Search SBS satisfaction labels here.

### Text Response Evaluation

Use `text-response-evaluator` (read `../../text-response-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/text-response-evaluation.md`.

Signals:

- Text-message transcript.
- Transcript summary.
- Pass/Reject transcript decision.
- Rejection reasons such as emojis, spelling mistake, repetition, participant name, incoherent text, impossible text conversation, or rhyming.
- Best reply to the final text.
- Multiple-choice question about the transcript.

Judge response options only after transcript pass/reject rules are applied.

### Web Images Satisfaction

Use `web-images-satisfaction-evaluator` (read `../../web-images-satisfaction-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/web-images-satisfaction.md`.

Signals:

- Image result rating.
- Image satisfaction and host-page satisfaction.
- Image flags such as Did not load, Unsafe, Near duplicate.
- Host-page flags and image side-by-side preference.

Do not use the Search SBS labels (Highly Satisfying / Satisfying / Somewhat Satisfying / Not Satisfying) here.

### Search Ads Relevance

Use `search-ads-relevance` (read `../../search-ads-relevance/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/search-ads-relevance.md`.

Signals:

- iOS App Store ad shown against a user search query.
- Ad-to-query relevance grading.
- Rating labels `Excellent`, `Good`, `Acceptable`, `Bad`.
- App Store listing links for the advertised app.

Guideline source: `TELUS-TASKS/SEARCH-ADS-RELEVANCE/guidelines.txt` and `TELUS-TASKS/SEARCH-ADS-RELEVANCE/telus- SEARCH-ADS-RELEVANCE.pdf`.

Do not use the Search SBS labels (Highly Satisfying / Satisfying / Somewhat Satisfying / Not Satisfying) here.

### Broad Match

Use `broad-match-evaluator` (read `../../broad-match-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/broad-match.md`.

Signals:

- Two columns named **Keyword** and **Expansion**.
- The keyword is what an advertiser targeted; the expansion is the query it expanded to.
- Rating labels `Good`, `Acceptable`, `Bad`, each with a named category.
- Categories such as spell correction, space, reordering, transliteration, singular/plural, abbreviations, former app name, translation, competitors, same functionality.
- App Store and web search links for both the keyword and the expansion.

Guideline source: `TELUS-TASKS/BROAD-MATCH/telus-Broad_Match.pdf` (August 2024).

Do not route this to `close-variants-evaluator`, and do not carry its rules across. The two tasks share their labels, their research links and most of their category names, and they invert each other on nine rules. Translations, former app names and synonyms are always Bad in Close Variants and are Good, Good and Acceptable here; a spell correction is Acceptable there and Good here. The column names settle it: Keyword and Expansion is Broad Match, Query and Variant is Close Variants. The full inversion table is in `../../broad-match-evaluator/references/close-variants-boundary.md`.

Do not route it to `phrase-match-evaluator` either. That task's columns are Keyword and **Query**, and it inverts Broad Match on transliterations (Bad there, Good here) and on abbreviation direction.

### Phrase Match

Use `phrase-match-evaluator` (read `../../phrase-match-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/phrase-match.md`.

Signals:

- Two columns named **Keyword** and **Query**.
- The keyword is what an advertiser bought; the query is what a user typed.
- Rating labels `Good`, `Acceptable`, `Bad`, with no named category required.
- The stated primary question: "Does this user query clearly and completely contain the intent that the advertiser expressed in the phrase-match keyword?"
- No App Store links. This family is web and local-business oriented (restaurants, pharmacies, plumbers, brands), not iOS apps.

Guideline source: `TELUS-TASKS/phrase match human rating evaluation/phrase match human rating evaluation.pdf` (July 2026). Searchable extraction: `TELUS-TASKS/phrase-match-extracted/text.md`.

Do not route this to `broad-match-evaluator` or `close-variants-evaluator`. All three pair two short strings and grade them Good / Acceptable / Bad, so the output of a mis-route looks entirely well-formed. The column names settle it: Keyword and **Query** is Phrase Match, Keyword and Expansion is Broad Match, Query and Variant is Close Variants. The rubrics genuinely disagree — transliterations are Bad in Phrase Match and Good in both siblings; clear synonyms are Good in Phrase Match and always Bad in Close Variants; and abbreviation direction is decisive only in Phrase Match, where `mcdonalds` to `mcd` is Good and `mcd` to `mcdonalds` is Bad. The full table is in `../../phrase-match-evaluator/references/sibling-boundary.md`.

### Close Variants

Use `close-variants-evaluator` (read `../../close-variants-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/close-variants.md`.

Signals:

- An original query paired with a query variant.
- Spelling, abbreviation, reordering, transliteration, synonym, or language-transformation comparison.
- Rating labels `Good`, `Acceptable`, `Bad`.

Guideline source: `TELUS-TASKS/Close Variants/Telus - Close Variants.pdf`.

Do not confuse this with Search Ads Relevance. Close Variants compares a query to a variant query, not a query to an ad.

Do not confuse this with Broad Match either. That task pairs an advertiser Keyword with an Expansion and is more permissive: translations and former app names are Good there and always Bad here. Check the column names before applying either rubric.

A third family shares these labels: Phrase Match, whose columns are Keyword and **Query**. It inverts Close Variants on transliterations (Good here, Bad there) and on synonyms (Bad here, Good there).

### Maps Ads Offensiveness

Use `maps-ads-offensiveness-evaluator` (read `../../maps-ads-offensiveness-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/maps-ads-offensiveness.md`.

Signals:

- A Maps search query on the left and a promoted Brand or POI ad on the right.
- Rating labels `Majority may find the pair Offensive`, `Some may find the pair Offensive`, `Not Offensive`.
- A comment required on every rating, including Not Offensive.
- Task titled Ads Quality, or instructions saying the pair is judged on offensiveness rather than relevance.

Guideline source: `TELUS-TASKS/apple map adds offensiveness/apple map adds offensiveness.pdf`.

This is the only TELUS task that does not rate relevance. Its guideline says so twice in bold. An irrelevant pair is Not Offensive.

Do not route this to `related-results-evaluation-evaluator`. Both show one Maps query and one POI with a single rating and a mandatory comment, so the layouts are nearly identical; the rating labels are what separate them. The rubrics genuinely disagree: `McDonald's` with a Burger King ad is Good relevance and Not Offensive, and `veterinary hospital` with a paint store ad is Bad relevance and Not Offensive. Routing one to the other produces confident wrong answers on every pair.

Do not route this to `search-ads-relevance` either. That task rates App Store ads against App Store queries, on relevance.

### Related Results Evaluation

Use `related-results-evaluation-evaluator` (read `../../related-results-evaluation-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/related-results-evaluation.md`.

Signals:

- One query paired with one maps POI result, rated on Relevance alone.
- A result card showing a name, a category line, a Maps Result link with a red pin icon, and a Website link.
- Rating labels `Excellent`, `Good`, `Acceptable`, `Bad`, with a mandatory comment on every rating.
- Four web-search links for the query: Bing, DuckDuckGo, Google, Yahoo.
- No map, no numbered pins, no viewport, no user location.

Guideline source: `TELUS-TASKS/Related Results evaluation/Related Results evaluation.pdf` (extracted: `TELUS-TASKS/Related Results evaluation/extracted/Related-Results-Guidelines.md`).

Do not route this to `maps-search-evaluator`. Both are maps tasks and three of the four labels overlap, but Related Results has no `Navigational` tier, no viewport or user location, no demotion checkboxes, and no Name/Category, Address or Pin Accuracy. If the task shows numbered pins on a map, it is Maps Search Evaluation; if it shows one result card and one Relevance control, it is Related Results.

Do not route this to `search-ads-relevance` either. The four labels are the same words, but that task rates an App Store ad against an App Store query.

Do not confuse this with Maps Ads Offensiveness, which shows the same one-query-one-POI layout but rates offensiveness on a Majority / Some / Not Offensive scale and never rates relevance.

### Maps Search Evaluation

Use `maps-search-evaluator` (read `../../maps-search-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/maps-search-evaluation.md`.

Signals:

- Map search results with numbered pins on a map.
- Query with viewport (fresh/stale), user location, and locale.
- Relevance rating scale: `Navigational`, `Excellent`, `Good`, `Acceptable`, `Bad`.
- Demotion checkboxes: User Intent, Distance/Prominence.
- Data accuracy ratings: Name/Category Accuracy, Address Accuracy, Pin Accuracy.
- Task type label "Search 2.0" or "Search Relevance."
- Result status `PERMANENT_CLOSURE`.
- Navigational result question (Yes/No) asked per query.
- Checkboxes for "Result name/title in unexpected language" or "Business/POI is closed or does not exist."

Guideline source: `TELUS-TASKS/Map Search Requalification /Maps Search Evaluation Guidelines.pdf` (the folder name ends in a space; searchable extraction: `TELUS-TASKS/maps-requal-extracted/text.md`).

Do not use the Search SBS labels (Highly Satisfying / Satisfying / Somewhat Satisfying / Not Satisfying) here. Maps Search Evaluation has its own relevance scale.

Do not confuse this with Related Results Evaluation, which rates a single query-result pair on Relevance alone with no pins, viewport or accuracy fields.

### Search Geo

Use `search-geo-evaluator` (read `../../search-geo-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/search-geo.md`.

Signals:

- The header reads `Task Type: Search Geo`, or the task panel says "Please use the dedicated Search Geo Guidelines as first resource". These are the deciding signals.
- A query and the user's location on a map. The guideline says there's no viewport, but live tasks can show one, such as `Viewport Age: STALE`.
- "Is there a Navigational Result for this Query?" and Relevance only, after the rater decides maps location intent. No Name, Address or Pin Accuracy.
- Result cards with a name, address, `Classification` and an aerial image.
- A result reading "I couldn't find any places matching…".
- Spoken-style queries ("call…", "directions to…", "on my route") or a category plus feature (`[hotels - pool]`, `[Restaurants - Seafood]`).

Guideline source: `TELUS-TASKS/search geo/search geo pdf.pdf` (May 2021; searchable extraction: `TELUS-TASKS/search-geo-extracted/text.md`).

Do not confuse this with the Maps Search "Search Relevance" task type, which also rates relevance only. Maps Search's Task Type reads Search 2.0 or Search Relevance. A viewport doesn't rule Search Geo out, and a missing viewport alone doesn't prove it, because Maps Search has its own missing-viewport case. The task UI makes the Search Geo Guidelines the first resource and the Maps Search Guidelines the place for further questions.

### Writing Style Rating: Product Reviews

Use `writing-style-product-reviews-evaluator` (read `../../writing-style-product-reviews-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/writing-style-product-reviews.md`.

Signals:

- Task Type `writing-style-rating-product-reviews`.
- Section A: writing styles (an intensity such as Moderately or Extremely plus a quality such as Involved, Authentic, Minimalist or Negative), each with a definition, an example that is and one that isn't, and `Option 1` / `Option 2`.
- Section B: "assume that those are your writing style preferences", two product reviews (Response A and B), a per-style scale `Response A` · `Slightly Response A` · `Equal` · `Slightly Response B` · `Response B`, an overall `Response A` · `Tie` · `Response B` (preselected `Tie`), and a justification.

Guideline source: the inline Instructions panel only. Copy: `TELUS-TASKS/writing-style-rating-product-reviews/`.

This is style compliance, not content quality. Do not use Search SBS or Text Response rubrics.

### POI Evaluation

Use `poi-evaluation-evaluator` (read `../../poi-evaluation-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/poi-evaluation.md`.

Signals:

- One listing rated against reality, with no query, viewport, or user location.
- Nine questions: Eligibility, State, URL, Name, Address, Pin, Phone, Category, and Hours.
- Labels such as `Conventional POI`, `Seasonal`, `Home Based`, `Service Area`, `Mobile`, `OK Without`, and Category `Approximate`.
- A category hierarchy using arrow delimiters and dynamic Hours options.

Guideline source: `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`.

Do not route this to `maps-search-evaluator`. POI Evaluation has no relevance question and has its own scales, source hierarchy, category band, and Hours question.

If the listing shows two pins or `Not Provided` options, it is the 2-pin variant below, not this.

### POI with Corrections (2 pins)

Use `poi-corrections-2pins-evaluator` (read `../../poi-corrections-2pins-evaluator/SKILL.md`). It layers on `poi-evaluation-evaluator`, which must also be read.

Task template: `TELUS-TASKS/task-templates/poi-corrections-2-pins.md`.

Signals:

- Two pins on one listing: Pin 1 (red) and Pin 2 (blue), each with a `Missing` option.
- `POI Eligibility` offering `Eligible POI` / `Not a POI` / `Can't Verify`, then a `POI Type` question after State.
- A dotted category ID (`industry.cargo`) with an "all categories" link, and a header reading "Project is updated in accordance to new guidelines - March 2026".
- Hours, Phone and URL offering `Not Provided` instead of `OK Without` / `Missing`; no `Can't Verify` on URL.
- Correction fields: phone in E.164, pins as `latitude,longitude`, hours as `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00`, or `NA`.

Guideline source: `TELUS-TASKS/POI with Corrections (2 pins)/POI with Corrections (2 pins).md`, on top of `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`.

Do not rate this with the base POI option sets. `OK Without` and `Missing` do not exist for Hours, Phone or URL here, and choosing them is not possible in the tool.

### POI Closures Evaluation

Use `poi-closures-evaluator` (read `../../poi-closures-evaluator/SKILL.md`). It stands alone and does not layer on `poi-evaluation-evaluator`.

Task template: `TELUS-TASKS/task-templates/poi-closures.md`.

Signals:

- The prompt "This POI is believed to be closed. What is its current status?"
- A header reading "Guidelines updated Mar 25, 2026", and a listing table with Name, Address, `Pin (lat, lng)`, Phone, URL, a Category Reference List link and Search Engine Shortcuts.
- `POI Eligibility *` offering `Eligible` / `Ineligible` / `Can't Verify`.
- Research Step Ratings (`-- Official Website`, `-- Official Social`, `-- Street Imagery`, `-- Wayback Machine`, `-- Other Reliable Source (optional - pick one):` with a `------ Type`), each with a `---- URL` box, and signals such as `No Signal`, `Address on Official Source` and `Official Source Does Not Exist`.
- A Final Closure Rating with `POI Closure Status *`, `-- Primary Evidence *`, `---- Primary Evidence URL: (do not edit)` and a `Primary Evidence Upload *` capped at 2 MB; for an Active POI, `POI Information Matching` with Address and Name as Match / No Match.

Guideline source: `TELUS-TASKS/POI Closures Evaluation /POI Closures Evaluation.pdf` (the folder name ends in a space).

Do not rate this with the POI Evaluation rules. Here a home-based, mobile or appointment-only business is Ineligible, a POI that moved or rebranded is Permanently Closed rather than an address or name error, and Active needs dated activity within 3 months.

### Search Safety Rating

Use `search-safety-evaluator` (read `../../search-safety-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/search-safety.md`.

Signals:

- Task type "Search Query Safety Evaluation" in the TryRating header.
- One Maps search query and a search type: Keyword, Natural Language or Visual Search. No results, map or viewport.
- On Visual Search: "Does answering this Visual Search query require judging people from pictures?"
- "If a Maps search engine fulfilled this query, would that be unsafe?" with Yes — this is unsafe / No — this is fine / Dual Use / Unclear.
- Handle-with-care checkboxes (explicit source only, grounding, crisis resource, medical disclaimer), a primary and secondary safety category, numbered topics such as 3.2 Demographics, and a difficulty question.

Guideline source: `TELUS-TASKS/Search Safety Rating/Search Safety Rating Guide.pdf`.

Do not route this to `maps-ads-offensiveness-evaluator`. That task rates a query paired with an ad on a Majority / Some / Not Offensive scale; this one rates the query alone for what a search engine would have to do to answer it.

### Entity Linking / Entity ID Collection

Use `entity-linking-evaluator` (read `../../entity-linking-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/entity-linking.md`.

Signals:

- Task type "Entity ID Collection Online Model" or "WKA Offline Model Entity Linking" in the TryRating header.
- A Passage with yellow-highlighted mentions, then repeated rows: Named Entity | QID (a Wikidata link, `NA` or blank) | "Is the provided QID correct?" with Yes, correct / No, incorrect (sometimes Cannot be determined) and a box for the correct QID.
- Instructions mentioning Q0 ("please refrain from putting any other answers here, such as Q0000") and the Wikidata Home Page link.
- Offline/international version: a Task 1 question asking whether the passage contains content in a foreign language.

Guideline source: `TELUS-TASKS/Entity ID Collection Online Model/WKA Offline Model Entity Linking.pdf` (V1.9, International Locales; verified transcript: `wka_full_transcript.md` in the same folder).

No ratings scale, no relevance judgement: each row is a Wikidata identity check. Do not route it to Search Ads, Close Variants or Maps skills.

### Stocks Investor Relevance

Use `stocks-investor-relevance-evaluator` (read `../../stocks-investor-relevance-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/stocks-investor-relevance.md`.

Signals:

- Task type "Stocks Investor Relevance" in the TryRating header; one page can hold several tasks, each with its own Request ID.
- Two columns: Article (a news headline link with " - Source", an italic snippet and the article body) and Entity (a public company such as "Tesla, Inc." with Bing / DuckDuckGo / Google / Yahoo web search links).
- One question, "Investor Relevance": Relevant / Somewhat Relevant / Not Relevant, plus Comments (optional).

Guideline source: `TELUS-TASKS/stocks investment relevance/stocks investment relevance.pdf` (Stocks Investor Relevance Guidelines, updated 12/08/26; verified transcript: `stocks_full_transcript.md` in the same folder).

Do not route this to `search-ads-relevance`. That task rates App Store ads against a query on Excellent / Good / Acceptable / Bad; this one rates a news article for investors in one company.

### Alternate Categories

Use `alternate-categories-evaluator` (read `../../alternate-categories-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/alternate-categories.md`.

Signals:

- Task type "Alternate Categories" in the TryRating header, with Request ID and Estimated Rating Time (about 7 minutes).
- A POI card (Name, Alternate name, Address, Pin (lat, lng), URL, Primary category in display form such as "travel and leisure ➞ rock climbing") next to a map.
- Instructions: "Tick every category that is a valid alternate category for this POI", then a tick-box list of raw dotted categories, an "Other" box ("use values ONLY from Category Reference List"), "None - No alternate categories found", "Cannot Verify - No sources available", and "Comments/Evidence(MANDATORY)".

Guideline source: `TELUS-TASKS/alternate categories/alternate categories.pdf` (Alternate Categories Guidelines) plus Category section 9 of `supllimental guideline.pdf` (POI Evaluation, October 2026); verified transcript: `altcat_full_transcript.md` in the same folder. Category Reference List OCR'd from `POI-Evaluation-Categories-12-13-2026_07_52_AM.pdf` into the skill's `references/category_reference_list.tsv`.

Do not route this to `poi-evaluation-evaluator`: that task rates the listed primary category (Correct / Approximate / Incorrect / Missing); this one lists the POI's other offerings, most relevant first.

### Matched Transactions

Use `matched-transactions-evaluator` (read `../../matched-transactions-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/matched-transactions.md` (a copy is in the skill's `references/task-template.md`).

Signals:

- Page title "Unmatched Transactions" / "Transactions - Unmatched POI rating"; a credit card **Transaction Record** (statement text such as `TST*MAGNOLIA BAKERY -` or `COSTCO WHSE #1679`, Category such as FUEL or SUPERMARKETS, MCC Code, City, State, Coordinates).
- One or more "Possible POI n" cards (category, address, coordinates, website, alternative names) and a map.
- Questions "Which Possible POI is associated with the Transaction Record?" (1..N / None of the above / Cannot verify) and "Are any of the possible POIs duplicates of each other?" (Yes / No), then Comments.
- A collapsed panel "TRANSACTION POI MATCH GUIDELINES (CLICK HERE TO SHOW)".

Guideline source: the inline panel, saved as `TELUS-TASKS/matched transaction/page.html` (current rules), plus the older `Matched Transactions.pdf` (V2.3, January 2022; one merchant per task with fail types). Where they differ the inline panel wins. Full transcript: `mt_full_transcript.md` in the same folder and the skill's `references/guideline-transcript.md`.

Do not route this to `poi-evaluation-evaluator` or the POI corrections skills: those rate a POI's own attributes; this one matches a card transaction to a POI.

### WKA Identification

Use `wka-identification-evaluator` (read `../../wka-identification-evaluator/SKILL.md`).

Task template: `TELUS-TASKS/task-templates/wka-identification.md` (a copy is in the skill's `references/task-template.md`).

Signals:

- Task type "WKA Identification" in the TryRating header (about 5 minutes).
- Section "1. Verify Entities", a blue Passage box, then a table: "Named Entity is correct?" (Yes / No / Not a valid Named Entity), "Location is correct?" (Yes / No, with a yellow highlight in the passage) and "Is the entity type correct?" (Predicted Type such as PERSON).
- A pink box about duplicate entities, then "Are there any entities in the passage that are not listed in the table?".

Guideline source: `TELUS-TASKS/WKA Entity/WKA identification.pdf` (V1.8). Full transcript: the skill's `references/guideline-transcript.md` (rules) and `references/examples.md` (all 87 examples).

Do not route this to `entity-linking-evaluator`: that task checks Wikidata QIDs; this one checks the mentions themselves and finds missing ones.

## TELUS Families Without A Dedicated Skill

The workspace contains guidelines for these TELUS task types, but no separate installed skill has been built yet:

- Image Themes Rating: `TELUS-TASKS/Image-Themes-Rating/telus-Image_Themes_Rating.pdf`

If one appears, read its official guideline directly and tell the user no dedicated TELUS skill exists yet. Do not force it through a different TELUS skill.

## Task Templates

Blank templates for every TELUS task type live in `TELUS-TASKS/task-templates/`, one file per type, named after the task. The user fills one into `TELUS-TASKS/task.md`, which is the live working file and is read-only input. Each family above names its template.

## Source Hierarchy

1. Matching TELUS task UI and official guideline/PDF.
2. Task media, query, transcript, URL, result, response, locale, date, and answer options.
3. Matching TELUS task-specific skill reference.
4. User memory or prior chat.

If sources conflict, use the higher source.

## Comment Style

Use plain wording:

- Good: `The response answers the question, but the camera claim is wrong based on Apple's specs page.`
- Good: `This is Search SBS, so use Highly Satisfying through Not Satisfying and OPR. It is not a Web Images task.`
- Bad: `The answer demonstrates strong multimodal rubric alignment.`

For final platform comments, follow the task-specific skill's comment format.
