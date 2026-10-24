# Corrections (§4.4, §5.3, §6.5, §7.10, §8.3, §9.3, §10.7)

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
| Name | Partially Correct · Incorrect (p63) | Text |
| Address | Correct - Formatting Issue · Incorrect (p77) | Text, **Address from Official Source**. On Incorrect, the component checkboxes come first |
| Pin | Approximate · Next Door · Wrong (p134) | Text, coordinates from the Pin Drop tool |
| Phone | Incorrect · Missing (p140) | Text |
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

## Name (§5.3, p63)

The value is the name *"as it should appear to receive a Correct rating."*

- Use the name as the **official website** shows it. If the site and the social page
  differ, the site wins. Never take it from a SERP or another non-official source.
- **Only lower-case letters**: `walmart`, `mcdonald's`, `7-eleven`, `ikea`;
  `new york marriott marquis` (p65).
- At most 65 characters, and it must not begin with `http`.
- No abbreviations (`university of north carolina`, not `unc`).
- No geographic qualifiers unless they are part of the official brand name (not
  `mcdonald's – sunnyvale` or `best buy – downtown`). A required modifier that *is*
  part of the name stays: `citibank cvs atm` (p65).
- No corporate structure (`Inc`, `LLC`, `LLP`). No unnecessary parentheses or periods.
  Correct spacing between words. No comments or research notes.
- Language and script: *"Any official brand, chain, or business name in the region's
  language or the official brand name commonly used in the market, even if it is not
  in the language of the test locale, is acceptable."*

## Address (§6.5, p77)

Opens on **Correct - Formatting Issue** and on **Incorrect**. The field is labelled
*Address from Official Source*: *"Cut and paste the POI address, without additional
edits, corrections or formatting."*

- **No edits at all.** Don't abbreviate or expand: official `boulevard` stays
  `boulevard`, official `blvd` stays `blvd`. Don't add or remove punctuation
  (parentheses, periods).
- If the official website and a social page differ, use the **website**. If one official
  source shows the address in different ways, any of its versions is fine as long as
  it points to the POI's physical location.
- Never take it from a Search Results page, or from a source that is neither official
  nor authoritative.
- No comments or research sources in the field. It must not start with `http`.

## Pin (§7.10, §7.10.1, p134)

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

## Phone (§8.3, pp140–141)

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
| India | +91 22 6685 1010 | `+912266851010` |
| Israel | +972 3-972-3333 | `+97239723333` |
| Italy | +39 0665951 | `+390665951` (Italy **keeps** its leading 0) |
| Japan | 03-5757-8111 | `+81357578111` |
| Netherlands | +31 20 794 0800 | `+31207940800` |
| Palestine | +970 2 294 1948 | `+97022941948` |
| Russia | +7 495 933-66-66 | `+74959336666` |
| Spain | +34 913 21 10 00 | `+34913211000` |
| Australia | +61 2 9667 9111 | `+61296679111` |
| Taiwan | +886-3-3982194 | `+88633982194` |

- Only one number: the **primary public** one. No extensions for specific people.
- Use the territory's own country code. Martinique is `+596`, not France's `+33`.
- A department phone under the same brand counts, such as the pharmacy inside a
  Walmart. A separate brand inside the POI doesn't, such as the CVS inside a Target
  or a Sephora inside a mall.

## Category (§9.3)

Pick the **best fit** from the dropdown, and read the category's description in the
Category Reference List before choosing. If official sources and reviews still leave two categories
equally good, use the first category keyword in the name (§9.1.2 rule 4, p145).
Shangri-la Chinese & Japanese Restaurant, menu roughly divided → `dining ➡ restaurant ➡
asian cuisine ➡ chinese cuisine`.

## Hours (§10.7)

**Which hours to use:** for restaurants, the dining room, drive-thru, take-away or
curbside hours, never delivery. For hotels, lobby hours, never reception desk hours.
For pharmacies, main-store or pharmacy-counter hours, never photo, pickup, money or
passport services; for a pharmacy inside a non-pharmacy store (Walmart), the counter
hours, never the parent store's (pp173–174). For gyms, member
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
