# POI Information Matching (§3.2)

A source only speaks for this POI if it's the **same entity**: the address matches
and the name matches. That applies to every research step (§3.3 reminder), to the
final rating, and to the two Match / No Match radios asked when the POI is Active.

Treating two similar POIs as one produces ratings that are too generous (§3.2):

- A POI that closed here and reopened elsewhere looks Active with a wrong address.
  **It's Closed**, and the new site is a separate POI.
- A closed branch of a chain looks Active because another branch shares its name.
  **It's Closed.**
- A spammy listing looks like a real POI with bad data. **It's Can't Verify**, and
  the real business is a separate entity.

**Galaxy Nail Bar (p13).** Listed at 3857 Stadium Drive, Springfield IL; the
real-world Galaxy Nail Bar is at 3864 W Wabash Ave, Springfield IL. Same name, close
numbers, but the address components differ, so it is "more likely a case of a bad
POI listing". The two "should be considered two separate POIs".

When the listing fails to match a real-world result (§3.2, p14), the rating is
"likely":

- **Closed**, "if web research returns clear and explicit evidence that the POI
  sharing the same name and address has closed".
- **Can't Verify**, "if most of the web results relevant to the POI using the listed
  name and address are unreliable, such as those from 3rd party business
  aggregators".

First **rule out that the POI used to be at the listed address** (§3.4, p26).
Trinity Episcopal School below is a No Match that was rated Closed for that reason.

## Address match (§3.2.1)

Two conditions, both needed:

1. **Components.** City/locality **and** state/region must both match. **At least
   one** of street number/building name **or** street name must match. A component
   missing from both addresses is fine.
2. **Close proximity (§3.2.1.1).** Ask: if GPS sent a user to the wrong one, how
   far away could the right one be before they'd be upset?
   - **Small shops:** adjacent or directly opposite is fine. More than a block is
     too far. On a very long block, the far end can be too far.
   - **Campuses and areas of interest:** more lenient for the parent entity, and
     stricter for a child POI inside it.

| Listing | Real world | Result |
|---|---|---|
| Brunel Road, Newton Abbot TQ12 | Brunel Industrial Estate, Brunel Rd, Newton Abbot TQ12 4XX | **Match.** The region matches and locality is missing from both. Road / Rd is a spelling variant |
| Wells Fargo, 1 Market St, SF 94105 | Wells Fargo, 333 Market St, SF 94103 | **No Match.** Street, city and state overlap but the two are too far apart. Closure: Can't Verify, since nothing shows a Wells Fargo at 1 Market St |
| Greater Wildwood Elks Lodge #1896, 112 West 1st Ave, North Wildwood NJ | 109 West 1st Ave | **Match.** Only the number differs; street, city and state match |
| Greater Wildwood Elks Lodge #1896, 112 Olde New Jersey Ave, North Wildwood NJ | 109 West 1st Ave | **No Match.** Very close, but neither number nor street matches |
| UPMC Sports Performance Complex, 3200 **N** Water Street, Pittsburgh | 3200 **S** Water St | **Match.** A typo in the direction, plus an abbreviation |
| UPMC Sports Performance Complex, **3400** S Water Street, Pittsburgh | **3200** S Water St | **No Match.** Same street, but far enough to confuse a user |
| Trinity Episcopal School, 1504 N Moody St, Victoria TX | 406 W San Antonio St | **No Match.** The real school is active, but its Lower School used to be on Moody St, so the listing is **Closed** |

**The bar is high** (Common Mistakes #6, Sep 2025). The addresses must match to
street level: if the street names differ, the street number or building name must
match, and vice versa. Its key point: if the candidate is "slightly out by being
next door", check the street name matches; "If the POI is on a corner, then the POI
next door could be on a different street. In this case, we cannot have confidence in
the data" and the status should be **Can't Verify**. It cites the Greater Wildwood
Elks Lodge #1896 No Match row as the example of a street-name mismatch. Before
settling on Can't Verify, still rule out that the POI used to be at the listed
address, and rate Closed if clear explicit evidence shows the POI at that name and
address closed (p14).

## Name match (§3.2.2)

Two conditions, both needed:

1. There is an **address match**.
2. The names share **overlapping elements.** An element is a word set off by a space
   or symbol. "Heytea" is one element; "Super Duper Burgers" is three.

**Acceptable variations:**

- Typos, when the name is still identifiable: "HM" and "H&M"; "Hetea" and "Heytea".
- Capitalisation: "HEYTEA" and "Heytea".
- Location modifiers, when the address matches: "Peet's Coffee & Tea" and
  "Peet's - Polk St".

**Caveats (§3.2.2.1):**

- **Generic elements usually don't carry a match.** "Burger", "Store", "Market",
  "Cafe", "Coffee" and the like. "Gino's Cafe" and "Saint Frank Cafe" don't match,
  which likely means a closure (rebrand or replacement) or Can't Verify for bad data
  (p18). The exception is South Charleston Ice Arena (p19): "Ice Arena" is generic,
  but ice arenas are rare and there's no other at that address, so it matches.
- **Check apparent misspellings.** "UPS" and "USPS" overlap heavily and are different
  organisations.
- **The listed URL and category reveal intent.** Use them to tell a parent entity
  from its child.

| Listing | Real world | Result |
|---|---|---|
| HEYTEA, 165 4th St | Heytea, 165 4th St | **Match.** Exact apart from capitals |
| Heytea, 165 4th St | Sharetea, 135 4th St (same building) | **No Match.** The addresses match, but "Hey" vs "Share" isn't a typo, and Sharetea is a separate brand |
| Heytea, 165 4th St | Hetea, 165 4th St | **Match.** The official address matches and "He" is a plausible typo |
| South Charleston Ice Arena | Memorial Ice Arena, same address | **Match.** "Ice Arena" is generic, but arenas are rare and there's no other at the spot |
| Cheung Hing Chinese Restaurant - Newark | Cheung Hing Kitchen, same address | **Match.** They share "Cheung Hing", and "Newark" is a location modifier |
| Coffee, 1918 E Yesler Way | Broadcast Coffee, same address | **No Match.** "Coffee" is too generic without a shared phone or site. The listing may be Soho Coffee Company, which used to be there |
| Stanford Business School, 450 Jane Stanford Way | Stanford GSB, 655 Knight Way | **No Match.** The listed address is the university's; the GSB has its own |
| Stanford, 655 Knight Way, URL stanford.edu | Stanford GSB, 655 Knight Way | **No Match.** The address and names line up, but the URL shows the listing means the whole university, not the business school |

## The radios on an Active POI

Active requires both matches (§3.1, §3.4), so an Active POI is **Address: Match ·
Name: Match**. If either is No Match, the POI isn't Active. Go back and decide
between Closed and Can't Verify.
