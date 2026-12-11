---
name: stocks-investor-relevance-evaluator
description: Strict TELUS Stocks Investor Relevance evaluator following the Stocks Investor Relevance Guidelines (last updated 12/08/26). Use when a TryRating task's Task Type is "Stocks Investor Relevance", or when a task pairs a news Article (left column, with a link, snippet and body text) with a stocks Entity such as "Tesla, Inc." (right column, with Bing/DuckDuckGo/Google/Yahoo web search links) and asks "Investor Relevance" with Relevant / Somewhat Relevant / Not Relevant and an optional comment. Also use for questions about passing mentions, market briefings, analyst or index mentions, consumer vs investor articles, executives, layoffs, lawsuits, FDA or regulatory decisions in this task. Not the App Store Search Ads Relevance task (Excellent/Good/Acceptable/Bad).
---

# Stocks Investor Relevance Evaluator

## File Locations

- `references/...` paths are inside this skill's folder.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (`<workspace>/train-ai/TELUS-TASKS/`).
- Blank task template: `TELUS-TASKS/task-templates/stocks-investor-relevance.md`. The live task is `TELUS-TASKS/task.md`.
- Source of truth: `TELUS-TASKS/stocks investment relevance/stocks investment relevance.pdf` ("Stocks Investor Relevance Guidelines", updated 01/14/21, 12/02/26 and 12/08/26). It has a text layer, but its example tables come out interleaved in plain text.
- Full verified transcript of the guideline, plus the first live task page word for word and full-article lookups: `TELUS-TASKS/stocks investment relevance/stocks_full_transcript.md`.
- Example task page (image only): `TELUS-TASKS/stocks investment relevance/stocks investor relevance.pdf`.
- All 53 guideline examples with a situation index: `references/examples.md`.
- If an external file is missing, use this skill and `references/examples.md` as the rubric and say the source was unavailable.

> **Context**: For each article–entity pair, answer the task's one question: **"How relevant would this article be to a current or prospective investor in this stocks entity?"** Base it on **how focused the article is on matters related to the entity's business, financials and/or stock price**, judged from an investor's point of view, not a customer's.

---

## 0. ABSOLUTE RULES

1. **`TELUS-TASKS/task.md` is READ-ONLY.** Output goes in chat only.
2. **Rate the pair, not the article.** The same article can be Relevant for one entity and Not Relevant for another (Apple–Broadcom deal: Relevant for Broadcom, Somewhat for Skyworks).
3. **Find every mention of the entity before rating.** Search the article for the company name, short names, brands, subsidiaries, executives and the ticker. The page often shows only part of the article. When the entity is absent or barely present in the visible text, **open the article link** and check the full text before you rate.
4. **Investor lens, not customer lens.** An article fully about Amazon products can be Not Relevant (Black Friday deals). An article that barely names the company can never be Relevant.
5. **A passing mention is Not Relevant.** Being in a list, a comparison or a single aside, with nothing an investor can use about this company, is Not Relevant, even when the article is about stocks.
6. **The entity's analysts, surveys or indexes are not the entity.** A Morgan Stanley analyst rating Slack, a Bank of America survey, or an MSCI index level → Not Relevant for that bank or index company.
7. **Check that the entity really is the company.** "visa-free travel" is not Visa Inc. "MetLife Stadium" is not MetLife's business. An unclear entity ("REVENUE") with no evidence of the company → Not Relevant, and comment.
8. **Rate each task on its own.** Pages hold several tasks. Use each task's own Request ID, entity and article.
9. **Pass the self-audit (Section 6) before answers reach chat.** The shared standard is `../telus-evaluator/references/quality-gate.md`.
10. **Platform isolation.** This is not Search Ads Relevance, Search SBS or any Handshake task. Do not import their scales.

---

## 1. The Task

**What the page shows**
- **Header:** Task Type "Stocks Investor Relevance", an estimated time of about 7 min 30 s, Request ID, a Rating Guidelines button, and Release Survey / Submit Rating and Pause / Submit Rating. One page can hold several tasks, each with its own Request ID.
- **Article column (left):**
  - a blue link with the headline and source ("… - MarketWatch") and an italic snippet;
  - then the reproduced article: section label, headline, sub-headline, byline, date and body text.
  - Images may be broken or shown as placeholders, and the body may be cut off.
