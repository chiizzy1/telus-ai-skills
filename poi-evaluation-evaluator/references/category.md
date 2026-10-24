# Category (§9, pp144–161)

Two questions at once: does the listed category describe the POI's **dominant
identity**, and is it the **best fit available** in the reference list? Page numbers are
the October 2026 edition.

| Option | Meaning |
|---|---|
| **Correct** | Accurately describes the dominant identity, and no other category is more relevant |
| **Approximate** | Accurately represents the POI, but is **either overly broad or only partially fits** — the list holds something more relevant |
| **Missing** | No category provided, but the reference list has one that fits |
| **Incorrect** | The category is not relevant to the POI |

## `Approximate` is the band Maps does not have

> An accurate-but-imperfect category is **`Approximate`, not `Correct`.**

This is the divergence that produced a wrong answer on a live assessment, where I
argued the option was a distractor because Maps has no such label. `Correct` requires
both accuracy *and* best fit.

`Approximate` covers more than "too broad" (§9.1, p144: "either overly broad or only
partially fits"). It is any category that describes something the POI **genuinely is
or does**, when a better fit exists:

| Kind | Example |
|---|---|
| Too broad | Old Navy as `shopping` (p156); PF Chang's as `dining ➡ restaurant` (p160); St. Patrick's as `church` (p159) |
| Too specific | GAP as `fashion accessory store` (p152); Shizen as `izakaya` (p155); Curry Up Now as `indian chinese restaurant` (p160) |
| Partial fit | Shangri-la as `japanese cuisine` (p151, p154); Shizen as `ramen restaurant` (p155); Old Navy as `womens clothing store` or `mens clothing store` (p156); Panera as `soup restaurant` (p157) |

`Incorrect` is for a category that describes something the POI **is not**, even when
it is related:

- St. Patrick's Cathedral as `shopping ➡ store ➡ bookstore ➡ religious goods store`:
  it "may contain a gift store, but is primarily not a shopping POI" (p159).
- Citi Bike as `bicycle rental`: bike sharing and bike rental "are different services"
  (p161).
- Shizen as `gyudon restaurant`: an all-vegan restaurant that serves no gyudon (p155).
- A Buddhist temple category on a Hindu temple (p158); a Kingdom Hall on a cathedral
  (p159).

**`Approximate` needs a better category to exist.** Rosenblum Groupe Inc as
`consumer sector ➞ professional ➞ real estate developer ➞ property management service`
is `Correct` because "In order to select 'Approximate', there needs to be a more
specific category available in the category list" (p160). If nothing better is in the
list, an accurate listed category is the best fit and `Correct`.

Which means **rule 5 below is not optional**: check the reference list even when the
listed category looks fine, because `Correct` is a claim about the whole list, not
just about the listed string.

## The six rating rules (§9.1.2, p145)

1. **Prioritise official sources.** A restaurant advertising steak and pizza but
   primarily serving steak is `dining ➡ restaurant ➡ steakhouse`.
2. **Then user reviews**, where official sources are absent or unreliable.
3. **On conflict, the official website wins** — over social media, and over reviews.
4. **"If category is still unclear, look at POI Name."** Only after official sources
   and reviews leave two or more categories equally good does the name decide: the
   **first** category keyword in it is the best fit. `Orlando Pizza & Steakhouse`,
   described equally as pizza and steak → `pizza_restaurant`. Shangri-la Chinese &
   Japanese, whose menu is "roughly divided", → `chinese cuisine` (p151). Do not use
   the name to override what official sources show is dominant.
5. **Always review the Category Reference List**, even when the listed category looks
   right, to confirm no better match exists.
6. **Never rely on categories assigned by other sources.** SERPs, maps services and
   review sites assign their own, and they do not follow these rules or this taxonomy.

## Search beyond the listed top level (§9.2, p152–153)

Start with keywords from the listed string, then widen: higher-level terms, the
Category field, and the Name and Description fields (p152).

> "Better fit categories can exist outside of the top-level category that is assigned.
> Do not limit your search for "Better Fit" categories to the existing top-level
> category." (p153)

McDonald's at 110 N Carpenter St, Chicago, is the corporate headquarters, so
`dining ! restaurant ! fast food restaurant` is **`Incorrect`**; the best fit is
`commercial sector ! real estate ! corporate campus ! corporate headquarters`, under a
different top level (p153).

## Anatomy of a category string (§9.1.3, p146)

Levels run general → specific, separated by `!` delimiters in the rating interface. The
guideline's examples also print them as `➡`; both mean the same separator. The
**listed** category is in bold in the interface and in the reference list. The top
level is L0.

```
dining ! restaurant ! latin american cuisine ! mexican cuisine ! taco restaurant
dining ! restaurant ! asian cuisine ! japanese cuisine ! donburi restaurant ! gyudon restaurant
```

The listed category can sit at any depth — L4 in the first, L5 in the second. Depth is
not itself a quality signal; fit is.

A category given **only at top level** is still rated for accuracy and fit (§9.2,
p150). `shopping` on Old Navy is `Approximate`, not unratable.

## The Category Reference List (§9.1.4, p147–149)

- **Locale dropdown**: the list defaults to `en`; set it to the POI's locale whenever
  one is available (p147).
- Search by raw name in the Search Bar, or by keyword in the Category, Name and
  Description column boxes (p148).
- The interface shows the raw `!` string; the Name column is what users see. Always
  read the **description**, since name and description can differ (p148–149).
- Widen truncated columns (`…`) to read full strings (p149). New categories are added
  regularly, so search it often (p148).

## Specific categories

- **Religious buildings** (p158–159): use the denomination-specific category. Generic
  `temple` only "if the type of temple cannot be determined"; `place of worship` only
  for organisations with no specific denomination, "such as a multi denominational
  chapel". Otherwise both are `Approximate`.
- **EV chargers** (p161): "All EV chargers are categorized as 'transportation ➡ ev
  charging station'."
- **Bike sharing** (p161): `travel and leisure ➡ sports equipment rental ➡ bicycle
  sharing service`, not `bicycle rental` (which is `Incorrect` on a bike-share POI).
  Sharing is short-term self-service at unattended docks, returned to any station;
  rental is attended, usually returned to the same station.
- **Hotel and casino** (p157): Paris Las Vegas is `hotel`; `casino` is `Approximate`.
- **Religious schools** (p158): St. Theresa School as `school` is `Approximate`;
  `specialty school ➡ religious school` is the fit.

## Correction (§9.3, p154)

Rated `Approximate`, `Incorrect` or `Missing` → a dropdown of all active categories
appears. Read the description before choosing.

**No `Can't Verify` exists on Category.** Local knowledge is an approved input for
determining dominant identity (§9.1.1, p144).
