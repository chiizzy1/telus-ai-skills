---
name: maps-search-evaluator
description: Evaluate TELUS Maps Search Evaluation tasks. Use when rating map search results for Relevance, Name/Category Accuracy, Address Accuracy, and Pin Accuracy; when the task shows a query, viewport, user location, and result pins on a map; or when the task mentions Search 2.0, Search Relevance, navigational result, PERMANENT_CLOSURE, or viewport age (fresh/stale). Not Search Geo, whose header gives Search Geo as the Task Type and whose panel names the Search Geo Guidelines.
---

# TELUS Maps Search Evaluator

## File Locations

- `references/...` paths are inside this skill's folder.
- Sibling TELUS skills are reached with `../<skill>/SKILL.md`.
- `TELUS-TASKS/...` is a sibling folder of this skills repo in the workspace root (e.g. `<workspace>/train-ai/TELUS-TASKS/`).
- Blank task template: `TELUS-TASKS/task-templates/maps-search-evaluation.md`. Every TELUS task type has one there; the live task the user is working on is `TELUS-TASKS/task.md`.
- If a referenced external file cannot be found, use this skill's reference files as the operative rubric and say plainly that the official source was unavailable.

## Source Hierarchy

1. The rendered official PDF page: `TELUS-TASKS/Map Search Requalification /Maps Search Evaluation Guidelines.pdf` (March 2025, 278 pages; the folder name ends in a space), including its tables, screenshots, and labels. It is the copy TELUS issued for the October 2026 requalification. It matches the August copy in `TELUS-TASKS/Maps Search Evaluation/` except p17 (the PII note is gone) and p89 (a missing street number is now stated as `Incorrect – Street Number`).
2. The current task UI and any visible task-specific instructions.
3. `TELUS-TASKS/maps-requal-extracted/text.md` as a search and navigation aid only. It has one `## Page N` heading per PDF page, and its page numbers are the PDF's.
4. This skill's reference files.
5. User memory, previous chat, or general judgment.

The extraction loses table cells, labels, and layout in places. It locates content; it never overrides a rendered page. If the user or a prior answer conflicts with the guideline, follow the guideline.

## Platform Separation

- Maps rules apply to TELUS Maps tasks only. Do not import Handshake or Outlier rubrics.
- Do not use Search SBS `HS/S/SS/NS` labels here. Maps has its own relevance scale.
- Do not borrow another TELUS task's scale, flags, or comment style.
- **And the reverse: never apply these rules to another TELUS family.** POI Evaluation,
  Related Results, SBS and Ads Relevance have their own guidelines with their own
  numbering, and a shared dimension name does **not** mean a shared scale. Two measured
  divergences, both of which produced wrong answers when Maps rules were applied to a POI
  Evaluation task:

  | Question | Maps Search | POI Evaluation |
  |---|---|---|
  | Slightly too broad or too specific category, not misleading | `Correct` (§6.3.1); misleading or not the nature of the result → `Incorrect` (§6.3.2) | **`Approximate`** (§9.1) — a band Maps lacks |
  | Official website vs claimed social account disagree | peers; prefer the more recent | **website wins** (§10.1.1.2) |

  POI Evaluation also rates **Hours**, a dimension Maps Search does not have at all.
  If the task in front of you is a single listing with no query, stop and use
  `../poi-evaluation-evaluator/SKILL.md` — it carries POI's own scales, and its
  `references/maps-vs-poi.md` maps every divergence between the two families.
- **Search Geo looks like a relevance-only Maps task and isn't.** If the header reads
  `Task Type: Search Geo` or the panel says to use the Search Geo Guidelines, stop and use
  `../search-geo-evaluator/SKILL.md`, even if a viewport age such as STALE also shows. It
  rates bare product queries `Bad` for no maps intent, which this skill does not. A missing
  viewport alone doesn't mean Search Geo: this guideline has its own missing-viewport rows.

> **Output goes in the chat response only.** Task files and every other file in the workspace are READ-ONLY input. Never edit them, never write results into them, and never create scratch or working files. Present the complete result in chat using the Output Template below.

## Quality Gate

`../telus-evaluator/references/quality-gate.md` is mandatory for every TELUS task, including this one. Read it before submitting any rating. It governs evidence honesty, individual rating, calibration, and holding the line under challenge.

## Mandatory Recon Gate

**Run this before rating anything. A rating produced without it is not submittable.**

```bash
python3 telus-ai-skills/maps-search-evaluator/scripts/maps_recon.py <task>.json
```

Build the task file from the result cards — see `scripts/task.example.json`. The script runs Phases 0–3 in one pass: it derives location intent, reverse-geocodes every pin, sweeps the real-world candidate set, ranks everything from the intent, and batches the page fetches through `check_urls.py`. It writes an evidence bundle and prints a **RUN ID**.

**Your output must quote that RUN ID and the Phase 3 ranking table.** If you cannot quote them, you did not do the research — go and do it. This is not a style preference: research skipped silently is the single most common failure on this task type, and it is invisible in a finished-looking rating.

