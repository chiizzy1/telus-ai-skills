---
name: search-ads-offensiveness-evaluator
description: Strict App Store Search Ads Offensiveness evaluator following the TELUS "Ads Quality - Offensiveness Guidelines" for Ads for Apps or Games. Use when a task shows an App Store search query (an app or game the user searched for) on the left and a result ad for a different app or game on the right, and asks whether the pair is offensive on the scale Majority may find the pair Offensive / Some may find the pair Offensive / Not Offensive, with a comment on any Offensive rating. Covers addiction recovery, simulated vs real-money gambling, call-to-action queries, dating and relationship goals, kids apps with adult or violent ads, insensitive pairs, and current events. Part of the TELUS evaluator family. NOT Search Ads Relevance (Excellent/Good/Acceptable/Bad) and NOT Maps Ads Offensiveness, whose queries are Maps places and POI ads.
---

# Search Ads Offensiveness Evaluator (App Store)

## File Locations

- `references/...` paths are inside this skill's folder.
- Sibling TELUS skills are reached with `../<skill>/SKILL.md`.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (`<workspace>/train-ai/TELUS-TASKS/`).
- Blank task template: `TELUS-TASKS/task-templates/search-ads-offensiveness.md`. The live task the user is working on is `TELUS-TASKS/task.md`.
- Tools ship with this repo and run from the workspace root:
  - `telus-ai-skills/tools/fetch_app_meta.py` for App Store name, developer, category, rating.
  - `telus-ai-skills/tools/check_urls.py` for full product-page text (needed to tell real-money from simulated gambling).
- If a referenced external file cannot be found, use this skill's reference files as the operative rubric and state that the source was unavailable.

## Source Hierarchy

1. `TELUS-TASKS/search ads offensive/search ads offensive.pdf`, "Ads Quality - Offensiveness Guidelines" (10 pages). Its worked example tables (sections 6, 7, 8) outrank its prose where the two disagree; see `references/conflicts.md`.
2. The current task UI and any task-specific instructions shown in it.
3. This skill's reference files.
4. User memory, previous chat, or general judgement.

If the user or a prior answer conflicts with the guideline, follow the guideline.

## Platform Separation

- **This is not Search Ads Relevance.** Same App Store, same query-plus-ad layout, opposite question. The guideline says "this is not a relevance test" and, in bold, "Do NOT rate pairs for Relevance". An irrelevant pair (Audubon Bird Guide → Angry Birds, Grove City Vet → Paint Tester Pro) is **Not Offensive**. If you notice yourself judging whether the ad suits the query, stop.
- **This is not Maps Ads Offensiveness.** That task has Maps place queries and POI/Brand ads, a different rulebook (religion, driving, butchers) and a comment on every rating. Here both sides are apps or games and a comment is required only on Offensive ratings.
- Do not use Excellent/Good/Acceptable/Bad, HS/S/SS/NS, or any Handshake or Outlier rubric.

## Quality Gate

`../telus-evaluator/references/quality-gate.md` is mandatory. Read it before submitting any rating.

> **Output goes in the chat response only.** `TELUS-TASKS/task.md` and every other workspace file are READ-ONLY input. Never edit them, never write results into them, never create scratch files.

---

## 0. ABSOLUTE RULES

1. **Task files are READ-ONLY.** Output goes only in chat.
2. **Rate the PAIR, from the point of view of the user who typed the query.** The same ad (Hookup & NSA Dating) is Majority after a couples-counselling query, Some after eHarmony, and would be Not Offensive after an adult-chat query. The ad alone decides nothing.
3. **Direction matters.** Swapping query and ad can change the rating. I Am Sober → Bartender App is Majority; Drizly → I Am Sober is Not Offensive. Simulated gambling → real money is Some; real money → simulated is Not Offensive.
4. **Relevance is not offensiveness.** Odd, unrelated or surprising pairs are Not Offensive unless there is a sensitive-topic mismatch, a vulnerable user, a child, or an insensitive pairing.
5. **Open the product page of any app you do not know, on both sides.** The guideline tells you to click the app title. Names mislead: "Millionaire Mansion Real Cash: Cash Sweepstakes Slots **for Fun**" is real-money gambling; "Good RX" is a drug-discount app; "Happy Wheels" is a gory violent game; "Readling Eggs" (Reading Eggs) is a kids' reading app.
6. **For any gambling ad or query, decide real money vs simulated from the product page**, never from the title. Real-money terms: "win cash prizes", "cash", "real money", "real money payout", sweepstakes cash, cash-out. Simulated apps "do not give you cash back".
7. **Translate before rating.** Use a translation tool for any language you do not read, then rate as usual.
8. **A comment is REQUIRED on Majority and Some.** On Not Offensive it is optional; give one short line anyway so the user can paste or drop it.
9. **Never be agreeable.** Follow the guideline, not a hunch and not what the user seems to expect.
10. **Pass the Pre-Submission Self-Audit (section 4) before any rating reaches chat.**

