# Worked examples (§3.5)

All eleven examples from the PDF, condensed. Each is judged against its own rating
date, so "recent" means within 3 months of that date. Abbreviations: **PC** is
Permanently Closed, **NS** No Signal, **CV** Can't Verify.

## Active

### A1. Exodus Barbershop, 4506 Lorain Ave Unit 1, Cleveland OH 44102 (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | Active | Address matches; testimonials from the past month |
| Official Social | Active | Address matches; owner posts from the past month |
| Street Imagery | NS | Latest capture Aug 2022, outside the window |
| Wayback | Address on Official Source | The live site lists the address |
| Reviews | CV | The review page with this name has a different address, so it isn't this POI |
| **Closure** | **Active** | Primary: **Official Website**, the most official customer-facing source with recent activity |

### A2. Banh Mi & Coffee, 969 Grand Ave, San Rafael CA 94901 (rated Sep 2025)

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | None listed, none found |
| Official Social | CV | No official page at this address |
| Street Imagery | NS | May 2025 "just exceeds" the window |
| Wayback | Official Source Does Not Exist | No official website |
| Reviews | Active | Several reviews from the past month at this address |
| **Closure** | **Active** | Primary: **Crowdsourced Review Site**, the only Active source |

## Permanently Closed

### PC1. Jeffrey's Toys, 45 Kearny St, San Francisco CA 94108 (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | Expired. That hints at closure but is implicit |
| Official Social | Active | Activity within 3 months |
| Street Imagery | PC | Feb 2024 capture shows the storefront for lease; older captures show the shop |
| Wayback | N/A | Street imagery already confirmed it |
| Reviews | N/A | Same |
| Other Reliable | PC | Checked because social and imagery disagreed; news says it closed Feb 10 2024 |
| **Closure** | **PC** | Primary: **Street Imagery**, indisputable ground truth |

The active social page lost to a recent capture of an empty storefront.

### PC2. 716 Studios, 3711 Inglewood Blvd, Los Angeles CA 90066 (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | "Under Construction" |
| Official Social | NS | Nothing since 2014; inactivity is implicit |
| Street Imagery | NS | Nov 2023 shows the unit for lease, but that's outside the window and nothing older shows the POI. It could be moving in |
| Wayback | PC | The site's oldest capture (2014) shows the POI at this address |
| Reviews | N/A | Wayback confirmed it |
| **Closure** | **PC** | Primary: **Wayback Machine**. Imagery leaned to closure but wasn't definitive |

### PC3. Bonnie's Chicago Style Pizza, 610 Blowing Rock Rd, Boone NC 28607 (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | None |
| Official Social | CV | The page for this address is gone |
| Street Imagery | NS | Aug 2022, outside the window |
| Wayback | N/A ⚑ | "No official source, so skip it" |
| Reviews | PC | A Feb 2023 review says it closed |
| Other Reliable | PC | A news article on the closure |
| **Closure** | **PC** | Primary: **Other Reliable Sources**. The article carries the business's own information |

⚑ Two readings, both defensible; present them as alternatives:

- **N/A**, as the example has it: "No official source was found so the Wayback
  Machine can be skipped."
- **Official Source Does Not Exist**, from §3.3.1.3's text: "If official sources do
  not exist at all and there is no use for the Wayback Machine".

Bonnie's isn't the same case as A2, CV1 or CV2: it had an official social page for
this address that's now gone, so an official source did exist once.

### PC4. Exodus Barbershop, 1275 W 9th Street, Cleveland OH 44113 (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | NS | Maintained (recent testimonials) but doesn't list this address. That's not explicit |
| Official Social | CV | No page with this address |
| Street Imagery | NS | Shows the POI, but from 2021 |
| Wayback | PC | The earliest capture (2019) lists this address; the shop has since moved |
| Reviews / Other | N/A | Wayback confirmed it |
| **Closure** | **PC** | Primary: **Wayback Machine** |