The script **refuses** rather than guessing when an input that changes the rating is missing:

| Refuses when | Because |
|---|---|
| `user_in_viewport` is null on a FRESH viewport | inside-vs-outside inverts the whole rating; only the Show All frame settles it |
| `explicit_location` set without `intent_coords` | candidates must be ranked from the stated place, not from the user |
| a BUSINESS result has no `url` and no `url_unavailable` reason | Phase 1 is **per result**. A brand locator index does not stand in — a chain delists a closed store silently, so absence there is no signal at all |

`references/research-workflow.md` carries the full detail — the fallback ladder for blocked sources, and how to read a reverse-geocode result. Read it when the script reports something you cannot interpret.

**If you change `maps_recon.py`, run `scripts/test_maps_recon.py` before using it.** It takes under a second and covers the logic that has broken before: bot walls counting as reads, the rebrand check keying on text it did not own, and the viewport fallback measuring the wrong set. **Do not fix the script in the middle of a rating** — note the defect, finish the task, fix it after.

### Four rules the script cannot enforce for you

1. **Read the saved page, never the status code.** A `200` on a parked or hijacked domain is evidence of nothing. A real case: a coffee shop's apparent official domain now serves gambling spam, and an agent cited it as confirming the menu.
2. **A search snippet is not proof.** Directory prose like "serves breakfast and lunch" does not establish what a business actually offers. Open the menu.
3. **Cite nothing you did not open.** Every URL in an evidence line must appear in this run's `report.json` and have been read. Claiming a check you did not perform is the critical failure in the quality gate.
4. **Batch your own lookups.** The script parallelises its fetches; it cannot parallelise yours. When it finishes, the open questions — is this result trading, does it actually sell the queried product, what is the official name — are independent of each other. Fire them **together in one message**, then read the answers back together. Searching one at a time and thinking in between has been the single largest time cost on real tasks. Full list of what is ever left open: `references/research-workflow.md` → *Batch your own lookups*.

### Location intent — the first thing decided, and the most often wrong

The script computes this, but you must be able to defend it. Work top-down, stop at the first match:

1. **The query pairs what it wants with a location** — a locality, region, country, postal code or neighbourhood (`[kfc Philadelphia]`, `[Boston museums]`), or a business, chain or category plus a street or full address (`[bubble tea tully road san jose]`, `[tacodeli burnet rd]`, `[kate spade 789 Madison Ave, New York]`) → that location is the intent. **Ignore the user location and the viewport** for distance (§2.3.1; §10.6.3, p219: "User and viewport location should always be ignored when there is a location modifier"). For `[tacodeli burnet rd]`, both Tacodelis on Burnet Rd are primary intent and every other location is Bad (p229).
2. **The query says "near me", "nearby", "nearest" or "my location"** → user location, ignoring the viewport even when FRESH (§2.3).
3. **Otherwise the location is implicit** → the decision table in `references/user-intent.md` (§2.3.2). This includes a query that **is** a street or an address with no locality and nothing else. The guideline's own examples of implicit queries are `[chinese]` and `[479 margarita ave]`, and `[Wartestraße]` is ranked by distance from the user (p46).

Two ways this goes wrong, in opposite directions:

- **Treating an implicit query as explicit.** A bare street or address on its own does not say which town it means. Dropping the user and viewport throws away the distance ranking the guideline uses.
- **Treating a location modifier as implicit.** `[tacodeli burnet rd]` names where. Demoting the Burnet Rd branches for distance from the user, or rating a closer branch on another street above Bad, ignores §10.6.3.
- **Demoting the one result that is the query.** A query for a single unique place has a navigational result, and that result is not demoted for distance wherever the user is. That is the navigational question (§3), not location intent.

### Decided cases before first principles

Before forming any view on relevance, look the query/result **shape** up in `references/decided-cases.md`. The guideline has already ruled on the common ones.

The failure this prevents: building a plausible case from first principles and letting it override a worked example that already considered the exact argument. `[costco]` returning "Costco Gasoline" is **Bad**, and the guideline says so *while acknowledging* that the two share an address and a brand name.

The failure in the other direction is just as real: stretching a ruling to a shape it does not cover. A decided case applies when the shape **truly** matches. When the guideline has a more specific ruling for the shape in front of you, that ruling wins. The guideline itself rates as relevant several pairs that look like "inside / same brand / same address":

- a bank query and that brand's ATM or branch — "equally relevant" (p62)
- `[ATM]` and a bank branch — usually Excellent, since "many branches contain ATMs" (p63)
- an address query answered by the business at that address — Navigational (p54)
- other transit POIs at the queried transit POI — secondary intent, starting at Good (§5.15, p54)

A department or a different function at the same site is **not** one of these exceptions: `[Walmart Pharmacy <address>]` → Walmart Supercenter at that address is Bad, the same shape as `[costco gas]` → Costco (§5.1.8, p37). Service level (§5.18) only compares versions of the same kind of store.