- **Entity column (right):**
  - the company name;
  - "Web search for entity" links to Bing, DuckDuckGo, Google and Yahoo;
  - **Investor Relevance**: Relevant / Somewhat Relevant / Not Relevant;
  - **Comments (optional)**.

**What counts as the article:** the body text, title and sub-titles. Ignore everything else:
- links to related articles ("Also read", "See also")
- ads
- author and publication information
- citations and legal boilerplate
- content attributions
- text embedded from social media posts

An entity that appears **only** in those parts is not in the article.

**Comments** are optional. Write one whenever the entity is ambiguous, you are unsure of the rating, or online information is outdated or thin. Also write one for a borderline call that rests on text found only in the full article.

---

## 2. The Two Kinds of Investor Relevance

**Explicit (directly pertinent)**: the story is directly useful to someone holding or considering the stock:
- the stock price itself, how it has changed or might change, analyst ratings and price targets
- earnings, sales, costs, growth and other finances
- products and services **as they matter to the company or its investors**, not to consumers
- hiring, firing or promotion of executives; layoffs
- legal or regulatory action by or against the entity, **including regulatory decisions on its products**: approvals, rejections, filings, trial authorizations (for example, an FDA drug approval)
- mergers and acquisitions, spinoffs
- partnerships or deals with companies or government agencies
- advice for current or potential investors in the stock

**Implicit (indirectly pertinent)**: not written for investors, but likely to interest someone trying to understand why the stock might move:
- major scandals or controversies involving the entity or top executives: privacy violations, accusations of racism, prejudice or harassment, bribery or corruption
- company or executive history (a business leader profile)
- company decisions with indirect business effects, even when money is only lightly mentioned
- opinions of celebrities or influential people about the entity or its products (Kylie Jenner leaving Snapchat → Snap)
- major industry- or sector-wide news strong enough that an investor in this stock would want it
- other significant events that could shift public opinion and move the price

---

## 3. Rating Scale

| Rating | Definition (guideline) | Typical cases |
|---|---|---|
| **Relevant** | The article is **focused on the stocks entity** and discusses it in a way that is **directly relevant** for investors. | Earnings or stock moves; analyst price targets; M&A or deals; strategy through products; operations halted; FDA or regulatory decisions; major lawsuits, raids or fines; executive changes; layoffs; recalls or quality problems analysed for business impact. |
| **Somewhat Relevant** | The article discusses the entity, but **it is not the primary subject**, or it is discussed in a context that is **indirectly relevant**. | Entity-focused but indirect stories (a disclosed issue, social campaigns, a political story touching regulation). Several companies with a small but relevant amount on this one. A competitor discussed secondarily with useful information. Consumer or enthusiast product pieces with business implications. Recalls written for customers. A market briefing with a chunk on this stock. Pay or bonuses. An executive's political rumour. A small individual lawsuit with PR risk. |
| **Not Relevant** | The article **fails to mention** the entity, mentions it **only in passing**, or does not discuss it in a context that is directly or indirectly relevant to an investor. | Customer-oriented deals, freebies and personal use. One local store. Something named after the company. An isolated glitch. The entity as a metaphor or illustration. The entity only as an analyst, survey or index owner. A passing mention in a list or as a competitor. A word mix-up. A former employee. |

---

## 4. Decision Procedure (apply in order for each task)

**Step 1: Identify the entity.** Note the exact name, short names, brands, subsidiaries, executives and ticker. Use the web-search links if the entity is unfamiliar or ambiguous. Ambiguous entity → comment.

**Step 2: Locate every mention.**
- Read the headline, snippet and body.
- If the entity is missing or appears only once or twice in the visible text, fetch the article link and search the full text.
- List each mention with a few words of context.
- Discard mentions in excluded parts (related links, ads, credits, boilerplate, embedded social posts).

**Step 3: What role does the entity play?**
- Not present, a word mix-up, or a namesake (stadium, travel visa) → **Not Relevant**.
- Only the source of analysis, a survey or an index, or a metaphor or example for another point → **Not Relevant**.
- One passing mention (in a list, a single aside, a competitor named in one line, used to explain another company) → **Not Relevant**.
- Discussed secondarily with real investor information about **this** company: its own stock move, figures, deal effect or competitive impact → **Somewhat Relevant**. Go to Step 5.
- The primary subject → go to Step 4.

