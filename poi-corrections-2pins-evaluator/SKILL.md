---
name: poi-corrections-2pins-evaluator
description: Evaluate TELUS "POI with Corrections (2 pins)" tasks. Use when a POI listing shows two pins (Pin 1 red, Pin 2 blue); when Eligibility is a single "Eligible" answer followed by a POI Type question (Conventional POI, Seasonal, Home Based, Service Area); when Hours, Phone or URL offer "Not Provided" instead of OK Without and Missing; or when the task asks for corrections in E.164, "latitude,longitude", or "Mo-Fr 09:00-17:00" hours format.
---

# TELUS POI with Corrections (2 pins)

## What this task is

A variant of POI Evaluation. The rules for judging each field are the base rules, and
the base skill holds them: **read `../poi-evaluation-evaluator/SKILL.md` and its
references first.** This skill covers only what the variant changes:

1. Eligibility is answered `Eligible`, and the POI type moves to a later question.
2. There are **two pins**, and each one is rated on its own.
3. Hours, Phone and URL have a **different option set**. `OK Without` and `Missing`
   are gone, and `Not Provided` takes their place.
4. Absent values are **corrected**, in formats that are strictly specified.

When this skill and the base skill disagree, this skill wins, because it is the
task-specific instruction. When this skill is silent, the base skill applies.

## File locations

- Task guideline: `TELUS-TASKS/POI with Corrections (2 pins)/POI with Corrections (2 pins).md`.
- Base guideline: `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`. The task guideline
  cites the **March 2026** edition, and the workspace copy is **July 2026**. Use the
  workspace copy, and if a rule seems to have changed between the two, say so.
- Blank template: `TELUS-TASKS/task-templates/poi-corrections-2-pins.md`. The live
  task is `TELUS-TASKS/task.md`.

## Mandatory recon gate

```bash
python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/two_pin_recon.py TELUS-TASKS/task.md
```

It runs the base recon's own phases with the variant's changes. It accepts one or
both pins missing, checks each present pin against the claimed address, measures the
pins against each other, and forward-geocodes the address as a starting point for a
missing pin. It rewrites base flags that mention options this variant does not offer.
It refuses to run on the single-pin questionnaire. Read `recon.md`, not just the
summary line. The four "rules the script cannot enforce" in the base skill still apply.

## Questions and options

Answer only the questions the interface shows. Some projects drop Hours, Phone, URL
or one of the pins entirely. That is expected, so don't flag it.

| Question | Options | What changed from base |
|---|---|---|
| **POI Eligibility** | `Eligible` for Conventional, Seasonal, Home Based or Service Area | Single answer; the type comes later |
| **POI State** | Active · Temporarily Closed · Permanently Closed · Can't Verify | Unchanged |
| **POI Type** | Conventional POI · Seasonal · Home Based · Service Area | Appears only after State = Active or Temporarily Closed |
| **Name, Address** | Base options | Unchanged |
| **Pin 1 (red), Pin 2 (blue)** | Present: Perfect · Approximate · Next Door · Wrong · Can't Verify. Absent: **Missing** | Two pins; `Missing` added |
| **Phone** | Present: Correct · Incorrect · Can't Verify. Absent: **Not Provided** | `OK Without` and `Missing` removed |
| **URL** | Present: Correct · **Partially Correct** · Incorrect. Absent: **Not Provided** | **No `Can't Verify`**; `OK Without` and `Missing` removed |
| **Category** | Present: base options. Absent: **Missing** | Correction required when Missing |
| **Hours** | Present: Correct · Incorrect · Can't Verify. Absent: **Not Provided** | `OK Without` and `Missing` removed |

The rule behind every "absent" row: **if a question exists but the listing has no
value for it, the only option is `Missing` or `Not Provided`.** It doesn't matter
whether the business really has a phone. The rating records that the source data has
none, and **the correction field records what the business really has.**

### Eligibility

Rate `Eligible` when the POI is one of the four eligible types, using the base
skill's `validity.md` tests: Home Based needs street-facing signage, Service Area
travels to the customer. A base `Not a POI` case is not eligible here either.

**Mobile is not among the four eligible types.** The variant lists only Conventional,
Seasonal, Home Based and Service Area. So a food truck with no fixed site cannot be
rated `Eligible`. Pick whichever non-eligible option the interface offers, and write
a comment saying the POI is Mobile. This is an inference from the list, not a rule
the guideline states. If a reviewer contradicts it, update this paragraph.

