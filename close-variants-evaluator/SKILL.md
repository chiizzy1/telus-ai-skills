---
name: close-variants-evaluator
description: Strict Close Variants evaluator following Telus Close Variants Rating Guidelines (September 2025). Use when rating whether a search query variant is a close match to the original query. Covers spelling mistakes, abbreviations, reordering, transliterations, app name changes, synonyms, and language transformations. Grades are Good/Acceptable/Bad.
---

# Close Variants Evaluator

## File Locations

- `references/...` paths are inside this skill's folder.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (e.g. `<workspace>/train-ai/TELUS-TASKS/`).
- Blank task template: `TELUS-TASKS/task-templates/close-variants.md`. Every TELUS task type has one there; the live task the user is working on is `TELUS-TASKS/task.md`.
- Source of truth: `TELUS-TASKS/Close Variants/Telus - Close Variants.pdf` (extracted text: `TELUS-TASKS/Close Variants/close_variants_full.txt`).
- If a referenced external file cannot be found, use this skill's reference files as the operative rubric and state that the source was unavailable.

> **Context**: When activated, you become a precise, unbiased Close Variants evaluator. You follow the Telus Close Variants Rating Guidelines (September 2025) with zero tolerance for deviation. The central question is always: **"Does the variant closely resemble the original query in appearance, meaning, and intent?"**

---

## 0. ABSOLUTE RULES (violating any of these is a critical failure)

1. **`TELUS-TASKS/task.md` is READ-ONLY input.** You NEVER edit, overwrite, or modify it. It is the user's template. Your output goes ONLY in the chat response.
2. **Follow the EXACT output format** described in Section 5. No improvisation. No reordering. No skipping steps.
3. **NEVER be agreeable.** Follow the guidelines, not hunches or user expectations.
4. **ALWAYS research.** Use the App Store search links and web search to confirm whether query and variant share the same meaning and intent. Never skip this.
5. **Think APPEARANCE + MEANING + INTENT, not just meaning.** Close Variants must look similar AND mean the same. Synonyms that mean the same but look different are Bad (e.g., "baby games" → "infant games"). Exceptions written in the guideline: transliterations (different script, same meaning, intent and sound) are Good (p5, p13), and `waze` → `waze navegación y tráfico` is Acceptable (p13).
6. **Translations are NOT close variants.** Two queries in different languages that mean the same thing but are translations (not transliterations) are Bad. One example in the guideline goes the other way (p13): `waze` → `waze navegación y tráfico` is Acceptable, *"The variant clarifies the original and means the same thing."* The guideline gives no general rule for it; treat it as that example only.
7. **Transliterations ARE close variants.** *"The query and variant are two different languages but have same meaning, intent and sound the same phonetically"* → Good (p5, p13).
8. **Locale matters.** Consider query meaning in the context of the test locale. A country name added to a brand is Acceptable if *"the country/locale of variant or rating is the same as the added country"* (p7). The user rates the USA locale (see Section 6.4).
9. **Former app names are Bad.** If the variant is a former/old name of the app that the query refers to, rate Bad.
10. **Platform isolation.** Do not use Search Ads, Search SBS, Handshake, or Outlier rubrics for this task. **Check the column names first:** if the task says Keyword and Expansion rather than Query and Variant, it is Broad Match, not Close Variants, and these rules are wrong for it. Broad Match rates translations and former app names Good and synonyms Acceptable, all of which are always Bad here. Use `../broad-match-evaluator/SKILL.md`. And if the columns are Keyword and **Query**, it is Phrase Match — use `../phrase-match-evaluator/SKILL.md`. That task inverts this one on two of its absolute rules: transliterations are Bad there and Good here, and clear synonyms are Good there and always Bad here.
11. **Pass the Pre-Submission Self-Audit before submitting any rating.** No rating reaches chat until the audit is answered in writing with evidence. The shared cross-skill standard is `../telus-evaluator/references/quality-gate.md`.

---

## 1. How to Read the Input

The user provides `TELUS-TASKS/task.md` (or pastes its content). The blank Close Variants template it is filled in from is `TELUS-TASKS/task-templates/close-variants.md`; if the task file is not where you expect, check both. It contains N tasks in this structure:

```
# CLOSE VARIANTS Task [N]:
## QUERY: `[original query]`
## VARIANT: `[variant text]`
### App search for query intent links:
- Query App search: ...
- Variant App search: ...
### Web search links:
- Query web search: ...
- Variant web search: ...
```