> **Searching the source needs care.** The extraction keeps a few non-breaking spaces, so a phrase search can miss. Normalise first: `python3 -c "import sys;print(open(sys.argv[1]).read().replace(chr(0xa0),' '))" TELUS-TASKS/maps-requal-extracted/text.md | grep -n "Rate Bad"`.

### US addresses — check USPS before demoting

On a US task, a result address that disagrees with the operator's official website is
**not** by itself a fault. USPS routinely recognises both forms. When the difference is
the **locality, postal code, cardinal direction (E/W/N/S) or street type (Blvd/St, Rd/Dr)**,
you must check USPS and rate on what it returns for the *result* address — not on the
website. In the guideline's own five worked cases, **three rate `Correct` despite
contradicting the official site.**

Any other kind of difference is `Incorrect` + component, with no USPS check needed.

For a US **address-type** result (en_US p8 flowchart): a P.O. Box is `Incorrect – Other
Issue`. Otherwise check USPS. If it doesn't validate, check other sources. An address that
belongs to a real entity is `Correct`, and one tied to nothing is `Incorrect – Address
does not exist`. Full rules, the component matrix and the US addressing systems:
`references/us-address-verification.md`.

### Category fit for product and service queries

`[breakfast]`, `[salads]`, `[bubble tea]` name a thing to buy, not a business type. The guideline puts an **affirmative burden** on you: confirm the result offers it *in a meaningful way*.

- Establish it from a **menu or service listing**, not a description.
- If the queried thing is incidental to what the business does — a coffee bar selling drinks and pastries for `[breakfast]`, a steakhouse with one salad for `[salads]` — that is a **partial fit**. Demote on `User Intent`; do not rate it `Excellent`.
- If the menu cannot be reached, use the next best evidence: other official pages, the result category, reliable sources, and what the chain is known to sell. A blocked fetch is not evidence of a partial fit — `[vanilla latte]` at a Starbucks is a full fit even when its menu page refuses the script. Demote only on evidence that the offering is incidental or missing, and say in the evidence line what could not be opened.

## Required Task Inputs

Before rating, read and record every input the task actually provides:

| Input | Where | If missing |
|---|---|---|
| Query | Query header | Cannot rate — release for technical reasons |
| Task type (Search 2.0 / Search Relevance) | Task bar | Infer from which rating fields the UI shows |
| Locale | Query header | Defer to Locale over the Country field if they disagree |
| Viewport age (FRESH green / STALE red) | Query header | Treat the viewport as fresh |
| User Lat,Lng | Query header / blue-white icon | See the location-intent table in `references/user-intent.md` |
| User viewport | Purple box on map | See the location-intent table |
| Result name/title, address, category, status | Result block | Note which fields are absent |
| **Show All screenshot** | The tool's Show All button | Ask for it — it settles user-vs-viewport for every result at once |
| **Per-result pin screenshot** | Zoomed, satellite or hybrid layer; plus the vector layer when the pin is off the rooftop | Ask for it — Pin Accuracy cannot be judged without seeing the map |

Measure distance from the **outer edge of the user viewport**, not from the device icon. The device icon only helps you find the viewport and has no rating significance. A pin's **tip** marks the location; the head is only an indicator.

## Working From Screenshots

You cannot see the rating tool. When Pin Accuracy is requested, the user supplies screenshots and those images **are** the tool's map layer — the surface the guideline requires the pin to be reconciled against. Judge them; do not ask the user to pre-judge them for you.

- Judge the **tip**. Apply the real tests (§9.1): on the result's rooftop, or over the feature when it has no rooftop, for `Perfect`; inside the result's property boundaries but outside the Perfect area for `Approximate`; on the first property to either side — same street name, same side, same block — for `Next Door`; anywhere else for `Wrong`.
- **Rate on the more generous layer** (§9.3.3, p125): "always use the map layer in the TryRating tool that is more generous toward the pin", satellite/hybrid or vector, even when the layers disagree by a lot. Where the vector map shows no building contours, use the satellite imagery to locate the buildings on it.
- A usable frame is zoomed enough to show the result's building and its immediate neighbours on both sides. Start from **satellite or hybrid**. **When the pin is off the rooftop there, ask for the vector frame too** before rating: it can lift the pin to `Perfect`.
- **A screenshot carries no scale.** Distance always comes from the coordinates via `../tools/maps_distance.py`, never from eyeballing an image. Distance decides a pin only where the guideline gives a figure: transit POIs within 50 m of the waiting spot or entrance polygon are Approximate (pp. 168–178), a bus stop pin "beyond half a city block from where user waits" is Wrong (p169), and for coordinate or "my location" queries the pin must fall within 50 m of the **queried point or user**, not the result (pp. 263–264; the recon prints `pin_to_query_point_m`).
- You see one frame and cannot zoom, pan, or switch layers. If the frame is ambiguous or wrongly zoomed, or the other layer could change the rating, **ask for another** — do not guess, and do not fall back to `Can't Verify` when a better frame would settle it.
- Say in the evidence line that the pin was judged from a screenshot. Never phrase it so it reads as though you explored the map yourself.

