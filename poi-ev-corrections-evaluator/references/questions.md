# EV questions — rules for each question

Source: the inline guideline, transcribed at
`TELUS-TASKS/POI with Correction - EV/POI with Correction - EV.md`. The **live options**
(confirmed 2026-12-02) are in SKILL.md "Questions". Each heading below gives the live
question with its options. Sections 5, 8, 10, 13 and 14 cover guideline topics the
current form doesn't ask: use them only if such a question appears.

## Sources and recency

| Source | Use for | Recency |
|---|---|---|
| Network official website (OW): station map or station page | Existence (enough on its own for "Yes"), attributes (preferred), name, URL | — |
| PlugShare and other aggregators (Chargemap, Chargefinder, Chargehub, AFDC) | Operational status | Reviews or photos from the **last 6 months** |
| Same | Attributes: ports, connectors, level, power, category, hours, access | Updated **within a year** |
| Street view, satellite 2D/3D | Existence, pin, port count, signage | Not needed, as long as the chargers are visible |
| Supplier's own dataset | **Never** to verify its own coordinates | — |

Network maps: ChargePoint https://eu.chargepoint.com/charge_point · EVgo
https://www.evgo.com/charging-locations/ · Volta https://voltacharging.com/charge/ · Blink
https://www.blinkcharging.com/blink-map · Tesla https://www.tesla.com/findus/list · Electrify America
https://www.electrifyamerica.com/locate-charger/ · FLO https://www.flo.com/drivers/map/ ·
Francis Energy https://francis.energy/network · ZEF Energy https://www.zefenergy.com/network.
Aggregators: https://www.plugshare.com · https://afdc.energy.gov/stations/#/find/nearest ·
https://chargemap.com/map · https://chargefinder.com/en/search · https://chargehub.com/map/#/en/map

**Can't find it?** Click the vendor's Lat/Long in the tool, search for nearby POIs to get
another address, then search the OW or PlugShare embedded map with that address.

## 1. Does the EV Charger exist at this location? — Yes / Yes, but it appears to be out of service / No / Not Sure

| Evidence | Answer |
|---|---|
| Listed on the network OW (even if on no 3rd-party site, even with no street view) | **Yes** |
| Exists, at least one port works | **Yes** |
| Exists, **every** port out of service (recent PlugShare reviews or the OW status) | **Yes, but it appears to be out of service** |
| Not on the OW, PlugShare or imagery after the nearby-address search; removal seen in imagery or reviews | No |
| Conflicting or too thin to decide | **Not Sure**, then explain in the free-text box |

**Not on the network's store finder** (worked case 2026-12-02, EVgo Savi Ranch: the EVgo
city page listed only another site). Never answer `Yes` from a search snippet: open the
store finder itself. Then let street view decide:

| Street view | Answer · follow-up |
|---|---|
| Network units still standing | Yes, but it appears to be out of service · *Not listed on Official Network Website* |
| Units removed, or empty bays | No · *Visual Evidence* |
| No usable imagery | No · *Official Website states business is closed, or not listed on store finder* |

Use *Visual Evidence* whenever street view shows the units gone, even if the store finder was also checked:
the imagery is the more direct proof.

If PlugShare shows working check-ins from the last 6 months despite the missing listing,
`Yes` is defensible. Explain it in the comment.

Follow-ups: **No** → *How do you know it doesn't exist?* (Visual Evidence · Official Website
states business is closed, or not listed on store finder · News Article · Web Research).
**Out of service** → *How do you know it's out of service?* (Not listed on Official Network
Website · 3rd Party Website (recent photos/reviews) · Street Imagery · Other (add comments)).
**Not Sure** → a free-text reason. All three end the task after Comments.

## 2. How did you verify existence? — Official Website / 3rd Party Website (recent photos/reviews) / Visual Evidence / Other (add comments)

