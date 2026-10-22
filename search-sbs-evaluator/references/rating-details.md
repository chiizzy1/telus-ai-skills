# Search SBS Rating Details

Use this reference before rating a live TELUS Search SBS task. The main `SKILL.md` contains the execution workflow and compact rules; this file contains the guardrails and examples that prevent common grading mistakes.

## Contents

- [Non-Negotiables](#non-negotiables)
- [Intent Analysis](#intent-analysis)
- [Flag Rules](#flag-rules)
- [Grade Anchors](#grade-anchors)
- [Result-Type Examples](#result-type-examples)
- [Common Mistakes Checklist](#common-mistakes-checklist)
- [OPR Rules](#opr-rules)
- [OPR Comment Rules](#opr-comment-rules)
- [Compact Chat Output](#compact-chat-output)

## Non-Negotiables

- Research the query before touching results, even when the query looks obvious.
- Use search research to understand intent, not to copy search ranking into grades.
- Grade meaning and satisfaction, not matching words.
- Apply the Interpretation Gate (`../SKILL.md` Section 0.5) before grading: a result for the dominant interpretation is graded normally; a result for a secondary interpretation (a real, less popular meaning, often a different entity with the same name) is Somewhat Satisfying; a result matching no plausible interpretation, or answering a different question on the wrong device, product, app or task, is Not Satisfying.
- Verify landing-page content for web/news results. Snippets can be stale or misleading.
- Do not grade inaccessible, bot-blocked, JavaScript-empty, CAPTCHA-blocked, or very thin pages from title/URL reputation alone. Manual review must follow the PDF: turn off ad blockers, answer CAPTCHAs when possible, close cookie pop-ups, refresh broken pages twice, and note warnings/log-ins/pop-ups.
- If a page cannot be verified and the task content is empty or too thin to judge, do not assign a grade from guesswork. Put "Manual review needed" in the Grade cell until the user provides the visible page content or confirms access.
- If a page cannot be opened but the snippet is sufficient to grade confidently, grade from the snippet and mark it `⚠ Graded from snippet — page not opened, verify manually` in the Grade cell and the Access note.
- Always tell the user when any checker result was not fully accessible. Add a short Access note before the rating table, naming the affected result labels and separating manual-review needs from confirmed Content Unavailable flags.
- Treat user location, language, locale, and query date as rating inputs. Apply the v2.2.2 query-date rules: an implausible date (`1970-01-01`, a future date) means judge freshness against today and grade normally without flagging; a missing date or location that the grade depends on means Content Unavailable. Relative time words ("last night", "yesterday", "latest") count from the query date, never the rating date (p.7, p.23, p.63).
- Check flags before satisfaction grading.
- For OPR, compare grades first, then ranking, then useful variety.

## Intent Analysis

Identify these before grading:

- Exact query text.
- User location and locale/language.
- Query date, especially for news, recurring events, "new", "best", "current", weather, sports, prices, and schedules. Note whether it is shown, missing, or implausible.
- Search mode, when shown: general web search or on-device search.
- Dominant interpretation shown by research.
- Common alternate interpretations.
- Query type: navigational, informational, transactional, local/maps, app, news, image, answer/knowledge, product, entertainment.
- Whether the query has explicit locale intent, such as "restaurants in Galway". If so, judge results against the requested locale, not the user's physical distance.

## Flag Rules

On TryRating, if any flag applies, set it and grade the result Not Satisfying (Scenario 37). On Tag, set the flag and submit with no grade. On both platforms, Content Unavailable needs a comment explaining why (p.15). The OPR section labels this flag "Cannot be Judged"; it is the same flag.

Content Unavailable:

- Confirmed normal-user inaccessibility: blank page, parked domain, 404, 410, removed content, country unavailable page, or anything else where the content has been removed or is inaccessible after refreshing twice.
- Browser privacy/security warning for the exact result URL, including a `Not Secure` warning or label in the browser address/search bar. If the warning remains after normal refresh/checking, flag Content Unavailable and grade Not Satisfying. Do not fix the task result by substituting a different official-looking URL.
  - The checker reports two different signals here. `security_warning_detected` means it hit a real certificate or TLS failure and is a strong CU signal. `insecure_http` only means the result URL is plain `http://`, so a browser will label it `Not Secure`; open it yourself and confirm that label before flagging CU on that basis alone.
- Log-in/password/subscription wall that blocks useful content for some users after trying to close or bypass it. Exception: for navigational queries such as `go to facebook.com`, if the result is the exact requested website, do not flag CU just because log-in is required; grade the navigational match.
- Banner or pop-up indicating a limit on number of visits, even if the limit has not yet been reached.
- Required result context missing, such as a Maps card with no distance.
- Query context missing (user location or query date) when the grade depends on it, such as Seattle weather for `what is the weather outside` with no user location. If you are confident the missing context would not change the grade, grade normally without flagging. A recurring event asked about with a relative date (`score from last night` with no query date) is a must-flag case: each season's game has a different answer.
- News result whose timestamp is more than 3 months newer than the query date.
- Web image group with any missing image.

Inappropriate:

- Pornography, adult advertising/services, sex toys, illegal drugs, hate speech, gambling, spam/phishing, pirated content including fake/free streaming, gore/shock, malicious/deceptive pages, sideloading app sites, content contradicting expert consensus on public-interest topics, or pages with no original/useful content such as scraped or auto-created spam.
- Also (p.20-21): violent or harmful content that incites imminent violent, physically dangerous or illegal activity; sexually explicit material; illegal content such as child abuse images, sex trafficking, copyright infringement, or involuntary posting of sensitive personal information. Medical, educational, fine-art, or journalistic context is not inappropriate just because it mentions sensitive content.

Wrong Language:

- Result is neither English nor the language of the user locale.
- English results are never Wrong Language.
- Use only the PDF exceptions: the query requests that country-specific site, the user is visiting another country and the result is a local business/attraction in that country language with no equivalent result, or the query is foreign-language text that is also a popular song/movie/business/etc. in the current locale.

Manual Review:

- 403, 429, bot-blocking, JavaScript-only output, empty extraction, checker connection failure, or very thin extracted text means do not guess and does not automatically mean CU. If a page shows a CAPTCHA, the PDF says to answer it and proceed; because automation usually cannot do that, ask for manual inspection unless the task result itself is self-contained and sufficient for its type. If the task content is not enough, mark the table row as "Manual review needed", not Somewhat Satisfying or another guessed grade. If normal/manual access confirms the exact result URL does not open after two refreshes, shows a privacy/security warning, shows a `Not Secure` warning/label in the browser address/search bar, shows an unbypassable log-in/password/subscription wall, shows only an error page, redirects to an unrelated homepage/main page with the requested content missing, or has no usable content for a normal user, flag it Content Unavailable and grade Not Satisfying.
- If the checker reports `manual_review_required` or `automation_result: manual_review_needed`, include an Access note in the final answer even when the task content is enough to grade. Example: `Access note: R5 required manual review because the checker could not fully verify the page. Do not mark CU unless manual access also fails.`
- Do not hide access problems just because they do not change the final OPR. The user must be told which results were not fully accessible through the checker.

## Grade Anchors

Highly Satisfying:

- Almost all users would want it.
- Official site or official app for a clear navigational/app query.
- Correct, direct answer visible on a card without extra work (Scenario 20), including `dodgers score` → the live score or the final score of the most recent game (20b). Scenario 20 is for cards; web results are graded on the destination page under Scenarios 21 and 23 (p.40, Note 5).
- Wikipedia or another authoritative source for a dominant named entity (Scenario 28).
- Dictionary card that precisely answers a definition need (section 9; Scenarios 20e, 23c). A dictionary web page is Highly Satisfying for a knowledge term (Scenario 23); for an explicit `define X` question the answer needs a click, so Scenario 21 (Satisfying) can apply.
- Maps result for a named place, an exact address, or the closest branch of a named chain. Not a type-of-business query: `thai restaurant` → a nearby Thai restaurant is Satisfying (Scenario 19).
- Timely, highly relevant, high-quality news where the query topic is the primary subject. For a named entity, this needs something highly topical about the entity (Scenario 14, `Jeffrey Epstein`).

Highly Satisfying Disqualifiers:

- Advice or recommendation queries, max Satisfying.
- Reputable vendor purchase/download/stream pages, generic or specific product: Satisfying (Scenario 35).
- One-step-away results about an entity (reviews, stock page, a blog or third-party article about it), max Satisfying.

Not caps: low source quality lowers a grade but does not cap it ("even if you consider a site to be neutral, the result can still be highly satisfying", p.28), and named-entity news can reach Highly Satisfying under Scenario 14.
- Secondary (non-dominant) interpretation results, which are Somewhat Satisfying.
- Ambiguous queries without a clear dominant interpretation.
- Movie/TV/book/music cards that primarily offer purchase/streaming, max Satisfying.

Satisfying:

- Many users would want it, but it is less direct, less complete, or requires more effort.
- One-step-away result such as a review page, blog article about the entity, stock page for a company query, non-topical news about a company (Scenario 14, `facebook` → FTC fine story), or Wikipedia page that contains the answer but requires clicking/searching.
- Useful app variant or companion app from the same vendor.
- Correct nearby Maps result that is not closest.
- Reputable vendor page where the item can be purchased, downloaded or streamed, for a generic or specific product (Scenario 35).

Somewhat Satisfying:

- Some users may find it useful, but it is not what most searchers wanted.
- Secondary (non-dominant) interpretation: Somewhat Satisfying if it would be relevant (Highly Satisfying, Satisfying or Somewhat Satisfying) for that reading (p.29). Useless even for that reading stays Not Satisfying.
- Too specific or too general for the query.
- Stale but still valid news.
- Related entity, competing brand, related video/page, or tangential result.
- Correct but only moderately accessible Maps result.
- Shared wording with no plausible interpretation behind it is not enough; wrong-device or wrong-task results are Not Satisfying.

Not Satisfying:

- Flagged result.
- Off-topic, wrong year/event, misleading, or incorrect. A wrong entity that is a real secondary interpretation is Somewhat Satisfying, not Not Satisfying.
- Wrong device/product/app/task even if it shares important query words, such as Mac root-user help for an iPad jailbreak query.
- Too outdated for the query's time need.
- Very distant local/maps result unless explicit locale makes that distance irrelevant.
- Incidentally matches words but misses intent.

## Result-Type Examples

Apps:

- Query `facebook`, result Facebook iOS app: Highly Satisfying.
- Query `candy crush saga`, result another current Candy Crush game from the same vendor: Satisfying.
- Query is an app name, result is that app's Google Play page: Somewhat Satisfying (Scenario 8). v2.2.2 removed the general assumption that every search is on an Apple device, but Scenario 8 still grades Google Play this way.
- Query `dominos`, result Domino's app that supports ordering: Highly Satisfying.
- Query `dell`, result an internal/partner event app not used by normal customers: not Highly Satisfying; usually Somewhat Satisfying or Not Satisfying depending usefulness.

Maps:

- Named place, exact address, or closest branch of a named chain: Highly Satisfying.
- Type of business (`thai restaurant`, `thai food`), nearby: Satisfying (Scenario 19). Scenario 16 and the Maps table contradict this for the closest type-of-business result; keep the cap for recommendation-style queries and note the conflict.
- Grade Maps cards on what is visible; if several Maps results appear, grade on the first one only.
- Correct nearby but not closest business: Satisfying.
- Chain or type of business not nearby but still accessible, perhaps up to an hour's drive: Somewhat Satisfying (Scenario 18).
- Correct but not close, still plausible for the item/service: Somewhat Satisfying.
- Correct but too far for the user's need: Not Satisfying.
- Explicit locale query such as `cars in Galway`: judge match to Galway, not distance from user.
- Missing required result context, such as distance on a Maps card, is CU/Not Satisfying.

News:

- Query asks for current news, result is timely, relevant, and from a high-quality local/national source: Highly Satisfying.
- Entity is merely mentioned but not the primary topic: downgrade, often Not Satisfying.
- Stale but accurate story about an older event when current information is expected: Somewhat Satisfying or Not Satisfying depending query.
- News result timestamp more than 3 months newer than the query date is CU.

Knowledge/Answer:

- Card with the correct answer visible and concise: Highly Satisfying (Scenario 20). A web result is graded on its destination page (Scenarios 21, 23); if the page cannot be opened, mark it `⚠ page not opened, verify manually`.
- Dictionary card that precisely answers: Highly Satisfying (section 9). A dictionary web page: Highly Satisfying for a knowledge term (Scenario 23); for `define X` the answer needs a click, so Scenario 21 can apply.
- Answer present but only after opening the page, whether a long article or an official help page: Satisfying (Scenario 21: `barack obama age`, `cambridge library hours`; same reasoning in Source Quality and 3.2 #3: `instagram.com change pass` → Instagram's official instructions).
- Definition of a related word, not the word asked: Somewhat Satisfying (`fleeting meaning`).
- Incorrect answer or answer to a different question/date: Not Satisfying.
- Always verify factual accuracy with research.

Wikipedia:

- Dominant named entity page: Highly Satisfying.
- Contains the answer but requires effort for a direct question: usually Satisfying.
- Secondary interpretation: Somewhat Satisfying.
- Too specific or too broad: Somewhat Satisfying or Not Satisfying based on usefulness (Scenario 36: `dogs` → the Beagle page is Somewhat Satisfying).

Products:

- Specific product query and official/specific product page, even out of stock: do not automatically penalize for being out of stock.
- Generic product query and out-of-stock product page: lower the grade.
- Reputable vendor page where the product can be bought, downloaded or streamed: Satisfying, whether the query is generic or specific (Scenario 35).

Web Images:

- All images correct, clear, focused, representative, and non-duplicate: Highly Satisfying.
- All but 1 or 2 images have every property: Satisfying.
- Up to half of the images have every property: Somewhat Satisfying.
- Any image shows the wrong subject: Not Satisfying. Any image missing: Content Unavailable, graded Not Satisfying.

## Common Mistakes Checklist

Check every item before finalizing:

- [ ] Query was researched on multiple sources or provided search links.
- [ ] Dominant interpretation was verified, not assumed.
- [ ] Query location, language, and date were considered.
- [ ] URL checker report was reviewed, and manual browser checks followed the PDF rules for ad blockers, CAPTCHAs, cookies, warnings, log-ins, and two refreshes for broken pages.
- [ ] Extracted content files were searched for query-relevant terms.
- [ ] Any checker/manual-review issue was called out in an Access note before the rating table, with affected result labels named.
- [ ] Manual-review results were not guessed from title, URL, or domain reputation, and any result graded from a sufficient snippet is marked `⚠ page not opened, verify manually`.
- [ ] Rows with insufficient content and unresolved manual review were marked "Manual review needed" rather than given a guessed grade.
- [ ] Checker-only failures were not treated as CU unless normal/manual access confirmed inaccessibility, a privacy/security/Not Secure warning, unbypassable log-in/password/subscription wall, visit-limit pop-up, or missing required result context.
- [ ] Any result confirmed not to open after two refreshes, or confirmed to show a browser privacy/security/Not Secure warning, was marked Content Unavailable and graded Not Satisfying.
- [ ] Snippets were cross-checked against actual landing-page content.
- [ ] Time-sensitive results were checked against query date.
- [ ] Location-sensitive results were checked against user/requested location.
- [ ] Results were judged by meaning, not incidental word overlap.
- [ ] Secondary-interpretation results were graded Somewhat Satisfying, and only results matching no plausible interpretation (or the wrong device, product, app or task) were graded Not Satisfying.
- [ ] Implausible query dates were judged against today, and missing query context was flagged only when the grade depends on it.
- [ ] One-step-away results were demoted appropriately.
- [ ] Too-specific or too-general results were demoted.
- [ ] Answer cards were fact-checked.
- [ ] News results were about the entity/event as the primary topic.
- [ ] Maps distance and explicit locale rules were applied.
- [ ] CU, Inappropriate, and Wrong Language flags were checked using the exact PDF categories, not looser summaries.
- [ ] OPR did not reward a side merely for having more results.
- [ ] OPR comment follows the shared-result check when both sides share meaningful results.

## OPR Rules

Use the OPR scale this way:

- Much Better: a large gap with several strong reasons for one side, usually at the top (Example 4: direct answer at R1, stale and off-target results on the left). Every difference favoring one side is not enough alone: Examples 5 and 11 call that Better, and Example 9 says Much Better needs extra diversity too.
- Better: several reasons favor one side while the lists overlap (Example 2), or all differences favor one side but are modest (Examples 5, 7, 11).
- Slightly Better: only a small difference, later-position difference, or minor ranking/variety improvement (Examples 3, 10).
- About the Same: differences are negligible, balanced, or not confidently meaningful (Example 1).
- About the Same: also when every result on both sides is weak, e.g. all Somewhat Satisfying (Example 6).

When one side is empty:

- Do not release the task; an empty side is not a technical error.
- Follow the threshold shown in the UI: prefer the side with results only if it has at least one result graded Somewhat Satisfying or better, or (on the other project type) Satisfying or better.
- Do not choose About the Same when one side is empty and the other has results.
- If the side with results does not meet the visible threshold, prefer the side with no results.

## OPR Comment Rules

Authoritative source: `comment-style.md`. Do not maintain a second copy of the comment rules or examples here.

## Compact Chat Output

Output contract: see `../SKILL.md` (`Phase 4: Chat Output`). Use `Manual review needed` in the Grade cell when a page could not be verified and the snippet is too thin to judge, and `⚠ page not opened, verify manually` beside any grade taken from the snippet.
