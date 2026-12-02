---
name: poi-ev-corrections-evaluator
description: Evaluate TELUS "POI with Correction - EV" tasks, which rate an EV charging location. Use when the Task Type header reads "POI with Correction - EV"; when the first question is "Does the EV Charger exist at this location?"; when the listing shows Network, Number of Ports, Free Charging, Access and an EV Table (Connector Type, Level, Power, Voltage); when the category is auto.evcharger or transportation.ev_charging_station; or when the form asks about ApplePay, connector types, charger type (Fast Charger (DC)), "Who can access/use the charger?" or "Is the Pin location within eyesight of the charger?". NOT POI with Corrections (2 pins), and NOT the plain POI Evaluation task.
---

# TELUS POI with Correction - EV

## What this task is

One **EV charging location**, with at least one EVSE and at least one connector, rated field by field, with a
correction for every wrong or missing value. The unit is the whole location, not a single charging unit: the
network's website usually describes the whole site.

The project is "based off of the POI Evaluation Guidelines", so **read `../poi-evaluation-evaluator/SKILL.md`
first** for the general method: research tiers, the Pin Drop rule and comment style. Then apply the inline EV
guideline, which **wins on every point where the two differ**. The differences that matter most:

| Topic | Base POI rule | EV rule (wins) |
|---|---|---|
| Pin | §7.8.1: anywhere on the parking facility is Perfect; Next Door exists | **Within 25 m AND in eyesight AND on the correct side of the street**, or inside the host POI's polygon. Otherwise Incorrect, with a reason |
| Name | Charger company **or** host facility (`Union Square Garage EV Charger`) | The **network or sub-operator name** on the charger. The host building's name is wrong |
| URL | Official website of the POI | The network's website (`www.evgo.com` for EVgo). No network → the PlugShare page |
| Phone, Hours, URL absent | `OK Without` for unattended POIs | `Not Provided`, then a researched value or `NA` |
| 3rd-party sources | Reliable tier | PlugShare and similar count if **updated within a year**. For "is it operational", reviews or photos from the **last 6 months** |
| Extra questions | — | Existence, verification sources, access, charger type, ApplePay, connectors, free charging, power/voltage/current, ports |

When this skill says nothing on a point, the base skill applies.

## File locations

- Inline guideline, transcribed: `TELUS-TASKS/POI with Correction - EV/POI with Correction - EV.md` (the source
  PDF in the same folder is image-only). Quote from the transcription.
- Base guideline: `TELUS-TASKS/POI Evaluation/POI Evaluation.pdf`, through the base skill.
- Transcription template: `TELUS-TASKS/task-templates/poi-ev-corrections.md`. You fill it from the screenshots.
- Per-question rules: `references/questions.md`. Correction formats: `references/corrections-format.md`.

## Input: screenshots only

The user sends **screenshots of the task**. Read everything off the images yourself.

1. **Transcribe** the listing into the template format and save it as `TELUS-TASKS/url_content/ev-<network>-<id>.md`
   (use the Request ID). Never overwrite `TELUS-TASKS/task.md`. Copy values exactly. Write `not provided` for a
   field label with nothing after it (Phone, Free Charging, Apple Pay). Copy every EV Table row in order: row 1 is
   `Connector1`.
2. **Run the recon** (below).
3. **Research** in this order: the network's own station map (links in `references/questions.md`) → PlugShare →
   street view and satellite (2D and 3D) in the tool. Use AFDC as well for US sites.
4. **Answer** with the paste-ready block under Output.

## Mandatory recon gate

```bash
python3 telus-ai-skills/poi-ev-corrections-evaluator/scripts/ev_recon.py TELUS-TASKS/url_content/ev-<name>.md
```

The script reads only the listing. It does no web lookups. It reports:

- AC or DC for each connector, from the connector type, the level and the voltage. It then gives the expected
  **charger type** and **category** (legacy or modern, matching the form the listing uses).
