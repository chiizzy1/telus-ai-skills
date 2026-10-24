---
name: poi-closures-evaluator
description: Evaluate TELUS POI Closures Evaluation tasks. Use when a task asks whether a listed POI is closed ("This POI is believed to be closed. What is its current status?"); when it shows POI Eligibility, then Research Step Ratings for Official Website, Official Social, Street Imagery, Wayback Machine, Crowdsourced Review Site and Other Reliable Sources, each with a URL box; when it asks for a POI Closure Status, a Primary Evidence type, a Primary Evidence URL and an evidence screenshot; or when it shows POI Information Matching with Address and Name set to Match or No Match.
---

# TELUS POI Closures Evaluation

## What this task is

One listing and one question: **is this POI still operating, at this address, under
this name?** Under the **Research Step Ratings** heading the form asks *"This POI is
believed to be closed. What is its current status?"* The guideline's objective (§1,
p3) is to "identify if an eligible POI is closed, and if that's not the case, prove
that it is active." Active has to be **proven**, normally with explicit activity from
the last 3 months on a source whose address and name match the listing. Two
exceptions (§3.3.1.6, p25) need no dated activity: a doctor found on the hospital's
active official site, and a mall POI with no official website or claimed social page
of its own that is found in the mall's official directory.

The form has four sections (§1.1):

1. **Eligibility.** `Ineligible` ends the task (§1.1, p3). Only `Eligible` goes on
   to the research steps; that `Can't Verify` also ends it is an inference.
2. **Research Step Ratings.** Five or six sources (the review step's place on the live form
   is unconfirmed), each with a signal and a URL box.
3. **Closure Rating.** The final status, which source is the primary evidence, a URL
   that fills itself, and a screenshot of the evidence.
4. **POI Information Matching.** Address and Name, each Match or No Match. Asked
   only when the POI is Active.

Nothing is corrected. A POI that moved isn't an address error here. It's a closure.

## If you know POI Evaluation, unlearn these

This task shares a PDF family and vocabulary with POI Evaluation and contradicts it
in places. Carry nothing over without checking this table.

| Situation | POI Evaluation | **POI Closures** |
|---|---|---|
| Business run from a home | `Home Based`, a valid POI | **Ineligible** (§2, §2.1) |
| Food truck or market with no fixed spot | `Mobile`, a valid POI | **Ineligible** (§2.1) |
| Plumber, locksmith or consultant registered at a residence | `Service Area` | **Ineligible** (§2.1) |
| Moved to a new address | Address `Incorrect`, plus a correction | **Permanently Closed** (§3.1) |
| Renamed or rebranded | Name `Incorrect`, plus a correction | **Permanently Closed** (§3.1) |
| How recent is "active"? | Social page updated within 12 months | **Dated activity within 3 months** (§3.1) |
| Branch missing from the parent's locator | A closure lead | **No Signal**, unless Wayback shows it was listed (§3.3.1.1) |
| Corrections | Every field | **None** |

## File locations

- Guideline PDF: `TELUS-TASKS/POI Closures Evaluation /POI Closures Evaluation.pdf`,
  41 pages, dated June 18 2026. **The folder name ends in a space.** Quote the path.
  The task header says *"Guidelines updated Mar 25, 2026"*. The only change since
  then is a note in §3.4.1: Wayback Machine evidence now needs a screenshot, and
  only Street Imagery is exempt. Use the workspace copy.
- Release notes: `TELUS-TASKS/POI Closures Evaluation /guideline.md`.
- TELUS's own training notes, in the same folder: `POI Closures Common Mistakes.pdf`
  (7 pages, Sep 2025) and `POI Closures Rating Tips.pdf` (3 pages). They show what
  reviewers mark wrong, and the rules below carry them. Rating Tips' outdated
  workflow diagram was removed (Oct 2026); the guideline's diagram (p22) is the one
  to use. Page 1 of Rating Tips still says "see below workflow": that means p22.
- Text extraction: `TELUS-TASKS/poi-closures-extracted/text.md`, one `## Page N`
  heading per PDF page. Page renders are in `poi-closures-extracted/pages/`. The
  interface screenshots (pages 3–4) and the workflow diagram (page 22) exist only as
  images there.