**Step 4: The entity is the focus. Is the angle direct or indirect for investors?**
- Direct, from the explicit list in Section 2 → **Relevant**.
- Indirect but plausibly price-moving: a disclosed issue, a social campaign with partners, a regulatory or political story, product issues hitting a sponsorship deal, a product's potential discussed for enthusiasts, a customer-oriented recall, pay or bonuses, an executive's political rumour, a small individual lawsuit → **Somewhat Relevant**.
- Written for customers (deals, how to get freebies, personal-use advice), about one local branch, or an isolated incident with no business angle → **Not Relevant**.

**Step 5: Apply the article-type rules** (Section 5). They override a general instinct.

**Step 6: Comment** if the entity was ambiguous, the call is borderline, it depends on the full article rather than the visible text, or sources were outdated.

---

## 5. Article-Type Rules

| Type | Rule |
|---|---|
| **Products and Strategy** | Products discussed as part of the entity's market strategy, with the entity a primary focus → **Relevant** (Amazon smart home, Starbucks Reserve, Tesla tax credit vs sales, Apple AirPods). A consumer-sounding headline can still be Relevant if the body is about business impact (Tesla tax credit). Written for potential customers → **Not Relevant** (Amazon Black Friday deals, Nike free shoes, Mastercard concierge). If some content has implications for the stock → **Somewhat Relevant** (Under Armour shoes vs sponsorship, Apple Watch clinical potential, Nvidia cards). Another company's product compared from a consumer view → Not Relevant (Samsung watch vs Apple). |
| **Recalls / quality problems** | Focused on business impact → **Relevant** (Tesla Model 3 quality). Reported for customers → **Somewhat Relevant**, not Not Relevant (Amazon power-bank recall). Recalls have a higher floor than ordinary consumer pieces. |
| **Market Briefings** | High-level overviews of many companies. A **chunk** of investor-relevant information about this entity (a section, a short item on its earnings or stock, being named among the sector's movers in a sector item) → **Somewhat Relevant** (Kinder Morgan premarket item, Tekcapital roundup part, Delta in the coronavirus travel hit, Apple section of a live blog). Mentioned only to explain another company → **Not Relevant** (Boeing in a Southwest item). A briefing is never Relevant for one entity unless it is mostly about that entity. |
| **Several companies** | A small amount of relevant information about this entity → **Somewhat Relevant** (BofA featured as a Goldman top pick; Skyworks gets a chunk on the Apple–Broadcom deal). Only named in passing → **Not Relevant** (Vonage as Twilio's competitor). |
| **Competitor coverage** | The article is about another company, but this entity is discussed secondarily as a competitor with useful information → **Somewhat Relevant** (Intel in AMD's pitch; Boeing in the Airbus A380 order). Named once as a competitor → **Not Relevant**. |
| **Employees** | Executive hires, promotions, resignations (especially scandalous ones), important hires, layoffs affecting the business → **Relevant**, if the entity is a primary focus. Compensation (bonuses, sick leave, stock grants) → **Somewhat Relevant**. Executive political rumours → **Somewhat Relevant**. A former employee → **Not Relevant**, unless the article explains why it still matters to the former employer. |
| **Legal Action** | Corporate or class-action suits against the entity, regulators' investigations or actions, and **regulatory decisions on its products** (approvals, rejections, filings, trial authorizations) → **Relevant**, if the entity is a primary focus (Japan raids Amazon; HSBC settlement; FDA approves J&J Erleada). Smaller lawsuits by individuals with potential business or PR effect → **Somewhat Relevant** (family sues Facebook). A judgment where the entity is the losing party is about the entity, even if the headline leads with the winner. |
| **Other Types** | Rate by the general rules. These can be relevant: M&A (announced, changed or **called off**); scandals or controversies without legal action; **viral trends or moments** involving the entity or its products; **macroeconomic or sector news when the entity is discussed in that context**. A viral moment still needs a business or price angle: an isolated embarrassing glitch was Not Relevant (Facebook's Xi Jinping translation). |

---

## 6. Pre-Submission Self-Audit (MANDATORY)

Answer each question in writing, with evidence, for every task.

1. **Where is the entity mentioned?** Quote or point to each mention. Did you check the full article whenever the visible text had few or no mentions? Name the URL you checked, or say it could not be fetched.
2. **What role does it play there?** Is it the subject, a secondary subject, a competitor, a list item, the analyst, survey or index owner, a namesake, or a word mix-up?
3. **Investor or customer?** Who is the article written for? Name the content that would matter to an investor in *this* stock.
4. **Which precedent?** Name the closest example from `references/examples.md` (for example "PS8", "MB3", "NR10") and say why this task matches or differs.
5. **Calibration:**
   - Too generous: Relevant when the entity is not the focus. Somewhat Relevant for a passing list mention or for analyst or index context. Crediting a consumer deals piece.
   - Too harsh: Not Relevant for a customer-oriented *recall* (floor is Somewhat). Not Relevant for a briefing with a real item on the entity. Somewhat Relevant for a major lawsuit or FDA decision centred on the entity, which is Relevant.
6. **Context:** the article's date versus what was known then (rate as of the article). The locale and market of the entity, if the listing is foreign (FTSE, Proactive). Any comment needed?

### Holding the line under challenge
If asked "are you sure?", re-check the mentions and the precedent. Change a rating only when the article or the guideline shows it was wrong, and name what changed. If the evidence supports the rating, say so and show it. If you skipped the full-article check, say so and do it.

---

## 7. Output Format

For each task, in page order:

```
**Task <n> · Request ID <id> · <Entity>**
- Article: <headline> - <source> (<date>)
- Entity mentions: <where and how; "full article checked: <url>" or "visible text only: <reason>">
- Role: <subject / secondary / competitor / list item / analyst-index / namesake / none>
- Investor content: <what an investor in this stock gets, or "none">
- Precedent: <row ID and one line>
**Rating: Relevant | Somewhat Relevant | Not Relevant**
Comment: <ready-to-paste comment, or "none needed">
```

End with a summary table: Request ID | Entity | Rating.

### Comment rules
- 1–2 plain sentences. State what the article does for this entity's investors.
- No em dashes, no filler ("delve", "moreover"), no guideline section numbers, no mention of tools.
- Examples:
  - `Coty is only listed among five stocks that rose off their March lows; the article is about Nvidia.`
  - `Bank of America is named only in the full article, in one line on bank shares rising 5.8% to 8.8% with Treasury yields.`
  - `The entity "REVENUE" is unclear and the article is about a YouTube creator's income, so no link to a company was found.`

---

## 8. Known Guideline Gaps (rulings this skill uses)

1. **"Directly" removed from the Rating Question (12/08/26).** The question now asks how focused the article is on "matters related to" the entity's business, financials and stock. This widens what counts (sector or macro news discussed with the entity, viral moments). It does **not** override the rating table: Relevant still needs focus and direct relevance, and a passing mention is still Not Relevant.
2. **Passing mention vs "small amount of relevant information".** It is Somewhat Relevant only if the article tells an investor something specific about **this** company: its own figures, its own stock move in a sector item, why it was picked, or the deal's effect on it. Being one name in a list attached to an article about another stock is a passing mention, so Not Relevant.
3. **Visible text vs full article.** The page reproduces the article and gives the link "for additional context". Rate the article itself. When the visible text is cut off and the entity appears only further down, use the full text, and say so in the comment.
4. **Recall floor.** Ordinary consumer product pieces → generally Not Relevant. Consumer-oriented **recall** reports → Somewhat Relevant (PS13).
5. **Somewhat Relevant's intro line** says "focused on the stocks entity", but its own examples include articles where the entity is secondary. Both kinds are Somewhat Relevant.
6. **Viral moments vs isolated incidents.** "Viral trends or moments" can be relevant (Other Types), but an isolated glitch with no plausible business effect stayed Not Relevant (NR3). Ask whether it could move the stock.
7. **Guideline errors to ignore:** some example links point to different stories (MB5, R4, NR7); PS4 calls its source "the video"; entity names vary ("Boeing Company" / "The Boeing Company"). These do not change the lessons.

For every example, read `references/examples.md`. For the verbatim guideline, read the transcript named in File Locations.
