# Correction formats — EV variant

From the guideline's "Expected Format of Corrections". The base formats are in
`../../poi-evaluation-evaluator/references/corrections.md`. Check every value with
`scripts/ev_check.py <kind> "<value>"`.

| Field | Format | Example | Checker kind |
|---|---|---|---|
| Phone | E.164 | `+31206241769` | `phone` |
| Pin | `latitude,longitude`, decimal degrees, six decimals, from the Pin Drop place card, no `: zoom` | `52.358834,4.893867` | `pin` |
| URL | `http(s)://`, no tracking parameters, no shorteners | `https://www.evgo.com/` | `url` |
| Category | An ID from the Category Reference List, in the listing's family (legacy or modern) | `transportation.ev_charging_station.ev_fast_charging_station` | — |
| Country | 2-letter code | `US` | `country` |
| Hours | Single line: `day_range time_range` blocks joined by `; ` | `Mo-Fr 09:00-21:00; Sa-Su 10:00-17:00` · `24/7` · `Sa-Su 00:00-24:00` | `hours` |
| Number of Ports | Digits only | `4` | `ports` |
| Free Charging, ApplePay | `True` or `False` | `False` | `bool` |
| Power / Voltage / Current | `Incorrect: Connector<N>, <param> - <value> <unit>` or `Missing parameter: Connector<N>, <param>: <value><unit>` | `Incorrect: Connector1, power - 50 kW` · `Missing parameter: Connector1, amperage: 200A` | `connector` |
| Not found after research | `NA` | `NA` | any |

Notes:

- **True/False casing.** The format section says `'True'` or `'False'`. The free-charging
  examples write "false"/"true". Use `True`/`False`. The checker accepts both but warns
  about lower case.
- **Connector parameter names.** The guideline uses `power` and `amperage`. Use `voltage`
  for voltage and `amperage` (not "current") for current, so all four forms stay
  consistent. One correction per line when there are several.
- **Hours typos in the guideline's example** (`Fri`, `08:00- 12:00`): don't copy them. Use
  `Fr` and no space inside a range.
- **Pin readout.** The bottom-left map readout is the map centre plus zoom. Never paste it.
