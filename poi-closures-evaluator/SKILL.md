---
name: poi-closures-evaluator
description: Evaluate TELUS POI Closures Evaluation tasks. Use when a task asks whether a listed POI is closed ("This POI is believed to be closed. What is its current status?"); when it shows POI Eligibility, then Research Step Ratings for Official Website, Official Social, Street Imagery, Wayback Machine, Crowdsourced Review Site and Other Reliable Sources, each with a URL box; when it asks for a POI Closure Status, a Primary Evidence type, a Primary Evidence URL and an evidence screenshot; or when it shows POI Information Matching with Address and Name set to Match or No Match.
---

# TELUS POI Closures Evaluation

## What this task is

One listing and one question: **is this POI still operating, at this address, under
this name?** The task opens with *"This POI is believed to be closed. What is its
current status?"* Closure is the working assumption. Active has to be **proven**,
with explicit activity from the last 3 months on a source whose address and name
match the listing.

The form has four sections (§1.1):

1. **Eligibility.** Anything other than `Eligible` ends the task.
2. **Research Step Ratings.** Six sources, each with a signal and a URL box.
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

**Review step (row 4).** The screenshots skip the stretch between Official Social
and Street Imagery. If the form has a review step, it sits there; if it doesn't, skip
row 4. The examples also write **N/A** for a step that an earlier definitive source
made unnecessary. Use it only if the dropdown offers it; otherwise leave an optional
step unselected.

**The live screen is the authority.** If it shows something different, follow it,
tell the user, and update this table.

Gates:

- **Eligibility `Ineligible` or `Can't Verify` ends the task.** Only `Eligible` goes
  on to the research steps (§1.1).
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

These are **eligible** but researched differently (§1.2.5, §3.3.1.6): EV chargers
(PlugShare, the Alternative Fuels Data Center, street imagery), bus stops (the
category reveals them), in-store kiosks (the host store's site), doctors inside
hospitals (the hospital's site is official) and shops inside malls (the mall
directory is official).

## The research steps

Work them in order. Full rules and the examples behind each are in
`references/research-steps.md`.

| Step | Ends the workflow early when it shows | Otherwise |
|---|---|---|
| **1 Official sources** | the POI itself says it closed, moved, renamed or was replaced | Active needs dated activity within 3 months. No dates → No Signal. None found, expired or under construction → Can't Verify |
| **2 Street imagery** | the POI was there in older imagery and something else is there now | Recent capture showing it → Active. Old capture or obstructed → No Signal. No imagery, or the POI is indoors or upstairs → Can't Verify |
| **3 Wayback Machine** | an older capture of an official page lists the address and today's doesn't | Current page lists it → Address on Official Source. No official site → Official Source Does Not Exist |
| **4 User reviews** | (not definitive) the most recent written reviews say it closed | Written reviews within 3 months → Active. Only old reviews → No Signal. None → Can't Verify |
| **5 Other reliable** | (not definitive) a registry or news report shows it closed | Required when no other step gave a signal |

Three rules govern every step:

- **Explicit signals only** (§3.3.3). These never decide a step:
  - an expired, dead or "under construction" site
  - a quiet social page
  - a branch missing from the parent locator
  - an old copyright line
  - a "Closed" banner on a review site
  - old reviews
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
- **Temporarily Closed.** Explicit evidence of a temporary closure: renovation,
  disaster, a seasonal POI closed on the rating date, or a "coming soon" POI before
  its announced opening. Changed hours with some services still running don't
  count, and neither do academic breaks or holidays.
- **Active.** At least one explicit, dated sign of activity inside the window, after
  checking several sources. The address and name match, and no stronger or newer
  source says otherwise. "No closure notice" is not a signal.
- **Can't Verify.** Every step exhausted, with no explicit closure and no recent
  activity, and nothing confusing about the POI's history: Burraneer Bakery, seen
  in 2021 imagery with a quiet social page and old reviews, is Can't Verify
  (examples.md CV2). Also use it when the listing doesn't match anything reliable.
- **Strong past presence + no sign it's still there = Permanently Closed**
  (Common Mistakes #2; TELUS quiz feedback, Oct 2026). Ideally research shows both
  that the POI was there and that it isn't now: a closure notice, or recent street
  imagery with another business on the spot. But "if the evidence that the POI
  used to exist at the expected location is very strong (address displayed on older
  version of the website, for example), then lack of evidence for the continued
  existence of the POI may be enough to establish closure". No announcement is
  needed. A confusing history (moves, renames, several URLs, a parent brand) is
  not a reason for Can't Verify either. Burraneer stays Can't Verify because its
  only past-presence evidence is a 2021 street capture, while its own social page
  still stands; nothing strong shows it gone.
- **A moved, rebranded or re-owned POI is a different POI** (Common Mistakes #2;
  TELUS quiz feedback, Oct 2026). The listed POI is closed when it moves, even
  with the same branding and owners, and when it rebrands **or changes ownership**
  at the same spot, even if it offers the same service. The new place is a separate
  entity.

When sources conflict, follow the whole workflow. The most recent, most explicit
source wins. A closure review from last week beats an official post from four weeks
ago. A storefront for lease beats an active social page (Jeffrey's Toys).

## Primary evidence (§3.4.1)

- **Active:** the source with the most recent activity. Among equals, the most
  official one, with the website first.
- **Closed:** the undeniable proof. It doesn't have to be an official source
  (Common Mistakes #5). When the official sources don't say the POI closed, use
  this priority (§3.4.1, as Common Mistakes #3 states it):
  1. **Historical street imagery** where it is indisputable the POI was at the
     address and has since been replaced. Usually the easiest and clearest proof
     of a rename or replacement.
  2. **Reliable sources with the owners' own information**: government sources,
     or news reporting what the owners said. Use news even when the official
     social page is still active, as it can be after a closure or a move.
  3. **The Wayback Machine** for an address that was listed and isn't now.
- **Pick only a step that confirms the rating** (Rating Tips). Never pick a step
  you rated No Signal or Can't Verify. The common error is choosing Official
  Website when the site says nothing about the closure, or is a parked domain
  ("…is parked free, courtesy of GoDaddy.com").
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

If the official website blocks the user's region, §3.3.1.1 says **release the task
under "Other"**, stating the site can't be accessed because of locale restrictions.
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
source shows and its date, what agrees or conflicts, and the URLs. Never use a URL
shortener. Examples: `references/comments.md`.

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
- **The review step on the form.** The screenshots skip the stretch between
  Official Social and Street Imagery, which is where it would be.
- **Two examples disagree with the rule text.** In both, this skill follows the rule
  text; `examples.md` marks them:
  - Bonnie's Wayback step is `N/A` where §3.3.1.3 says Official Source Does Not
    Exist.
  - MacKerricher's reviews step is `No Signal` where §3.3.1.4 says Can't Verify.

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
12. Can't Verify: did you rule out that the POI used to be at this address? If its
    history is muddled and it was there once, is it Permanently Closed instead?
13. Is the primary evidence the strongest explicit source, the most recent one for
    Active, and N/A for Can't Verify? Is it a step you rated as confirming the
    rating, never one you rated No Signal or Can't Verify?
13a. Matching: if the listing is next door to the real POI, is the street name the
    same? On a corner the neighbour may be on another street → Can't Verify.
14. Is there a screenshot unless Street Imagery is primary? Is it under 2 MB, and
    did you look at it?
15. Is the URL left out for every Can't Verify step, and was every URL opened?
16. Is the comment two or three sentences with the deciding source and its date?
    Does it end with the primary evidence URL, in case that field doesn't fill?
17. If the screen offered an option this file doesn't list, stop and tell the user.
