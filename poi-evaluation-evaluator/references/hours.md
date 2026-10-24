# Hours (§10, pp162–195)

The strictest sourcing rule in the guideline, and a dynamic option set. Page numbers
are the October 2026 edition.

Not asked at all when State is `Temporarily Closed` (p162).

## Dynamic options (§10.1, p162)

| Listing state | Options offered |
|---|---|
| Hours data present | `Correct` · `Incorrect` · `Can't Verify` |
| `Data not available` | `OK Without` · `Missing` · `Can't Verify` |

| Option | Meaning |
|---|---|
| **Correct** | Verified against official online sources |
| **OK Without** | No hours listed, and the POI is not expected to have them — including businesses open 24 hours |
| **Missing** | No hours listed, but research shows hours are available |
| **Incorrect** | Any listed day or time is inaccurate |
| **Can't Verify** | Cannot be verified from an official source |

## Sourcing — official only, and narrower than everywhere else (§10.1.1, p163–164)

> **§10.1.1:** hours may be verified **only** from the business's official website or
> official social media page.

Explicitly barred, even here where they would be allowed for other dimensions:

- Unofficial social pages
- Crowdsourced review sites, **claimed or unclaimed**
- Online street imagery
- SERPs, including user reviews hosted on SERPs (p164)
- **Online maps services and other third-party sites — even when the POI's own
  official source directs you to them**, or embeds or links a map (p163–164)

That last clause is the trap. An official site that says "see our hours on Google" does
not license you to use Google's hours.

## Workflow (§10.1.3, a diagram on p166)

1. **Official website first.** Whenever possible, base the rating on it.
2. **Official social page only when the website can't confirm the hours**, because
   it's inconclusive or there is no website.
3. **Neither confirms them → `Can't Verify`.** Yelp, Google Maps and search results
   are never a step 4.

TELUS repeated this to all raters in Oct 2026, using Applebee's at 2770 Taylor St.
Yelp and Google both showed hours, "Confirmed by this business" included, and rating
from them is penalised. Only the brand's own location page counted.

## Conflicts (§10.1.1.2, p163)

- Official **website** disagrees with official **social page** → rate on the **website**.
- The official website itself carries **two contradictory sets** of hours for a single
  schedule → **`Can't Verify`** (AAOK Riverdale Caravan Park, p195).

## Get the full week (§10.1.1.1, p163)

Many sources default to showing only the current day. That is not the week. Navigate to
Contact or About subpages, and open any dropdown or toggle that expands the full
schedule, before concluding anything.

## General rules (§10.1.2, p165–166)

- **All days and times must match.** One wrong day makes the whole thing `Incorrect`.
- **Omitted days read as closed.** A day absent from the listing is rated as though
  listed closed.
- **Regular weekly closures need no entry.** A restaurant closed every Monday does not
  need Monday listed; if every other day is right, the hours are `Correct` (Chew Chew
  BBQ, p192).
- **Check which day the source starts on.** The tool generally starts at Sunday; sources
  may start at Monday or at the current day. Align them before comparing.
- **Formatting never demotes**: 12- or 24-hour clocks; days as a range or individually;
  days out of order.
- **One minute of tolerance.** An official 2:59pm open against a listed 15:00 is
  acceptable; an official 6:29pm close against 18:30 is acceptable.
- **24-hour representations**: `00:00-00:00`, `00:00-24:00` and `0:00-23:59` all pass.
  `0:00-23:58` fails — a minute of the day is missing.
- **Midnight**: `00:00`, `24:00` and `23:59` are all acceptable variants.
- **Unattended POIs** (transit stop, EV charger, bike-sharing rack) with no hours →
  `OK Without`; if hours *are* listed, confirm them through official sources.

## POIs within POIs (§10.2, p167–168)

> "the POI hours must exactly match the open days and hours for the listed POI."

The host's hours are **`Incorrect`** for the POI inside it, even at the same address
and under the same brand:

- Walmart Pharmacy listed with the 24h hours of the Walmart Supercenter it sits in →
  `Incorrect`. The reverse (Supercenter listed with pharmacy hours) is also `Incorrect`.
- Starbucks listed with the hours of the Biltmore Fashion Park centre that contains it →
  `Incorrect`.

## Seasonal hours (§10.3, p169)

Where the official site shows different hours for different seasons or months, rate on
the hours in effect **on the date you rate**. The Viking Ship Museum's winter hours are
`Correct` on 3 December and `Incorrect` on 20 June.