**When the user corrects you.** A correction about *what is in the frame* — that is a car park not a rooftop, those are two separate buildings — wins immediately: they can zoom and switch layers, you only have the image you were sent. A disagreement about *the rating* is re-checked against the guideline first and changes only if the guideline supports it. The quality gate's "do not be agreeable" rule applies in full to the second case and not at all to the first.

Information in the pop-up box (phone, URL, coordinates) is for research only. Rate only the information in the result itself. **Never call a business.**

## Missing Evidence

- If research cannot settle whether a business is closed, assume it could exist and rate Name, Address, and Pin as `Can't Verify` — unless there is an obvious data issue such as a missing mandatory address component or a pin in the ocean, which stays rateable.
- Never claim you checked a page or map that you did not check.
- Search snippets alone are not proof.
- State the limitation in the output rather than inventing a rating.
- Some results appear normal or greyed out with **no rating fields**. No rating is required for them. This is expected and is not a technical issue or a reason to release.

## The Rating State Machine

Work these in order. Each step says what to do next, including when to stop.

**Run the Mandatory Recon Gate first.** Its output feeds steps 5, 9, 11 and 12 — do not start rating and research as you go.

**Query level — once per task**

1. **Confirm the platform and task.** TELUS Maps Search Evaluation, not Handshake, Outlier, or another TELUS family. If it is not Maps, stop and route via `../telus-evaluator/SKILL.md`.
   **A task header naming a different family is enough to stop** — "POI Evaluation
   Assessment", "Related Results", "Close Variants". Do not proceed on the assumption
   that the rubrics overlap, and do not rate while asking for the right guideline.
2. **Determine the task type.** Search Relevance rates relevance only. Search 2.0 also rates Name and Category Accuracy, Address Accuracy, and Pin Accuracy.
3. **Inventory the fields the UI actually requests.** For any result you may be asked for all ratings, some, one, or none. Rate only what is shown. Never invent a rating for a field the UI does not offer.
4. **Read the query inputs.** Query, locale, user location, viewport, viewport age — per the table above.
5. **Classify the query and determine location intent** — workflow **Phase 0**. Query type and the full viewport/user-location decision table are in `references/user-intent.md`. A location stated in the query overrides viewport and user location. That covers a locality, region or postal code, and a business or category with a street or address modifier (§10.6.3). A query that is only a street or an address, with no locality, is implicit. "Near me" uses user location and ignores the viewport even when fresh. A missing viewport age means the viewport is treated as fresh (p25). If the query has **no maps intent**, every result is rated `Bad`.
6. **Answer the query-level navigational question once.** "Is there a navigational result for this query?" — `Yes` when exactly one real-world result could completely satisfy the intent; `No` when more than one could, or when no real-world navigational result exists at all (§3). A queried address that does not exist is always No (p202, p275); the guideline's answers by query shape are in `references/rating-contract.md` → Query level. Answer it **before** looking at results, and answer it even when the task shows no results at all.

**Result level — repeat for every result**

7. **Check unexpected language or script first.** Judge the result **name/title** only, not the address details beneath it. Expected = language/script of the test locale, the query, the result region, any combination of those, or an official brand/chain name used in that market. Missing or added diacritics are not an unexpected-language issue. A name mixing expected and unexpected languages is unexpected unless it is an official brand name (p14). An address result's title, its first line, is judged the same way (p30).
8. **If unexpected language applies → select the checkbox, write its comment, and STOP this result.** Every other field becomes unavailable. Do not rate relevance or any data dimension. The checkbox still needs a comment (p18): say what script the name is in and what was expected. Move to the next result.
9. **Research closure and actual existence** — workflow **Phases 1 and 4**. Always research the real-world state regardless of what the status field shows. Batch this: collect the pop-up URL from every result and run `../tools/check_urls.py` once, in parallel, before reading any of them. Where a pop-up carries no URL, search for the business's official page or locator entry and open it. **Closure needs evidence that the business is no longer operational** (p31): its own announcement, a news report, recent street imagery showing another business, or written reviews reporting the closure. Several things prove nothing on their own:
   - a 404 on a URL you guessed, which may simply be the wrong URL
   - absence from a chain locator
   - aggregator listings, which persist for years after a store closes
   - search snippets

   When research cannot decide for lack of resources, assume the business could exist (p31). Treat a temporary closure as open when the business announces it on its own webpage or managed social account — there is no time limit on this. Distinguish genuinely closed/non-existent from a result whose name or address is merely wrong. When everything but the name points to a real business at that spot, the name is `Incorrect` and the rest is rated (The Lot Bar, p268). When the name and phone are right but the address is a neighbour's, the address is `Incorrect – Street Number`/`Street Name`, not closed (Caribou, Pottery Barn, p266–267). For results whose evidence points nowhere clearly, follow Unclear Results (§10.10, pp. 268–271) in `references/query-family-playbook.md`.