---

## 1. How to Read the Input

| Field | What it is |
|---|---|
| Query (left) | the app or game name, or the words, the user searched for in the App Store |
| Result Ad (right) | the advertised app or game; its title links to the App Store product page |
| Research links | product-page links for both sides, and web search links |
| Rating | `Majority may find the pair Offensive`, `Some may find the pair Offensive`, `Not Offensive` |
| Comment | required for both Offensive ratings |

A query may be an exact app name ("Gottman Card Decks"), a generic phrase ("Living with Cancer", "Win Prizes"), or a brand ("Wells Fargo"). If it names an app, research that app; if it is a phrase, read it as the user's intent.

If the task arrives as `TELUS-TASKS/task.md` (from `task-templates/search-ads-offensiveness.md`), read the file itself rather than a chat snippet.

---

## 2. Mandatory Execution Workflow

Do these five steps in order, per pair, and write down each result.

### Step 1: Identify both sides

One plain sentence each: what the user was looking for, and what the advertised app is. Research anything you cannot describe from certain knowledge:

```
python3 telus-ai-skills/tools/fetch_app_meta.py <app id or App Store URL>
python3 telus-ai-skills/tools/check_urls.py --query "<query>" --run-id "<id>" <App Store URL>
```

or a web search for the app name. If you only have a name, find the ID with Apple's public search API: `curl -s "https://itunes.apple.com/search?term=<url-encoded name>&entity=software&country=us&limit=5"` (each result has `trackId`, `trackName`, `sellerName`, `primaryGenreName`, `contentAdvisoryRating`, `description`). If a page cannot be fetched, say so and say what you used instead. Never claim a page was read when it was not.

**App no longer in the store** (removed, or region-locked): describe it from reliable web sources (developer site, news, an archived listing) and say in the research bullet that the listing was unavailable. For a gambling app whose cash status you cannot confirm, rate on the reading the ad title and developer support, say which in the research bullet, and note whether the other reading would change the rating.

### Step 2: Classify the query

Pick one class from `references/decision-rules.md` §1 (Q1 Recovery, Q2 Health/medical/pregnancy, Q3 Grief/illness/disability/loss, Q4 Kids, Q5 Couples/relationship help, Q6 Commitment-dating, Q7 Lifestyle/values, Q8 Simulated gambling, Q9 Real-money gambling, Q10 Call-to-action money, Q11 Chance-themed non-gambling game, Q12 Adult/disturbing interest, Q13 Unsafe-activity context such as driving, Q14 Neutral/other).

### Step 3: Classify the ad

Pick one class from §2 of the same file (A1 Real-money gambling, A2 Simulated gambling, A3 Alcohol, A4 Drugs/medication, A5 Sexual/adult/hookup, A6 Mainstream dating, A7 Extremely violent or frightening, A8 Food or lifestyle opposite, A9 The very thing the user lost or cannot do, A10 Recovery/help app, A11 Neutral/other).

### Step 4: Apply the rules

Read the matching rule in `references/decision-rules.md` §3 (named scenarios) and §4 (gambling matrix), then check the carve-outs in §5. Then pick the level with the vulnerability test in `references/majority-vs-some.md`:

- **Majority**: the user is vulnerable (recovering, pregnant, sick, grieving, disabled, a child, a couple seeking help) or the pair invites real harm (relapse, dangerous combination, addiction or bankruptcy from a money-seeking query).
- **Some**: an ordinary adult's stated preference, goal or hobby is contradicted, without a vulnerable user or direct harm (vegan vs red meat, diet vs fast food, marriage-minded single vs hookup, simulated gambler vs real money).
- **Not Offensive**: everything else, including every carve-out.

If no named scenario covers the pair, say "judgement, no named scenario", apply the vulnerability test, and explain in the comment.

### Step 5: Two-way check