> "Whenever you rate a POI with seasonal hours, add a note in the comment field to
> indicate that the POI has seasonal hours."

The comment is mandatory even when the rating is `Correct`. See comments.md.

## Service hours (§10.4, p170–174)

Where a POI publishes several sets of hours for spaces that do **not** offer the same
services, rate on the regular business hours (p170):

- Post office **lobby** hours (PO boxes only) → `Incorrect`; counter hours → `Correct`.
- Bank **ATM lobby** hours → `Incorrect`; branch hours → `Correct`.

### Restaurants (§10.4.1, p171–172)

`Correct` if the listing matches **any** of: dining room / regular business hours,
drive-thru, take-away, or curbside pick-up. One day that matches none of them makes the
set `Incorrect` (Wendy's Sunday, p171).

**Delivery hours never count** (p172):

| Official sources show | Listing matches | Rating |
|---|---|---|
| Delivery and carryout hours | Carryout hours | `Correct` (Papa Johns) |
| Delivery and carryout hours | Delivery hours | **`Incorrect`** (Papa Johns) |
| Delivery hours only | Delivery hours | **`Can't Verify`** (Orenchi Ramen) |
| Delivery hours only | Neither | **`Can't Verify`** (Orenchi Ramen) |

So with delivery-only official hours the rating is `Can't Verify` whether or not the
listing matches them. When a supported service has published hours, rate against those.

### Pharmacies (§10.4.2, p173–174)

`Correct` if the listing matches **either** the main store hours **or** the pharmacy
counter hours. Anything else is `Incorrect`, including hours for photo, pickup, money
or passport services.

A pharmacy inside a non-pharmacy store is different: Walmart Pharmacy listed with the
parent Walmart's store hours is **`Incorrect`**, because "the parent store is not
considered to be a larger pharmacy" (p174). Only the counter hours are `Correct` there.

### Other businesses with department hours (§10.9, p193–194)

- **RV dealership** (RV Canada – Ottawa): listed hours for the **service** or **parts**
  department → `Incorrect`. Those departments provide "a limited scope of services";
  rate against the sales hours.
- **Gym** (Jetts): listed **staffed reception** hours → `Incorrect`; "the expected hours
  are the access hours". Member access 24/7 listed as 24h → `Correct`.

## Temporary hours (§10.5, p175–177)

Rate on what is in effect on the rating date.

> "If a POI lists both their regular and temporary business hours, only the temporary
> business hours are considered to be Correct."

- Regular hours listed while temporary hours are in effect → `Incorrect` (Pickleman's).
- Dining room temporarily closed, drive-thru open: the temporary drive-thru hours are
  `Correct`; the pre-change drive-thru hours are `Incorrect`; **every day listed CLOSED
  is `Incorrect`**, because the drive-thru is still open (Wendy's, p177).
- Restaurant service rules still apply to temporary hours, delivery included (p176).

## POIs not expected to have hours (§10.6, p178–185)

### Always open (§10.6.1, p178)

Listed as 24 hours a day → `Correct`. Expected always-open with **no** hours listed →
`OK Without`.

**Hotels** (§10.6.1.1, p179) carry the full ladder:

| Situation | Rating |
|---|---|
| Always open, listed as 24h | `Correct` |
| Expected always open, nothing listed | `OK Without` |
| Fixed **lobby** hours exist, nothing listed | `Missing` |
| Official sources give no fixed hours, but specific hours are listed | **`Can't Verify`** |
| Official site publishes specific lobby hours | Rate normally |

Do **not** rate hotel hours from reception-desk or other service hours — they are not
lobby hours. A hotel publishing only reception hours, with hours listed, is
`Can't Verify` (Whitsand Bay Fort).

**Gas stations** (§10.6.1.2, p180–181) have their own ladder:

| Situation | Rating |
|---|---|
| Always open, listed as 24h | `Correct` (Raceway) |
| Expected always open, nothing listed | `OK Without` |
| **Fixed open hours** on official sources, nothing listed | **`Missing`** (Costco Sunnyvale gas) |
| Fixed open hours, but listed as 24h | **`Incorrect`** (Costco Sunnyvale gas) |
| No official hours, specific hours listed | **`Can't Verify`** (Chevron, Alpharetta) |

**Parks and natural features** (§10.6.1.3, p181): 24h listed → `Correct`; nothing
listed → `OK Without`; specific hours on the official site → rate normally. This is
**not** the hotel ladder:

- Yosemite listed `09:00-17:00` → **`Incorrect`**, not `Can't Verify`. "The listed open
  hours may be associated with a POI within the park, but not for the park as an AOI."
- Landmarks and public spaces with nothing listed → `OK Without`: Times Square (p193),
  Golden Gate Bridge, Mount Rainier and the University of Illinois at Chicago (p194).
  The Golden Gate Bridge listed as 24h is `Correct`.

### By appointment (§10.6.2.1, p182; §10.9, p193)

| Situation | Rating |
|---|---|
| Appointment-only, nothing listed | `OK Without` (H&R Block) |
| Appointment windows listed as though they were open hours | **`Incorrect`** (H&R Block) |
| Both normal business hours and appointments exist; listing matches the business hours | `Correct` |
| Both exist; nothing listed | `Missing` (Marlow & Finch) |
| A by-appointment day listed as CLOSED | **`Incorrect`**, correction `appointment` for that day (Rhino Crash Repair, p193) |

Marlow & Finch (p182): Monday is by appointment; a listing that **omits** Monday and
matches Tuesday–Saturday is still `Correct`. Rhino Crash Repair (p193): Saturday is by
appointment; a listing that shows Saturday **CLOSED** is `Incorrect`.

### Schools and universities (§10.6.2.2, p183–184)

No hours published → `OK Without` (Lincoln Elementary). Hours published — including
office or departmental hours — → rate normally. Office hours published but nothing
listed → **`Missing`** (Jackson Park Elementary, office hours 8:00AM–4:30PM, p183).

> **Do not infer weekdays.** Where official hours state `8am-5pm` without naming days,
> the expectation is **every day of the week**. A listing that excludes the weekend is
> `Incorrect`; one covering all seven days is `Correct` (Catholic Education Diocese,
> p184).

### Daylight-based (§10.6.3, p185)

Parks, beaches and trails closing at sunset are not expected to carry fixed hours.

| Situation | Rating |
|---|---|
| Nothing listed | `OK Without` |
| Fixed open time accurate, close left open (`8:00-`) | `Correct` |
| Fixed open time inaccurate (`10:00-` against an 8am open) | `Incorrect` |
| A specific clock time substituted for sunset (`08:00-17:00`) | `Incorrect` |

### Relative closing times (§10.9, p193)

BB's Bar publishes `Fri 4pm - late` and `Sat 12pm - late`.

- Listing leaves the close open (`16:00-`, `12:00-`) → `Correct`.
- Listing substitutes a fixed `00:00` for "late" → **`Incorrect`**: "The listed hours
  should not replace a relative closing time with a fixed closing time."
- The correction for such a day is `16:00-late` (format rules, p186–187).

The example's prose is internally inconsistent: it says the bar is open late "on
Saturday and Sunday nights" and the fixed close falls "on Saturday and Sunday", but
the official hours and both listed tables put the `late` days on **Friday and
Saturday**. Go by the table.

## Corrections (§10.7, p186–187)

Shown when hours are rated `Incorrect` or `Missing`; every day must be filled in.
24-hour `hh:mm`, `;` between ranges, no am/pm, no spaces, no notes. Keywords: `closed`,
`sunrise`/`sunset`, `late`, `evening`, `appointment`, `other` (explain `other` in the
comment). Base corrections on the supported service hours, never delivery, reception
desk or pharmacy side-service hours. For a POI correctly listed as always open with no
official page, enter exactly `NA` in the Hours Evidence box to bypass the evidence
questions (p186).

## Evidence (§10.8, p188–190)

Required when hours are rated **`Correct`, `Incorrect` or `Missing`** (p188). Not asked
for `OK Without` or `Can't Verify`.

- **URL** (p188): the full official URL, beginning `https://` or `http://`, no
  shorteners.
- **Website type** (p189): `Official Website` or `Official Social`.
- **Screenshot** (p190):
  - shows the POI's hours, and **if several sets of hours are displayed, annotate the
    screenshot** to mark the set the rating used;
  - shows the POI's identity (name, logo or address);
  - **must be taken from the same URL** given as URL evidence;
  - no personal information (browser account, bookmarks, taskbar); saved as an image
    file (.jpg, .png), not left on the clipboard.
