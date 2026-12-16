---
name: telus-evaluator
description: Router and source-of-truth controller for TELUS task work. Use when asked to rate, audit, verify, or structure TELUS tasks; when task type is unclear; when working from TELUS-TASKS/task.md, TELUS-TASKS PDFs, or TELUS guideline folders; or when deciding which TELUS task-specific evaluator skill/rubric should apply.
---

# TELUS Evaluator

## File Locations

- `references/...` paths are inside this skill's folder.
- Sibling skills are reached with `../<skill>/SKILL.md`.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (e.g. `<workspace>/train-ai/TELUS-TASKS/`).
- Blank task templates live in `TELUS-TASKS/task-templates/`, one file per TELUS task type. The live task the user is working on is `TELUS-TASKS/task.md`.
- If a referenced external file cannot be found, use this skill's reference files as the operative rubric and state that the source was unavailable.

## Core Rule

Use TELUS rules only for TELUS tasks. Keep TELUS separate from Handshake, Outlier, and Data Annotation Tech.

Before routing a task, read `references/task-router.md`.

> **Output goes in the chat response only.** Task files and every other file in the workspace are READ-ONLY input. Never edit, overwrite, or write results into them, and never create scratch or working files. Every task skill defines an output template; present the complete result in chat using it.

## Quality Gate (applies to every TELUS task)

`references/quality-gate.md` is mandatory for all TELUS work, whichever task skill you route to. Read it before submitting any rating. In short:

1. The guideline is the single source of truth, above instinct, prior answers, and what the user seems to want.
2. Never claim a check you did not run. Say plainly what was skipped or blocked.
3. Judge meaning, not word overlap. Text search locates content; it never justifies a rating by itself.
4. Rate every item individually, with its own reason and its own evidence.
5. Calibrate honestly, neither generous nor harsh, and name the rule behind each rating.
6. Apply locale, time sensitivity, position, and variety wherever the task type allows, and say so when one does not apply.
7. Re-read the skill's output examples before writing a comment, and match the pattern they teach.
8. When challenged, re-verify against the guideline and answer with evidence. Change a rating only if the guideline supports it, never to be agreeable.

## One Task Type Per Chat

Handle each TELUS task type in its own chat. Rubrics from different task types compete with each other — Search SBS satisfaction grades leaking into a Maps task, or Search SBS flags into a Bot Reply task, is the most common way a rating goes wrong. A fresh chat per task type keeps the loaded rules clean.

Starting a fresh chat, this is enough:

```text
Follow the official guideline as the single source of truth. Do not be agreeable. Confirm the task
type first, read the full task, and only rate what can be verified from the task content or
accessible pages. Keep comments brief and natural.
```

Then paste the task. This skill routes it to the right evaluator, and that skill carries the rubric.

## Source Hierarchy

1. The current TELUS task UI and matching official TELUS guideline/PDF.
2. The visible task content: query, locale, date, transcript, image, page, response, result set, media, or answer options.
3. The matching TELUS task-specific skill and its reference file.
4. User memory, previous chat, or general judgment.

If the user or a prior answer conflicts with the TELUS guideline, follow the guideline.

## Routing Workflow

1. Confirm the task is TELUS, not Handshake or Outlier.
2. Identify the TELUS task type from the title, UI controls, rating labels, guideline folder, or task.md content.
3. Route to the matching task-specific TELUS skill.
4. Read that skill's `SKILL.md` and required reference file before rating.
5. Apply the task-specific hard gates before choosing scores.
6. Verify facts, pages, URLs, images, or cited sources when the task type requires it.
7. Present the result in chat using the routed skill's output template, filling every section it defines.

## Task Type Map