- Transcription template: `TELUS-TASKS/task-templates/poi-closures.md`.
- References in this skill: `research-steps.md` (every step's options and rules),
  `matching.md` (address and name matching), `examples.md` (all eleven worked
  examples) and `comments.md`.

## Source hierarchy

1. The rendered PDF page, including its tables and screenshots.
2. The live task screen and any instructions on it.
3. The text extraction, for searching only. It scrambles the example tables.
4. This skill's reference files.
5. Memory, previous chats, general judgment.

If an answer or the user conflicts with the guideline, follow the guideline.

## Input: screenshots only

The user sends **screenshots of the task** and nothing else. Read everything off
the images yourself. Don't ask them to fill in a template or type the listing out.

1. **Transcribe** the listing into the template and save it as
   `TELUS-TASKS/url_content/closure-<name>.md`. Never overwrite `TELUS-TASKS/task.md`.
   Copy values exactly as shown.
2. **Street View is the one step you can't do.** The agent can't open Street View.
   When the screenshots include a Street View frame, transcribe its *Image capture*
   date and what it shows. When they don't, finish everything else, then give the
   Street Imagery rating the evidence makes likely, plus a one-line rule for the
   other outcomes. Say at the top of the answer if Street View could change the
   final rating.
3. **Run the recon** (below), search for the official site, social page, review
   pages and news, add what you find under `Candidate URLs`, and run it again.
   - Only the task's `URL` and pages under `## Official URLs:` (or prefixed `official:`)
     count as official. Everything else goes under Step 5 and never feeds Step 1 or the
     Wayback reading. Aggregators are never evidence (§1.2.4).
   - Put the mall directory under Official URLs when the POI has no site of its own.
   - Unsure a site is the POI's? Prefix it `wayback:` (Common Mistakes #1). The recon
     looks it up without trusting it; a capture showing the listed name or address ties
     the site to the POI, so re-mark it `official:` and run again.
4. **Answer with the paste-ready block** described under Output.

## Mandatory recon gate

```bash
python3 telus-ai-skills/poi-closures-evaluator/scripts/closure_recon.py TELUS-TASKS/url_content/closure-<name>.md
```

It refuses to run without a name and an address. It prints the **3-month window**
from the rating date, then for every page it fetched it reports:

- whether the listed address is on the page
- whether the name is on it
- explicit closure, relocation, rename or temporary wording, with the text around it
- implicit-only signals, which may not be used
- every date it found inside the window

For the official site it pulls the **Wayback Machine** record. That covers the
first, middle and latest captures, whether each one lists the address, and the
domain's captured contact and location pages, checked the same way. It ends with a
one-line reading of which Step 3 case the evidence matches. It also geocodes the
address and builds the Street View link. It never assigns a rating. Allow about a
minute; `--no-wayback` skips the archive, `--fast` skips the browser fallback.

The base skill's four rules still hold:

1. **Read the saved page, not the status code.** A 404 is an implicit signal here,
   never closure.
2. **A snippet is not proof.** Snippets locate a source; the opened source decides.
3. **Cite nothing you did not open.** Every URL in a box is one you read.
4. **Batch your lookups.** Collect the URLs, fetch them in one pass, then reason.

## Questions and options

### What the screen shows

The layout below was confirmed from the live task on 15 Oct 2026. The header reads
*"Guidelines updated Mar 25, 2026"*.

**The listing table, top of the page:**

| Row | What it holds |
|---|---|
| Name | e.g. `Nupa` |
| Address | Over three lines: `100 First Ave SW` · `Rochester, MN 55902` · `United States` |
| Pin (lat, lng) | e.g. `44.0223694, -92.464242` |
| Phone | E.164, e.g. `+15079231521` |
| URL | e.g. `https://eatnupa.com` |
| Category | A **Category Reference List** link |
| Search Engine Shortcuts | `Name + Address` and `Address` links for Bing, DuckDuckGo and Google |

**The questions, in order.** Labels are copied from the screen, dashes included.

| # | On screen | Options | Shown when |
|---|---|---|---|
| 1 | **Eligibility Rating** → `POI Eligibility *` | **Eligible** · Ineligible · Can't Verify | Always |
| 2 | **Research Step Ratings** → `-- Official Website` + `---- URL` | Active · Temporarily Closed · Permanently Closed · No Signal · Can't Verify | Eligible |
| 3 | `-- Official Social` + `---- URL` | same as Official Website | Eligible |
| 4 | Crowdsourced Review Site + URL | Active · Temporarily Closed · Permanently Closed · No Signal · Can't Verify | See note |
| 5 | `-- Street Imagery` + `---- URL` | Active · Permanently Closed · No Signal · Can't Verify | Eligible |
| 6 | `-- Wayback Machine` + `---- URL` | Permanently Closed · No Signal · Can't Verify · Address on Official Source · Official Source Does Not Exist | Eligible |
| 7 | `-- Other Reliable Source (optional - pick one):` + `---- URL` + `------ Type` | Signal: as Official Website. Type: Government business registries · Articles in primary publications · Postal authorities · Official government maps | Eligible; optional |
| 8 | **Final Closure Rating** → `POI Closure Status *` | Active · Temporarily Closed · Permanently Closed · Can't Verify | Eligible |
| 9 | `-- Primary Evidence *` | One of the research steps | Eligible |
| 10 | `---- Primary Evidence URL: (do not edit)` | Fills itself from that step's URL box | With Primary Evidence |
| 11 | `Primary Evidence Upload *` | One file, **2 MB maximum** | With Primary Evidence |
| 12 | **POI Information Matching** → `Address *`, `Name *` | Match · No Match | Status = Active (§1.1) |
| 13 | `Comments` | Free text | Always |

Where the options come from:

- **Seen live:** `Eligible`, `No Signal`, `Can't Verify`, `Permanently Closed`, and
  every label in the questions column.
- **Taken from the guideline:**
  - the other options, from the §3.3.1 rules and the worked examples
  - the Type list, which is printed above that step's dropdown
  - Information Matching, from §1.1 and PDF page 4

**Review step (row 4).** The Common Mistakes screenshot (p5, under #4) shows
`-- Street Imagery` directly after Official Social's `---- URL` box, with no review
step between them. So the form may have no review step; if it doesn't, skip row 4.
That screenshot may predate the current UI, so let the live form confirm it. The
examples also write **N/A** for a step that an earlier definitive source
made unnecessary. Use it only if the dropdown offers it; otherwise leave an optional
step unselected.

**The live screen is the authority.** If it shows something different, follow it,
tell the user, and update this table.

Gates:

- **Eligibility `Ineligible` ends the task** (§1.1, p3: "If the POI is Ineligible,
  the task is concluded"). p3 sends only `Eligible` on to the research steps; that
  `Can't Verify` ends the task too is an inference, not stated.
- **A step rated `Can't Verify` has no URL box** (§3.3.2; seen live on Street
  Imagery). Every other step names the one source behind its signal: the most recent
  or strongest, if there are several.
- **The Primary Evidence URL copies the chosen step's URL box.** Put the deciding
  source in that box. If the field stays empty, that step's URL box is empty: fill
  it there. Rating Tips calls an unfillable field a sign the flow wasn't followed. The screen says: *"If this field does not populate, paste the
  URL into the comments."* Always end the comment with that URL, so it's there either
  way.
- **The upload is marked required.** §3.4.1 waives it when Street Imagery is the
  primary evidence. If the form still demands a file, upload the user's Street View
  frame. Since June 2026, Wayback Machine evidence needs a screenshot too. Keep every
  file **under 2 MB**.
- **Other Reliable Source is optional.** It is still required in substance when no
  other step gave a signal (§3.3.1.5). When you use it, set **Type** to match the
  source.

## Eligibility (§2)

`Eligible` (the guideline's "Eligible POI") is anything a user would want to find on
a map and navigate to.
`Ineligible` covers:

- **No physical location.** Online-only businesses, and businesses registered at an
  address they don't operate from.
- **No consistent location.** Food trucks and stands, and farmers markets with
  irregular dates. Also seasonal pop-ups that reopen somewhere new each season.
- **Residences.** Homes and apartment units; vacation, short-term and room rentals;
  and businesses run from or registered to a residence. That includes service trades
  (plumber, handyman, locksmith, landscaper, consultant) that see customers by
  appointment and have no regular hours or storefront.
- **Amenities.** Stairs, escalators, elevators, restricted restrooms.
- **Non-public offices.** Admin or operations offices with no public hours.

`Can't Verify` means research can't establish what the entity even is.

These are **eligible** but researched differently (§1.2.5, p8-9; §3.3.1.6, p25):

- **EV chargers:** PlugShare, the Alternative Fuels Data Center, street imagery.
- **Bus stops:** the category reveals them.
- **In-store kiosks:** the official website of the kiosk or of the host POI (grocery
  store, gas station, retail store).
- **Doctors inside hospitals:** the hospital's site is official. "If a doctor can be
  found within the active official site for the hospital, rate Active."
- **POIs inside malls:** when the POI "does not have an official website or claimed
  social media page", the official mall directory counts as official. If the
  directory "is the only active official resource available and the POI can be
  found" there, rate Active. Old directory captures in Wayback work even when the
  POI has its own site (PC6).

## The research steps

Work them in order. Full rules and the examples behind each are in
`references/research-steps.md`.

**Search** (§1.2.1, p4) with the POI name plus the locality (town, city, village).
When the POI at the spot has changed, searching just the address may find more.

| Step | Ends the workflow early when it shows | Otherwise |
|---|---|---|
| **1 Official sources** | the POI itself says it closed, moved, renamed or was replaced | Active needs dated activity within 3 months, except a doctor on the hospital's active site or a mall POI (with no site or claimed social of its own) in the mall's official directory: those are Active without dates (§3.3.1.6). No dates → No Signal. None found, expired or under construction → Can't Verify |
| **2 Street imagery** | the POI was there in older imagery and is gone or replaced now (any age); or a capture within 3 months shows it isn't where it should be | Recent capture showing it → Active. Recent but obstructed, or nothing recent → No Signal. No imagery → Can't Verify; the examples also use Can't Verify for a POI indoors or upstairs |
| **3 Wayback Machine** | an older capture of an official page lists the address and today's doesn't | Current page lists it → Address on Official Source. No official site → Official Source Does Not Exist |
| **4 User reviews** | (not definitive) the most recent written reviews say it closed | Written reviews within 3 months → Active. Only old reviews → No Signal. None → Can't Verify |
| **5 Other reliable** | (not definitive) a registry or news report shows it closed | Required when no other step gave a signal |

If the official website can't confirm the closure, check whether Official Social
does, and use that (Rating Tips).

Four rules govern every step:

- **Explicit signals only** (§3.3.3). These never decide a step (sources in
  `research-steps.md`):
  - an expired, dead or "under construction" site
  - a quiet social page
  - a branch missing from the parent locator
  - an old copyright line
  - a "Closed" banner on a review site, such as "Yelpers report this location has
    closed" (Rating Tips; Common Mistakes #1)
  - old reviews
- **Nothing from a search results page** (§1.2.6, p9). No address, hours, reviews or
  other information that a SERP shows about the POI.
- **Matching applies at every step.** A source counts only if its address and name
  match the listing (§3.2, `references/matching.md`). A same-name page at another
  address isn't a source for this POI.
- **The window is 3 months from the rating date.** Street View dates are month-only,
  so compare months. For a September rating, a May capture "just exceeds" (Banh Mi
  & Coffee). A capture that shows the POI *replaced* counts at any age.

## Final closure rating (§3.4)

- **Permanently Closed.** Explicit evidence it closed, moved or rebranded. Usually
  that's the POI's own announcement, street imagery showing a successor, Wayback
  showing the address used to be listed, recent reviews saying it closed, or news.
- **Temporarily Closed.** Explicit evidence of a temporary closure (§3.1, p12). The
  causes the guideline names are regular seasonal closures, "construction,
  remodeling, natural disaster, disease, or other reasons". It also covers a
  seasonal POI that is closed on the rating date, and a "coming soon" POI that "set
  a future opening date", until that date. "Coming soon" with no announced date is
  no lead. Schools count "only" when "an announcement of the closure is posted on
  official sources"; academic breaks and holidays don't. Changed hours or services
  with some still open don't count.
- **Active.** At least one explicit, dated sign of activity inside the window, after
  checking several sources. Two exceptions need no date (§3.3.1.6, p25): a doctor
  found on the hospital's active official site, and a mall POI with no official
  website or claimed social of its own that is found in the mall's official
  directory, when that directory is the only active official resource. The address
  and name match, and no stronger or newer source says otherwise. "No closure
  notice" is not a signal. With no official resource at all, rate "according to
  consensus from multiple reliable sources" (§1.2.4, p6).
- **Can't Verify.** Every step exhausted, with no explicit closure and no recent
  activity. Burraneer Bakery, seen in 2021 imagery with a quiet social page and old
  reviews, is Can't Verify (examples.md CV2). Also use it when the listing doesn't
  match anything reliable (§3.2, p14). Before rating it, rule out that the POI used
  to be at the listed address (§3.4, p26).
- **Strong past presence + no sign it's still there = Permanently Closed** (TELUS
  quiz feedback A2, Oct 2026). A2 in full: "Ideally, your research will show that
  the POI used to exist at the expected location and will also show, clearly, that
  it is not there now - through a notification of closure on the official website,
  or recent street imagery showing a different POI in the exact same spot where the
  target POI is visible in older images. However, if the evidence that the POI used
  to exist at the expected location is very strong (address displayed on older
  version of the website, for example), then lack of evidence for the continued
  existence of the POI may be enough to establish closure - such as the address no
  longer being displayed on the official website (even though there is no direct
  announcement that the POI has closed)."
  - **"Very strong" means an official listing of the address**, as in A2's own
    example: an older capture of the official website, store locator or mall
    directory, or the official site's current history placing the POI there.
  - **Not "very strong":** an old street capture that still shows the POI, or a
    quiet social page. They show it existed, not that an official source listed it
    there. That's why Burraneer (CV2) stays Can't Verify: its only past-presence
    evidence is a 2021 street capture, and its own social page still stands.
- **Common Mistakes #2 (Sep 2025)** warns against rating Can't Verify only because
  the research is confusing (several locations or URLs, links to malls or parent
  companies). Focus on confirming the POI existed at the listed address; once that
  is confirmed, "if there is no strong evidence that the POI is still there, we can
  then consider it closed." It says Permanently Closed fits "in most cases where,
  overall, there is good evidence for the POI having existed at the listed address
  in the past, but the present picture is not clear". The confusion decides nothing
  by itself; the evidence of past presence does, and A2 sets its bar.
- **A moved, rebranded or re-owned POI is a different POI** (TELUS quiz feedback
  A3, Oct 2026): "For the purposes of this task, a POI is considered closed when it
  moves to a new location, even if it retains the same/similar branding and
  ownership. Also, if the POI undergoes rebranding or a change in ownership but
  stays in the same location, it is considered closed, even if it continues to
  offer the same service, etc. In both cases, the POI in the new location / the
  renamed POI is considered a separate entity to the target POI, which has now
  closed." Common Mistakes #2's Rating Tip shows the renamed case: an ownership
  change and a new name mean the target POI has closed, even if the same kind of
  business runs there (often a gas station).

When sources conflict, follow the whole workflow. The most recent, most explicit
source wins. A closure review from last week beats an official post from four weeks
ago (§3.4.1). A storefront for lease beats an active social page (Jeffrey's Toys).

## Primary evidence (§3.4.1)

**The guideline's rule (§3.4.1, p27).** "Always pick the source containing the most
definitive explicit evidence as the Primary Evidence Type."

- **Active:** "the source that has the most recent activity." Among equals, the most
  official one, with the website first: drawn from Active Example 1 (p28), where the
  website is "the most official, customer-facing evidence available".
- **Closed:** "the source that has undeniable proof confirming that the POI has
  closed." It doesn't have to be an official source (Common Mistakes #5).
- **A dissenting source wins** when it "is the most recent and provides the strongest
  piece of evidence". The guideline's example: official sources lean Active from a
  post 4 weeks ago, reviews from 1 week ago say it closed, so the review page is the
  primary evidence. Reviews can be primary (also Banh Mi & Coffee, A2).

**Outside official sources** (Common Mistakes #3, Sep 2025; its box is headed "GL
3.4.1", but the current §3.4.1 doesn't contain this list), prioritise:

1. **Historical street imagery** where it is indisputable the POI was at the
   address and has since been replaced by a different POI. Usually the easiest and
   clearest proof of a rename or replacement.
2. **Reliable sources with the owners' own information**: government sources, or
   news reporting what the owners said. Use news even when the official social page
   is still active, as it can be after a closure or a move (Common Mistakes #5).

**The Wayback Machine is not ranked below these.** It is the primary evidence in 4
of the 7 closure examples (PC2, PC4, PC5, PC6), and Common Mistakes #1 is about
failing to use it as primary evidence.

- **Pick only a step that confirms the rating** (Rating Tips). Never pick a step
  you rated No Signal or Can't Verify. The common error is choosing Official
  Website when the site says nothing about the closure, or is a parked domain
  ("…is parked free, courtesy of GoDaddy.com"). If the website can't confirm the
  closure, check whether Official Social does and pick that.
- **Never cite the new business's website** as evidence. It isn't the POI being
  rated (Common Mistakes #3).
- **Can't Verify:** none; select N/A only if the screen still asks.

**Screenshot.** Capture the part that decides it, such as the address on a Wayback
capture or the date on a post:

```bash
python3 telus-ai-skills/poi-closures-evaluator/scripts/evidence_shot.py "<url>" --find "<street number and name, or the dated text>"
```

It saves the image under `TELUS-TASKS/url_content/evidence/`. It keeps the Wayback
date bar, outlines the matched text, and keeps the file **under the upload's 2 MB
limit**, switching to JPEG when needed. Look at the image before handing over its
path. Pages behind a login or a bot wall need the user's own screenshot.

## POI Information Matching (Active only)

Address and Name are each `Match` or `No Match` (§3.2). Since Active requires both to
match, an Active POI is Match / Match. If either fails, the POI isn't Active, so go
back and rate the closure again. Rules and examples: `references/matching.md`.

## When the official site won't open

If the official website blocks the user's region, **release the task under "Other
Reason"** (§1.2.2, p5; §3.3.1.1 on p23 shortens it to "Other"), stating the site
can't be accessed because of locale restrictions.
That's only when it fails in the user's own browser. A script hitting a bot wall is
just a failed fetch.

Cloudflare's "Just a moment…" check stops both the fetch and the browser fallback
(eatnupa.com, Oct 2026). When that happens:

- Rate the website step from what the user's screenshots show of the site.
- Use the latest Wayback capture as the nearest stand-in for today's page, and say
  that's what it is.
- Never write that the live site lacks the address when nothing read it.

## Comments

Required whenever you rate. §1.2.7 asks for a short note on how you verified the
POI, or why you couldn't. Write two or three plain sentences: what the deciding
source shows and its date, what agrees or conflicts, and the URLs, ending with the
primary evidence URL (Street Imagery included). Never use a URL shortener. Examples: `references/comments.md`.

## Output

One block the user can follow top to bottom while clicking through the form. Show
only the questions the answers will make appear, with a one-line reason under each
step.

```text
POI Eligibility: Eligible

Official Website: No Signal
  URL: https://www.example.com/locations
  · site is maintained but no longer lists 1275 W 9th St
Official Social: Can't Verify
  · no page for this location
Street Imagery: No Signal
  URL: https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=41.49,-81.70
  · latest capture 2021, shows the shop
Wayback Machine: Permanently Closed
  URL: https://web.archive.org/web/20190301000000/https://www.example.com/contact
  · the March 2019 capture lists this address
Other Reliable Source: leave unselected
  · optional, and Wayback already settled it

POI Closure Status: Permanently Closed
Primary Evidence: Wayback Machine
Primary Evidence URL: fills itself; check it shows the Wayback link
Primary Evidence Upload: TELUS-TASKS/url_content/evidence/wayback-20190301-example-com-contact-….png (0.4 MB)

Comments: The current site no longer lists 1275 W 9th St, but its March 2019 Wayback capture shows the shop at this address, so it has moved. https://web.archive.org/web/20190301000000/https://www.example.com/contact
```

When Other Reliable Source is used, add its `Type` under the URL. For an Active POI,
add `Address: Match` and `Name: Match` after the upload. Include the review step only
if the form shows one.

## Not settled by the guideline

Say so when a task turns on one of these, and don't present the call as the PDF's.

- **Google Maps reviews.** §1.2.6 excludes reviews hosted on a search results page.
  It doesn't mention Google Maps. Prefer Yelp, TripAdvisor, Facebook or a booking or
  delivery site. If Google Maps is the only source, name it in the comment.
- **N/A as an option.** The examples use it. The 15 Oct screenshots don't show an
  open dropdown, so it's still unconfirmed.
- **The review step on the form.** The Common Mistakes screenshot (p5) shows
  `-- Street Imagery` directly after Official Social's URL box, with no review step
  between them. It may predate the current UI; the live form should confirm it.
- **Two examples sit awkwardly with the rule text.** `examples.md` marks them:
  - Bonnie's Wayback step. The example rates it `N/A` ("No official source was
    found so the Wayback Machine can be skipped"); §3.3.1.3's text gives Official
    Source Does Not Exist when "official sources do not exist at all". Bonnie's
    did have an official social page that's now gone, so both readings are
    possible: present them as alternatives.
  - MacKerricher's reviews step is `No Signal` where §3.3.1.4 says Can't Verify
    when there are no sources. This skill follows the rule text.

## Before you submit — audit

1. Did the recon run, and did you read `recon.md`, not just its summary line?
2. Is every "recent" claim dated on or after the window's start?
3. Eligibility: is a home-based, mobile or appointment-only business `Ineligible`,
   not carried over as a valid type from POI Evaluation?
4. Did every step's source match the listed address **and** name?
5. Is a move or rebrand rated Permanently Closed, not Active?
6. Did any step get a closure signal from an implicit sign? Recheck it.
7. If the official site doesn't show the address, did you check Wayback, including
   the URL list for old contact and location pages, the parent locator and any mall
   directory?
8. Street imagery: did you use the capture date, try *See more dates* and the
   adjacent road, and rate an indoor or upstairs POI Can't Verify?
9. Reviews: are they written, dated within the window, at the matching address, and
   not a banner or a search-page panel?
10. Did you run Other Reliable Sources when nothing else gave a signal, including any
    country-specific registry the task links?
11. Active: is there one explicit, in-window sign of activity? Is Information
    Matching Match / Match?
12. Can't Verify: did you rule out that the POI used to be at this address? Is
    there very strong evidence it was (an official listing of the address, A2)?
    Then the lack of evidence it's still there may make it Permanently Closed.
13. Is the primary evidence the strongest explicit source, the most recent one for
    Active, and N/A for Can't Verify? Is it a step you rated as confirming the
    rating, never one you rated No Signal or Can't Verify?
13a. Matching: if the listing fails to match (next door, on a corner, on another
    street), did you first rule out that the POI used to be at the listed address
    (Trinity, a No Match, was rated Closed)? Then: clear explicit evidence that the
    POI at that name and address closed → Closed; mostly unreliable results →
    Can't Verify (§3.2, p14).
14. Is there a screenshot unless Street Imagery is primary? Is it under 2 MB, and
    did you look at it?
15. Is the URL left out for every Can't Verify step, and was every URL opened?
16. Is the comment two or three sentences with the deciding source and its date?
    Does it end with the primary evidence URL, in case that field doesn't fill?
17. If the screen offered an option this file doesn't list, stop and tell the user.
