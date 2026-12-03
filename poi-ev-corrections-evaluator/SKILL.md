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

The user sends **screenshots of the task** and nothing else.

1. **Transcribe** the listing into the template format and save it as
   `TELUS-TASKS/url_content/ev-<network>-<request id>.md`. Never overwrite `TELUS-TASKS/task.md`. Copy values
   exactly. Write `not provided` for an empty field. Copy every EV Table row in order.
2. **Run the solver.** It does everything below in one go:

   ```bash
   python3 telus-ai-skills/poi-ev-corrections-evaluator/scripts/ev_auto.py TELUS-TASKS/url_content/ev-<name>.md
   ```

3. **Hand over** its ANSWERS block (adjusted by your judgment), the NEEDS YOUR EYES items, and the comment.
   Ask the user only for what the script can't see: mainly the pin's eyesight and, for a "No", whether units
   still stand in street view.

## What `ev_auto.py` does (and its limits)

| Step | Source | Gives |
|---|---|---|
| Listing parse | `ev_recon.py` | AC/DC per connector, expected type and category, format flags |
| Pin's area | OpenStreetMap Nominatim | Street, centre name, city, state |
| Network listing | Network store finder (`ev_network.py`, EVgo adapter) | Listed or not, distance to the nearest listed site |
| Network feed | **AFDC** (`developer.nlr.gov`; `developer.nrel.gov` was retired on 2026-05-29), 300 m and 10 km | The site's status, last-confirmed date, connectors, ports, hours, access, pricing, and the network's other sites nearby. AFDC imports the networks' own data daily, so it stands in for the store finder when the site blocks scripts |
| Mapped chargers | OpenStreetMap Overpass (three mirrors) | Operator and sockets, when mapped |
| Decision | `decide()` | Each live-form answer with a confidence level and its evidence |

- **EVgo's site returns HTTP 429 to scripts** (both `evgo.com` and `www.evgo.com`). When the solver reports it,
  **open the store-finder URL yourself with WebFetch** (or the web-fetch agent); that route loaded
  `https://www.evgo.com/find-a-charger/ca/yorba-linda/` on 2026-12-02. Ask the user only if that fails too.
- **Choosing the "No" follow-up:** street view shows the units removed or empty pads → **Visual Evidence**. No
  usable imagery, and the store finder has been checked → **Official Website states business is closed, or not
  listed on store finder**. The store finder wasn't reachable by any route → **Web Research**.
- **Stale aggregators don't count.** Third-party records (ChargeAlong, ChargeHub, MapQuest) verified more than a
  year ago are noted in the comment as outdated, never used as proof of existence.
- **Pin answers are only a lean.** Dataset coordinates aren't the physical bays.
- **Level/Power/Voltage/Current defaults to Not Sure**, because no open source gives per-connector values.
- Network access comes from `.claude/settings.local.json` (allowed domains, and an allow rule for these scripts).
- `NREL_API_KEY` (free) lifts the DEMO_KEY rate limit. `OCM_API_KEY` adds Open Charge Map.

## Source lookup (manual, optional)

`ev_sources.py <lat> <lng>` and `ev_network.py <lat> <lng> --network X` run the same steps one at a time.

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

The options below were **confirmed from the live form on 2026-12-02** (Request ID 728236717, all four
existence branches opened). The first answer decides which questions appear. `*` = required.

**Branch on Q1 — Does the EV Charger exist at this location? \***
`Yes` · `Yes, but it appears to be out of service` · `No` · `Not Sure`

| Q1 answer | Follow-up (then Comments, then the task ends unless Yes) |
|---|---|
| **No** | **How do you know it doesn't exist? \***: Visual Evidence · Official Website states business is closed, or not listed on store finder · News Article · Web Research |
| **Yes, but it appears to be out of service** | **How do you know it's out of service? \***: Not listed on Official Network Website · 3rd Party Website (recent photos/reviews) · Street Imagery · Other (add comments) |
| **Not Sure** | **Why are you not sure whether the EV Charger exists?**: a free-text box |
| **Yes** | The full attribute set below |

