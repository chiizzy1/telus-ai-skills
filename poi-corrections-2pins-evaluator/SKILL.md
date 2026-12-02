---
name: poi-corrections-2pins-evaluator
description: Evaluate TELUS "POI with Corrections (2 pins)" tasks. Use when a POI listing shows two pins (Pin 1 red, Pin 2 blue) on a Hybrid map; when POI Eligibility offers Eligible POI / Not a POI / Can't Verify, POI State offers "Active or Temporarily Closed", or POI Type offers "Conventional, Seasonal or Service Area / Home Based / Mobile"; when the category is a dotted ID such as industry.cargo with an "all categories" link; when Hours, Phone or URL offer "Not Provided"; or when the page header says "Project is updated in accordance to new guidelines - March 2026". NOT "POI with Correction - EV" (an EV charger listing with an EV Table), which has its own skill.
---

# TELUS POI with Corrections (2 pins)

## What this task is

A variant of POI Evaluation, built on `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`.
Every rule for judging a field comes from that PDF, and the base skill holds those
rules: **read `../poi-evaluation-evaluator/SKILL.md` first**, including
`references/corrections.md`. This skill covers only what the variant changes:

1. Eligibility is `Eligible POI`. State and type are each asked in two steps, and
   there is no Address question.
2. There are **two pins**, and each one is rated on its own.
3. Hours, Phone and URL use `Not Provided` instead of `OK Without` and `Missing`.
4. Absent values must be corrected too, not only wrong ones.

When this skill and the base skill disagree, this skill wins. When this skill says
nothing, the base skill applies.

## File locations

- Task sheet: `TELUS-TASKS/POI with Corrections (2 pins)/POI with Corrections (2 pins).md`.
- Base guideline: `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`. The task header
  says *March 2026* and the workspace copy is *July 2026*. Use the workspace copy, and
  say so if a rule looks different between the two.
- US country guidelines: `TELUS-TASKS/Country Specific Guidelines- en_US.pdf`
  (text in `TELUS-TASKS/country-specific-extracted/en_US.txt`). They cover addresses
  only, and are already distilled in
  `../maps-search-evaluator/references/us-address-verification.md`. This project has
  no Address question, so use them only to confirm the address exists (USPS) before
  placing a pin.
- Transcription format: `TELUS-TASKS/task-templates/poi-corrections-2-pins.md`. You
  fill it from the screenshots; the user never does. The live
  task is `TELUS-TASKS/task.md`.

## What the interface looks like

The **left side** is a Hybrid map with a red Pin 1 and a blue Pin 2, a toolbar at the
top right (pin drop, ruler, flag, binoculars), and a readout at the bottom left such
as `37.895642,-121.667754 : 17.29`. That readout is latitude, longitude, then **zoom**.

Below the map, the listing appears in this order:

```text
Name · Address · Phone · URL · Hours · Category · Category List: all categories
Pin 1 red (Lat/Long) · Pin 2 blue (Lat/Long)
```

The **right side** shows the questions one at a time, starting with POI Eligibility.

How to read the listing:

- **Hours shown as an empty bullet** means no hours in the source data, so it's
  `Not Provided`.
- **The category is a dotted ID** such as `industry.cargo`, not an arrow path. The
  "all categories" link opens the reference list in the same form. Take any category
  correction from that list.
- **Listed pins vary in precision and spacing.** For example, `37.896626, -121.666294`
  and `37.8968069, -121.6662681`. That's the source data, not a rating issue. Only
  *your* corrections must have exactly six decimals.
- **The address isn't rated here**, but it anchors the research and the pin
  placement. It may give a county where the city should be, as in
  `24661 Marsh Creek Rd Contra Costa County California 94513 US`. Search on the street
  number and ZIP code, not the county.
- **The map readout follows the selected pin.** With Pin 1 active it reads
  `37.896626,-121.666294 : 19`, which is Pin 1 plus the zoom level.

## Input: screenshots only

The user sends **screenshots of the task** and nothing else. Don't ask them to fill
in a template or type the listing out. Read everything off the images yourself: the
listing under the map, both pins, the map imagery, and the dropdowns on the right.

1. **Transcribe** the listing into the template's format and save it as
   `TELUS-TASKS/url_content/poi2-<name>.md`. Never overwrite `TELUS-TASKS/task.md`.
   Copy values exactly as shown. Write `missing` for a pin that isn't listed and
   `not provided` for a blank Phone, URL or Hours (an empty bullet).
2. **The URL is cut off** with "…" in the screenshot. The domain and path are usually
   enough to rate it, for example a registry such as `safer.fmcsa.dot.gov` is
   `Incorrect` whatever the query string says. Ask for the full link only if the
   rating depends on the part that's hidden.
3. **Run the recon** on that file (below), then research and rate.
4. **Answer with the paste-ready result** described under Output, including the
   Comments text.

## Mandatory recon gate

```bash
python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/two_pin_recon.py TELUS-TASKS/url_content/poi2-<name>.md
```