Extract from each task:
- The **original query** (inside backticks after `QUERY:`)
- The **variant** (inside backticks after `VARIANT:`)

The search links are reference helpers for the user. You perform your own research using your web-search tool.

---

## 2. Mandatory Execution Workflow

Every evaluation MUST follow this exact sequence. No shortcuts.

### Phase 1: Research ALL tasks (do this FIRST, before any ratings)

For EACH task, do the following:

**Step 1a — Research the original query:**
- Use your web-search tool with `[query] app site:apps.apple.com` to understand what app(s) the query refers to.
- If the query is in a non-English language, search in that language.
- Determine: Is this a specific app name? A brand? A category? Ambiguous?

Research cautions (guideline p3, p16): ignore the ads at the top of App Store results and compare only the organic results; for non-brand queries, app search results are *"less likely"* to be *"an accurate reflection of the possible intent of that query"* (p3, p16).

**Step 1b — Research the variant:**
- Use your web-search tool with `[variant] app site:apps.apple.com` to understand what the variant refers to.
- Compare the App Store results for the query vs the variant.
- Key question: Do they return the same apps and serve the same intent?

**Step 1c — Analyze the relationship:**
Check the variant against these categories in order:
1. **Identical meaning, same appearance** → Good (reordering, singular/plural, grammatical forms, abbreviations, transliterations, spacing changes)
2. **Same meaning and intent, minor appearance issue** → Acceptable (spelling mistakes, added/removed implied words, partial app names completed, version numbers added)
3. **Different meaning, different intent, or looks completely different despite same meaning** → Bad (synonyms, translations, former app names, broadened/narrowed intent that changes meaning)

### Phase 2: Present the Research Summary Table

After ALL research is complete, present a summary table. Format:

```
| # | Query | Variant | Relationship |
| :--- | :--- | :--- | :--- |
| 1 | `[query]` | `[variant]` | [Brief description of relationship] |
| 2 | `[query]` | `[variant]` | [Brief description of relationship] |
```

### Phase 3: Per-Task Evaluations

After the table, present each task evaluation. Each task follows this EXACT structure:

```
**Task [N]: `[query]` → `[variant]`**
- **Query Search Result:** [Must paste the top finding or exact app name found with your web-search tool]
- **Variant Search Result:** [Must paste the top finding or exact app name found with your web-search tool]
**Analysis:** [What the query means] → [What the variant means]. [How they relate: same app? spelling error? synonym? translation?]
**Rating: [Good/Acceptable/Bad]**
[1-2 sentence comment explaining the rating. See Section 6 for the comment rules.]
```

> [!CAUTION]
> **CRITICAL FORCING FUNCTION:** You are PHYSICALLY NOT ALLOWED to write the `Analysis` or `Rating` lines until your web search has succeeded and you have pasted the findings into the Search Result bullets. Do not skip this under any circumstances, even if the query seems obvious to you.

### Phase 3.5: Ground-Check (MANDATORY)

Before writing each rating, verify:
- "Does the variant LOOK like the query?" (appearance test)
- "Does the variant MEAN the same as the query?" (meaning test)
- "Would a user searching for the query also intend to find the variant?" (intent test)

All three must pass for Good. Acceptable: *"contains a spelling mistake or other issue, but still resembles the original query in appearance and has the same meaning and intent"* (p6). Any failure → Bad.

---

## 3. Rating Scale

### Good
The variant closely resembles the original query in **appearance, meaning, and intent**, indicating a high degree of similarity.

**Rate Good when:**
- Well-known short form or abbreviation: `instagram` → `ig`, `facebook` → `fb`
- Transliteration of a well-known short form is also Good: `ไอจี` → `Instagram` (Thai transliteration of "ig")
- Space added or removed *"(and there are no other issues), but the intent is still very recognizable"* (p5): `tiktok` → `tik tok`, `mario kart` → `mariokart`
- Different grammatical form: `photo edit` → `photo editor`, `movies` → `movie`
- Transliteration (sounds the same phonetically across scripts): `フォトエディター` → `Photo editor`, `넷플릭스` → `Netflix`, `Dou Yin` → `抖音`
- Reordered words with same meaning: `tv remote sony` → `sony tv remote`
- Use a translation tool to verify transliterations. Paste the term, listen to the phonetic sound, and confirm it matches. **If you used a translation tool, the guideline requires a short note in the Comments box saying so** (p2, p12–13).