Note the guideline's own typo: "Convectional POI" means **Conventional POI**.

### Two pins

**Rate Pin 2 by exactly the rules for Pin 1**, which are the base skill's
`references/pin.md`. That means the same five bands, the same boundary tests, the
same more-generous-layer rule and the same `Perfect` follow-up if it appears.

- **Each pin is rated against the POI, never against the other pin.** Two pins 60 m
  apart can both be `Approximate` on a large parcel, or one can be `Perfect` and the
  other `Wrong`. If they agree with each other, that doesn't mean either one is right.
- **A missing pin is `Missing`, and you enter the correct coordinates.** Locate the
  rooftop from imagery and the official address. The recon's forward geocode lands on
  the street or the parcel centroid, so move it onto the building first.
- **Both missing:** rate both `Missing` and enter coordinates for both. For a
  single-rooftop POI, the same coordinates in both fields are fine.
- **A present pin rated anything but `Perfect`:** give corrected coordinates in the
  comment, as the base skill requires, and in the correction box if one is shown.

### Hours, Phone, URL

| Listing has a value | Listing has no value |
|---|---|
| Rate it with the base rules (§8, §4, §10) | Rate **`Not Provided`** |
| Correction box, if shown: the right value when `Incorrect` | Search for the real value and enter it. **If none exists, enter `NA`** |

- `Not Provided` is not a research finding. `NA` in the correction field **is** one.
  Don't write `NA` until the search for an official site, phone or hours has come
  back empty.
- **Hours corrections follow the base sourcing rule:** use only the official website
  or official social page (§10.1.1). If hours exist only on Google or Yelp, enter
  `NA`, because barred sources cannot supply the correction either.
- **URL without `Can't Verify`.** On a 503 or maintenance page, the base skill's
  answer isn't available. Decide whether the URL is the right official page from
  other evidence, such as the official social page linking to it, an archived copy,
  or the domain in official listings. Then rate `Correct`, `Partially Correct` or
  `Incorrect`, and note the downtime in the comment.
- `Partially Correct` on URL keeps its base meaning. It's the parent homepage when a
  location-specific page exists.

## Corrections

Formats are strict and a reviewer checks them. The full rules, the guideline's own
mistakes and worked examples are in `references/corrections-format.md`. Check every
phone, pin and hours string before you hand it over:

```bash
python3 telus-ai-skills/poi-corrections-2pins-evaluator/scripts/check_correction.py hours "Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00"
```

| Field | Format | Example |
|---|---|---|
| Phone | E.164 | `+31206241769` |
| Pin 1, Pin 2 | `latitude,longitude`, decimal, no space | `52.358834,4.893867` |
| Hours | `day_range time_range; ...`, two-letter days, 24-hour clock | `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00` |
| Category | A category from the Category Reference List | `dining ➡ restaurant ➡ asian cuisine ➡ ramen restaurant` |
| Anything not found | `NA` | `NA` |

Other correction fields have no format rule.

## Comments

The base skill's `references/comments.md` applies unchanged. Write a comment for every
contradiction and every `Can't Verify`, give the research URLs, and cite the rule
when the rating turns on a guideline intricacy. A correction box doesn't replace the
comment: the box holds the value, and the comment says where it came from.

## Output

Give the answers in interface order, as a list the user can tick through. For each
question, give the rating; the correction string in a code span, if there is one;
and one line of evidence. Then add the comment, ready to paste.

## Before you submit — audit

Run the base skill's audit first. Then:

1. Did the recon run on the **2-pin** questionnaire, and did you read `recon.md`?
2. Did you answer only the questions the interface showed?
3. Eligibility: is the POI one of the four eligible types? Did you treat Mobile as
   not eligible and comment on it?
4. Was each pin rated against the POI on its own, not against the other pin?
5. Does every `Missing` pin have coordinates entered, moved onto the rooftop?
6. Did every absent Hours, Phone or URL get `Not Provided`, never `OK Without` or
   `Missing`?
7. Did every `Not Provided` get a researched value, or `NA` only after a real search?
8. Did hours corrections come only from the official site or official social page?
9. Did a down URL get rated on identity rather than `Can't Verify`, which isn't
   offered?
10. Did every phone, pin and hours string pass `check_correction.py`?
11. Was Category `Missing` given a correction from the reference list?
12. If the interface offered an option this file doesn't list, stop and tell the user.
    The project may be a different variant.