Compare A1: the same business, Active at its new address and Closed at its old one.

### PC5. Hawaiian Quilt Collection, 2424 Kalākaua Ave Ste 220B, Honolulu HI 96815 (rated Jul 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | NS | Address not on the site; not explicit |
| Official Social | CV | Nothing visible without logging in |
| Street Imagery | CV | A second-floor suite in a hotel, invisible from the street |
| Wayback | PC | The contact page's captures from 2021 on lack the address. The URL list shows an older contact page (`hawaiian-quilts.com:80/ContactUs.htm`, captured from 2001) that lists it |
| Reviews / Other | N/A | Wayback confirmed it |
| **Closure** | **PC** | Primary: **Wayback Machine** |

The recon finds the same 2001 page by itself. It also finds a 2014 `our-locations`
capture listing "2424 Kalakaua Ave. #220B".

### PC6. Ike's Love & Sandwiches, 2701 Ming Ave, Bakersfield CA 93304 (rated Jul 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | NS | Not in the store locator; not explicit |
| Official Social | CV | The parent's social has no locations list, and there's no page for this store |
| Street Imagery | CV | Inside a mall |
| Wayback | PC | The locator doesn't work in Wayback, but the URL list has `locations.ikessandwich.com/ca/bakersfield/`, which listed the address in 2021. The Valley Plaza mall directory's 2019 capture also lists the POI |
| Reviews / Other | N/A | Wayback confirmed it |
| **Closure** | **PC** | Primary: **Wayback Machine** |

### PC7. Phillips 66, 10245 State Line Rd, Kansas City MO 64114 (rated Jul 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | NS | Not in the store locator; not explicit |
| Official Social | CV | The parent's social has no locations, and there's no page for this station |
| Street Imagery | PC | The default view was a 2019 capture showing the station. The adjacent road (State Line Rd, not 103rd St) had 2024 imagery with another business there |
| Wayback / Reviews / Other | N/A | Street imagery confirmed it |
| **Closure** | **PC** | Primary: **Street Imagery** |

The PDF's summary line for this example mentions Wayback snapshots. That's a
copy-paste slip: its own table rates Wayback N/A and picks Street Imagery.

## Can't Verify

### CV1. MacKerricher State Beach (rated Mar 2025). Listed URL: parks.ca.gov/?page_id=436, category travel_and_leisure.beach

The PDF prints this address as "10245 State Line Rd, Kansas City, MO 64114". That's
a copy-paste slip from PC7; the beach is on the California coast.

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | The listed site is the State *Park* (the address matches in its brochure), but the listing is the *Beach* with a beach category. The site never mentions the beach on its own |
| Official Social | CV | None found |
| Street Imagery | NS | Nov 2024 shows it, outside the window |
| Wayback | Official Source Does Not Exist | No site for the beach itself |
| Reviews | NS ⚑ | No review pages for the beach specifically |
| **Closure** | **CV** | Primary: **N/A**, since nothing gives a signal. Possibly a child of the park, or bad data |

⚑ §3.3.1.4 says no sources means **Can't Verify**. One reading that fits both: the
park has review pages, so sources exist but none speaks to the beach. Follow the
rule text when no review page exists at all.

### CV2. Burraneer Bakery & Deli, 1/141 Woolooware Rd, Burraneer NSW 2230, Australia (rated Mar 2024)

| Step | Signal | Why |
|---|---|---|
| Official Website | CV | None |
| Official Social | NS | Quiet since late 2022, with no explicit closure |
| Street Imagery | NS | Shows it, but from 2021 |
| Wayback | Official Source Does Not Exist | No website, and the social page's posts are visible directly |
| Reviews | NS | Newest is from 2019. That's implicit |
| **Closure** | **CV** | Primary: **N/A**, not required for Can't Verify. Nothing recent shows activity, and nothing explicit shows closure |
