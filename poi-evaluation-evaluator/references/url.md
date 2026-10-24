# URL (§4, p38–43)

Whenever possible the listing should show an **official website**. Only if none exists
may an official social media page take its place. Page numbers are the October 2026
guideline PDF.

## The rating table (§4.1, p38)

The guideline sorts each option by **Scenario**: `Single Location`, `Multiple Location`,
or `Both`. Decide first whether the POI is a single-location business or one branch of
a multi-location business.

| Option | Scenario | Meaning |
|---|---|---|
| **Correct** | Single Location | Official website exists → URL directs to the **homepage**. No official website → URL directs to an official, claimed social page updated within the past year (*"any qualifying page if multiple exist"*) |
| **Correct** | Multiple Location | Location-specific page exists → URL directs to that location-specific website or social page. No location-specific page → URL directs to *"the parent website's main/address page or business-wide social media page"* |
| **Partially Correct** | Multiple Location | A location-specific page exists (website or social), but the URL directs to the parent homepage or the business-wide social page |
| **OK Without** | Both | No URL listed, and research confirms neither an official website nor an active official social page (updated within the past year) |
| **Missing** | Both | An official website or active official social page exists, but no URL is listed. Exception: unattended POIs (below) |
| **Incorrect** | Both | Irrelevant or unofficial site · redirects to a domain-hosting or spam page · a social page when an official website exists · a social page not updated within the past year · an outdated version of the official presence (e.g. a replaced, unmaintained social account) · a 404 or other permanent-access error |
| **Incorrect** | Single Location | *"URL points to an irrelevant sub-page of the official site (e.g., a specific blog post instead of the homepage)"* |
| **Incorrect** | Multiple Location | *"URL points to the wrong branch or location-specific page on the official website"* |
| **Can't Verify** | Both | The business has an official website or social page, but the URL returns a 503, a maintenance page, or another sign of **temporary** downtime. Also: a URL listed for an **unattended POI** that cannot be confirmed either way (p39) |

> A 404 is `Incorrect`. A 503 is `Can't Verify`. The distinction is permanent versus
> temporary, not reachable versus unreachable, and `Can't Verify` is not a place to
> record that *your* fetch failed.

## URL Rating Notes (p39)

- **Unattended POIs** (transit stops, bike-share racks, etc.): *"These POIs are not
  required to have a URL. If no URL is listed, rate as OK Without. This overrides the
  standard Missing criteria above, even if an official website or social media page
  happens to exist. If a URL is listed, it must be verified against official sources: if
  confirmed accurate, apply the standard rating options above; if it cannot be confirmed
  either way, rate as Can't Verify."*
- **Website vs. social media priority:** a social page is `Incorrect` whenever an
  official website exists, *"regardless of how accurate or current that social media
  page is"*.
- **Freshness:** *"The "updated within the past year" requirement applies only to social
  media pages, never to official websites. A stale but otherwise legitimate website page
  is not disqualified on freshness grounds alone."*

## The conditional that decides most multi-location cases

If a location-specific page exists, that page is `Correct` and the parent homepage is
`Partially Correct`. If no location-specific page exists, the main page (or the page
carrying the addresses) is `Correct`.

So `Partially Correct` is never safe by default. Go and check whether the chain
publishes per-location pages. Many do, under a store locator, and the answer turns on
that. Claymont Steak Shop (p42) has several locations but no location-specific pages,
so both `claymontsteakshop.com/` and `claymontsteakshop.com/locations/` are `Correct`.

The same rule applies to social media: a location-specific social page makes the
business-wide page `Partially Correct`; if none exists, the business-wide page can be
`Correct`.

## Worked examples (§4.6, p41–43)

| POI | Listed URL | Rating | Why |
|---|---|---|---|
| McDonald's, 696 N Mathilda Ave (p41) | The location page | `Correct` | Location-specific page on the official site |
| same | `mcdonalds.com` homepage | `Partially Correct` | A location page exists |
| same | `mcdonalds.com/.../restaurant-locator.html` | `Partially Correct` | *"A location-specific page exists for this business at this specific location, so the general store locator on the official website is Partially Correct."* |
| same | Location page for 550 Lawrence Expy | `Incorrect` | Wrong branch |
| same | `facebook.com/McDonalds696NMathildaAve` | `Incorrect` | Official website exists, so the location social page loses |
| same (p42) | `careers.mcdonalds.com/us` | `Incorrect` | *"This is the careers sub-page on the official website. Since it is neither the correct location-specific page, or the main page on the official website, this page is Incorrect."* |
| Middlesbrough Rail Station (p42) | `nationalrail.co.uk` | `Partially Correct` | Governing transport body's main page; the station page exists |
| Toy Go Round (p43) | none | `Missing` → Facebook page, `Official Social` | No website; an official social page updated regularly |
| **Weller Court Parking** (p43) | none | `OK Without` | *"If a parking lot is located on the property of another POI, such as a mall or apartment complex, and does not have its own official URL, then rate OK Without. It is not necessary to provide the URL for that POI"* |
| 19th Ave & Lincoln bus stop (p43) | none | `OK Without` | Transit stops are not expected to have websites |
| **ChargePoint EV Charger** (p43) | none | `Missing` → `https://www.chargepoint.com`, `Official Website` | *"URLs for EV chargers are mandatory because EV chargers typically require a subscription/account. In order to access or create an account, a user needs the correct URL."* |
| **Heritage Clothing** (p43) | `heritage-coaches.com` | `Incorrect`, correction `NA` | *"This POI does not have an official website or an official social media page. Since the URL displayed is unrelated to the listed POI, this should be rated Incorrect."* |

**EV chargers are not unattended POIs for URL purposes.** Unlike transit stops and bike
racks, a charger with no URL listed is `Missing` when the network has an official site.

## The `NA` correction (p40)

*"If an Incorrect URL is displayed in the POI listing but research shows that the
business has no official webpages, the exact comment below must be entered into the URL
Correction text box to bypass the Webpage Type question: NA"*.

## What never counts as a correct URL (§4.3, p39)

Business directory sites such as Yellow Pages · third-party sites, **even where the
business claims and actively updates the page** · any URL not associated with the POI.

## Multiple official sites or social pages

- Multiple official websites: *"any one of them can be considered the official URL"*
  (p40).
- No website but several claimed social pages: for the rating, any qualifying page is
  `Correct` (p38). For the correction, p40 says *"the most recently updated page,
  provided it was updated within the past year, should be considered the official URL."*

## A listed URL that leads nowhere also bears on State

If the listed URL redirects to an unrelated site or a domain-registry page, check State
too. §3.2.1.2.3 (p34) allows `Permanently Closed` when no official, authoritative or
reliable source shows the POI open. See `validity.md`.
