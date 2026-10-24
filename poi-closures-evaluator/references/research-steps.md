# Research steps (§3.3)

Each step gets its own signal and URL. Rate a step on what *that source* shows about
*this* POI: same name, same address. Then rate the closure from all of them together.

The workflow diagram (PDF page 22) runs top to bottom:

```text
Maintained official site or social?
  yes → do they confirm closed / relocated / replaced? → yes: Temporarily/Permanently Closed
  no / no ↓
Replaced by a different POI on street imagery?           → yes: Permanently Closed
  no ↓
Wayback capture proves the POI used to be here?          → yes: Permanently Closed
  no ↓
Do recent user reviews say it closed?                    → yes: Temporarily/Permanently Closed ┐
  no ↓                                                                                         ┆ dashed:
Do other reliable sources say it closed?                 → yes: Temporarily/Permanently Closed ┤ keep checking
  no ↓                                                                                         ┘
Does any step show it active within the last 3 months?   → yes: Active · no: Can't Verify
```

The first three exits are **definitive**. They end the research, and the later
steps become `N/A` in the examples. Reviews and other sources are **not
definitive** when anything contradicts them, so finish the workflow (§3.3).

**Searching (§1.2.1, p4).** Search the POI name plus the locality (town, city,
village). "POI changes at the location may occasionally mean that searching for just
the address provides more relevant information."

**Search results pages (§1.2.6, p9).** When a SERP shows its own address, hours,
reviews or other information about the POI, don't use it to corroborate anything.
Reviews hosted directly on a SERP aren't a crowdsourced review site.

---

## Step 1: Official Website and Official Social (§3.3.1.1)

Rated separately, by the same rules.

| Signal | When |
|---|---|
| **Permanently / Temporarily Closed** | The official source **directly states** the POI closed, relocated, renamed, or was replaced. Primary evidence; nothing more is needed |
| **Active** | Activity **dated within 3 months** on a source that carries the listed address: posts, testimonials, events, news. Then keep going: the official source is "in consideration for Active (provided that other signals corroborate this status)" (p23). Exceptions with no date needed: a doctor on the hospital's active site, and a mall POI found in the mall's official directory (below) |
| **No Signal** | The source exists and is readable, but has no dates or recency. Or it's maintained but **doesn't list this location**. Or the social page has gone quiet |
| **Can't Verify** | No official source exists. Or it's expired, under construction, unavailable, or visible only after logging in. Or it's the parent's page with no list of locations |

From the examples:

- **Testimonials or posts from the past month with a matching address → Active**
  (Exodus Barbershop, Lorain Ave).
- **Maintained site, listed address missing → No Signal**, never closure (Exodus
  1275 W 9th, Hawaiian Quilt, Ike's, Phillips 66). Wayback decides those.
- **Expired site → Can't Verify** (Jeffrey's Toys). **"Under Construction" → Can't
  Verify** (716 Studios). Both hint at closure; neither is a signal.
- **Official social quiet since 2014 → No Signal** (716 Studios). Quiet since late
  2022 → No Signal (Burraneer). Inactivity is implicit.