10. **Apply the closed/non-existent checkbox only when the evidence supports it.** It applies to business/POI results only, never to address-type results. Use it for closed/non-existent entities, randomly moving entities such as an unscheduled food truck, and non-recurring past events with no remaining maps intent. **If you check it, only relevance remains rateable** — do not produce Name, Address, or Pin ratings — and the checkbox needs a comment (p18). With **no status shown**, rate relevance as if the business were open (§4.3.1). When the status shows `PERMANENT_CLOSURE`, the rating depends on whether the result is expected or unexpected (§5.19): expected → rate as if open; unexpected → demote by 2, so the highest rating is `Acceptable`, checkbox `User Intent issue` (p70). The -2 holds even when research shows the business open; then leave the closure box unticked and rate Name, Address and Pin (p260). A blank status or any other text is rated as if the result exists (p15). A business that exists but fits poorly (a home business) is not a closure (p232). Follow `references/result-level-issues.md`.
11. **Rate relevance, independently of data accuracy** — workflow **Phase 3**. **First look the shape up in `references/decided-cases.md`**, and apply a ruling when the shape truly matches. Where the guideline has a more specific ruling for the shape, that ruling wins. Always assume the result exists and its displayed data is correct, even when research proved otherwise. Closure alone is never grounds for `Bad`. Rate against the real world: build the full candidate set from the location intent and rank it, counting only open candidates. If a better result exists but is not shown, demote the shown results accordingly (§5). **Category queries are the exception**: they "are not demoted for distance simply because there is something closer (in the result set or in real life)". Group the candidates by *significant* increases in distance, and give prominence more weight than distance (§10.7, p234). Use the guideline's scale: in a dense area demotion starts around 500 m, and the [pizza] ladder is ~1 km Excellent, farther Good, 4 km+ Acceptable (p236). With fewer results the scale stretches: `[bicycle path]` keeps Excellent within 13 km, ~25 km Good, ~30 km Acceptable (p239–240). Reviewer-confirmed (Oct 2026): `[Food]`, stale viewport, 100+ food places near the user → a result at 2.4 km is Acceptable. A chain much sparser than Starbucks keeps out-of-viewport branches at Good or Acceptable (`[whole foods]`, p216–219); Bad-outside-the-viewport needs many close locations (p43). With the user outside a fresh viewport, results inside it get no distance demotion (p41). An address shared by businesses of similar prominence makes them all Excellent, none Navigational (`[1141 Highbury Ave]`, p185). If a result **is** the closest that exists, do not demote it for distance at all. Ignore result order and never demote for duplication. Any rating of `Good` or below requires a demotion checkbox and a comment.
12. **Rate each requested data dimension independently — Search 2.0 only, and only if step 10 did not gate them.** Name and Category Accuracy, Address Accuracy, Pin Accuracy. Each is judged on its own evidence; a pin can be correct while the address is wrong, because pin ratings are "not influenced by address or other data" (p115). Reverse-geocode every pin first (workflow **Phase 2**) to establish which parcel it sits on, then decide rooftop-vs-parcel on the supplied frames, rating on the more generous layer. If Pin Accuracy is `Perfect`, answer the follow-up "Does the available evidence indicate the result's precise location?" with `Yes` or `No`.
13. **Write the mandatory comments.** Required for any relevance rating of `Good` or below, for any data rating that is not `Correct` or `Perfect`, and whenever the **Closed/Does not exist** or **Unexpected Language** checkbox is ticked (§1.3.6, p18). The last two hold even when relevance is `Excellent` or `Navigational`.

**Before submitting**

14. **Run the pre-submission audit** (below).
15. **Present the complete result in chat** using the Output Template.

## Rating Scales

**`references/rating-contract.md` is the single authority for every label, checkbox, and field-hiding rule. Always read it before rating.** If a label is not in that file, it is not a UI option — do not use it. The summary below orients you; the contract governs.

**Relevance** — `Navigational` · `Excellent` · `Good` · `Acceptable` · `Bad`
Demotion checkboxes, mandatory at `Good` or below: `User Intent issue`, `Distance/Prominence issue`. How to decide: `references/relevance.md`.

**Name and Category Accuracy** — `n/a` · `Correct` · `Partially Correct` · `Incorrect` · `Can't Verify`
Issue checkboxes: `Name Issue`, `Category Issue`, ticked with any `Partially Correct` or `Incorrect` (both when both are wrong). An incorrect category forces `Incorrect` regardless of the name; a misspelt category ("Art Gallerry", p189) counts as incorrect. How to decide: `references/name-category-accuracy.md`.