The guideline says to tick every source (OW, + PlugShare, + street view). The live control
looks like a single-select dropdown. If it accepts only one, pick the **strongest source you
used**: Official Website > 3rd Party Website (recent) > Visual Evidence (street view or
satellite). Use *Other (add comments)* for AFDC or other datasets, and name them in the
comment. If it lets you select several, select every source you used.

## 3. Who can access/use the charger? — Anyone, it's public / Restrictions apply / No one, it is residential / Other

- Default **Public** when no source says otherwise.
- **Restrictions apply** when reviews or the OW say customers, employees, fleet or residents
  only, or "NO PUBLIC ACCESS". Also car dealerships, hotels and private employment buildings.
  **Quote the restriction in Comments.**
- Public (**Anyone, it's public**): malls, parking lots with no boundaries, street chargers.
- **No one, it is residential**: a home or private residential charger (apartment
  resident-only chargers count as restricted unless the listing is a private home).

## 4. Name — Correct / Partially Correct / Incorrect / Not Provided

- Correct = the **network** (ChargePoint, EVgo, Semaconnect, Blink, eMP, NCS…) or the
  **sub-operator** named on the charger. The sub-operator is the one that provides the
  charging, not the owner of the building.
- The host building's name (`Westfield Mall`, `Union Square Garage`) → **No**. This
  overrides base §5.2.3.
- No photo or street view, but the location is on that network's OW → **Correct**.
- **Partially Correct**: the right network with extra or wrong words (e.g. `EVgo Fast
  Charging - Mall Garage`, or the parent brand where the charger shows a sub-operator).
  **Not Provided**: the name is blank.

## 5. Category (not asked on the current form)

| Site | Legacy | Modern |
|---|---|---|
| AC only | `auto.evcharger` | `transportation.ev_charging_station` |
| ≥1 DC port | `auto.evcharger.dcfast` | `transportation.ev_charging_station.ev_fast_charging_station` |
| Tesla Supercharger | `auto.evcharger.teslasupercharger` | `transportation.ev_charging_station.ev_fast_charging_station` |

Correct in the same family (legacy or modern) the listing uses, with an ID from the Category
Reference List. A mixed AC+DC site takes the DC category.

## 6. What type of an EV Charger is this? — Fast Charger (DC) / Slow Charger (AC) / Tesla Supercharger / Not Sure

- **Tesla Supercharger** has its own option: pick it for a Supercharger site.
- **AC or DC decides, not kW.** Every AC charger is slow, even 19 kW.
- **At least one DC port → Fast Charger (DC).** If both types are there, follow the category:
  `dcfast` with both confirmed → Fast Charger (DC).
- DC clues: CHAdeMO, CCS1/CCS2/Combo, Tesla Supercharger, Level 3, voltage > 240 V (usually
  ≥ 400 V). AC clues: J1772/Type 1, Mennekes/Type 2 (as a socket or tethered AC), Level 1/2,
  ≤ 240 V. NACS/Tesla can be either: a Supercharger is DC, a Destination or Wall Connector is
  AC.
- The guideline's AC/DC reference image failed to load. Only the text rule above is available.

## 7. Is the Pin location within eyesight of the charger? — Yes / No / Not Sure / Missing

See SKILL.md "Pin, the strict rule". Reasons, in the guideline's order: Wrong side of the
street · Under 25m, but not within Eyesight · Over 25m, but under 50m, but not within
Eyesight · Over 50m away. Tools: street view, PlugShare photos (any age if the source has
recent reviews; example spot https://photos.plugshare.com/photos/374543.jpg), satellite
2D/3D with labels off, and the parking-lot shape compared with the photos.

## 8. ApplePay (not asked on the current form)

| Free charging (verified) | ApplePay listed | Answer |
|---|---|---|
| Free | False | Yes |
| Free | True | No (correction `False`) |
| Not free | True or False | **Cannot Verify**, unless a phone call, review or station image proves Apple Pay is or isn't accepted |
| — | blank | **Not Provided** |

## 9. Are the connector types correct? — Yes, all are correct / No, SOME are correct, some are incorrect / No, ALL are incorrect / No, SOME are missing / No, ALL are missing / Not Sure

- Rate **types**, not counts. A count difference belongs to Ports.
- **CCS (Combo) ≡ CHAdeMO**, so either one satisfies the other. Mennekes = Type 2.
  CCS = Combo.
- A type present on the listing at least once → not missing. On the guideline's own examples
  (OW 2× Mennekes + 2× CHAdeMO + 2× Combo; listing 2× CHAdeMO + 1× Mennekes) the answer is
  **Yes, all are correct**.
- If a type on site has no equivalent in the listing (for example, J1772 on site and no AC
  connector listed), the answer is "missing" or "incorrect". Use the option text the screen
  gives.
- GB 3-pin square plugs aren't EV connectors. A listed one is incorrect.
- One EVSE carrying CCS + CHAdeMO: one correct type makes that EVSE correct.

## 10. Free charging (not asked on the current form)

True = free, False = not free.

| OW or source | Listed flag | Answer · correction |
|---|---|---|
| Fee shown | blank | Not Provided · `False` |
| Fee shown | True | No · `False` |
| Fee shown | False | Yes |
| "Free" shown | True | Yes |
| "Free" shown | False | No · `True` |
| "Free" shown | blank | Not Provided · `True` |

Big paid networks (EVgo, Electrify America, ChargePoint DC, Tesla) are paid unless the
station page says free. Confirm on the station page anyway.

**Not Sure** when the site's connector list can't be found anywhere recent.

## 11. Are the Level, Power, Voltage and Current (Amperage) provided correctly for each connector? — Yes, ALL connector parameters are correct / No, SOME parameters are incorrect or missing / Not Sure

- The question isn't starred, but answer it when the evidence allows.
- An EV Table with **no Current column at all** isn't "missing" on that alone: the guideline's
  "missing" correction needs the real amperage. If no source gives amperage, rate the values
  that are shown, and use **Not Sure** if even those can't be checked.
- Connectors are numbered by EV Table row: row 1 = `Connector1`.
- Wrong value → `Incorrect: Connector1, power - 50 kW`. Absent value or column →
  `Missing parameter: Connector1, amperage: 200A`. Several go in the same box, one per line.
- Compare with the OW station page or PlugShare (within a year). Typical values: J1772
  L2 ≈ 6.6–7.2 kW / 208–240 V; CHAdeMO 50 kW / ~400–500 V; CCS 50–350 kW / 400–1000 V.
  These are only for spotting likely errors, never as evidence.

## 12. Are the Hours describing when the charger can be accessed correct or make sense? — Yes / No / Not Sure / Not Provided

- From the OW, or 3rd-party pages of the charger or its parent.
- **24/7 without a stated source:** parking lots with no gates, 24/7 garages, street
  chargers, and dealership lots with no physical boundary.
- Gated lots, or lots with set hours, take the **parent POI's hours**.
- Absent → `Not Provided`, then a single-line correction or `NA`.

## 13. Number of ports (not asked on the current form)

- Ports = cords or plugs that go into the car. Count cords coming out of the units in
  photos or street view. The guideline's ChargePoint example counts **5**.
- The listing counts the whole location, not one unit.
- Correction: digits only.

## 14. Phone (not asked on the current form)

- Present: rate with base §8 (Correct / Incorrect / Can't Verify).
- Absent → `Not Provided`, then the station's support number in E.164, or `NA`.
  **Open point:** the guideline doesn't say whether a network-wide driver-support number
  counts. Use one only if the station page or the unit's signage shows it, and say so in
  the comment.

## 15. Website — Correct / Incorrect / Partially Correct / Not Provided

- Correct = the network's website (`https://www.evgo.com/` for an EVgo listing). A deep
  link to the station page is also correct.
- No network → the PlugShare location page is correct.
- Registry, directory or host-building pages → not the charger's URL.
- No `Can't Verify`. `Partially Correct` exists for URLs only. Use it for the right network
  with a wrong region or page.
- Absent → `Not Provided`, then the network or PlugShare URL.