- Connector families, with CCS ≡ CHAdeMO, Mennekes ≡ Type 2 and Combo ≡ CCS. It flags UK 3-pin plugs.
- Whether **Number of Ports** matches the EV Table's row count. A mismatch is only a hint: ports are counted on
  site, as cords.
- The Free Charging and ApplePay logic, and which fields are `Not Provided`.
- Pin, phone, URL and hours strings in the listing that would fail the correction formats.

It can't see the site, so it can't rate existence, eyesight, access or the real port count. Those come from your
research.

## Questions

**Only the first question has been seen on screen** (2026-12-02): *Does the EV Charger exist at this location?
\** with a Select… dropdown, then Comments. The rest follow the guideline's headings, and the answer options are
taken from its wording. **The first time a later question appears, record its real options** in
`references/questions.md` (replace the "unconfirmed" mark) and tell the user if they differ.

| # | Question (guideline heading) | Options (✓ seen · ~ from guideline text) |
|---|---|---|
| 1 | Does the EV Charger exist at this location? \* | ✓ dropdown. ~ Yes · Yes, but it appears to be out of service · No · Can't Verify |
| 2 | How did you verify existence? | ~ checkboxes: Official Network Website · 3rd Party Website (recent photos/reviews) · Street Imagery |
| 3 | Who can access/use the charger? | ~ Public · Restrictions apply |
| 4 | Is the name the name of the network or the name on the charger? | ~ Yes · No (+ correction) |
| 5 | Category | ~ Correct · Incorrect (+ ID from the Category Reference List) |
| 6 | What type of an EV Charger is this? | ~ Fast Charger (DC) · a slow / AC option |
| 7 | Is the Pin location within eyesight of the charger? | ~ Yes · No → **Why is the Pin Incorrect?**: Wrong side of the street · Under 25m, but not within Eyesight · Over 25m, but under 50m, but not within Eyesight · Over 50m away (+ pin correction) |
| 8 | Is the ApplePay flag set correctly? | ~ Yes · No · Cannot Verify · Not Provided |
| 9 | Are the connector types correct? | ~ Yes, all are correct · (some incorrect / missing) |
| 10 | Is the free charging flag set correctly? | ~ Yes · No · Not Provided (+ True/False) |
| 11 | Are the Power, Voltage and Current correct for each connector? | ~ Yes · No / Missing (+ connector-parameter correction) |
| 12 | Hours | Present: Correct · Incorrect · Can't Verify. Absent: Not Provided (+ correction or NA) |
| 13 | Number of ports | ~ Yes · No (+ numeric correction) |
| 14 | Phone | Present: Correct · Incorrect · Can't Verify. Absent: Not Provided (+ E.164 or NA) |
| 15 | URL | Present: Correct · Incorrect · Partially Correct (**no Can't Verify**). Absent: Not Provided (+ URL or NA) |
| 16 | Comments | Free text |

The project may leave out some attribute questions. Answer only what appears. **Fill every correction box that
appears**, using `NA` only after a real search.

The rules for each question, with the guideline's own examples, are in `references/questions.md`. Read them before
rating. The rules that most often change the answer:

- **Existence "Yes"** needs only the network's website. "Out of service" only if **every** port is down.
- **Fast Charger (DC)** if at least **one** port is DC. AC versus DC decides, not kW.
- **Connectors:** CCS and CHAdeMO are interchangeable. A type that appears at least once is not "missing"; a count
  difference changes **Ports** instead.
- **Ports** = cords or plugs coming out of the units. A dual-cord unit counts 2.
- **ApplePay:** free → should be False. Paid → `Cannot Verify` unless proof exists. Blank → `Not Provided`.
- **Access:** public unless a source says otherwise. Dealerships, hotels and private employers are restricted.
  Malls, open lots and street chargers are public.
- **Hours:** an open, ungated lot is `24/7`, even at a dealership. A gated lot takes the host POI's hours.

## Pin, the strict rule

The 25 m eyesight rule, not base §7.8.1:

1. Find the actual chargers: PlugShare photos, then street view, then satellite in 3D. Turn map labels off to see
   the parking bays.
2. Measure from the pin to the chargers with the tool's ruler.
3. **Correct** = ≤ 25 m **and** visible from the pin (no building, tree line or two rows of parked cars in between)
   **and** on the correct side of the street. Also Correct: a pin more than 25 m away that lands **inside the host
   POI's polygon** (mall, hospital, park grounds).
4. Otherwise **Incorrect**, with the first reason that fits: wrong side of the street → under 25 m but not in
   eyesight → 25–50 m and not in eyesight → over 50 m.
5. **Correction:** get it from the tool's Pin Drop place card, placed on the charger bays, six decimals, no `: zoom`
   suffix (base §7.10.1). An agent can't click the map, so describe where to drop the pin using landmarks in the
   screenshot.
6. Don't verify coordinates with the supplier's own dataset (for example, PlugShare if PlugShare is the vendor).

The bottom-left readout (`33.871997,-117.736789 : 19`) is the **map centre and zoom**, not the pin. Rate the listed
`Pin red (Lat/Long)`.

## Corrections

Formats are in `references/corrections-format.md`. Check each one:

```bash
python3 telus-ai-skills/poi-ev-corrections-evaluator/scripts/ev_check.py <phone|pin|url|hours|ports|bool|country|connector> "<value>"
```

## Comments

Put the question name first. Separate questions with `;` and a new line. Give the source URLs and the date of the
reviews or photos you relied on. Any access restriction **must** be in the comment (guideline).

```text
Existence: Listed on EVgo station map (https://www.evgo.com/...) and PlugShare check-ins Nov 2026;
Ports: 4 cords seen in PlugShare photo dated 2026-10-14, listing says 3;
Free charging: EVgo shows per-kWh pricing, so false
```

## Output

One block in form order, showing only questions that appear. Put a one-line reason under anything not
Correct/Yes:

```text
Does the EV Charger exist: Yes
How verified: [x] Official Network Website  [x] 3rd Party Website  [x] Street Imagery
Who can access: Public
Name: Yes
Category: Correct
Charger type: Fast Charger (DC)
Pin within eyesight: No → Over 25m, but under 50m, but not within Eyesight
  Pin correction: (drop on the four bays at the NE corner of the lot, beside the solar canopy)
ApplePay: Not Provided → correction: (only if a box appears) NA
Connector types: Yes, all are correct
Free charging: Not Provided → correction: False
Power/Voltage/Current: Yes
Hours: Correct
Number of ports: No → correction: 4
Phone: Not Provided → correction: NA
URL: Correct
Comments: <paste-ready, question-prefixed, ;-separated>
```

## Before you submit — audit

1. Did `ev_recon.py` run, and did you read its flags?
2. Existence: did you check the network's website, then PlugShare (reviews from the last 6 months), then street
   view? "Out of service" only if every port is down?
3. Did the verification checkboxes match the sources you actually found?
4. Is the name the network or sub-operator name, not the host building?
5. Are category and charger type consistent: DC present → dcfast / fast charging station and Fast Charger (DC)?
6. Pin: did you measure it? Is it within 25 m, in eyesight and on the correct side of the street (or inside the host
   polygon)? Was a reason picked, and does the correction come from Pin Drop?
7. Connectors: did you apply CCS ≡ CHAdeMO, Mennekes ≡ Type 2, "present once is enough", and no GB 3-pin plugs?
8. Were ports counted as cords, with a numeric correction?
9. Are Free Charging and ApplePay consistent, with corrections written `True`/`False`?
10. Does every `Not Provided` have a researched value or `NA`?
11. Were 3rd-party sources used for attributes only if updated within a year?
12. Does the comment record any access restriction and the sources with dates?
13. Did every correction pass `ev_check.py`?
14. Did any option on screen differ from this file? If so, record it and tell the user.