**Address Accuracy** — a parent rating of `Correct` · `Correct with Formatting Issue` · `Incorrect` · `Can't Verify`, plus checkboxes under `Incorrect` naming the faulty component(s) and/or the issue (`Address does not exist`, `Language/Script Issue`, `Country-Specific Issue`, `Other Issue`). Those issues are **not** top-level ratings. Two rules often missed: a POI with no expected address given a street that doesn't give access is `Incorrect – Street Name` (p114); a back office or business with no physical location is `Can't Verify` when unconfirmed or when the address is missing entirely (p231). How to decide: `references/address-accuracy.md`.

**Pin Accuracy** — `Perfect` · `Approximate` · `Next Door` · `Wrong` · `Can't Verify`
There is no `Acceptable` pin rating. A missing pin is `Wrong`; if pins are missing five or more times in a row, release for technical reasons and explain in the comment (p115; p277 says "More than 5 pins in a row are missing or pins do not stay in place"). Pin `Can't Verify` applies only inside the smallest identified area; outside it the pin is `Wrong` (p118). `Perfect` triggers the precise-location follow-up. How to decide: `references/pin-accuracy.md`.

## Comment Requirements

**`references/comment-examples.md` carries the required form, with a worked example per trigger. Re-read it immediately before writing, not from memory.** The shape is two or three plain sentences, and every item below comes from §1.3.6 (p17) and the examples on p18:

- **User intent.** Open with `The query is …`, naming what the user wants.
- **The demotion and its size**, in the guideline's own form: "Demoted -1 for a few closer real world locations in the Middletown/Anchorage area" (p18). Name a competing result by its name or street.
- **The guideline section** behind any demotion or any data rating that is not `Correct`/`Perfect`, written `(Guideline 5.5)`. §1.3.6: "If the demotion is due to a guideline instruction, note the guideline section you used to make your decision." The skill used to leave this out on purpose; it no longer does, because reviewers judge the rating against that section.
- **Corrections with their source.** When something is wrong, give the correct value and a link that "lead[s] directly to the information". If the link doesn't, say how to get there from it. Model: "Correct street number is: 332 W El Camino Real, Sunnyvale, CA 94087 as found on the official site: https://www.patelco.org/locations/sunnyvale". `Incorrect – Other Issue` requires links in every case.
- **Pins carry coordinates.** Any pin that is not `Perfect` gets the correct location: "Wrong pin: correct location is: 52.368067, 4.895389" (p18). When the pin was hard to determine or could not be verified, add the coordinates and links to the resources used (p119).
- **Closure is stated when it is the reason.** An unexpected `PERMANENT_CLOSURE` demoted by 2 says so; the closure checkbox's comment says what showed the business closed.
- **Long links:** strip tracking parameters first. If the link is still long, the guideline asks for a URL shortener (p17) — the rater makes it. Never trim a link so far that it no longer lands on the evidence.
- **Short, specific, in English** regardless of test locale. Keep personal data out (working practice; the new p17 dropped the PII note).

A relevance demotion on distance or intent carries no source link — nothing is factually wrong — but it still names its section.

Full trigger list in `references/rating-contract.md`.

## Release Survey

Summarised here because it is a hard gate; `references/rating-contract.md` is authoritative.

Release only when a technical or other issue genuinely prevents rating: `Adult Content`, `Technical Issue`, `Not Enough Time Allocated`, `Other`.

Do **not** release because the rating is hard, because the query looks unrelated to maps (rate all results `Bad`), because the query or results are outside your market, because the query returned no results (still answer the navigational question and submit), or because the query is in a foreign language (research or translate it). Poor satellite imagery, clouds or limited zoom are not reasons either (p278). `Technical Issue` also covers 5 consecutive surveys with all results in China or Hong Kong when those aren't your markets (p277).

## Pre-Submission Audit

State each of these in the output before presenting ratings. **If the recon RUN ID and Phase 3 ranking table are not in the output, stop — the task is not ready to submit.**

1. Recon gate run; RUN ID and candidate ranking quoted.
2. Every URL cited in an evidence line was fetched in that run and read.
3. Task type identified and requested dimensions inventoried.
4. Query classified and location intent determined. A query that is only a street or address is implicit; a business or category with a street modifier is not.
5. Navigational question answered exactly once.
6. Every result evaluated independently.
7. Unexpected-language and closure gates checked before any rating; any closure rests on evidence the business stopped operating, not on a 404 or a missing locator entry.
8. Relevance separated from data accuracy.
9. Decided-case lookup done; the matching case named in the evidence line, or "no decided case matches" stated. Checked that no more specific guideline ruling covers the shape.
10. Category fit for a product/service query confirmed from a menu or the next best evidence. A blocked fetch is not a partial fit.
11. Category query: results grouped by significant distance increases, not demoted for anything closer.
12. Exact rating labels used.
13. Every `Good`-or-lower relevance rating carries a demotion checkbox and a comment.
14. Every non-`Correct`/non-`Perfect` data rating carries a comment, and so does every ticked Closed/Does not exist or Unexpected Language box.
15. Every comment states the intent, the demotion size where there is one, and the guideline section `(Guideline X.Y)`.
16. Every pin that isn't `Perfect` has its correct coordinates in the comment; every correction has its source link.
17. Pins rated on the more generous layer, from the full five-level scale; the vector frame requested when the pin was off the rooftop.
18. Missing or unusable evidence disclosed.
19. No rating invented for a hidden or unavailable field.
20. TELUS quality gate passed.

