# Corrections (§4.4, §5.3, §7.10, §8.3, §9.3, §10.7)

When a rating is not `Correct`, the tool opens a correction field for that question.
Each field has its own format, and a reviewer checks it. A correction is the value
**as it should appear to receive a Correct rating**. It is not a note: research
sources and explanations go in the comment, never in a correction field.

Check every string before handing it over:
`../poi-corrections-2pins-evaluator/scripts/check_correction.py <kind> "<value>"`.

## When each field opens

| Question | Correction opens on | Field type |
|---|---|---|
| URL | Partially Correct · Incorrect · Missing | Text, then a **Website Type** dropdown |
| Name | Partially Correct · Incorrect | Text |
| Pin | Approximate · Next Door · Wrong | Text, coordinates from the Pin Drop tool |
| Phone | Incorrect · Missing | Text |
| Category | Approximate · Incorrect · Missing | Dropdown of active categories |
| Hours | Incorrect · Missing | One text box **per day of the week** |

## URL (§4.4, §4.5)

- The official URL, beginning `https://` or `http://`.
- If a location-specific page exists, use it. A website beats a social page. If there
  are several official sites, any one of them is fine. If there is no website and
  several claimed social pages, use the **most recently updated** one, as long as it
  was updated within the past year.
- **Don't** copy a URL from an ad, a sponsored result or a maps service. Those carry
  tracking parameters (`?source=campaign...&y_source=...`).
- No URL shorteners. Paste the full URL. Nothing else goes in the field.
- If an Incorrect URL is listed and the POI has **no official website or social page**,
  enter exactly `NA`. That skips the Website Type question.
- **Website Type** dropdown, when it appears: `Official Website` or `Official Social`.

## Name (§5.3)

- Use the name as the **official website** shows it. If the site and the social page
  differ, the site wins. Never take it from a SERP or another non-official source.
- **Only lower-case letters**: `ikea`, `mcdonald's`, `7-eleven`,
  `new york marriott marquis`.
- At most 65 characters, and it must not begin with `http`.
- No abbreviations (`university of north carolina`, not `unc`).
- No geographic qualifiers unless they are part of the brand (not
  `best buy – downtown`).
- No corporate structure (`Inc`, `LLC`, `Ltd`). No unnecessary parentheses or periods.
  Single spaces only.
- Use the brand's own language and script, as it is commonly used in the market.

## Pin (§7.10, §7.10.1)

**Where to put the pin:**

| POI | Point |
|---|---|
| Single building | Closest point to the centre of the POI's rooftop |
| Several buildings: plaza, mall, campus, airport | Closest point to the centre of the POI's parcel |
| AOI: park, beach, lake | As close to the centre of the feature as possible |

**How to get the coordinates:** use the rating tool's **Pin Drop**. Click the pin
icon at the top right of the map, click where a Perfect pin would sit, and copy the
lat/lng from the place card.

- **Exactly six digits after the decimal point** (`58.301124`, not `58.3011`).
- Paste the place card's text as it is. Don't add or edit punctuation or spaces.
- **Never** take coordinates from outside the tool. That includes the official
  website, search results, online maps and this skill's recon geocode, which is only
  a hint about where to look.
- An agent can't use the Pin Drop tool. It can say where to drop the pin, using
  landmarks visible in the user's screenshot. The **user** drops it and pastes the
  place card values back.

## Phone (§8.3)

E.164: `+`, then the country code (1–3 digits), then the subscriber number (at most
12 digits). Remove all spaces and punctuation, and drop the domestic trunk `0`.

| Locale | Official source | Enter |
|---|---|---|
| UK | 0844 571 7410 | `+448445717410` |
| UK | 0344 892 0322 | `+443448920322` |
| US | (650) 821-8211 | `+16508218211` |
| Canada | (416) 247-7678 | `+14162477678` |
| Germany | (040) 50750 | `+494050750` |
| France | +33 1 70 36 39 50 | `+33170363950` |
| Italy | +39 0665951 | `+390665951` (Italy **keeps** its leading 0) |
| Japan | 03-5757-8111 | `+81357578111` |
| Australia | +61 2 9667 9111 | `+61296679111` |
| Taiwan | +886-3-3982194 | `+88633982194` |

- Only one number: the **primary public** one. No extensions for specific people.
- Use the territory's own country code. Martinique is `+596`, not France's `+33`.
- A department phone under the same brand counts, such as the pharmacy inside a
  Walmart. A separate brand inside the POI doesn't, such as the CVS inside a Target
  or a Sephora inside a mall.

## Category (§9.3)

Pick the **best fit** from the dropdown, and read the category's description in the
Category Reference List before choosing. If the POI is a mix, lead with what its name
leads with. Shangri-la Chinese & Japanese Restaurant → `dining ➡ restaurant ➡ asian
cuisine ➡ chinese cuisine`.

## Hours (§10.7)

**Which hours to use:** for restaurants, the dining room, drive-thru, take-away or
curbside hours, never delivery. For hotels, lobby hours, never reception desk hours.
For pharmacies, main or pharmacy hours, never the photo counter. For gyms, member
access hours rather than staffed reception hours.

**Format, one box per day.** Fill **all seven days**, even when only one day was wrong.

- 24-hour `hh:mm`. No `am`/`pm`. **No spaces anywhere.**
- Several ranges in one day are separated by `;`: `09:00-13:00;17:00-19:00`.
- Midnight close: `20:00-00:00`. Open 24 hours: `00:00-00:00`. **Past midnight:**
  `11:00-03:00`.

| Situation | Enter |
|---|---|
| Closed that day | `closed` |
| By appointment only | `appointment` |
| Sunrise to sunset | `sunrise-sunset`; `10:00-sunset` |
| "Until late" or "evening" | `11:00-late`; `10:00-evening` |
| Anything else (sold out, after school, "call for hours") | `other`, in either or both positions: `10:00-other`, `other-19:00`, `other`. **Explain in the comment** |

**Hours Evidence box:** for a POI correctly shown as always open with no official page,
enter exactly `NA`. That skips the Hours Evidence and Webpage Type questions.

> Variants can override these formats. *POI with Corrections (2 pins)* uses a
> single-line hours format. Its skill explains how to tell which one the tool wants.
