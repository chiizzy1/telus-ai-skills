# Corrections in the 2-pin variant

The base formats come from the PDF and live in
`../../poi-evaluation-evaluator/references/corrections.md`. Read that first. This file
covers only what the variant changes. Check every string with
`scripts/check_correction.py`.

## When a correction is required

The variant adds the absent-value cases to the base triggers.

| Rating | Correction |
|---|---|
| Pin 1 or Pin 2: `Missing`, `Approximate`, `Next Door`, `Wrong` | Coordinates from the Pin Drop place card |
| Category: `Missing`, `Approximate`, `Incorrect` | An ID from the "all categories" list |
| Hours, Phone or URL: `Not Provided` | The researched value, or `NA` |
| Name `Partially Correct`/`Incorrect` · Phone `Incorrect` · URL `Partially Correct`/`Incorrect` · Hours `Incorrect` | The right value, in the base format |

## Pins

The task sheet's format, `latitude,longitude` (`52.358834,4.893867`), matches what
the tool's map shows. Two rules from §7.10.1 apply on top of it:

- **Exactly six decimals.** `check_correction.py pin` rejects any other number.
- **Pin Drop only.** The bottom-left readout (`37.895642,-121.667754 : 17.29`) ends
  with the **zoom level**. Never paste `: 17.29`. The checker rejects any value
  containing `:`.

## Phone

E.164, as in base §8.3. The task sheet's example `+31206241769` and the PDF's table
agree. Use one number only, with no extension.

## URL

Base §4.4: begin with `http(s)://`, no tracking parameters, no shorteners. Use `NA`
when the POI has no official site and no claimed social page updated within a year.
If a **Website Type** dropdown follows, answer `Official Website` or
`Official Social`.

## Category

The variant shows category IDs in dotted form (`industry.cargo`). Pick the best fit
from the "all categories" list, read its description, and enter it **in the form the
list or dropdown uses**. Don't convert it to the PDF's arrow paths.

## Hours: single line

The interface shows **one "Hours Correction" text box** (confirmed 2026-10-05), so the
task sheet's single-line format applies. Check it with `check_correction.py hours`.
The base §10.7 per-day format (`hours-day`) is for ordinary POI Evaluation tasks.

### Single-line format (task sheet)

- Days are `Mo Tu We Th Fr Sa Su`. A range uses a hyphen (`Mo-Fr`). If days aren't
  consecutive, give each its own block. Each day appears in **one block only**.
- Times are `HH:MM-HH:MM` on a 24-hour clock. Several ranges on the same days go in
  one block, separated by a comma and a space: `Mo-We 08:00-12:00, 14:00-17:00`.
- Blocks are separated by `; `. Leave closed days out. `24/7` stands alone. Open 24
  hours on certain days is `Sa-Su 00:00-24:00`.
- **Past midnight:** `Fr 18:00-02:00`. §10.7 confirms this form (`11:00-03:00`).
- **Two typos in the task sheet's own example; don't copy them:** `Fri` (write `Fr`)
  and `08:00- 12:00` (no space inside a range).
- §10.7's words `sunset`, `late` and `other` aren't defined for this format. Use them
  only when nothing else fits, and explain in the comment.

| Official site says | Single line |
|---|---|
| Mon–Fri 9am–9pm, Sat–Sun 10am–5pm | `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00` |
| Tue–Sat 11:30–14:30 and 17:30–22:00 | `Tu-Sa 11:30-14:30, 17:30-22:00` |
| Mon, Wed, Fri 9–5 | `Mo 09:00-17:00; We 09:00-17:00; Fr 09:00-17:00` |
| Mon–Thu 9–5, Fri 9–5 and 6–8pm | `Mo-Th 09:00-17:00; Fr 09:00-17:00, 18:00-20:00` |
| Open 24 hours | `24/7` |
| Only on Google, nothing official | `NA` |