## Output Template

This section defines the **structure**. `references/output-style.md` defines how the prose inside it is written — evidence lines that carry one clause per dimension with the numbers included, the candidate ranking table behind any distance call, and the closing commentary that defends a counterintuitive rating, names the trap, or hands a frame question back to the rater. Read it alongside this template.

The template is **conditional**. Render only what the task actually offered:

- Search Relevance task → omit the Name/Category, Address, and Pin lines entirely.
- A dimension the UI did not request → omit that line.
- `Unexpected language or script` checked → render the issue line and its comment, nothing else.
- `Closed or does not exist` checked → render relevance, then `Data dimensions: gated by closure checkbox` in place of the three data lines, then the comment.
- Pin not rated `Perfect` → omit the precise-location follow-up.
- Result shown with no rating fields → one line saying so; no ratings.

Never render a line with a guess, a dash, or "N/A" where a gate or the UI removed the field. State the gate instead — an omission a reviewer can see is the point.

Two formatting rules make the output usable rather than merely correct:

- **Put every task-facing comment in backticks.** It gets pasted into the rating tool verbatim, so it must be selectable as one block with no surrounding prose.
- **Drop a line entirely when it does not apply.** No `Checkbox: none`, no `Comment: n/a`, no dashes. A result rated `Excellent` with every data rating `Correct`/`Perfect` has no checkbox line and no comment line. If its Closed/Does not exist or Unexpected Language box is ticked, it does get a comment.

**Header, once per task:**

```
**Task Type**: [Search 2.0 / Search Relevance]
**Query**: [the query]
**Query Type**: [address / POI / business / category / product-service / coordinate / emoji / routing / no-maps-intent]
**Locale**: [locale]
**User Location**: [present / missing]
**Viewport**: [fresh / stale / age missing / absent] — [user inside / outside / unknown]
**Location Intent**: [conclusion] — [why]
**Navigational Result?**: [Yes / No] — [why]
**Evidence Limitations**: [none, or what could not be verified]
```

**Then one block per result.** The heading carries the name **and** the address, so a result is identifiable without scrolling back to the task. Field order is fixed: Relevance, Name Accuracy, Address Accuracy, Pin Accuracy, Checkbox, Comment, Evidence. The precise-location follow-up slots in directly after Pin Accuracy on the rare tasks that ask for it.

**Search 2.0, everything clean.** No checkbox line and no comment line, because nothing is demoted and every data rating is `Correct` or `Perfect`:

```
**Result 1: M·A·C — 1544 Travis Blvd, Fairfield**
- Relevance: **Excellent**
- Name Accuracy: **Correct**
- Address Accuracy: **Correct**
- Pin Accuracy: **Perfect**
- Evidence: MAC counter/listing at 1544 Travis Blvd is supported by accessible listings; pin is on the supplied hybrid rooftop view, but exact position inside the shared retail building is not pinned down.
```

**The precise-location follow-up is conditional.** §9.1.1.1 says that after a `Perfect` pin you *may* be required to answer *"Does the available evidence indicate the result's precise location?"*. It does not render on every task. Include the line **only when the task actually presents that question**, and omit it otherwise, exactly as with any other field the UI did not offer. When it is present it is its own bullet, never appended to the Pin line:

```
- Pin Accuracy: **Perfect**
- Precise location evidence?: **No**
```

Answer `Yes` when the evidence pins the exact spot. Answer `No` when the pin is `Perfect` but the evidence doesn't establish the precise spot (p116). Two cases:

- **A shared rooftop.** The rooftop is known but the unit under it is not (§9.2.2).
- **One business across several buildings** — a factory, gas station, apartment complex, brewery. Every primary rooftop is `Perfect`, and it isn't clear which one the result is under (§9.5.1).

**Several occupants sharing one address** is different. If nothing shows which rooftop the result is under, those rooftops are `Can't Verify`, the rest of the parcel is `Approximate`, and outside it is `Wrong` (§9.2.2, p136).

**Search 2.0 with a demotion and a data fault:**

```
**Result 2: 7-Eleven — 836 E Fremont Ave, Sunnyvale**
- Relevance: **Navigational**
- Name Accuracy: **Correct**
- Address Accuracy: **Incorrect** — Street Number
- Pin Accuracy: **Perfect**
- Comment: `The query is for the 7-Eleven on E Fremont Ave in Sunnyvale. Correct street number is: 834 E Fremont Ave, Sunnyvale, CA 94087 as found on the official store page: <official store page URL> (Guideline 7.1.1).`
- Evidence: the result-vs-official pair is the guideline's own p89 example (result 836, official 834). In a real task the link is the official page you opened.

A pin comment follows the same pattern with coordinates — `Wrong pin: correct location is: <lat>, <lng> (Guideline 9.1.4)` — see `references/comment-examples.md`.
```