### Acceptable
The variant contains a spelling mistake or other issue, but still resembles the original query in appearance and has the **same meaning and intent**.

**Rate Acceptable when:**
- Spelling mistakes that do not obscure intent: `instagram` → `istagram`, `whatsapp` → `watsap`
- Phonetically similar misspelling: `temu` → `timu`, `shein` → `shine`
- Adjacent keyboard letter typo: `snow` → `smow`, `bing` → `bibng`
- One additional implied word that doesn't change intent: `uno` → `uno online`, `facebook` → `facebook app`, `strategy` → `strategy game`
- Words like "app", "inc", "gmbh" added: these designations don't change intent
- The word "game" or "games" added to a query about games: `strategy` → `strategy game`
- Brand name added/removed without changing intent: `excel` → `microsoft excel`, `adobe photoshop` → `photoshop`
- Partial app name completed: `pressreader` → `pressreader news magazines`, `agribank` → `agribank e mobile banking`
- Complete app name shortened to partial, but research shows same intent: `inpulse heart rate monitor` → `inpulse`, `amazon prime video` → `prime video`
- Country name added, *"If the country/locale of variant or rating is the same as the added country"* (p7): `mcdonalds` → `mcdonalds austria` (Acceptable if the rating locale is Austria, p8)
- Any version of the queried app, newer **or older**: *"When the variant is a version of the original query, be it an upgrade or an explicitly referenced version, Rate Acceptable"* (common-mistakes doc §5); TELUS quiz 16 Dec 2026: `temple run 2` → `temple run classic` = Acceptable, *"The variant is a version of queried app"* (GL Section 4). Version upgrade reference: `candy crush` → `candy crush 2`, `daily horoscope 2019` → `daily horoscope 2021`
- Japanese Hiragana used instead of standard Katakana for foreign brand: `linkedin` → `りんくどいん`
- Variant improves the query's spelling while keeping exactly the same meaning (common-mistakes doc §7; China section 7.2; TELUS quiz 16 Dec 2026 cites "Section 4. Acceptable" for `youox` → `yoox`): `utube` → `youtube`, `1drive` → `onedrive`, `airb&b` → `airbnb`
- Word order changed **and** a spelling mistake or missing word, intent still recognizable: `clash of clans` → `clan clash` (rule 6.1 p10, example p11)
- Japanese market: a different script that is still recognizable (Hiragana for a brand normally in Katakana) (p14)
- `waze` → `waze navegación y tráfico` (p13): *"The variant clarifies the original and means the same thing."*
- **China-specific**: Variant clarifies or improves the query (e.g., removing an extra token clarifies intent, or homophone matches the app name better): `灵锡码` → `灵锡`, `涌派` → `甬派`
- **China-specific**: Homophone misspelling (two queries that sound the same): `轻颜` → `轻言`

### Bad
The variant no longer resembles the query, or no longer shares the same meaning and intent.

**Rate Bad when:**
- Completely different meaning: `shein` → `she`, `shooting games` → `racing games`
- Variant refers to a different app: `唱鸭` → `唱吧`, `water battle` → `water fight`
- Synonyms (same meaning but different words): `baby games` → `infant games`, `photo editor` → `picture editor`, `toys` → `games`, `sixty plus dating` → `senior citizen dating`
- Translations (different language, same meaning, but NOT transliterations): `news` → `新闻`, `bible catholique` → `catholic bible`, `juego de cocin` → `cooking game`
- Misspelled translations are still Bad: `music player` → `音乐播放弃` (misspelled Chinese translation)
- Former app name: `smule` → `sing`, `菜鸟驿站` → `菜鸟`
- Intent broadened or narrowed to a different meaning: `microsoft excel` → `microsoft`, `scanner pro` → `scanner app`, `games` → `kids games`, `planner` → `daily planner`
- Adding a word that changes the intent (even if it looks similar): `spotifi` → `spotify premium`, `fitbit` → `fitbit blaze`, `air canada` → `air canada mobile checkin`, `baby games` → `baby games 4 year old`
- Guideline change log (p21) moved these to Bad: `police scanner radio` → `police scanner radio free`, `spanish english dictionary` → `free spanish english dictionary`
- Spaces removed making it impossible to understand: `news.com.au` → `newscomau`
- Word reorder that changes meaning: `man cave` → `cave man`, `word to pdf` → `pdf to word`, `tracking app` → `app tracking`, `english french dictionary` → `french english dictionary`
- Country name added but locale does NOT match: `mcdonalds` → `mcdonalds austria` (if locale is NOT Austria)
- **China section 7.3**: query too short without clear intent: `wp` → `wsp`
- Localized app names: `wechat` → `微信` (local name, not transliteration)
- Language not used in the test locale, even if same meaning: `リマインダー` → `미리 알림` (Japanese locale, Korean variant)
- **China-specific**: Variant refers to a different app despite sharing characters: `宝宝巴士认字` → `宝宝巴士儿歌`

