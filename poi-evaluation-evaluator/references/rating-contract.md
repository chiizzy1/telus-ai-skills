# Rating Contract

The exact option set for every question, transcribed from the rendered guideline
(October 2026 PDF; page numbers cited). This file is the wrong-rubric detector.

> **If the task UI offers an option that is not in this file, you are not on a POI
> Evaluation task.** Stop and get the right guideline. Noticing the anomaly is not
> enough. Explaining it away is the failure. And hedging is not enough either — a
> confidence estimate does not substitute for the governing document.

**Country Specific Guidelines** (§1.5.1, p7) sit on the Guidelines tab of each task page.
Review them for the locale you are rating, *"as these may take precedence over some of
the policies outlined in this POI Evaluation Guidelines document"*. They can cover
research resources, Name (including special characters), Address (required components
and formatting) and category-specific policies.

## Flow (p12)

- Eligibility `Not a POI` or `Can't Verify` → the survey ends.
- Eligibility `Home Based` or `Mobile` → Address and Pin are not rated.
- State `Permanently Closed` or `Can't Verify` → the survey ends.
- State `Temporarily Closed` → Hours is not rated.

*"POI Evaluation surveys may include some, or all, of the Rating Questions and Rating
Options described in this document."* (p12)

## Alternate Values (§1.6.3.1, p13)

Some components carry alternate values, such as slightly different versions of the name
or category, grouped by component in the survey. *"Any data provided as an alternate
value should be rated against ground truth, based on the best available research
evidence, and independently from any other alternate value."* Do not let one alternate's
rating carry over to another.

## Dynamic rating options (§1.6.3.2, p13)

Options depend on whether the listing has data for the field. *"Some rating questions
may also include, Partially Correct, Wrong, or other minor changes in rating options."*

| Question | Data available | Data not available |
|---|---|---|
| **URL** | `Correct` · `Partially Correct` · `Incorrect` · `Can't Verify` | `OK Without` · `Missing` · `Can't Verify` |
| **Address** | `Correct` · `Correct - Formatting Issue` · `Incorrect` · `Can't Verify` | `OK Without` · `Missing` · `Can't Verify` |
| **Phone** | `Correct` · `Incorrect` · `Can't Verify` | `OK Without` · `Missing` · `Can't Verify` |
| **Hours** | `Correct` · `Incorrect` · `Can't Verify` | `OK Without` · `Missing` · `Can't Verify` |

If you were offered `Correct` you were shown data; if you were offered `Missing` you
were not. Do not reach for a band the interface did not present.

## 1 · Eligibility (§3.1.1, p22–25)

`Conventional POI` · `Seasonal` · `Home Based` · `Service Area` · `Mobile` · `Not a POI` ·
`Can't Verify`

`Not a POI` and `Can't Verify` end the task. `Can't Verify` is for an entity that cannot
be verified at all from insufficient, outdated or unreliable information.

## 2 · State (§3.2.1, p30)

`Active` · `Temporarily Closed` · `Permanently Closed` · `Can't Verify`

`Permanently Closed` and `Can't Verify` end the task. `Temporarily Closed` removes the
Hours question.

## 3 · URL (§4.1, p38)

`Correct` · `Partially Correct` · `OK Without` · `Missing` · `Incorrect` · `Can't Verify`

## 4 · Name (§5.1)

`Correct` · `Partially Correct` · `Incorrect`

**No `Can't Verify`.** On `Partially Correct` or `Incorrect`, tick every applicable
reason (checkbox list as shown in the p12 and p14 screenshots): Acronym/Abbreviation ·
Article · Capitalization · Misspelling · Punctuation · Synonyms · Missing Words · Extra
Words · Category as Name · Service-Level Mismatch · Location Modifier · Holding
Name/Corporate Structure · Diacritic/Special Character · Language/Script Issue · Market
Specific Issue · Other. A Name Correction text box also appears (p14).

## 5 · Address (§6.1)

`Correct` · `Correct - Formatting Issue` · `Incorrect` · `OK Without` · `Missing` ·
`Can't Verify`

On `Incorrect`, tick every item that influenced the rating (p12, p14): Street Number ·
Unit/Apt · Street Name · Sub-Locality · Locality · Region/State · Postal Code · Country ·
Language/Script Issue · Market Specific Issue · Other.

## 6 · Pin (§7.1)

`Perfect` · `Approximate` · `Next Door` · `Wrong` · `Can't Verify`

`Perfect` triggers: *Does the available evidence indicate the POI's precise location?*
→ `Yes` · `No` (p15).

## 7 · Phone (§8.1)

`Correct` · `OK Without` · `Missing` · `Incorrect` · `Can't Verify`

## 8 · Category (§9.1)

`Correct` · `Approximate` · `Missing` · `Incorrect`

**No `Can't Verify`.** `Approximate` is real — it is the band for a category that
accurately represents the POI but is overly broad or only a partial fit, where the
reference list contains something more relevant.

## 9 · Hours (§10.1)

Dynamic, as in the table above.

## Corrections you may be asked for (§1.6.3.3, p14–15)

| Trigger | Field |
|---|---|
| URL `Partially Correct`, `Incorrect`, `Missing` | The official URL, then Website Type: `Official Website` · `Official Social` (p15). `NA` for an `Incorrect` URL when the POI has no official webpages (p40) |
| Name `Partially Correct`, `Incorrect` | The official name |
| Address `Correct - Formatting Issue`, `Incorrect` | The correct address (p14). Not opened by `Missing` |
| Pin `Approximate`, `Next Door`, `Wrong` | Corrected latitude/longitude (p15, p134). Not opened by `Can't Verify` |
| Phone `Incorrect`, `Missing` | The correct number |
| Category `Approximate`, `Incorrect`, `Missing` | The best-fit category from the drop-down (p15) |
| Hours `Incorrect`, `Missing` | The correct weekly hours |

### Hours evidence (§10.8, p188–190)

*"If the Hours were rated Correct, Incorrect, or Missing, you will be asked to provide
the official source that you used to verify the POI's hours."* That means **`Correct`
too**, not only the demotions. Provide:

1. **URL Evidence** — the full URL of the official page (no shorteners), starting
   `https://` or `http://` (p188).
2. **Website Type (Hours)** — `Official Website` · `Official Social` (p189).
3. **Screenshot Evidence** — from the same URL; showing the hours (annotate which set if
   several are shown) and the POI's identity; no personal browser details; saved as an
   image file such as .jpg or .png, not pasted from the clipboard (p190).

Only an official website or official social page is acceptable evidence (p188).