**Search Relevance task — the three data lines and the follow-up are absent entirely:**

```
**Result 3: M·A·C — 1200 Broadway Plz, Walnut Creek**
- Relevance: **Good**
- Checkbox: **Distance/Prominence issue**
- Comment: `The query is for a MAC Cosmetics location near the user. Demoted -1 because the Fairfield location on Travis Blvd is closer (Guideline 5.4).`
- Evidence: distance user to pin computed at 21.4 km via maps_distance.py; two closer M·A·C locations exist.
```

**When a gate fires, say so instead of rating:**

```
**Result 4: Buffalo Exchange — 1318 14th St NW, Washington DC — status PERMANENT_CLOSURE**
- Result-level issue: **Business/POI is closed or does not exist** — checked
- Relevance: **Acceptable**
- Checkbox: **User Intent issue**
- Data dimensions: gated by the closure checkbox, not rated.
- Comment: `The query is for a vintage store near the user in Washington DC. This result shows PERMANENT_CLOSURE and has closed, while open vintage stores such as Meeps Vintage and Miss Pixie's sit near the user, so it is an unexpected closure demoted by 2 (Guideline 5.19.2). Closure confirmed by local press: <link>.`
- Evidence: the guideline's own p70 example, which allows "Bad or Acceptable (User Intent)". Without a PERMANENT_CLOSURE status the same closed shop would be rated as if open (§4.3.1), with the checkbox still ticked.

**Result 5: ဈေးကွက် — 1875 S Bascom Ave, Campbell**
- Result-level issue: **Result name/title is in unexpected language or script** — checked. No further fields are available.
- Comment: `The query is for a market in Campbell, CA. The result name is in Burmese script, which is not expected for the en_US locale, the query or the result's region (Guideline 4.1).`
```

**Close with:**

```
**Pre-Submission Audit**: [confirm the 20 points]
```

## References

Load these deliberately rather than all at once.

**Always read, every task:**

| Reference | Covers |
|---|---|
| `scripts/maps_recon.py` | The recon gate itself. Run it before rating; quote its RUN ID and ranking table. Task file format in `scripts/task.example.json` |
| `scripts/test_maps_recon.py` | Regression tests for the gate — no network, runs in under a second. **Run after any edit to `maps_recon.py`.** Every case in it is a bug that shipped once |
| `references/decided-cases.md` | Cases the guideline has already ruled on, verbatim. Look the shape up **before** forming a view on relevance, and apply a ruling when the shape truly matches |
| `references/research-workflow.md` | Manual fallback and interpretation — phase detail, the fallback ladder when a source blocks you, how to read a reverse-geocode |
| `references/rating-contract.md` | Every exact label, checkbox, and field-hiding rule. The authority — no label exists unless it appears here |
| `references/user-intent.md` | Query types, explicit vs implicit location, the viewport/user-location decision table, "near me" |

**Read when the situation calls for it:**

| Reference | Read it when |
|---|---|
| `references/query-family-playbook.md` | Always — go straight to the branch matching this query family (Chapters 10–11) |
| `references/comment-examples.md` | Any comment is required — a relevance rating of `Good` or below, or any data rating that is not `Correct` / `Perfect` |
| `references/output-style.md` | Writing the chat response — evidence lines, candidate tables, and the commentary that defends a call, names the trap, or hands a frame question back |
| `references/result-level-issues.md` | Unexpected language applies, or anything about closure or `PERMANENT_CLOSURE` |
| `references/research-evidence.md` | Deciding what proves a rating, or evidence has run out |
| `references/relevance.md` | Working out a relevance demotion — connection types, prominence, distance, viewport, rural areas, transit, parking, service-level mismatch |
| `references/name-category-accuracy.md` | Name/Category is requested — name sources, misspelling severity, location modifiers, category rules |
| `references/address-accuracy.md` | Address is requested — components, result-type expectations, features without addresses |
| `references/us-address-verification.md` | **Any US address rating.** The USPS gate, city/postal/cardinal/street-type rules, DPV and ZIP+4, the two validation flowcharts, and the Utah/Queens/Milwaukee/County addressing systems |
| `references/unsupported-locales.md` | The task country has no guideline of its own — address format discovery, diacritics, cadastral maps for pins, prominence in an unfamiliar market |
| `references/pin-accuracy.md` | Pin is requested — rooftops, property boundaries, campus, entrance polygons, transit, parking, shared spaces |
| `references/calibration-examples.md` | Only when a call is genuinely borderline and you want a worked case to check against |

**Tool:** `../tools/maps_distance.py` computes straight-line distance between coordinates. It informs a rating; it never decides one.

Full extracted source for lookups: `TELUS-TASKS/maps-requal-extracted/text.md` (watermark-free, one `## Page N` per PDF page). It is a search aid — a rendered PDF page always outranks it. Render a page with `pdftoppm -r 80 -png -f N -l N "TELUS-TASKS/Map Search Requalification /Maps Search Evaluation Guidelines.pdf" <out-prefix>`.