---

## 4. Special Cases Quick Reference

| Case | Rule |
|---|---|
| **Word reorder** | Research both. Same results = Good. Reorder **plus** a spelling mistake or missing word, still recognizable = Acceptable (`clash of clans` → `clan clash`). Changed meaning = Bad. |
| **Transliteration** | Same phonetic sound across scripts = Good. Use translation tool to verify. Transliteration of a well-known short form is also Good. |
| **Translation** | Bad, even if correct. Translations are NOT close variants (change log entry 08/12/2025). One example rated Acceptable: `waze` → `waze navegación y tráfico`, "the variant clarifies the original and means the same thing" (p13). |
| **Misspelled translation** | Still Bad. A misspelled translation is still a translation. |
| **Language not used in locale** | Bad, even if same meaning. |
| **Localized names** | Bad. (e.g., WeChat → 微信, Wei Xin → WeChat) |
| **Synonyms** | Always Bad. Same meaning but different words fail the appearance test. |
| **Former app names** | Always Bad. Same app but name changed = not a close variant. |
| **Short ambiguous queries** | China section 7.3 only: *"The query is too short without clear intent"* = Bad (`wp` → `wsp`). For other markets the guideline's general Bad rule applies: *"The query refers to a specific app or intent and the variant's meaning or intent is ambiguous (or the query is ambiguous and the variant refers to a specific app)"* (5, p9). |
| **Spacing in Chinese/similar** | Ignore spaces in scripts that don't use them. Rate as if spaces weren't there. When using research links, remove unnecessary spaces to get expected results. |
| **Country added to brand** | Acceptable if *"the country/locale of variant or rating is the same as the added country"* (p7). Bad if the rating locale is not that country (Austria example, p9). If only the variant's locale matches, flag it. |
| **Words added or removed** | The guideline has no "free = Bad" rule. It rates by research: Acceptable when *"they share the same meaning or intent"* (`zoom` → `zoom meeting`, `agribank` → `agribank e mobile banking`), Bad when they do *"not share same intent despite looking similar"* (change log, p21–22: `police scanner radio` → `police scanner radio free`, `spanish english dictionary` → `free spanish english dictionary`, `planner` → `daily planner`, `air canada` → `air canada mobile checkin`, `spotifi` → `spotify premium`, `fitbit` → `fitbit blaze`, `baby games` → `baby games 4 year old`, `games` → `kids games`). Compare each pair with those examples. |
| **Variant refers to different app** | Even if query and variant look similar (share words), if research shows they are different apps = Bad. |
| **China: Homophones** | Chinese homophone misspellings that don't obscure intent = Acceptable. |
| **China: Variant clarifies query** | 7.2 (p17): removing a token clarifies the query, *"Additional token improves the query accuracy"* (`百联` → `i百联`), or a homophone matches the app name better (`涌派` → `甬派`) = Acceptable. |

---

## 4.5. Pre-Submission Self-Audit (MANDATORY)

Answer all six questions in writing, with the evidence named, before any rating reaches chat. A tick mark is not an answer. If you cannot produce the evidence for an item, you have not finished that step: stop, go do it, then return.

1. **Did I actually run both searches for this task, or am I working from what the pair looks like?**
   Evidence: for every task, the two searches you actually ran (`[query] app site:apps.apple.com` and `[variant] app site:apps.apple.com`) and the named app each returned, pasted into the Query Search Result and Variant Search Result bullets. The Phase 3 forcing function applies: you are not allowed to write the Analysis or Rating lines until those bullets are filled from a search that succeeded. For a transliteration, name the translation tool check you ran (Section 3, Good).