The script runs the base recon's own phases. It accepts one or both pins missing,
checks each pin against the claimed address, and measures the two pins against each
other. It rewrites base flags that mention options this variant doesn't offer. Its
forward geocode is **only a hint about where to look**: §7.10.1 bars using
coordinates from outside the rating tool. Read `recon.md`. The base skill's "four
rules the script cannot enforce" still apply.

## Questions and options

The flow below was confirmed from the live interface on 2026-10-05. A question marked
`*` is required. Answer only what appears on screen.

| # | Question | Options | Appears when |
|---|---|---|---|
| 1 | **POI Eligibility** | Eligible POI · Not a POI · Can't Verify | Always |
| 2 | **POI State** | Active or Temporarily Closed · Permanently Closed · Can't Verify | Eligible POI |
| 3 | **POI Business Status** | Active · Temporarily Closed | State = Active or Temporarily Closed |
| 4 | **POI Type** | Conventional, Seasonal or Service Area · Home Based · Mobile | After Business Status |
| 4a | **POI Type Conventional Seasonal or Service Area** | Conventional · Seasonal · Service Area | Type = the first option |
| 5 | **Name \*** | Correct · Partially Correct · Incorrect | Always |
| 6 | **URL \*** | Present: Correct · Incorrect · Partially Correct. **No Can't Verify**. Incorrect opens **URL Correction** + **Web page type** (Official Website / Official Social) | Always |
| 7 | **Phone \*** | Present: Correct · Incorrect · Can't Verify. Incorrect opens **Phone Correction**; Can't Verify opens nothing, so the comment carries it | Always |
| 8 | **Hours \*** | Present: Correct · Incorrect · Can't Verify. Absent: **Not Provided** only, plus an **Hours Correction** text box | Not when Temporarily Closed (base rule) |
| 9 | **Category \*** | Present: Correct · Approximate · Incorrect | Always |
| 10 | **Pin 1 \***, **Pin 2 \*** | Perfect · Approximate · Next Door · Wrong · Can't Verify; `Missing` when no pin is listed | Conventional / Seasonal / Service Area. **Not shown for Mobile** |
| 11 | **Comments** | Free text, optional | Always, at the end |

**No Address question appears.** The listing shows the address, but this project
doesn't rate it. Use it for research and pin placement only.

**Absent values.** When the listing has no value for a question, the only option is
`Missing` (pins, category) or `Not Provided` (hours, phone, URL). The rating records
what the source data lacks. The correction box records what the business really has.

**These dropdowns are the complete option sets.** Don't look for others.

**Every box that appears must be filled. Nothing is left empty.**

- **URL Correction:** the official URL. If the POI has no official website and no
  claimed social page updated within a year, enter `NA`. Then answer **Web page
  type** (Official Website / Official Social) for the URL you entered.
- **Phone:** if the number can't be confirmed from an official source, rate
  `Can't Verify`. That opens no box. If it's wrong, rate `Incorrect` and fill
  **Phone Correction** in E.164.
- **Hours Correction**, which appears with `Not Provided`: the official hours on a
  single line, or `NA` if none exist.
- Any other correction box: the right value in the format from
  `references/corrections-format.md`, or `NA` when research finds nothing.

### Eligibility, State and Type

- **Eligible POI** means the POI is any valid type: Conventional, Seasonal, Service
  Area, Home Based or **Mobile**. Apply the base `validity.md` tests. Anything that
  is `Not a POI` under the base rules is `Not a POI` here. Eligibility `Not a POI` or
  `Can't Verify` ends the task.
- **State** has two steps. "Active or Temporarily Closed" keeps the task going, then
  **Business Status** picks between them, using the base §3.2 closure procedure.
  `Permanently Closed` or `Can't Verify` ends the task.
- **Mobile** (§3.1) is a POI with no consistent location that moves to find
  customers, such as a roaming food truck, ice cream truck or grooming van. It is
  never `Not a POI`. One parked permanently is Conventional. Choosing Mobile removes
  both pin questions.
- **Seasonal** is rated on the rating date. Open today → Business Status `Active`;
  inside its regular shutdown → `Temporarily Closed`.

**Businesses run from a residence**, such as trucking, contracting or landscaping
companies registered at a home address, are the common hard case. Check the property
in the tool's imagery and street view (the binoculars):

| What research shows | Answer |
|---|---|
| Street-facing signage at the residence | Eligible POI → Home Based |
| No signage; the business goes to its customers (homes, farms, venues, job sites) | Eligible POI → Service Area. The PDF's eligibility summary table defines Service Area as "variable location types — commercial, warehouse, or home" where the "business goes to the customer". Its appendix rates a caterer that "delivers to event venues, no walk-ins" as Service Area |
| A trucking or haulage firm registered at a home, no signage, picking up loads at shippers' sites | Service Area, by the same row. Confirm it's active with FMCSA SAFER |
| No signage; customers don't visit and the business doesn't go to them either (virtual-only, a mailing address, a residence with no business) | `Not a POI` (§3.1: private residences with no signage, virtual-only listings) |

