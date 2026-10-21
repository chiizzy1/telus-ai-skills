# Research and Evidence Protocol

What counts as proof for each rating dimension, and what to do when proof is not available.

The governing rule comes from the shared TELUS quality gate: **never report a verification you did not perform.** Saying a page could not be read is always better than implying you read it.

> **This file says what counts as proof. `research-workflow.md` says how to go and get it** — the phase order, the exact commands for `check_urls.py`, reverse-geocoding and distance ranking, and the fallback ladder for when a source returns 403, a captcha, or an empty JavaScript shell. Run the workflow; use this file to judge what it brings back.

## Contents

- [Absolute rules](#absolute-rules)
- [Source priority](#source-priority)
- [Research by dimension](#research-by-dimension)
  - [Query intent](#query-intent) · [Existence and closure](#existence-and-closure) · [Official name](#official-name) · [Category](#category) · [Address](#address) · [Pin location](#pin-location) · [Prominence](#prominence) · [Distance](#distance)
- [When evidence runs out](#when-evidence-runs-out)
- [Disclosing evidence in the output](#disclosing-evidence-in-the-output)

## Absolute rules

1. **Never call a business.** Phone numbers in the pop-up box are research context only — for matching an entity against a known listing, never for dialling.
2. **Never claim a page, map, or image was checked when it was not.**
3. **A search snippet is not proof.** Snippets locate a source; only the source itself substantiates a rating.
4. **Pin ratings need consensus** from multiple reliable resources, including aerial and street-level views wherever both exist.
5. **The task's own map is the final arbiter for pins.** Even when coordinates were gathered elsewhere, rate pin placement on what is actually visible in the tool's layers.
6. **Do not rate the pop-up box.** Rate only the information in the result itself.
7. **An obvious error stays rateable** even when everything else is unverifiable — a missing mandatory address component or a pin in the ocean does not become `Can't Verify` merely because the official website is unreachable.

## Source priority

The guideline sorts sources into **three buckets, not a ranked list**. Use an Official
Resource first. Only when none exists do you fall back to consensus among multiple
Reliable Resources. Unreliable resources are never used at all.

### Official — always try these first

| Source | Use for |
|---|---|
| The entity's **official website** — About/About Us, storefront signage shown on it | Name, address, category, closure |
| **Official chain locator** page | Chain branch names and addresses (p73). A missing branch or a 404 is a reason to keep researching, not closure evidence (p31) |
| **Claimed social media pages** — Facebook, Instagram, X | Name, address (claimed and updated within the last 6 months, p100), closure announcements, current signage |
| **Street-level imagery** | Signage, whether the premises still operate, which unit a business occupies |
| **Postal authorities** — USPS in the US | Address existence and component accuracy. See `us-address-verification.md` |
| **Official government maps and business registries**, land registry / cadastral maps | Address existence, property boundaries, which rooftop |
| **Official venue maps and directories** — malls, campuses, airports, stations | Unit-level location inside a complex |

> **Claimed social media is OFFICIAL, not a fallback.** The guideline lists claimed social
> media pages among the official sources for a name (p73), and for an address when updated
> within the last 6 months (p100). Many small businesses use a Facebook page instead of a
> website (working practice). Treat a claimed, recently managed account as equal to the operator's own site — go there *before* directory
> listings, not after. A name demoted on directory consensus while the operator's own
> page said otherwise is a wrong rating.

### Reliable — consensus among several, when no official source exists

| Source | Use for |
|---|---|
| **Crowdsourced user review sites** (p101), such as Yelp and TripAdvisor | Name, address, hours, closure reports. Open the listing itself; its search snippet is not proof |
| **Articles in primary publications**, meaning newspapers or similar outlets that do their own reporting (p101), local press included | Closure, renaming, relocation |
| **Reliable online map resources, including vector and hybrid views** (p119) | Pin placement, boundaries, street layout |
| **Street imagery** on claimed social pages, review sites or primary publications (p119) | Signage, which unit a business occupies |

The guideline names the types, not the sites. The site names above are working practice.

These are **usable**, not merely corroborating. Where no official source exists, a
consensus across several of them supports a rating on its own (p101).

Wikipedia is in none of the guideline's lists. In working practice it can lead you to a
landmark's coordinates, which you then confirm on map imagery. It never counts toward a
consensus on its own.

### Unreliable — never use

Data aggregators, spammy directory sources, unverified listing scrapers (p101). **Consensus
between unreliable sources is to be disregarded entirely** — three aggregators agreeing
is worth nothing. This is also why an aggregator listing that persists years after a
closure proves nothing.

Directory and listing sites such as Yellow Pages, MapQuest's business listings and
chamberofcommerce.com belong here (working practice). They can point you to an official
source, but they don't count toward a consensus. Search-engine result pages are a locator
only.

Official restaurant menus, including scanned or user-photographed ones, are acceptable
supporting evidence for a business name.

## Research by dimension

### Query intent

Establish what the user wanted **before** looking at results. Research the query itself when it has more than one plausible reading — the guideline is explicit that you must understand the query rather than guess. Obvious misspellings are read as the intended term. Foreign-language queries are researched or translated, never released.

### Existence and closure

Always research the real-world state, whatever the status field claims.

**Batch the page fetches first.** Each result's pop-up carries a URL. Collect them and run one parallel pass before reading anything:

```bash
python3 telus-ai-skills/tools/check_urls.py --query "<the map query>" --run-id "<task-id>" <url1> <url2> ...
```

It fetches concurrently (default 4 workers, `--workers N` to change), falls back to a browser for JavaScript-heavy or bot-protected pages, and writes the extracted text plus `report.json` to `TELUS-TASKS/url_content/<run-id>/`. One run settles the page-based half of existence, official name, and address for every result at once, instead of fetching them one at a time.

Read the saved content, not just the status codes. A `200` on a chain locator that no longer lists the branch is a reason to look further, not closure evidence. A `200` on a parked domain is not evidence of anything.

What the checker cannot do here, so do not wait on it for these:

- **Pin accuracy** — needs map imagery, not page text. That comes from the screenshot.
- **Distance** — from coordinates via `../../tools/maps_distance.py`.
- **Address-type results** — a street, locality or postal code has no business URL to fetch.
- **Results whose pop-up has no URL** — fall back to searching for the official site by name.

A checker failure (403, CAPTCHA, timeout, empty extraction) is **manual review**, not proof of closure. Treat it as evidence not yet gathered, and say so.

Tick `Business/POI is closed or does not exist` only with evidence that the business is no longer operational (p31).

- Evidence **for** closure: an official page or claimed social account saying so; a primary publication reporting it; recent street imagery showing the premises vacant or occupied by another business; recent reviews on crowdsourced review sites reporting the closure. The list is working practice; p31 asks only for evidence.
- **Not evidence of closure**: a 404 on a URL you guessed, which may simply be the wrong URL; a branch missing from a chain locator; aggregator or directory listings; search snippets; a site that blocked the fetch.
- Evidence **against**: current opening hours on the official site, recent managed-account posts, a current chain-locator listing.
- A temporary closure announced by the business is **open**, with no limit on duration (p31).
- When research can't decide for lack of resources, assume the business could exist and rate Name, Address and Pin `Can't Verify`, unless there is an obvious data issue (p31).
- When the result's data points to a real business at that spot under a different name, that is a data fault: Name `Incorrect`, not closure (The Lot Bar, p268; Santa's Professional Dog Grooming, p270). The same goes for an entity that exists nearby with wrong result data: when "a business with the same name and phone number is found in the immediate surrounding area", the address is `Incorrect` (Street Number and Street Name), not closed (Caribou Coffee, p266; Pottery Barn, p267).
- Use the unrated pop-up URL and phone number to identify the result (p265). Tick the box when the information "does not overwhelmingly point" to the named business and none exists in the area (Holiday Inn, p268), when it splits between two businesses with "no clear consensus" (Shell/Mobil, p271), when it belongs to other entities with no evidence the business exists (Dinosaur Inc, p272), or when it "does not represent a single POI" (job-opening result, p272).
- A business that exists but is a poor result is **not** a closure. The home florist for `[flower shop]` keeps its data ratings and is Bad (User Intent); the box is reserved "for businesses and POIs that truly do not exist" (p232).
- The status field doesn't decide the box. A `PERMANENT_CLOSURE` result that research shows is open gets no box and keeps its data ratings, and is still rated Acceptable when unexpected (McDonald's 556 E El Camino Real, p260). A status that is blank "or displays any other text" is rated as if the result exists (p15). Full table in `rating-contract.md`.
- For a chain, check each branch on the chain's official site and "research to verify that it actually exists at the address listed in the result" (p216).

### Official name

Every name a location uses for itself is correct. Look for it in the chain locator, the About section, storefront signage on official sites or claimed accounts. Failing those: signage in recent street or online imagery, crowdsourced review pages, recent primary publications, official menus.

The corporate name is not automatically the correct name for a specific location. If the name cannot be confirmed and nothing is objectively wrong with it, rate `Can't Verify`.

### Category

Research what the entity actually does, and what entities of that kind typically offer **in that market** — soft-category membership is market-dependent. An incorrect category forces the combined rating to `Incorrect` regardless of the name.

### Address

Confirm against the official website first, then the other official resources: claimed social pages updated within the last 6 months, street imagery, postal authorities and government property registries (p100). With no official resource, rate on a consensus of multiple reliable sources (p101). Failing that, rate `Can't Verify`. The "official website or consensus of three sources" rule is specific to back-office businesses and businesses with no physical location (10.6.4, p231).

`Can't Verify` is the right call when there is no official webpage, no official address listed, a general absence of official resources, no street imagery, or the official source uses an unexpected format such as an intersection (`Main St and 2nd St`) or exit (`Exit 5, Hwy 101`) address.

### Pin location

Build **consensus** across map resources, aerial views, hybrid views, street imagery, and official venue maps. Then reconcile with the task's own map layers — that reconciliation is mandatory, not optional.

**In practice that reconciliation happens through a screenshot.** An agent cannot open the rating tool, so the user supplies a zoomed satellite or hybrid frame per result, plus one Show All frame for the task. Those images are the tool's map layer; judge them rather than asking the user to pre-judge them. Full method in `pin-accuracy.md` → *Judging a pin from a screenshot*. Three rules carry over here. An image has **no scale**, so distance still comes from coordinates via `../../tools/maps_distance.py`. Rate on whichever TryRating layer is more generous to the pin, satellite/hybrid or vector (p125), so when the pin is off the rooftop in satellite/hybrid, ask for the vector frame. And `Can't Verify` is for evidence that does not exist, not for a frame you were not sent. Ask for a better frame first.

Evidence strength determines how precise the pin must be to earn `Perfect`: the more evidence available for the location, the tighter the Perfect area becomes.

| Situation | Rating |
|---|---|
| Specific location under a shared rooftop identified by strong evidence | Only that location is `Perfect` → follow-up `Yes`. The rest of the connected rooftop and the parcel is `Approximate`, so a pin on the right rooftop over a neighbouring unit is `Approximate` (§9.2.2, p119; Starbucks Emeryville, p223) |
| Shared rooftop identified, specific location within it unconfirmed | The whole rooftop is `Perfect` → follow-up `No` (§9.2.2, p119) |
| **One business across several buildings**: a factory, gas station, apartment complex, brewery or company headquarters (§9.5.1) | Every primary rooftop is `Perfect`, with follow-up `No` when it's unclear which rooftop the result is under (p116). The rest of the parcel and any auxiliary buildings are `Approximate`, and the next-door property is `Next Door` (p144–145) |
| **Several rooftops share the address with different occupants**, and nothing shows which one the result is under | Those rooftops are `Can't Verify` (§9.2.2, p119). The rest of the parcel is `Approximate` (p136), and anything outside the shared space is `Wrong` (9.3.2.1, p124) |
| Several rooftops share the address, and evidence identifies the result's rooftop but not the unit | That rooftop is `Perfect` → follow-up `No`. Other buildings in the shared lot are `Approximate` (p135) |
| Campus: a university or a medical, retail or other complex containing other public-facing POIs | The whole parcel, all rooftops included, is `Perfect`. No `Approximate` and no `Next Door` (§9.5, p144) |

> **The distinction that decides this.** First ask what the parcel is. If it's one entity across several buildings (§9.5.1), uncertainty about which building is `Perfect` + `No`, because every primary rooftop is `Perfect`. That is the first `No` scenario in the §9.1.1.1 table (p116). If it's several occupants sharing one address, uncertainty about which rooftop is `Can't Verify` (§9.2.2). The §10.1 apartment complex (p179) is the §9.5.1 case: every building carries the address and the pin on any rooftop is `Perfect`. Confirm against rendered pages 116, 119, 136 and 144 if a task turns on it.

Pins are rated on their own evidence, independently of the address and the other data (p115).

Any pin that is not `Perfect` gets its correct coordinates in the comment (p18). Leave coordinates *and* resource links whenever the pin was difficult to judge or could not be verified (p119).

### Prominence

Judge against real-world candidates, not the returned set. Primary publications, official rankings, and visitor-volume evidence support a prominence claim. "It appeared first" is not evidence of prominence.

### Distance

Measure from the **location intent**. That means the stated place for an explicit query and the user's location when that is the intent. When the viewport is the intent, measure from the outer edge of the user viewport (p9). Never measure from the device icon, which has no rating significance (p9). The tool's ruler gives distances directly.

Compare against **all real-world candidates**, not only the displayed results — a closer option that was not returned still demotes the ones that were (§5, p32; 5.6). Only open, existing candidates count (5.6; p42), and a result whose name is `Incorrect` because its data belongs to another business is treated as non-existent when rating the others (p270). Density sets the scale: the same absolute distance can be acceptable in a rural area and a demotion in a dense one (5.4). For chains, "the more locations the chain business has in the area, the closer the results should be" (p216).

**Category queries are the exception.** They "are not demoted for distance simply because there is something closer (in the result set or in real life)". Group the possible results by significant increases in distance, and give prominence more weight than distance (10.7, p234). The guideline's figures: in a dense area "demotion for distance starts approximately 500m away from the user (around 3 to 6 blocks away)" (p234); `[pizza]` in Campbell has the ~1 km group Excellent, a significantly farther group Good and a result "over 4km away" Acceptable (p236); `[bicycle path]`, with fewer results, has Excellent "within 13km", ~25 km Good and ~30 km Acceptable (p239–240). The full ladder is in `research-workflow.md`, Phase 3.

**Viewport limits.** With the user inside a fresh viewport, nothing inside it drops to Bad for distance alone. With the user outside a fresh viewport, results inside it get no distance demotion at all (p41).

`../../tools/maps_distance.py` computes straight-line distance between coordinate pairs deterministically. It informs a rating; it never decides one.

## When evidence runs out

Say so, then apply the rubric's own fallback — do not invent a rating and do not default everything to the middle.

| Situation | Correct outcome |
|---|---|
| Closure undecidable for lack of resources | Assume it could exist; Name/Address/Pin → `Can't Verify`, unless there is an obvious data issue (p31) |
| Name unconfirmable, nothing objectively wrong | Name → `Can't Verify` |
| Address unconfirmable | Address → `Can't Verify` |
| Pin unconfirmable | Pin → `Can't Verify` only inside "the smallest area that can be identified as a potentially correct location"; outside it, `Wrong` (§9.1.5, p118). Coordinates and links in the comment (p119) |
| Address rated `Incorrect – Address does not exist` | Pin → `Can't Verify` (p118, p203) |
| Back-office or no-physical-location result | Address per the official site or a consensus of three sources, else `Can't Verify`; entire address missing → `Can't Verify`. Pin by the address in the result; no address → `Can't Verify` (§10.6.4, p231) |
| Poor satellite image, clouds, limited zoom | Not a reason to release (p278). Build the smallest identified area from other reliable resources, as for cloud-covered 350 Bukit Batok Street 34 (p118) |
| Evidence genuinely tied on existence | Check `Business/POI is closed or does not exist`; rate relevance as if it existed (p266) |
| Rating Search Relevance only, existence unclear | Same as tied — checkbox, then relevance as if it existed (p266) |
| Result data conflicts and points at two different businesses, with no clear consensus | Check `Business/POI is closed or does not exist`; rate relevance as if it existed (Shell/Mobil, p271) |
| Obvious data fault present | Stays rateable. `Can't Verify` does not apply |

`Can't Verify` is a finding, not an escape hatch. Use it only where the rubric permits it, and never to avoid a judgement the evidence actually supports.

### Two checks you must run before rating `Can't Verify`

Both are cheap, and skipping either has produced a wrong `Can't Verify` on a real task:

1. **Forward-geocode the result's real address and measure the pin against it.** Use the address your research confirmed, which may differ from the one the result displays, because pins are rated on where the result really is, independently of the address (p115). Two exceptions: for an address-type result the address *is* the result, and for a back-office business 10.6.4 says to rate the pin by the address in the result (p231). The recon prints *pin sits N m from the claimed address*. Treat that as a lead. A reverse lookup only says what is *nearest*, and in a shared building it may name the neighbouring door. A small distance does not make the pin `Perfect`. When street imagery or other strong evidence identifies the result's unit, a pin on the right rooftop but over another unit is `Approximate` (Starbucks Emeryville, p223; §9.2.2, p119). When nothing identifies the unit, the whole shared rooftop is `Perfect` + `No`.
2. **Run one targeted search for another source.** If a rating turns on a source count, such as a consensus of multiple reliable sources (p101) or the back-office rule's official site or three sources (10.6.4, p231), go and look for the missing one before giving up. **A host on the recon's walled list can still count.** Use search to find the Yelp or TripAdvisor listing, then open the listing itself. If neither you nor the rater can open it, it doesn't count, because a snippet is not proof (rule 3). Directory listings don't count toward a consensus whether or not you open them (p101), and the skill treats MapQuest's business listings as directory listings (working practice).

`Can't Verify` means the evidence does not exist. It does not mean the script could not fetch it.

## Disclosing evidence in the output

Every non-obvious rating names the evidence type behind it, or states plainly why verification was impossible. These phrases are the **floor**:

- `official site — hours listed, open`
- `chain locator — branch absent; primary publication confirms closure`
- `aerial + street imagery agree; reconciled with task map`
- `no official page, no street imagery — Can't Verify`

**The working standard is one clause per dimension the source supports, with the numbers included — see `output-style.md`.** The task-facing comment carries what the guideline asks for: the intent, the demotion size, the section, corrected values with source links, and corrected coordinates for any pin that is not `Perfect` (`comment-examples.md`). The chat output also carries the distances, every source consulted, the evidence tiers and the reasoning, so the rater can audit each rating and overrule you where the evidence is thin.