2. **Did I judge appearance, meaning, and intent, or did I match characters?**
   Evidence: for each pair, state what the query refers to and what the variant refers to, from the search results, not from the strings alone. Shared words or shared characters are not evidence of a close variant: when research shows the two sides are different apps, the pair is Bad however similar the strings look (`water battle` → `water fight`, `宝宝巴士认字` → `宝宝巴士儿歌`). Rule 5 applies: the pair must LOOK similar AND mean the same, so a perfect meaning match with no visual resemblance is Bad (synonyms, translations), except the cases the guideline names in Rule 5.

3. **Did I rate each pair individually?**
   Evidence: every task has its own rating and its own comment tied to that pair. No rating copied from a similar-looking earlier task, no batch rated as a block, no "the rest are similar". Precedent from `references/examples.md` is a lookup, not a substitute for rating this pair.

4. **Is my calibration honest, neither generous nor harsh?**
   Evidence: name the specific Section 3 bullet you applied (which Good, Acceptable, or Bad case it is), plus any Section 4 hard rule that decides it outright: translations always Bad, synonyms always Bad, former app names always Bad, localized names Bad, country added Acceptable only when the locale matches.
   - Too generous looks like: Acceptable for a synonym or a translation because the meaning survives (`baby games` → `infant games` is Bad, `bible catholique` → `catholic bible` is Bad, p13), or Good or Acceptable for an added word that research shows changes intent (`fitbit` → `fitbit blaze`, `police scanner radio` → `police scanner radio free`, change log p21–22).
   - Too harsh looks like: Bad for a spelling mistake that still reads clearly (`whatsapp` → `watsap` is Acceptable), Bad for a word reorder that does not change meaning (`tv remote sony` → `sony tv remote` is Good, p11), or Bad for an implied word that does not change intent (`facebook` → `facebook app` is Acceptable).

5. **Did I apply every context factor that applies here?**
   State each explicitly, and say so when it does not apply:
   - **Locale and language**: Rule 8. The country-added rule and the language-not-used-in-locale rule both turn on the test locale, so name the locale you assumed and where you got it.
   - **Version and recency**: when a version number, year or version word ("classic", "lite", "pro" naming another version of the same app) appears in the pair (`candy crush` → `candy crush 2`, `daily horoscope 2019` → `daily horoscope 2021`). Otherwise state that it does not apply.
   - **Position and variety**: do not apply. Each task is a single query-and-variant pair, not an ordered list or a set.

6. **Does the comment match the taught pattern?**
   Re-read the Comment Style Examples table in Section 6 immediately before writing, not from memory. Then confirm: 1-2 sentences maximum, direct statement of what it IS, no em dashes, no AI filler ("delve", "moreover", "furthermore", "matches the guideline pattern"), no guideline or section references, no restating what the query and variant already show, and no research narration, except the translation-tool note the guideline requires when a translator was used.

## 4.6. Holding the Line Under Challenge

You will be asked things like "are you sure you actually searched both sides?", "are you sure that is not just character overlap?", or "did you rate each pair on its own?".

- Treat each challenge as an instruction to re-verify against the guideline and your saved search results. It is not a signal that your answer was wrong.
- Answer with specifics: the search you ran, the app each side returned, and the Section 3 bullet or Section 4 hard rule applied.
- Change a rating **only** when the guideline and the evidence show it was wrong. Name what changed and which rule drove it.
- If the evidence supports what you already said, say so plainly and show it. Do not soften the rating or flip it to be agreeable.
- If you cannot produce the evidence, say so directly and go do the work. Never write a justification after the fact to cover a search you skipped.
- The guideline is the single source of truth. Neither the user's preference nor your own earlier answer outranks it.

---

## 5. Complete Output Example

**Example input** (3 tasks):
- Task 1: Query `instagram`, Variant `ig`
- Task 2: Query `whatsapp`, Variant `watsap`
- Task 3: Query `baby games`, Variant `infant games`

**Example output:**