- Search SBS, Search Satisfaction, side-by-side web search, OPR, or the satisfaction slider (Highly Satisfying / Satisfying / Somewhat Satisfying / Not Satisfying, formerly abbreviated HS/S/SS/NS): use `search-sbs-evaluator` (read `../search-sbs-evaluator/SKILL.md`).
- TELUS AI Assistant, Bot Reply Validation, Apple assistant Human Evaluation, or Accuracy/Relevancy/Compliance/Fluency/Safety/Overall Quality: use `telus-bot-reply-validator` (read `../telus-bot-reply-validator/SKILL.md`).
- Text Response Evaluation, text-message transcript pass/reject, transcript summary, best reply, or transcript MCQ: use `text-response-evaluator` (read `../text-response-evaluator/SKILL.md`).
- Web Images Single Side Image Satisfaction, image side-by-side, image flags, host page flags, near duplicates, or image OPR: use `web-images-satisfaction-evaluator` (read `../web-images-satisfaction-evaluator/SKILL.md`).
- Search Ads Relevance, iOS App Store ad relevance, ad-to-query grading, or Excellent/Good/Acceptable/Bad ad ratings: use `search-ads-relevance` (read `../search-ads-relevance/SKILL.md`).
- Broad Match, an advertiser Keyword paired with the Expansion it produced, rated Good/Acceptable/Bad with a named category, and more permissive than Close Variants since translations and former app names are Good: use `broad-match-evaluator` (read `../broad-match-evaluator/SKILL.md`).
- Phrase Match, an advertiser `Keyword` paired with a user `Query`, rated Good/Acceptable/Bad by whether the query clearly and completely contains the keyword's intent: use `phrase-match-evaluator` (read `../phrase-match-evaluator/SKILL.md`).
- Close Variants, query-variant similarity, spelling/abbreviation/transliteration/synonym evaluation, or Good/Acceptable/Bad variant ratings: use `close-variants-evaluator` (read `../close-variants-evaluator/SKILL.md`).
- Maps Ads Offensiveness, Ads Quality, a Maps query paired with a promoted Brand or POI ad, rated Majority may find the pair Offensive / Some may find the pair Offensive / Not Offensive with a mandatory comment, and explicitly not a relevance test: use `maps-ads-offensiveness-evaluator` (read `../maps-ads-offensiveness-evaluator/SKILL.md`).
- Search Ads Offensiveness (App Store Ads Quality), an App Store query for an app or game paired with a result ad for a different app or game, rated Majority may find the pair Offensive / Some may find the pair Offensive / Not Offensive, with comments required on Offensive ratings, covering addiction recovery, simulated vs real-money gambling, dating goals, kids apps and insensitive pairs: use `search-ads-offensiveness-evaluator` (read `../search-ads-offensiveness-evaluator/SKILL.md`). Not Search Ads Relevance (Excellent/Good/Acceptable/Bad) and not Maps Ads Offensiveness (Maps place queries and POI ads).
- Related Results evaluation, one maps query paired with one POI result, Relevance rated Excellent/Good/Acceptable/Bad with a mandatory comment, a result card with a Maps Result pin link and a Website link, and no map pins or accuracy fields: use `related-results-evaluation-evaluator` (read `../related-results-evaluation-evaluator/SKILL.md`).
- Maps Search Evaluation, Search 2.0, Search Relevance, map search results with pins, Navigational/Excellent/Good/Acceptable/Bad relevance, Name/Category Accuracy, Address Accuracy, Pin Accuracy, viewport age (fresh/stale), PERMANENT_CLOSURE, or result-level distance/prominence demotion: use `maps-search-evaluator` (read `../maps-search-evaluator/SKILL.md`).
- Search Geo, a header reading `Task Type: Search Geo`, a task panel saying "Please use the dedicated Search Geo Guidelines as first resource", "Is there a Navigational Result for this Query?" and Relevance only, result cards with a Classification, or a result reading "I couldn't find any places matching": use `search-geo-evaluator` (read `../search-geo-evaluator/SKILL.md`), which checks the Search Geo Guidelines first and the Maps Search Guidelines for further questions. The header or panel decides: a viewport age such as STALE can appear on a Search Geo task, and a missing viewport alone does not prove Search Geo.
- Writing style rating for product reviews (Task Type `writing-style-rating-product-reviews`), Section A choosing Option 1 or 2 for styles such as Moderately Involved or Extremely Minimalist, and Section B comparing Response A and B per style on Response A / Slightly Response A / Equal / Slightly Response B / Response B, then overall with Tie, plus a justification: use `writing-style-product-reviews-evaluator` (read `../writing-style-product-reviews-evaluator/SKILL.md`).
- POI Evaluation, one listing rated across Eligibility, State, URL, Name, Address, Pin, Phone, Category, and Hours, or labels such as Conventional POI, Service Area, Mobile, OK Without, and Approximate category: use `poi-evaluation-evaluator` (read `../poi-evaluation-evaluator/SKILL.md`).
- POI with Corrections (2 pins), a POI listing with a red Pin 1 and a blue Pin 2, POI Eligibility offering `Eligible POI` / `Not a POI` / `Can't Verify` followed by a POI Type question, a dotted category ID such as `industry.cargo`, `Not Provided` in place of OK Without/Missing for Hours, Phone and URL, and correction fields in E.164, `lat,lng` or `Mo-Fr 09:00-17:00` format: use `poi-corrections-2pins-evaluator` (read `../poi-corrections-2pins-evaluator/SKILL.md`), which builds on the base POI skill.
- POI with Correction - EV, a Task Type header reading "POI with Correction - EV", a first question "Does the EV Charger exist at this location?", a listing with Network, Number of Ports, Free Charging, Access and an EV Table (Connector Type, Level, Power, Voltage), an `auto.evcharger` or `transportation.ev_charging_station` category, or questions about ApplePay, connector types, Fast Charger (DC), access, or whether the pin is within eyesight of the charger: use `poi-ev-corrections-evaluator` (read `../poi-ev-corrections-evaluator/SKILL.md`), which builds on the base POI skill but overrides its pin, name and URL rules for chargers.
- POI Closures Evaluation, a listing "believed to be closed", under a header reading "Guidelines updated Mar 25, 2026", rated through POI Eligibility (Eligible / Ineligible / Can't Verify), Research Step Ratings (Official Website, Official Social, Street Imagery, Wayback Machine, an optional Other Reliable Source with a Type) each with a URL, a POI Closure Status with Primary Evidence, an auto-filled Primary Evidence URL and a 2 MB Primary Evidence Upload, and Address/Name Match for an Active POI: use `poi-closures-evaluator` (read `../poi-closures-evaluator/SKILL.md`). It stands alone; do not apply the POI Evaluation rules to it.
- Search Safety Rating (TryRating task type "Search Query Safety Evaluation"), a Maps search query with a search type (Keyword, Natural Language or Visual Search) and the question "If a Maps search engine fulfilled this query, would that be unsafe?" (Yes — this is unsafe / No — this is fine / Dual Use / Unclear), handle-with-care reasons, and a safety category such as People Targeting or Place Claims: use `search-safety-evaluator` (read `../search-safety-evaluator/SKILL.md`). It has no results to rate and no research step; do not route it to the Maps Search or Ads Offensiveness skills.
- Entity Linking (Task Type "Entity ID Collection Online Model" or "WKA Offline Model Entity Linking"), a passage with highlighted mentions and rows of Named Entity / Wikidata QID / "Is the provided QID correct?" (Yes, correct / No, incorrect, sometimes Cannot be determined), a box for the correct QID, Q0 for no valid item, NA for a missing QID, and an offline Task 1 foreign-language question: use `entity-linking-evaluator` (read `../entity-linking-evaluator/SKILL.md`). It is an identity check against Wikidata, not a relevance rating.
- Stocks Investor Relevance (Task Type "Stocks Investor Relevance"), a news Article (headline link, snippet, body) paired with a stocks Entity (a public company, with Bing/DuckDuckGo/Google/Yahoo search links), rated Relevant / Somewhat Relevant / Not Relevant for a current or prospective investor, with an optional comment: use `stocks-investor-relevance-evaluator` (read `../stocks-investor-relevance-evaluator/SKILL.md`). Not App Store Search Ads Relevance.
- Alternate Categories (Task Type "Alternate Categories"), a POI card (Name, Alternate name, Address, Pin, URL, Primary category) with "Tick every category that is a valid alternate category for this POI", a tick-box list of raw categories, an Other box (values only from the Category Reference List), None / Cannot Verify and a mandatory Comments/Evidence box: use `alternate-categories-evaluator` (read `../alternate-categories-evaluator/SKILL.md`). It also bundles the searchable Category Reference List (`references/category_reference_list.tsv`, `scripts/catlist.py`), which the POI skills can use to look up category descriptions. Not POI Evaluation's Category question.
- Matched Transactions / Unmatched Transactions: a credit card Transaction Record (statement text, Category, MCC Code, City, State, Coordinates) and one or more "Possible POI n" cards, with "Which Possible POI is associated with the Transaction Record?" (1..N / None of the above / Cannot verify) and "Are any of the possible POIs duplicates of each other?" (Yes / No): use `matched-transactions-evaluator` (read `../matched-transactions-evaluator/SKILL.md`). The inline "TRANSACTION POI MATCH GUIDELINES" panel overrides the 2022 PDF.
- WKA Identification (Task Type "WKA Identification"), a passage and a table of model-found entities asking "Named Entity is correct?" (Yes / No / Not a valid Named Entity), "Location is correct?" (Yes / No, yellow highlight) and "Is the entity type correct?" (Predicted Type), then "Are there any entities in the passage that are not listed in the table?": use `wka-identification-evaluator` (read `../wka-identification-evaluator/SKILL.md`). No QIDs: if rows show a Wikidata QID, use `entity-linking-evaluator`.

## Known TELUS Task Types Without A Dedicated Skill Yet

These are TELUS task families in the workspace, but they do not yet have installed task-specific skills:

- Image Themes Rating: read `TELUS-TASKS/Image-Themes-Rating/telus-Image_Themes_Rating.pdf`.

Do not force these into Search SBS, Bot Reply, Text Response, Web Images, Search Ads, Broad Match, Phrase Match, or Close Variants. If the user repeatedly needs one of these, create a separate TELUS task skill for it.

## Platform Separation Rules

- Do not use Handshake or Outlier rubrics for TELUS.
- Do not use TELUS rubrics for Handshake or Outlier.
- Do not mix TELUS task scales. Highly Satisfying / Satisfying / Somewhat Satisfying / Not Satisfying belongs to Search SBS only; Web Images uses Moderately and Slightly Satisfying.
- Do not use Search SBS flags for Bot Reply or Text Response tasks.
- Do not use Bot Reply metrics for TI2T, Handshake, or other text tasks.
- Do not be agreeable. Verify against the visible task and the official TELUS guideline.
- Do not rate from snippets, first impressions, or memory when the task requires page/source verification.

## Unsupported Or Unclear Tasks

If the TELUS task type is unclear:

1. Read the visible task title, instructions, labels, and rating controls.
2. Read `TELUS-TASKS/task.md` if the task is stored there. The blank template it came from is in `TELUS-TASKS/task-templates/`, and its filename names the task type.
3. Search only inside `TELUS-TASKS/` for the matching guideline.
4. State plainly if no task-specific skill exists yet.
5. Apply the matching official TELUS guideline directly rather than borrowing another task's rubric.

## Final Checklist

- TELUS platform confirmed.
- Task type identified.
- Correct TELUS skill or official guideline selected.
- Wrong-platform and wrong-task rubrics avoided.
- Current task UI and official guideline used over memory.
- Verification done when required.
- Output presented in chat using the routed skill's template, with every required section filled.
