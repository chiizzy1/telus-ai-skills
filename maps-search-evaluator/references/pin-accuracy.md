# Pin Accuracy

Pin accuracy rates how correctly a result's pin is placed on the map. The pin should reflect the result's physical location.

**Rate the pin on its own (p115).** "Pin ratings should be evaluated individually and not influenced by address or other data. A pin can be correct when other rating components are rated Wrong." Find where the result really is from research on the result itself, then judge the pin against that place. In Caribou Coffee (p266–267) the listed address belongs to a Nike store in the same shopping centre; the pin lands where the mall website places Caribou, so the address is `Incorrect` and the pin is `Perfect`.

**The exception: back offices and businesses with no physical location (§10.6.4, p231).** "If an address is present, rate the pin according to the address in the result. If no address is present, rate the pin Can't Verify."

## Contents

- [Rating Scale](#rating-scale)
- [Which rooftop, and where under it](#which-rooftop-and-where-under-it)
- [Judging a pin from a screenshot](#judging-a-pin-from-a-screenshot)
- [Boundaries of the Feature](#boundaries-of-the-feature)
- [Single Rooftop Results](#single-rooftop-results)
- [Multiple Rooftops on One Property](#multiple-rooftops-on-one-property)
- [Shared Rooftops and Shared Spaces](#shared-rooftops-and-shared-spaces)
- [Campus Results](#campus-results)
- [Features Without Rooftops](#features-without-rooftops)
- [Coordinate and "my location" queries](#coordinate-and-my-location-queries)
- [Map View Layers](#map-view-layers)
- [Pin Display Issues](#pin-display-issues)
- [Research Resources for Pin Accuracy](#research-resources-for-pin-accuracy)
- [Pin comments](#pin-comments)

---

## Rating Scale

| Rating | Definition |
|--------|-----------|
| **Perfect** | Pin drops on the result's **rooftop(s)**, as determined by research, or on the **listed feature** when the result has no rooftop (p115–116). |
| **Approximate** | Pin drops within the **property boundaries** of the result and outside the Perfect area: same property, same side of the street, same block (p116–117). This includes any rooftop on the property that is not the intended one (p129). |
| **Next Door** | Pin drops anywhere on the property **immediately next to** the intended property: same street, the Next Door property has the **same street name** as the result, same side, first property to any side, same block (p117). The Half 'n Half rule applies to Next Door properties too (p117). There is no Next Door inside the same property boundaries or around a shared space (p117, p124). |
| **Wrong** | Pin falls outside the property boundaries of the result and its neighbouring properties (p117). Also a missing pin and a pin at 0,0 (p129). |
| **Can't Verify** | No specific rooftop or boundary can be identified, and the pin is inside the smallest area that can be identified as potentially correct; outside that area is `Wrong` (p118). Also used when the address is rated Incorrect (Address does not exist) (p118), and when closure cannot be decided for lack of resources, unless the pin is obviously wrong, such as in the ocean (p31). |

Which bands exist depends on the feature type. Check the table under [Features Without Rooftops](#features-without-rooftops) before rating anything that is not an ordinary building.

### Perfect — the follow-up question

After a `Perfect` pin you **may be required** to answer *"Does the available evidence indicate the result's precise location?"* (§9.1.1.1, p116). Answer it only when the task shows it.

- **Yes**: the best available evidence (street imagery, an official venue map or directory, the other resources in §9.2.1) indicates the result's precise location.
- **No**: it does not. p116 lists, among other scenarios: *"The result is located on a parcel with multiple rooftops, but it is not clear which rooftop it is under"* and *"The result is located under a shared rooftop with multiple POIs, but it is not clear exactly where it is located under that rooftop."*

For natural features, administrative divisions, streets and transit POIs, a pin in the Perfect area answers `Yes` (p160, p163, p164, p168).

## Which rooftop, and where under it

§9.2.2 (p119): "the more evidence that can be found to verify a result's location, the more precise the pin's location must be in order to be rated Perfect". The worked cases are on p130–150. First decide **whose buildings they are**.

| What the evidence establishes | Perfect | Follow-up | Approximate | Everything else |
|---|---|---|---|---|
| The result's own spot under a shared rooftop (street imagery, official directory) | Only that part of the rooftop | `Yes` | The rest of the connected rooftop, and the parcel or shared lot | See [Shared Rooftops and Shared Spaces](#shared-rooftops-and-shared-spaces) for Next Door/Wrong |
| The result's rooftop, but not its spot under it | The whole rooftop | `No` | The parcel or shared lot | As above |
| **One business occupies several buildings on its own property** (§9.5.1: factory, gas station, apartment complex, company HQ, lumberyard, brewery) | **Every primary rooftop** | `Yes` when the evidence shows the precise location; `No` when it is unclear which rooftop (p116) | The parcel, **and its support buildings**: guardhouses, dumpsters, storage sheds, donation bins, utility buildings, toilets (p145) | Next Door property → `Next Door`; beyond → `Wrong` |
| **Several rooftops share the address with different occupants**, and no strong evidence says which one the result is under | None | — | **The rest of the parcel** (p136; Canadian Tire Gas+, p147) | Those rooftops → **`Can't Verify`** (p119); outside the parcel → **`Wrong`** |

**The deciding question is whether the buildings belong to the result.** When every building on the property is the result's own, any primary rooftop is `Perfect`, and "not clear which rooftop" is answered with the follow-up `No` (p116). When the rooftops share an address with other occupants and nothing says which is the result's, those rooftops are `Can't Verify` (p119), not `Perfect`.

**Address results.** When the result *is* an address that several buildings genuinely carry, a pin on any of those buildings is `Perfect` and a pin on the parcel or a support structure is `Approximate`: the apartment complex at 12112 Sugarloaf Key St (p179), and the five buildings at Merkuriuksentie 13, Helsinki (p150).

---

## Judging a pin from a screenshot

An agent cannot open the rating tool, so the user supplies screenshots of it for each result. Those images **are** the tool's map layers, the surface §9.2.1 requires the pin to be reconciled against. Judge them directly rather than asking the user to pre-judge them.

Read the frames in this order:

1. **Find the pin tip.** The head is only an indicator. A tall pin head can sit over a neighbouring roof while the tip is on the correct one.
2. **Locate the result from research, not from its address.** Use what research says the result is and where it trades (its own site, street imagery, an official venue map), plus the street layout and any labels in frame. The pin is rated independently of the address (p115). Two exceptions: for an **address result** the address *is* the result; for a **back office or a business with no physical location**, rate the pin by the address in the result, or `Can't Verify` when there is none (p231).
3. **Trace the property boundary.** Fences, walls, hedges, water and kerb lines are boundaries; a parcel includes half the road where a road is present. With no visible divider, drop an imaginary 90° line to the road or apply the Half 'n Half rule.
4. **Place the tip** against that boundary: on the rooftop → `Perfect`; inside the boundary but off the rooftop, same side of the street and same block → `Approximate`; on the first property to either side, same street name and side and block → `Next Door`; beyond the result's property and its neighbours → `Wrong`. Buildings with several rooftops, shared spaces, campuses and features without rooftops change these areas; use the sections below.
5. **Rate on the more generous layer (§9.3.3.1, p125).** "Always use the map layer in the TryRating tool that is more generous toward the pin", satellite/hybrid or vector, even when the layers are shifted across a whole city or region. **When the pin is off the rooftop in the satellite or hybrid frame, ask for the vector frame before finalising**: it can raise the rating. Where the vector map has no building contours, use the satellite frame to locate the buildings on the vector map, then rate there. Compare only the layers TryRating provides.

What to ask for:

| Frame | Why |
|---|---|
| Satellite or hybrid layer | Shows rooftops, parking and dividers |
| **Vector layer** as well, whenever the pin is off the rooftop in the satellite or hybrid frame | The more generous layer decides the rating (p125). A vector frame is usable; where it shows no building contours, place the buildings from the satellite frame |
| The result's building **and** its neighbours on both sides | `Next Door` and `Wrong` are relative judgements, so a cropped frame cannot tell them apart |
| Visible pin tip | The rating is about the tip |
| Scale bar, only if the frame supports a distance claim | Distance otherwise comes from coordinates |

Hard limits, and what to do about them:

- **No scale in an image.** Never infer distance from apparent pixel gaps. Use `../../tools/maps_distance.py` on the coordinates. Distance does not decide a pin rating, except for the 50 m transit figures (p168–178) and the 50 m rule for coordinate and "my location" queries (p263–264).
- **One fixed frame.** You cannot zoom, pan, or change layer. If the frame is ambiguous or wrongly zoomed, or the other layer could change the rating, **ask for another**. Do not guess, and do not retreat to `Can't Verify` when a better frame would settle it. `Can't Verify` is for evidence that does not exist, not for evidence you were not sent.
- **Say what you did.** The evidence line reads "pin judged from the supplied screenshot(s)", never anything implying the live map was explored.

If the user corrects what is in the frame (that is a car park, not a rooftop; those are two buildings, not one), accept it at once; they can zoom and switch layers and you cannot. If they dispute the **rating**, re-check it against the rules here and change it only if the guideline supports the change.

---

## Boundaries of the Feature

To rate pins, you must understand where a feature begins and ends. The boundaries of a feature always include half of the road when a road is present (p120).

### Property Boundaries
Boundaries can be:
- Fences, walls, garden plants/bushes
- Bodies of water (lakes, rivers, oceans)
- Other dividers
- Property boundaries confirmed by official sources
- If no divider exists → draw an imaginary 90-degree line to the road, or use the Half 'n Half rule

### Parking lots are never split

**Treat a parking lot or parking structure as belonging entirely to the feature** (§9.7, p166–167). Do **not** apply the Half 'n Half rule to it, even when the lot is shared and plainly does not belong to the feature alone. The shared lot is the feature's `Approximate` area, and it extends to the public road (Sourdough & Co, p166).

Where a structure can be verified as parking from satellite imagery (parked cars or parking-lot striping), treat the **whole structure** as a parking lot, on the assumption that it holds no businesses other than parking-related ones.

Half 'n Half still applies to the **street** and to qualifying **internal access roads**.

**Campus exceptions.** When a campus is the result, parking belongs to it only on the guideline's terms:
- **Single-complex campus:** a parking facility is included only if it is "owned by the POI and contiguous to the campus", meaning not separated from the campus by a street (p154).
- **Disneyland Park (p157):** "Parking lots separated by a road should not be included in the polygon." Utility buildings outside the public park premises are not included either.
- **Dispersed campus (Virginia Commonwealth University, p158):** a pin on a **standalone, campus-associated parking facility is `Wrong`**.

### Half 'n Half Rule
Extend the feature's boundaries to the **middle of the road**. This defines the outer limits of the Approximate area (p121).

It also applies between buildings: divide the space between two buildings in half to create a boundary. It applies to Next Door properties too (p117).

### Tennis Rule (for close calls)
- If the **tip** of the pin is still **touching** the boundary line → pin is **inside**.
- If the **tip** points **outside** → pin is **outside**.

---

## Single Rooftop Results

Standard buildings (homes, standalone businesses), §9.4, p129:

| Pin Position | Rating |
|-------------|--------|
| On the rooftop of the intended property | **Perfect** |
| Within the property boundaries, including on any rooftop that is not the intended one | **Approximate** |
| On the Next Door property | **Next Door** |
| Outside the property boundaries and Next Door; any pin outside the Approximate area in a shared space | **Wrong** |

Cases that decide real tasks:

- **Empty plot (86 Liberty St, p139–140).** A feature without a rooftop is `Perfect` anywhere within its boundaries. There is **no `Approximate`**. `Next Door` still exists.
- **High-density urban area (57 Neal Street, p140).** Next Door is to the left or right. The building behind is not Next Door because it has a different street address. Next Door boundaries include half of the street.
- **Corner house (44 Russel Square, p141).** On a corner, the Next Door property can be **behind** the result, as long as it shares the same street name. A property on another street (Montague Street) is not Next Door.
- **Rural area (100 Mulligan Rd, p142).** The Next Door property will often be large. This is expected.
- **Same block (1491 Kooser Rd, p142).** A neighbour on a different block is not Next Door.

### Residential property with more than one building

§9.4.1, p143. Where a home shares its parcel with a garage, shed or other outbuilding, the buildings are **not** equal:

| Pin Position | Rating |
|---|---|
| On the rooftop of **the house** (any of them, if several houses share the parcel), or on **any other structure that the evidence shows could also be a dwelling** | **Perfect** |
| Within the parcel, **including on a support or auxiliary building**: sheds, garages, greenhouses, playhouses, pergolas, doghouses | **Approximate** |
| The next-door property | **Next Door** |
| Outside the parcel and outside next door | **Wrong** |

The trap: a garage has a rooftop, so "pin is on a rooftop" reads as Perfect. It is **Approximate**, unless the evidence shows the structure could also be a dwelling: "If the evidence shows that any other structure on the property could also be a dwelling, it can also be rated Perfect" (p143).

---

## Multiple Rooftops on One Property

§9.5 (p144) has two kinds of multiple-rooftop result:

1. **Multiple-rooftop:** a POI that contains no other POIs and consists of more than one building. Primary rooftops are `Perfect`, the parcel is `Approximate`, Next Door properties are `Next Door`.
2. **Campus:** a university, or a medical, retail or other business complex, most often containing other public-facing POIs. The whole property is `Perfect`; there is no `Approximate` and no `Next Door`. See [Campus Results](#campus-results).

### One business, several buildings (§9.5.1, p144–151)

Single businesses or POIs that operate out of more than one building and generally contain no other businesses: factories, gas stations, apartment complexes, company headquarters, lumberyards, breweries, and similar.

| Rating | When |
|---|---|
| **Perfect** | Any primary rooftop on the property |
| **Approximate** | Within the property boundaries, including **support or auxiliary buildings**: guardhouses, dumpsters, storage sheds, donation bins, utility buildings, toilets |
| **Next Door** | The Next Door property |
| **Wrong** | Outside the property and the Next Door property |
| **Can't Verify** | See Can't Verify |

Follow-up: `Yes` when the evidence indicates the precise location; `No` when the result is on a parcel with multiple rooftops but it is not clear which rooftop it is under (p116).

Worked cases: Super Gaz, a gas station whose shop and pump canopy are both Perfect (p146); Bremac, three buildings at one address (p148); Fazerintie 2, a factory that has no Next Door area (p149); Merkuriuksentie 13, five apartment buildings sharing one address (p150); 33 Mile Roadhouse, whose storage shed is Approximate (p151).

### A business on a parcel shared with other businesses (Canadian Tire Gas+, p147)

The gas station shares its parcel with other businesses and a picnic area.

- **With** street imagery or other strong evidence for the gas station's rooftops: those rooftops are `Perfect`, follow-up `Yes`; the rest of the parcel is `Approximate`.
- **Without** it: all rooftops are `Can't Verify` and the rest of the parcel is `Approximate`.
- It is a shared parcel, so there is no `Next Door`, and anything outside the Approximate area is `Wrong` (p117, p124).
- When the result is the **whole business complex** containing the gas station, it is a campus and the entire parcel is `Perfect` (p147).

---

## Shared Rooftops and Shared Spaces

### Key Rule: No Next Door in Shared Spaces
A feature **cannot be Next Door** to another feature within the **same property boundaries**. Two buildings in the same shared parking lot or parcel can never be rated Next Door to each other (p117, p124).

No Next Door ratings are made outside the parcel or shared space either. Any pin falling outside the Approximate area in a shared space is **Wrong**.

### Which layout is it?

The townhouse Next Door rule belongs to one layout only: **"MULTIPLE STREET NUMBERS UNDER ONE ROOFTOP WITHOUT SHARED PARKING"** (p130). A strip mall, or any building in a shared parking lot, never uses it.

| Layout | With street imagery or strong evidence for the result's section | Without it |
|---|---|---|
| **Multiple street numbers under one rooftop, without shared parking**: townhouses, row buildings, patchwork rooftops (Breitensteinstrasse 77, p130–132) | That section `Perfect` (`Yes`). That section's property `Approximate`. The rest of the connected rooftop: `Next Door` for the immediately adjacent section's property, `Wrong` farther along | Whole rooftop `Perfect` (`No`). The property `Approximate`. The buildings to the left and right `Next Door` |
| **One building with multiple street numbers in a shared parking lot** (Supercuts, p132–133) | That section `Perfect` (`Yes`). **The rest of the connected rooftop and the shared lot `Approximate`** | Whole rooftop `Perfect` (`No`). The shared lot `Approximate` |
| **One building, one street number, multiple units, shared lot** (Subway #155, p133–134) | Same as Supercuts; a unit number in the address makes no difference | Same as Supercuts |
| **Several rooftops, one street number, multiple units, shared lot** (Samurai Sam's, p134–136) | Evidence for rooftop and unit: that section `Perfect` (`Yes`), the rest of the connected rooftop and the lot `Approximate`. Evidence for the rooftop only: whole rooftop `Perfect` (`No`), the lot `Approximate` | No evidence for the rooftop or unit, but evidence for the parcel: **all rooftops in the parcel `Can't Verify`, the parcel `Approximate`** |
| **One building, one street number, multiple businesses** (Circle K, p136–137) | That section `Perfect` (`Yes`). The rest of the connected rooftop and the parcel, including any other rooftops on it, `Approximate` | Whole rooftop `Perfect` (`No`). The parcel `Approximate` |
| **Store in a multi-storey mall** (H&M, p137–139) | The official mall directory counts as strong evidence: that section `Perfect` (`Yes`), the rest of the connected rooftop and the parcel `Approximate` | Whole rooftop `Perfect` (`No`). The parcel `Approximate` |
| **Shopping mall with a single rooftop, the mall is the result** (Westfield Valley Fair, p137) | Rooftop `Perfect`. Parking structures (the entire structure) and lots `Approximate`, out to half the street | — |

In every shared-parking layout, other buildings in the shared lot that are not connected to the Perfect location are also `Approximate` (p132–135), there is no `Next Door`, and anything outside the Approximate area is `Wrong` (p133).

**Townhouses in a shared lot.** The shared-lot rows say "This guidance also applies to residential buildings with shared rooftops, like townhouses" (p132–134). Townhouses that share a parking lot follow the shared-lot rows, not the first row.

**Unit numbers.** "Whether a result contains a unit number or not, the goal is to use the best available evidence to find the result's location" (p133; also p119).

### Shared Spaces with Through Roads
If the shared parcel has public roads running through it (p122–123):
- Apply the Half 'n Half rule to through roads.
- The through road is a boundary: the result's Approximate area stops at half the through road.
- Features on the other side of the through road are **Wrong**.

When Nordstrom is the result at Stanford Shopping Center, only the south part of the mall, up to half of Arboretum Rd, is `Approximate`; the north side is `Wrong` (p123). With no through road, the whole shared parcel is `Approximate` (Pho 2 Love, p124).

**Through roads** are part of the public road network and can be used to go places other than the specific parcel.

Internal access roads within the parcel can only be used as boundaries if ALL THREE conditions are met:
1. They continue all the way through the parcel
2. They have an exit and entrance to public roads at both ends
3. They are continuously and clearly separated from parking by curbs, barriers, road markings, do-not-cross lines or similar

If any condition is not met → the internal road is NOT a boundary.

---

## Campus Results

§9.5.2, p151–159. Campuses include universities, hospitals and **airports**, and can include shopping and strip malls with multiple rooftops, amusement parks, resorts and zoos (p151). Many campuses can be recognised by POIs inside the POI: stores in a multiple-rooftop mall, departments in a hospital, colleges in a university, terminals in an airport (p152). A result that is an address can also need the campus rule (p152).

**When the campus itself is the result, there is no `Approximate` and no `Next Door`.** Perfect or Wrong only.

| Rating | When |
|---|---|
| **Perfect** | Inside the campus or business-complex boundaries as determined by research: its buildings, any shared parking lots that belong to it, and Half 'n Half (p151) |
| **Approximate** | N/A |
| **Next Door** | N/A |
| **Wrong** | Outside those boundaries |

- **Polygons.** Map polygons may be missing or imperfect; rate against the true boundaries found by research (p152, p154).
- **Parking.** See the campus exceptions under [Parking lots are never split](#parking-lots-are-never-split): owned and contiguous only (p154), lots across a road excluded (Disneyland, p157), standalone campus-associated parking `Wrong` on a dispersed campus (VCU, p158).
- **Dispersed campus (p157–159).** A campus spread across a city. Pins on campus-associated, non-parking facilities are valid. Apply the single rooftop rules to a standalone, non-parking campus building; where two or more campus buildings are next to each other, apply the single-complex logic. A pin on a non-campus-associated building is `Wrong` (VCU, p158). A pin on a standalone, non-parking building associated with the campus is `Perfect` (Boston University, p159).

**When a specific building or POI inside a campus or shared space is the result**, only that POI's area is `Perfect`. The rest of the shared parcel is `Approximate` up to half of any through road, and beyond that is `Wrong` (Nordstrom, p123; Sephora inside Westfield Valley Fair, p248).

---

## Features Without Rooftops

> ### Which bands exist for which feature type
>
> The guideline switches `Approximate` and `Next Door` **off** for several feature types.
> Awarding a band that does not exist is a rating error, and it is the commonest mistake in
> this chapter. Check here before rating anything that is not an ordinary building.
>
> | Feature type | Perfect | Approximate | Next Door |
> |---|---|---|---|
> | Single rooftop / ordinary building | yes | yes | yes |
> | Residential property, multiple buildings | yes | yes | yes |
> | One business with several buildings (§9.5.1) | yes | yes | yes |
> | **Empty plot** (feature with no rooftop on a parcel) | yes | **N/A** | yes |
> | Shared space (strip mall, shopping centre, shared parcel) | yes | yes | **N/A** |
> | **Campus / business complex, when the campus IS the result** (includes airports) | yes | **N/A** | **N/A** |
> | **Street** | yes | **N/A** | **N/A** |
> | **Administrative division** (neighbourhood, locality, state, country) | yes | **N/A** | **N/A** |
> | **Natural feature** | yes | sometimes, see below | **N/A** |
> | **Transit POI** | yes | yes | **N/A** |
> | **Coordinate or "my location" query** | yes | **N/A** | **N/A** |

### Natural Features (Mountains, Rivers, Parks)

Turns on the feature's **defining feature**: the water for a river or ocean, the cliffs or peak for a mountain, the sand for a beach. Features bounded arbitrarily instead (parks, national forests) use their polygon, or where the polygon would be if the data existed.

| Rating | When |
|---|---|
| **Perfect** | On the defining feature, or inside the polygon for an arbitrarily bounded feature. Answers **Yes** to the precise-location follow-up |
| **Approximate** | Outside the defining feature but **still on the feature**: the slope of a mountain rather than its peak, the shore of a river or lake rather than the water |
| **Next Door** | **N/A** |
| **Wrong** | Anything meeting neither |

Two qualifiers: **not every natural feature has an Approximate area** (judge each one individually), and where the feature sits in an urban or suburban area you may apply the Half 'n Half rule (p160).

Note the difference from the old reading: Approximate is land **still part of the feature**, not adjacent land outside it.

### Transit POIs

§9.8, p167–178. Transit POIs include stops, stations, toll booths and terminals. If a transit POI meets the criteria for the Single Rooftop or Campus/Complex guidelines, use those (p167). Otherwise rate it on this table, which uses a **50-metre** figure. There is **no Next Door** for any transit POI.

| Rating | When |
|---|---|
| **Perfect** | On the transit POI's polygon, on the spot where a user would **wait** for transit, or inside the **entrance polygon** of an underground station. Answers **Yes** to the follow-up |
| **Approximate** | Within **50 m** of the waiting spot, or within station **parking lots and surrounding property** as far as Half 'n Half allows |
| **Next Door** | **N/A** |
| **Wrong** | Farther than **50 m** from the ideal location · within 50 m but **on a non-associated rooftop** · outside the Half 'n Half boundary |

The middle Wrong case is the one that catches people: being close enough is not sufficient if the pin lands on a building that has nothing to do with the stop.

#### Bus, Tram and Streetcar Stops
Usually at the roadside with a single boarding spot (p169). **Perfect** = the waiting spot itself. **Approximate** = within 50 m of it, inside Half 'n Half, and not on a building rooftop. **Wrong** = farther than 50 m, beyond half a city block from the waiting spot, beyond Half 'n Half, on a rooftop, or somewhere nobody would wait, such as an agricultural field.

In the Noriega St and 46th Ave example the satellite view puts the pin in the street, and the vector map is used because it is more generous (p169).

#### Stations with several rooftops or platforms (§9.8.2, p170–172)
Draw one polygon around the station's rooftops and platforms, as for a campus. If the vector view has a polygon for the POI, rate against it.
- **Perfect**: the station's polygon, its rooftops or platforms, or the area between them (San Jose Diridon, p170). A station with only a platform: where users wait, or the area between waiting spots (Sunnyvale, p171). A station with a building and an open platform: both count (Solana Beach, p172).
- **Approximate**: within 50 m of where users wait, or within station parking lots and surrounding property up to Half 'n Half.
- **Wrong**: farther than that.

A transit POI with a single rooftop uses the single rooftop rules (§9.8.3, p173).

#### Underground stations (§9.8.4, p173–178)
- **If the map has a polygon for the station, rate against it** (Jingu Marutamachi, p175).
- **Otherwise draw one entrance polygon.** Find at least three entrances, using street imagery or the transit provider's station map, and **connect them as the corners of one enclosed polygon** (p174). With only two entrances, draw Half 'n Half property boundaries around each and connect the closest points of the two (16th St Mission BART, p174). With one entrance, the polygon around it is the Perfect area (p175).
- **Perfect**: inside the entrance polygon and not on a building rooftop, unless that building contains a station entrance (p176–178). Exclude rooftops without an entrance from the polygon (p174).
- **Approximate**: within **50 m of the polygon**, measured from the polygon's edge rather than from a single entrance, or within the property that Half 'n Half covers (p173–177). "If the pin falls on any other building within the polygon, rate it Approximate" (p173).
- **Wrong**: more than 50 m outside the polygon, or outside the Half 'n Half area.

Grand Central Terminal (p173) is a station with its own building: its rooftop is Perfect, its parking lots and surrounding property up to Half 'n Half are Approximate, and anything farther is Wrong.

#### Airports and other large transit hubs
- **An airport as the result is a campus** (p151; airport screenshot, p153). The whole airport inside its researched boundary is `Perfect`, with **no `Approximate` and no `Next Door`**; outside is `Wrong`.
- **A terminal as the result is a POI inside that campus** (p152). It is `Perfect` on its own rooftops according to the official airport map (Terminal 8, JFK, p248). The guideline has no worked case of a terminal pin elsewhere on the airport. The nearest rule is a POI inside a campus or shared space (above): the rest of the shared parcel is `Approximate` up to half of any through road, and there is no `Next Door`.
- **Ferry ports, bus terminals and other hubs**: pick the matching rule by structure. A campus-like hub with POIs inside it uses the campus rule, a station with several rooftops or platforms uses §9.8.2, and a single building uses the single rooftop rules.

### Parking lots and structures as the result
The guideline has no worked case of a parking lot as the result. The general rule applies: "All features that do not have a rooftop will be rated as Perfect if the pin is dropped within the boundaries of the feature" (p139). A parking structure is a building, so the single rooftop rules apply to it.

### Streets

**There is no `Approximate` and no `Next Door` for a street result.** The scale is Perfect or Wrong. A pin *near* the street but not on it is **Wrong**, not Approximate.

| Rating | When |
|---|---|
| **Perfect** | Anywhere on the street, including **medians**, **physical road dividers**, **bridges that are part of the street**, and **intersections the street passes completely through** |
| **Approximate** | **N/A** |
| **Next Door** | **N/A** |
| **Wrong** | Everything else, including **sidewalks** and **intersections the street does not pass through** |

Three details that decide real cases:

- **Sidewalks are not part of the street.** A pin on the pavement is Wrong.
- **Intersections only count where the street passes completely through.** For Jersey St in
  NYC, the Lafayette St intersection is Perfect because Jersey passes through it; the
  Mulberry St and Crosby St intersections are **Wrong**, because Jersey does not.
- **A divider still counts even in water.** A pin on the physical divider of a bridge
  (Highway 92 on the San Mateo–Hayward Bridge) is Perfect even though it falls over water.

If the satellite view and the vector map disagree on where the street edge is, **use the
most favourable layer** (p164). A `Perfect` street pin answers **Yes** to the precise-location
follow-up.

### Administrative Divisions (neighbourhood, locality, state, country)

**No `Approximate`, no `Next Door`.** Perfect or Wrong only.

- **Perfect** = anywhere inside the division's boundary or polygon. Answers **Yes** to the
  precise-location follow-up.
- **Wrong** = anywhere outside it.

---

## Coordinate and "my location" queries

§10.9.2, p263–265. Pin and relevance are rated separately, using a 50 m radius around the queried coordinates, or around the user location for "my location" queries and their variants ("current location", "where I am").

- A pin inside the 50 m radius is `Perfect`; a pin outside it is `Wrong`.
- The pin and the result title need not match: a United Furniture Club result whose pin sits at the queried coordinates is `Perfect` on pin, even though relevance is `Bad` (p265).
- If no result can be found within 50 m, the closest address or street up to 100 m away is accepted, and beyond that, depending on the market, a locality or sub-locality (p264).

---

## Map View Layers

§9.3.3.1, p125. This is step 5 of [Judging a pin from a screenshot](#judging-a-pin-from-a-screenshot), and it applies to every pin.

When satellite imagery and the vector map place the pin differently:
- **Always use the layer that is more generous toward the pin.**
- If the pin is on the rooftop in satellite but in the parking lot on vector → use satellite (rooftop = better rating). The reverse holds just as well: if vector is the more generous layer, rate on vector (Noriega St bus stop, p169).
- Even for major shifts between layers across an entire city or region, rate by the most generous layer.
- When the vector map has no building contours, use satellite as a reference to locate the buildings on the vector map, then rate on the vector map. If satellite imagery is unavailable, use your best judgement.
- Compare only the vector and satellite views TryRating provides.

---

## Pin Display Issues

### Leaning Buildings
Satellite photos can show buildings that appear to lean, so that the rooftop appears displaced from the building's base (p126–128).
- **Do NOT trust satellite alone** for leaning buildings.
- Research the building's true location using vector views, hybrid views, street imagery and reliable online map resources.
- Rate based on the building's **actual location** as confirmed by research. A pin off the rooftop but on the property, including on any rooftop that is not the intended one, is `Approximate`.
- If no reliable resources are available and the pin is not objectively wrong → **Can't Verify** (leave a comment).

In the Langham Place example (p127–128), a pin that appears to sit on the leaning tower in satellite is actually on the Jollibee at 16 Argyle Street, across the street. Jollibee cannot be seen in satellite view, but reliable resources confirm its location, so the pin is `Perfect` for Jollibee.

### Missing Pins
- If the pin is completely missing, the tool shows a map centred on the intersection of **De Anza Blvd and Stevens Creek Blvd**. A missing pin is **Wrong** (p129).
- If pins are missing **5 or more times in a row** → release the task for technical reasons and explain why in the comments (p115).

### Pin at 0,0 Coordinates
- If the pin falls on latitude 0, longitude 0 (in the Atlantic Ocean off the east coast of Africa) → **Wrong** (p129).
- Explain a missing or 0,0 pin in the comment.

---

## Research Resources for Pin Accuracy

Rate pin placement using consensus from **multiple reliable online resources**, including both aerial and street-level views whenever possible (§9.2.1, p119):

1. **Reliable online map resources**, including vector and hybrid views
2. **Street imagery**, also from claimed social media, crowdsourced review sites and primary publications
3. **Official venue maps and directories**, which may contain information not in street imagery
4. **Government business and property registries**
5. **Official government maps**: land registry/cadastre, GIS maps

**Critical**: after researching elsewhere, always verify pin placement using the TryRating tool's own layers. Rate on what you can see in TryRating, even if you gathered coordinates elsewhere.

---

## Pin comments

Any pin rating other than `Perfect` needs a comment (p18).

- **Give the correct location as coordinates.** The guideline's own example: `Wrong pin: correct location is: 52.368067, 4.895389` (p18).
- **When the pin was hard to determine, or could not be verified**, the comment also carries the coordinates and links to the resources used (p119). This covers every `Can't Verify`, including a leaning building with no reliable resources (p126).
- **A missing pin or a pin at 0,0**: say so in the comment (p129).
- Link only pages you actually opened.