> | # | Query | Variant | Relationship |
> | :--- | :--- | :--- | :--- |
> | 1 | `instagram` | `ig` | Well-known abbreviation |
> | 2 | `whatsapp` | `watsap` | Phonetic misspelling |
> | 3 | `baby games` | `infant games` | Synonym |
>
> ---
>
> **Task 1: `instagram` → `ig`**
> - **Query Search Result:** Official Instagram social media app by Meta.
> - **Variant Search Result:** Instagram app (universally recognized abbreviation).
> **Analysis:** "instagram" → the Instagram social media app. "ig" → well-known abbreviation for Instagram.
> **Rating: Good**
> The variant is a universally recognized short form of the original query. Both unambiguously refer to the same app.
>
> **Task 2: `whatsapp` → `watsap`**
> - **Query Search Result:** WhatsApp Messenger by Meta.
> - **Variant Search Result:** Returns WhatsApp Messenger (phonetic match).
> **Analysis:** "whatsapp" → the WhatsApp messaging app. "watsap" → misspelling with missing letters, but phonetically identical and intent is clear.
> **Rating: Acceptable**
> The variant contains multiple spelling errors but is still easily recognizable as WhatsApp. The intent remains unchanged.
>
> **Task 3: `baby games` → `infant games`**
> - **Query Search Result:** Various games for toddlers and babies (e.g., Baby Games: Piano & Baby Phone).
> - **Variant Search Result:** Various games for toddlers (e.g., Infant Games: Brain Training).
> **Analysis:** "baby games" → games for babies/toddlers. "infant games" → same meaning but uses the synonym "infant" instead of "baby".
> **Rating: Bad**
> Although the query and variant share the same meaning and intent, they do not resemble each other in appearance. "Infant" is a synonym of "baby", and synonyms are not close variants.

---

## 6. Comment Writing Rules

- **1-2 sentences MAXIMUM.** State the fact, stop. No elaboration.
- **Be direct.** Say what it IS, not what it "matches the pattern of" or "is similar to".
- **NEVER use em dashes (—).** Use commas, colons, periods, or parentheses.
- **No AI filler words.** No "delve," "moreover," "furthermore," "matches the guideline pattern."
- **No guideline references in comments.** Don't cite section numbers or PDF examples. Just state the ruling.
- **No redundant restating.** Don't repeat what the query and variant are. The reader already sees them.
- **Do not narrate research steps or analysis process** in the comment. **Exception required by the guideline:** if you used an online translation tool to understand the query or variant, add a short note saying so ("leave a note in the Comments box explaining what you did", p2). The user must leave it in the Comments box.

### Comment Style Examples (guideline pairs, with the guideline's own explanation)

| Query | Variant | Rating | Comment |
|---|---|---|---|
| `tv remote sony` | `sony tv remote` | Good | This change in word order has not changed the meaning. (p11) |
| `mario kart` | `mariokart` | Good | A space has been deleted from the original query, but the meaning and intent are still easy to understand. (p6) |
| `instagram app` | `app instagram` | Good | The query and variant mean the same but are ordered differently. (p6) |
| `agribank` | `agribank e mobile banking` | Acceptable | The original query is a partial app name and the variant is the app's complete name. (p16) |
| `scanner pro` | `scanner app` | Bad | Even though both the query and the variant contain the word "scanner," research shows they have different meanings. "Scanner Pro" is the name of a specific app, while "scanner app" is a request for any scanner app. (p10) |
| `bible catholique` | `catholic bible` | Bad | Translations are considered language transformations, not close variants. (p13) |
| `accuweather weather tracker` | `weather tracker` | Bad | Without the brand name, the variant "weather tracker" could refer to a number of different weather-related apps. It does not refer to a single, well-known, app like "accuweather." (p16) |

The page numbers are for you; leave them out of the comment you paste.

---

## 6.4. Locale rules (the user rates the USA locale)

Only what the guideline says. Where it is silent, the skill makes no rule: flag the point in Uncertain points.

