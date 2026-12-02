# EV questions — rules for each question

Source: the inline guideline, transcribed at
`TELUS-TASKS/POI with Correction - EV/POI with Correction - EV.md`. Options marked
**unconfirmed** come from the guideline's wording, not the live dropdown. Replace them
with the real options once seen, and add the date.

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

## 1. Does the EV Charger exist at this location? (seen 2026-12-02; options unconfirmed)

| Evidence | Answer |
|---|---|
| Listed on the network OW (even if on no 3rd-party site, even with no street view) | **Yes** |
| Exists, at least one port works | **Yes** |
| Exists, **every** port out of service (recent PlugShare reviews or the OW status) | **Yes, but it appears to be out of service** |
| Not on the OW, PlugShare or imagery after the nearby-address search; removal seen in imagery or reviews | No |
| Conflicting or too thin to decide | Can't Verify (if offered) |

## 2. How did you verify existence? (unconfirmed)

Tick what you found: OW only → *Official Network Website*. OW + PlugShare → add *3rd Party
Website (recent photos/reviews)*. OW + PlugShare + street view → add *Street Imagery*.

## 3. Who can access/use the charger? (unconfirmed: Public / Restrictions apply)

- Default **Public** when no source says otherwise.
- **Restrictions apply** when reviews or the OW say customers, employees, fleet or residents
  only, or "NO PUBLIC ACCESS". Also car dealerships, hotels and private employment buildings.
  **Quote the restriction in Comments.**
- Public: malls, parking lots with no boundaries, street chargers.

## 4. Name (unconfirmed: Yes / No)

- Correct = the **network** (ChargePoint, EVgo, Semaconnect, Blink, eMP, NCS…) or the
  **sub-operator** named on the charger. The sub-operator is the one that provides the
  charging, not the owner of the building.
- The host building's name (`Westfield Mall`, `Union Square Garage`) → **No**. This
  overrides base §5.2.3.
- No photo or street view, but the location is on that network's OW → **Yes**.

## 5. Category (unconfirmed: Correct / Incorrect)

| Site | Legacy | Modern |
|---|---|---|
| AC only | `auto.evcharger` | `transportation.ev_charging_station` |
| ≥1 DC port | `auto.evcharger.dcfast` | `transportation.ev_charging_station.ev_fast_charging_station` |
| Tesla Supercharger | `auto.evcharger.teslasupercharger` | `transportation.ev_charging_station.ev_fast_charging_station` |

Correct in the same family (legacy or modern) the listing uses, with an ID from the Category
Reference List. A mixed AC+DC site takes the DC category.

## 6. What type of an EV Charger is this? (unconfirmed: Fast Charger (DC) / slow-AC option)

- **AC or DC decides, not kW.** Every AC charger is slow, even 19 kW.
- **At least one DC port → Fast Charger (DC).** If both types are there, follow the category:
  `dcfast` with both confirmed → Fast Charger (DC).
- DC clues: CHAdeMO, CCS1/CCS2/Combo, Tesla Supercharger, Level 3, voltage > 240 V (usually
  ≥ 400 V). AC clues: J1772/Type 1, Mennekes/Type 2 (as a socket or tethered AC), Level 1/2,
  ≤ 240 V. NACS/Tesla can be either: a Supercharger is DC, a Destination or Wall Connector is
  AC.
- The guideline's AC/DC reference image failed to load. Only the text rule above is available.

## 7. Is the Pin location within eyesight of the charger? (unconfirmed: Yes / No + reason)

See SKILL.md "Pin, the strict rule". Reasons, in the guideline's order: Wrong side of the
street · Under 25m, but not within Eyesight · Over 25m, but under 50m, but not within
Eyesight · Over 50m away. Tools: street view, PlugShare photos (any age if the source has
recent reviews; example spot https://photos.plugshare.com/photos/374543.jpg), satellite
2D/3D with labels off, and the parking-lot shape compared with the photos.

## 8. Is the ApplePay flag set correctly? (unconfirmed: Yes / No / Cannot Verify / Not Provided)

| Free charging (verified) | ApplePay listed | Answer |
|---|---|---|
| Free | False | Yes |
| Free | True | No (correction `False`) |
| Not free | True or False | **Cannot Verify**, unless a phone call, review or station image proves Apple Pay is or isn't accepted |
| — | blank | **Not Provided** |

## 9. Are the connector types correct? (unconfirmed: "Yes, all are correct" / …)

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

## 10. Is the free charging flag set correctly? (unconfirmed: Yes / No / Not Provided)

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

## 11. Power, Voltage and Current for each connector (unconfirmed)

- Connectors are numbered by EV Table row: row 1 = `Connector1`.
- Wrong value → `Incorrect: Connector1, power - 50 kW`. Absent value or column →
  `Missing parameter: Connector1, amperage: 200A`. Several go in the same box, one per line.
- Compare with the OW station page or PlugShare (within a year). Typical values: J1772
  L2 ≈ 6.6–7.2 kW / 208–240 V; CHAdeMO 50 kW / ~400–500 V; CCS 50–350 kW / 400–1000 V.
  These are only for spotting likely errors, never as evidence.

## 12. Hours

- From the OW, or 3rd-party pages of the charger or its parent.
- **24/7 without a stated source:** parking lots with no gates, 24/7 garages, street
  chargers, and dealership lots with no physical boundary.
- Gated lots, or lots with set hours, take the **parent POI's hours**.
- Absent → `Not Provided`, then a single-line correction or `NA`.

## 13. Number of ports

- Ports = cords or plugs that go into the car. Count cords coming out of the units in
  photos or street view. The guideline's ChargePoint example counts **5**.
- The listing counts the whole location, not one unit.
- Correction: digits only.

## 14. Phone

- Present: rate with base §8 (Correct / Incorrect / Can't Verify).
- Absent → `Not Provided`, then the station's support number in E.164, or `NA`.
  **Open point:** the guideline doesn't say whether a network-wide driver-support number
  counts. Use one only if the station page or the unit's signage shows it, and say so in
  the comment.

## 15. URL

- Correct = the network's website (`https://www.evgo.com/` for an EVgo listing). A deep
  link to the station page is also correct.
- No network → the PlugShare location page is correct.
- Registry, directory or host-building pages → not the charger's URL.
- No `Can't Verify`. `Partially Correct` exists for URLs only. Use it for the right network
  with a wrong region or page.
- Absent → `Not Provided`, then the network or PlugShare URL.