### Two pins

Shown for Conventional, Seasonal and Service Area. **Gone for Mobile.**

**Rate Pin 2 by exactly the rules for Pin 1**, using the base `references/pin.md`.

- Rate each pin against the POI, **never against the other pin**. If the two agree,
  that doesn't make either one right.
- **`Missing`** → enter coordinates. **`Approximate`, `Next Door` and `Wrong`** → enter
  a correction as well (§7.10). Put it at the rooftop centre for one building, the
  parcel centre for several buildings, or the feature centre for an AOI.
- Get the coordinates **only from the tool's Pin Drop** place card: six decimals,
  pasted as shown. Never use the bottom-left readout with its `: zoom` suffix, and
  never a geocoder or online map. An agent can't click the map. Describe where to drop
  the pin using landmarks in the screenshot, and have the user paste back the place
  card value.
- Both pins correct: rate both `Perfect`. Both missing: rate both `Missing` and enter
  coordinates for both. Using the same coordinates in both fields is fine.

### Hours, Phone, URL

| Listing has a value | Listing has no value |
|---|---|
| Rate it with the base rules (§8, §4, §10) | Rate **`Not Provided`** |
| Correction: the right value, in the base §4.4 / §8.3 / §10.7 format | Search for the real value and enter it. **If none exists, enter `NA`** |

- `Not Provided` isn't a research finding. `NA` in the correction field **is** one.
  Write it only after the search comes back empty.
- **Hours come only from the official website or official social page** (§10.1.1). If
  hours exist only on Google or Yelp, enter `NA`.
- **Unattended POIs** (transit stops, bike racks): no URL listed is `Not Provided`,
  and the correction is `NA` even if a website exists (base §4.1 note, p39). A listed
  URL that can't be confirmed would be `Can't Verify` in the base task; this variant
  has no such option, so rate on the evidence you have and explain in the comment.
  EV chargers are **not** unattended for URL purposes: their URL is mandatory (p43).
- **URL without `Can't Verify`:** for a 503 or a maintenance page, judge whether the
  URL is the right official page from other evidence. Then rate Correct, Partially
  Correct or Incorrect, and note the downtime in the comment.
- **Registry and directory URLs are never the POI's URL** (§4.3). FMCSA SAFER, state
  business registries, Yellow Pages and similar can *verify* name, address, phone and
  status, but a listing whose URL points at one is `Incorrect`. The correction is the
  official site or a claimed social page updated within a year. If neither exists,
  enter `NA`.

## Corrections

The base `references/corrections.md` has the formats from the PDF (names in lower
case, E.164, six-decimal pins, URL rules). `references/corrections-format.md` has the
variant's changes. **Hours Correction is one text box**, so use the task sheet's
single-line format, `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00` (checker kind `hours`).
The base §10.7 per-day format doesn't apply here.

Check every string before handing it over:

```bash
python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/check_correction.py <phone|pin|url|name|hours|hours-day> "<value>"
```

## Comments

The base `references/comments.md` applies. A correction box doesn't replace the
comment: the box holds the value, and the comment says where it came from.

## Output

One block the user can follow top to bottom while clicking through the form:

```text
POI Eligibility: Eligible POI
POI State: Active or Temporarily Closed
POI Business Status: Active
POI Type: Conventional, Seasonal or Service Area → Conventional
Name: Correct
URL: Incorrect
  URL Correction: NA
  Web page type: Official Website
Phone: Correct
Hours: Not Provided
  Hours Correction: NA
Category: Correct
Pin 1: Approximate
  (drop the corrected pin on <landmark in the screenshot>)
Pin 2: Perfect
Comments: <two or three plain sentences, ready to paste>
```

Show only the questions the chosen answers will make appear. Put a one-line reason
under any rating that isn't Correct or Perfect. The comment follows the base
`references/comments.md`: what the listing claims, what the official source shows,
the corrected values, and the source URLs.

## Before you submit — audit

Run the base skill's audit first. Then:

1. Did the recon run on the **2-pin** questionnaire, and did you read `recon.md`?
2. Did you answer only the questions the interface showed?
3. Eligibility: for a home address, did you check signage in imagery or street view?
   For a Mobile POI, did you choose Type `Mobile`, not `Not a POI`?
3a. State: did you answer Business Status (Active or Temporarily Closed) as well?
4. Was each pin rated on its own, not against the other pin?
5. Does every pin rated Missing, Approximate, Next Door or Wrong have a Pin Drop
   correction with six decimals and no zoom suffix?
6. Did every absent Hours, Phone or URL get `Not Provided`?
7. Did every `Not Provided` get a researched value, or `NA` only after a real search?
8. Is a registry or directory URL rated `Incorrect`?
9. Did hours corrections come only from the official site or official social page,
   and in the format the boxes on screen call for?
10. Did every correction pass `check_correction.py`?
11. If the interface offered an option this file doesn't list, stop and tell the user.