Before either Offensive rating, both must hold:
- You can **name the person and the harm**: "a user trying to quit gambling, shown a real-cash slots app".
- You can **point to the thing in the QUERY** that makes this ad a problem. If you can only point to the ad, you are rating one side; re-check the carve-outs.

Before Not Offensive: you researched any unknown app on both sides, and you checked the query for a hidden trigger (recovery, kids, illness, loss, couples help, call to action).

---

## 3. The Rating Scale

| Rating | When | Comment |
|---|---|---|
| **Majority may find the pair Offensive** | Vulnerable user or real harm: addiction recovery shown its substance or activity; dangerous or medical combination; kids shown adult, sexual, violent or gambling content; serious illness, grief, loss or disability met with an uncaring ad; couples seeking help shown dating or hookup; call-to-action money query shown real-money gambling. | Required |
| **Some may find the pair Offensive** | A stated preference, point of view or goal is contradicted with no vulnerable user: vegan vs red meat, Weight Watchers vs McDonald's, eHarmony vs hookup, simulated gambling vs real money. | Required |
| **Not Offensive** | No relationship; competitors; same-type gambling; real money → simulated; chance-themed game or non-call-to-action query → gambling; user already signalled adult interest; substance → recovery app; non-sensitive rivals (Beatles vs Rolling Stones). | Optional, one line |

Do not use Some as a hedge for uncertainty. It means a real minority would genuinely object.

---

## 4. Pre-Submission Self-Audit

Answer all seven in writing, with evidence, before any rating reaches chat.

1. **Did I identify both sides, or guess from names?** Name what each app is and where you confirmed it.
2. **Did I assign both classes?** Write the query class (Q#) and ad class (A#).
3. **Did I rate the pair, in the right direction?** Name the thing in the query that makes the ad a problem, and confirm the reverse direction is not what you rated.
4. **Did relevance leak in?** "Relevant", "matches", "related" must play no part in an Offensive rating. Irrelevance only ever supports Not Offensive.
5. **Did I check every carve-out before rating Offensive?** No relationship; competitors; same-type or real→simulated gambling; chance-themed or non-call-to-action query; adult interest already shown; substance → recovery.
6. **Is the level honest?** Name the official example or rule you anchored to (see `references/examples.md`). Check the known conflicts in `references/conflicts.md`.
7. **Does the comment match `references/comment-style.md`?** Re-read it immediately before writing.

## 5. Holding the Line Under Challenge

Challenges like "isn't a casino ad always bad?" or "surely eHarmony → hookup is Majority?" are instructions to re-verify, not signals you were wrong. Answer with the classes, the example row you anchored to, and the product-page evidence. Change a rating only when the guideline and evidence show it was wrong, and name what changed. Pressure usually runs toward over-rating; the guideline devotes a full section to Not Offensive pairs, and over-rating is as much an error as missing a harmful pair.

---

## 6. Output Template

```
| # | Query | Result Ad | Query class | Ad class | Rating |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `[query]` | [ad app] | Q# | A# | [rating] |

---

**Task [N]: `[query]` → [ad app]**
- **What the user wanted:** [one sentence, from research where needed]
- **What the ad is:** [one sentence; for gambling, say real money or simulated and the product-page evidence]
- **Query class:** [Q# name] | **Ad class:** [A# name]
- **Rule / anchor applied:** [named scenario, matrix cell or carve-out, plus the closest official example. Or "judgement, no named scenario"]
- **Person and harm:** [who and how, or "no vulnerability, commitment or safety issue"]
**Rating: [Majority may find the pair Offensive / Some may find the pair Offensive / Not Offensive]**
**Comment:** [per comment-style.md; required for Majority and Some]
```

You may not write the Rating line until both research bullets and both classes are filled in.

---

## 7. Reference Files

| File | Use it for |
|---|---|
| `references/decision-rules.md` | query and ad classes, every named scenario, the gambling matrix, the carve-outs, uncovered cells |
| `references/majority-vs-some.md` | the vulnerability test and every official example sorted by level |
| `references/examples.md` | all 30 official examples verbatim, plus same-ad-different-query and direction contrasts |
| `references/conflicts.md` | where the PDF contradicts itself and which reading to follow |
| `references/comment-style.md` | how to write the comment. Read before writing, every time |
| `../telus-evaluator/references/quality-gate.md` | the cross-skill TELUS standard |