**After `Yes`**, in this order on screen:

| # | Question | Options |
|---|---|---|
| 2 | How did you verify existence? (shown as required) | Official Website · 3rd Party Website (recent photos/reviews) · Visual Evidence · Other (add comments) |
| 3 | Name \* | Correct · Partially Correct · Incorrect · Not Provided |
| 4 | Is the Pin location within eyesight of the charger? \* | Yes · No · Not Sure · Missing |
| 5 | Website \* | Correct · Incorrect · Partially Correct · Not Provided |
| 6 | Are the Hours describing when the charger can be accessed correct or make sense? \* | Yes · No · Not Sure · Not Provided |
| 7 | What type of an EV Charger is this? \* | Fast Charger (DC) · Slow Charger (AC) · **Tesla Supercharger** · Not Sure |
| 8 | Are the connector types correct? \* | Yes, all are correct · No, SOME are correct, some are incorrect · No, ALL are incorrect · No, SOME are missing · No, ALL are missing · Not Sure |
| 9 | Are the Level, Power, Voltage and Current (Amperage) provided correctly for each connector? (not starred) | Yes, ALL connector parameters are correct · No, SOME parameters are incorrect or missing · Not Sure |
| 10 | Who can access/use the charger? \* | Anyone, it's public · Restrictions apply · No one, it is residential · Other |
| 11 | Comments | Free text |

**What this form does NOT ask** (as of 2026-12-02): Category, ApplePay, Free Charging, Number of Ports, Phone.
The guideline covers them, so use those rules only if one of these questions shows up on a later task. Record any
new question or option, and any correction box that opens on a `No`/`Incorrect` (none has been opened yet).

**Not Sure** exists on most questions. Use it only when research really can't decide, and say why in the comment.
The guideline doesn't mention "Not Sure", so it's not a shortcut for skipped research.

**Tesla Supercharger** is its own charger type. Pick it, not Fast Charger (DC), for a Tesla Supercharger site.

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

One block in form order, showing only the branch the Q1 answer opens. Put a one-line reason under anything not
Correct/Yes:

```text
Does the EV Charger exist: Yes
How did you verify existence: Official Website
Name: Correct
Pin within eyesight: No  (reason in comment: over 25 m, chargers behind building)
Website: Correct
Hours: Yes
Charger type: Fast Charger (DC)
Connector types: Yes, all are correct
Level/Power/Voltage/Current: Yes, ALL connector parameters are correct
Who can access: Anyone, it's public
Comments: <paste-ready, question-prefixed, ;-separated>
```

The form has no "Why is the Pin Incorrect?" box (as of 2026-12-02). When the pin is `No`, put the guideline's reason
(wrong side of the street / under 25 m not in eyesight / 25–50 m / over 50 m) and the measured distance in the
comment.

## Before you submit — audit

1. Did `ev_recon.py` run? Did `ev_sources.py` run (here or on the user's machine), and did you read both outputs?
2. Existence: did you check the network's website, then PlugShare (reviews from the last 6 months), then street
   view? "Out of service" only if every port is down? Did a No / out-of-service / Not Sure answer get its
   follow-up?
3. Does "How did you verify existence?" name the strongest source you actually used?
4. Name: is it the network or sub-operator name, not the host building?
5. Pin: did you measure it? Is it within 25 m, in eyesight and on the correct side of the street (or inside the
   host polygon)? For `No`, does the comment give the reason and the distance?
6. Charger type: one DC port → Fast Charger (DC). Tesla Supercharger has its own option.
7. Connectors: did you apply CCS ≡ CHAdeMO, Mennekes ≡ Type 2, "present once is enough", and no GB 3-pin plugs?
8. Hours: an open lot is 24/7; a gated lot takes the parent POI's hours.
9. Access: public by default; was any restriction quoted in the comment?
10. Were 3rd-party sources used for attributes only if updated within a year?
11. If a question outside the table appeared (Category, ApplePay, Free Charging, Ports, Phone), did you use
    `references/questions.md` and record it?
12. Did every correction pass `ev_check.py`, and is the comment question-prefixed with sources and dates?