- **The location's social page no longer exists → Can't Verify** (Bonnie's).
- **The parent's social has no locations list → Can't Verify** (Ike's, Phillips 66).
- **The listed URL names a related but different entity → Can't Verify**
  (MacKerricher: the site is for the State *Park*, while the listing is the State
  *Beach* with a beach category).

**Exceptions (§3.3.1.6, p25; §1.2.5, p9).**

- **Doctors within hospitals.** The hospital's official site counts as an official
  source for a doctor who works there. "If a doctor can be found within the active
  official site for the hospital, rate Active."
- **POIs within malls.** When the POI "does not have an official website or claimed
  social media page", the official online mall directory counts as an official
  source. If it "is the only active official resource available and the POI can be
  found" there, rate Active. Its old captures work with Wayback even when the POI
  has its own site: listed then, missing now → Closed (PC6).
- **In-store kiosks.** Confirm the listing through the official website of the kiosk
  or of the host POI (grocery store, gas station, retail store).

These are the only Active ratings without dated activity.

**If the website can't confirm a closure** (Rating Tips), check whether Official
Social does. If it does, that step is the one to pick as primary evidence.

**What counts as official social (§1.2.3).** It has posts and photos from the
business itself, a verified or claimed badge, a custom URL such as
`facebook.com/LaTaqSF`, and no "Claim this page" link. Stay logged out, never use a workaround to reach hidden content, and use only
what's visible without logging in.

**Multi-location brands (§1.2.2, p5).** "Always check that the listed URL directs
to the right location": branches may "share the same name, URL, or phone number".
The listed URL may go to the parent or to another branch, so verify against the
listed address; two branches rarely share an address. Use the store locator, and
try the postal code or city alone if the full address finds nothing.

**Parent site doesn't list the branch.** That's not closure unless Wayback shows
the branch used to be listed (Step 3). Parents don't always list smaller POIs: mall directories often
omit kiosks, which change owners often. A missing listing shows neither closure
nor that the POI never existed (TELUS quiz feedback, Oct 2026).

**Locale block.** If the site won't open in the user's region, release the task
under "Other Reason" (§1.2.2, p5; the note under §3.3.1.1 on p23 says "Other"),
stating the site can't be accessed because of locale restrictions.

---

## Step 2: Street Imagery (§3.3.1.2, §1.2.4.1)

| Signal | When |
|---|---|
| **Permanently Closed** | A capture within 3 months shows the POI isn't where it should be. Or the POI is in **older** imagery and **gone or replaced** in newer imagery, at any age |
| **Active** | A capture within 3 months shows the POI |
| **No Signal** | A recent capture with the POI obstructed by trees or traffic. Or imagery exists but **nothing is recent** |
| **Can't Verify** | No imagery exists at the location. In the examples, also a POI on an upper floor or inside a mall, where imagery can't see it |

From the examples:

- **Capture under 3 months old shows "for lease", and older imagery shows the POI →
  Permanently Closed** (Jeffrey's Toys, Feb 2024 for a March 2024 rating).
- **The default view had only 2019 imagery. The adjacent road had a 2024 capture
  showing a different business → Permanently Closed** (Phillips 66). Always try the
  other lane, the adjacent road and *See more dates*.
- **"For lease" more than 3 months old, with no older image of the POI → No
  Signal** (716 Studios). The business may be moving in, not out.
- **Shows the POI but is older than 3 months → No Signal** (Exodus Aug 2022;
  Bonnie's; Burraneer 2021; MacKerricher Nov 2024 for Mar 2025). A capture 4 months
  old "just exceeds" the window (Banh Mi & Coffee, May 2025 for Sep 2025).
- **Suite on a hotel's second floor → Can't Verify** (Hawaiian Quilt). **Inside a
  mall → Can't Verify** (Ike's).

URL box: the Street View link of the capture you used. Street Imagery as the primary
evidence needs **no screenshot**.

**The two questions** (Common Mistakes #4): can you see the target POI, and can
you see a change in it? A timeline showing the POI at the address and later
renamed, demolished or replaced is Permanently Closed, however old the later
capture is. Check other angles, other streets and other lanes: each has its own
dates.

---

## Step 3: Wayback Machine (§3.3.1.3, §1.2.4.1)

| Signal | When |
|---|---|
| **Permanently Closed** | The listed address **isn't** on today's official source, but an **older capture listed it**. The POI moved or closed |
| **No Signal** | Captures exist, but none lists the address |
| **Can't Verify** | The official source has no captures at all |
| **Address on Official Source** | Today's official source carries the address, so Wayback isn't needed |
| **Official Source Does Not Exist** | There's no official website to look up |

From the examples:

- **The site is gone, and its oldest capture (2014) shows the POI at the address →
  Permanently Closed** (716 Studios).
- **Earliest capture (2019) lists the address, and today's site doesn't →
  Permanently Closed** (Exodus 1275 W 9th).
- **Today's contact page and its 2021+ captures don't list it. The URL list shows
  the site's old map, with `ContactUs.htm` captured since 2001, and that lists it →
  Permanently Closed** (Hawaiian Quilt).
- **Store locator pages broke in Wayback, but the URL list had
  `locations.ikessandwich.com/ca/bakersfield/` from 2021, which lists it.
  Separately, the mall directory's 2019 capture lists it → Permanently Closed**
  (Ike's).
- **No official website, only a visible official social → Official Source Does Not
  Exist** (Burraneer). Social posts are visible, so their history isn't needed.

**Which sites to check** (Common Mistakes #1). Not only the confirmed official
site. Run Wayback on any site that search engines tie to the listed name or
address, or to the same area or product, even when you're not sure it belongs to
the POI. A capture showing the listed name or address can prove the site was the
POI's own. Add such sites under `Candidate URLs` so the recon checks them.
Follow the captures through redirects to other URLs; a chain's site may now serve
other branches still trading under the same URL (TELUS quiz feedback, Oct 2026).
Announcements on social media also disappear from public view over time, so a
missing announcement proves nothing.

**What it proves.** A capture showing the POI at the listed address, when today
nothing shows it there, is enough for Permanently Closed. It doesn't matter that
the POI rebranded or still trades elsewhere, and no closure announcement is needed.
It is a stronger signal than a review site (Common Mistakes #1).

**How to search it.**

- Start at the earliest capture, then the middle, then the middle of each half.
  Captures close together rarely differ.
- When the site's structure has changed, open the domain's **URL list** (the "URL"
  link) and filter for `contact`, `location`, a state code, or the city.
- A parent locator built on an **embedded map** won't show in captures, so a
  missing branch there may be unprovable through Wayback; fall back to street
  imagery (Common Mistakes #3).
- Parent store locators and mall directories work the same way. The POI listed in
  an old capture but missing today is a closure signal, even when the POI has its
  own website (§3.3.1.6).
- The recon does this automatically and reports which case the evidence matches.
  Open the capture it names before relying on it.

---

## Step 4: Crowdsourced Review Site (§3.3.1.4)

| Signal | When |
|---|---|
| **Permanently / Temporarily Closed** | The **most recent** written reviews say the POI closed. No 3-month limit applies to a review reporting closure (June 2024 change) |
| **Active** | Written reviews **within 3 months** show customers still using it. §3.1 (p11) also counts customer "questions posted" in the window as activity |
| **No Signal** | No recency indication, or only old reviews |
| **Can't Verify** | No review source for this POI |

From the examples:

- **Several reviews within the past month at this address → Active** (Banh Mi &
  Coffee, the only Active source there).
- **A Feb 2023 review says it closed → Permanently Closed** (Bonnie's, rated March
  2024).
- **Newest review is from 2019 → No Signal.** It hints at closure, but only
  implicitly (Burraneer).
- **A same-name review page at a different address → Can't Verify.** It isn't this
  POI (Exodus, Lorain Ave).

**What counts.** Crowdsourced review sites, social media pages, and booking,
reservation or delivery sites with **timestamped written reviews**. **What doesn't:**
"Closed" banners on review pages (§3.3.1.4 note, p24), such as Yelp's "Yelpers
report this location has closed" (Rating Tips; Common Mistakes #1), and reviews
shown inside a search results page (§1.2.6). The PDF doesn't address Google Maps place pages. Prefer another site, and
name Google Maps in the comment if it's all there is.

---

## Step 5: Other Reliable Sources (§3.3.1.5)

On screen this is `-- Other Reliable Source (optional - pick one):`. It has a signal
dropdown, a `---- URL` box and a `------ Type` dropdown. The Type is one of the four
kinds printed above it, listed below. **Pick one source**, the strongest, and set Type
to its kind.

Optional when other steps gave adequate signals. **Required when they gave none.**
Leave it unselected when it wasn't needed.

Priority, by how often each is available and how strong it is:

1. **Government business registries.** When the task shows country-specific
   resources, check the local registry they name every time (Nov 2024 note).
2. **Articles in primary publications**, meaning outlets that do their own reporting.
3. **Postal authorities**, for postal codes and locality names.
4. **Official government maps**: land registry, cadastre, GIS.

From the examples:

- **News articles say it was closing on Feb 10 2024 → Permanently Closed**
  (Jeffrey's Toys). They were checked because the social page and street imagery
  disagreed.
- **News article about the closure → Permanently Closed, and it's the primary
  evidence**, because it carries the business's own information (Bonnie's).

Data aggregators and spammy directories are never used, and agreement among them
counts for nothing (§1.2.4, p7). When no official resource can be found, rate
"according to consensus from multiple reliable sources" (§1.2.4, p6): reviews,
street imagery, Wayback and these.

---

## Explicit vs implicit (§3.3.3)

§3.3.3 itself (p25-26) lists only official-source signals. Its explicit list is one
item; its implicit list is three. The other rows come from the sections named.

| Signal | Kind | Source |
|---|---|---|
| The POI announcing it ceased operations: social post or image, press release, website banner | Explicit | §3.3.3 (p25) |
| Street imagery showing the POI gone or replaced | Explicit | §3.3.3 intro calls street imagery ground truth; §3.3.1.2 (p23) |
| A Wayback capture listing the address today's official source lacks | Closure signal | §3.3.1.3 (p24); Common Mistakes #1 |
| A news article on the closure | Explicit | §3.1 (p12); §3.4 (p26) |
| The most recent written reviews reporting the closure | Closure signal | §3.3.1.4 (p24) |
| No recent activity on official social | Implicit | §3.3.3 (p26) |
| An outdated copyright line on the official site | Implicit | §3.3.3 (p26) |
| The branch missing from the parent's site | Implicit | §3.3.3 (p26); §3.3.1.1 (p23) |
| An expired website | Implicit | Jeffrey's Toys example (p30): "hints at closure but cannot be used as a signal" |
| An "Under Construction" website | Rated Can't Verify | 716 Studios example (p31) |
| Old reviews only | Implicit | Burraneer example (p41) |
| A "Closed" banner on a review page | Not allowed | §3.3.1.4 note (p24); Rating Tips; Common Mistakes #1 |
| Lack of closure messaging, as a sign of Active | Not acceptable | §3.4 (p26) |
