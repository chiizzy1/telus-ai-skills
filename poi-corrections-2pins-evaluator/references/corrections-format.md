# Correction formats

Copied from the task guideline, with the guideline's own slips corrected. Run
`scripts/check_correction.py <phone|pin|hours> "<value>"` on every string.

## When a correction is required

| Rating | Correction |
|---|---|
| Pin 1 or Pin 2 `Missing` | Required: coordinates |
| Category `Missing` | Required: a category from the reference list |
| Hours, Phone or URL `Not Provided` | Required: the researched value, or `NA` if none exists |
| Any rating where the interface shows a correction box | Fill it with the right value in the format below |

## Phone — E.164

`+` then the country code, then the national number with **no trunk prefix, spaces,
dashes or brackets**.

| Source shows | Enter |
|---|---|
| 020 624 1769 (Netherlands) | `+31206241769` |
| (415) 555-0123 (US) | `+14155550123` |
| 020 7946 0958 (UK) | `+442079460958` |
| +49 (0)30 1234567 (Germany) | `+49301234567` |

The national trunk `0` is dropped once the country code is added. That includes the
`(0)` some European numbers print.

## Pins — `latitude,longitude`

Decimal degrees, latitude first, comma, **no space**: `52.358834,4.893867`.

- Use 6 decimal places. Five is about 1 m, four is about 11 m, which is a whole
  building.
- Latitude is -90..90. A value like `121.99,37.35` has the two numbers swapped.
- The comment style in the base skill (`Correct pin: 37.353150, -121.997281`, with a
  space) is for comments. **The correction field takes the strict form with no space.**

## Hours

```
day_range time_range[, time_range]; day_range time_range; ...
```

- **Days:** `Mo Tu We Th Fr Sa Su`. Two letters, capital then lowercase.
- **day_range:** one day (`Fr`), or two days joined by a hyphen covering every day
  between them (`Mo-Fr`).
- **time_range:** `HH:MM-HH:MM`, 24-hour, two-digit hour `00`–`24`, no spaces
  inside it.
- **Several time ranges on the same days:** separate them with a comma and one space
  (`08:00-12:00, 14:00-17:00`).
- **Blocks:** separated by `; `.
- **Closed days:** leave them out. An omitted day reads as closed.
- **Open around the clock every day:** `24/7`, on its own.
- **Open around the clock on some days:** `00:00-24:00` (`Sa-Su 00:00-24:00`).

### Days that aren't consecutive

The guideline says individual days are "separated by semicolons". In practice, that
means each one is its own block. Don't comma-list days.

| Wanted | Write | Not |
|---|---|---|
| Mon, Wed, Fri 9–5 | `Mo 09:00-17:00; We 09:00-17:00; Fr 09:00-17:00` | `Mo,We,Fr 09:00-17:00` |
| Mon–Wed and Fri, split shift | `Mo-We 08:00-12:00, 14:00-17:00; Fr 08:00-12:00, 14:00-17:00` | |

**Each day goes in one block only.** If Friday has an extra evening slot, give Friday
its own block with both ranges: `Mo-Th 09:00-17:00; Fr 09:00-17:00, 18:00-20:00`.

### Slips in the guideline's own examples, which you shouldn't copy

- `Fri 08:00-12:00`: three letters. Write `Fr`.
- `08:00- 12:00` and `14:00- 17:00`: stray spaces. Write `08:00-12:00`.

### Not covered by the guideline

**Hours past midnight.** For example, a bar open Friday 18:00 to 02:00. The checker
accepts `Fr 18:00-02:00` with a warning. That is the standard opening-hours
convention, and it matches the guideline's format, but the guideline doesn't confirm
it. Use it, and say in the comment that the range runs past midnight.

### Worked examples

| Official site says | Correction |
|---|---|
| Mon–Fri 9am–9pm, Sat–Sun 10am–5pm | `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00` |
| Tue–Sat 11:30–14:30 and 17:30–22:00, closed Sun & Mon | `Tu-Sa 11:30-14:30, 17:30-22:00` |
| Open 24 hours | `24/7` |
| Weekdays 7–7, Saturday 8–noon | `Mo-Fr 07:00-19:00; Sa 08:00-12:00` |
| Only on Google, nothing official | `NA` (§10.1.1 bars the source) |

## Category

Pick from the Category Reference List in the base PDF, and pick the best fit, not
just an accurate one. The base `Approximate` band exists because a broad category
that is merely accurate isn't the best answer.

## URL

No format rule. Enter the official website, or the location-specific page if one
exists (base §4.1). Use a social page only when there is no website, and only one
that is claimed and was updated within the last 12 months.