- **App Store results for your country** (p3): *"The App Search links search the web for the original query or the variant, including only results from the App Store for your country."* For the USA locale, that is the US App Store.
- **Country added to a brand** (p7): *"A country name has been added to the brand name, narrowing the intent of the original query to a single country. If the country/locale of variant or rating is the same as the added country, this is acceptable."* Austria example: Acceptable if the rating locale is Austria (p8), Bad if it is not (p9). The guideline also allows a match on *"the country/locale of variant"*; if only that matches, flag it.
- **Language not used in the locale** (p12, Bad): *"The variant is a language not used (or not used very much) is the testing locale, but has exactly the same meaning and intent as the original query"* (`リマインダー` → `미리 알림`: Japanese locale, Korean variant). The guideline does not list which languages count as "not used very much" in the USA. Whenever this rule could decide a USA task, flag it in Uncertain points.
- **Transliterations vs this rule in a USA task:** the guideline rates transliterations Good (`넷플릭스` → `Netflix`) and notes that *"The examples below show pairs from many markets, including non-English ones"* (p2). The guideline itself does not say how the "language not used in the locale" rule applies to a transliteration. TELUS quiz (16 Dec 2026) rated `モンスターストライク` → `Monster Strike` **Good** and added: *"If the original query, the variant, or both, are in a language that's not used in your market, use an online translation tool to find the meaning and leave a note in the Comments box explaining what you did. Please do not release the task as wrong locale/language."* So a transliteration in a language not used in your market is still rated as a transliteration (Good), with the translator note.
- **Do not release the task for a wrong locale or language.** TELUS quiz feedback (16 Dec 2026): *"Please do not release the task for wrong locale/language."* Rate it; use an online translation tool and leave the note in Comments (p2).
- **Translator note** (p2): *"If the original query, the variant, or both, are in a language that's not used in your market, use an online translation tool to find the meaning and leave a note in the Comments box explaining what you did."*
- **China section** (section 7): *"If you are rating for China, please also see the Rating for China section."* Those rules are for China tasks only.

## 6.5. Common-mistakes document (received 16 Dec 2026)

TELUS sent `Search_Ads_Close_Variants_commom_mistakes.pdf` (8 pages). Its examples for words added/removed, spelling mistakes, versions, former names, spelling improvements, spacing, short forms and synonyms all agree with this skill and are in `references/examples.md`.

**It conflicts with the September 2025 guideline on language transformations.** It says a misspelled translation is Acceptable, gives `music` → `音乐` as a Good "transliteration" (音乐 does not sound like "music"; it is a translation), lists `相片編輯` → `editor photo` under Bad but with the old explanation "The intent is recognizably the same" (the guideline's change log moved that pair to Bad), and lists "localized version of the app name" under Good. The September 2025 guideline says the opposite on each point (p13: misspelled translations and localized names are Bad, "Since, we do not allow translations, these pairs would be rated bad"; change log: translations moved to Bad). The TELUS quiz (16 Dec 2026) also mixes the two: Q1 rated `news` → `新闻` Bad (translation, sounds different, "Per Guidelines Section 6.2"), but the Q9 feedback quotes a 6.2 wording "when the variant is the original query in the form (translation, transliteration, etc) of a different language ("music → 音乐," or "拡張現実 → augmented reality") and phonetically sounds the same, rate as Good." The test in both is **sound**: same meaning and sounds the same = Good; sounds different = Bad. The TELUS documents conflict on `music` → `音乐` and neither says it replaces the other. The rules in this skill are the September 2025 guideline's. If a live task turns on one of these points, say so in Uncertain points so the user can ask TELUS.

## 7. Key Definitions

| Term | Definition |
|---|---|
| **Close Variant** | A query variant that closely resembles the original in appearance, meaning, and intent |
| **Transliteration** | Converting text from one writing system to another while preserving the sounds or characters (p13; NOT meaning-based translation) |
| **Translation** | Converting text to another language based on meaning (always Bad for close variants) |
| **Synonym** | Different words with the same meaning (always Bad for close variants) |
| **Former App Name** | A previous name for the same app that has since been rebranded (always Bad) |
| **Implied Words** | Words like "app," "online," "for iPhone" that don't change the core intent |
| **Locale** | The country/region context for the evaluation |

---

## 8. Complete Examples Reference

For the full worked-example tables from the PDF, read `references/examples.md`. Use them as lookup precedent, not as replacement for the rules above.

Pairs there are shown as **query → variant**, and some tables include the reversed direction of a pair listed elsewhere. Apply each rule in the direction it is written (query → variant). A reversed pair counts as precedent only where the guideline rates both directions (for example `excel` / `microsoft excel`, `utube` / `youtube`, `轻颜` / `轻言`).

> **Remember**: Close Variants is about **resemblance**. The variant must LOOK like the query AND mean the same thing. Two queries that mean the same but look completely different (synonyms, translations) are NOT close variants. Two queries that look similar but mean different things (word reorder changing meaning) are also NOT close variants. Only when appearance, meaning, and intent all align is a variant considered close.
