---
name: "Mulkey 2020 — Distribution Transformer Loading (IEEE PES T&D panel PS31 slides)"
description: "Slides summarising 2018 Dominion Energy AMI loads on about 60,000 distribution transformer banks: peak kW / nameplate kVA mode 0.46 overall (0.51 residential, 0.41 commercial without zeros), annual load factor about 0.3; truncated Wayback capture."
type: document
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20211205140745/https://grouper.ieee.org/groups/transformers/subcommittees/distr/EnergyEfficiency/F20-DistrTransfLoading-Mulkey.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: b48851023daa36f367e9d0f67720f029c28697c6ebb0b72e3616845013c34e22
    bytes: 1048576
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# Mulkey 2020 — Distribution Transformer Loading (IEEE PES T&D panel PS31 slides)
## What it is

Dan Mulkey, P.E., "Distribution Transformer Loading". These are the slides for the 2020 IEEE PES T&D panel session PS31, "Discussion of New Dual Nameplate kVA for Distribution Transformers". They were posted by the IEEE Transformers Committee's Distribution Subcommittee, energy-efficiency task force.

Mulkey is a former PG&E distribution engineer (slide 2). Slide 32 is dated 10/19/2019. DOE's 2021 TSD cites this deck (its fn. 18) for the loading data it examined.

## What was read

All 44 slides, through the text layer. The capture is truncated (see Defects). Slides 24–26 were rendered, but the embedded fonts are broken, so the images show charts without legible labels, and the numbers rest on the text layer.

## What it establishes

- **The data (slides 4–5).** Dominion Energy 2018 AMI loads in 30-minute intervals, for 415,652 customers (365,236 residential and 44,904 commercial). They cover 56,091 transformer banks. 25,204 are single-phase overhead and 22,155 single-phase pad-mount. The 25, 50 and 100 kVA sizes are about 70% of banks.
- **Method (slides 6, 10).** Each factor is computed per bank and rounded to two places. The mode and the "range at ½ mode" are read from the histogram, and zero loads are ignored for the mode.
- **Peak kW load / nameplate kVA, "a version of Utilization Factor".**
  - All 60,725 Dominion banks: mode 0.46, range at ½ mode 0.24–0.93 (slide 24).
  - Summary (slide 26):

    | Population | Mode |
    |---|---|
    | Residential only | 0.51 |
    | Commercial only | 0.0 (0.41 without zero loads) |
    | Mixed use | 0.53 |
    | Toronto Hydro, residential only | 0.9 |
    | Duke Energy | 0.7 |

  - Con Edison's overall average "Capacity Factor" is 26%, on a network system with second-contingency design.
  - Notes: the Duke data come from 36 transformers and the Toronto Hydro data from 3,252. The verdict is "Need more data".
- **Overall summary (slide 34).** "Peak / Nameplate: Commercial 0.4, Residential 0.5". The annual load factor (average / peak) is about 0.3, "a reasonable number", and rises with transformer size and customer count.
- **Annual load factor, Dominion 2018 (slides 9, 22).** Average / peak has a mode of 0.26 overall, 0.26 residential, 0.37 commercial and 0.29 mixed. RMS / peak has a mode of 0.30–0.31.
- **Peak responsibility factor (load at system peak / bank peak; slide 32).** Mode 0.32 overall (range 0.17–0.94), 0.91 commercial and 0.81 mixed use.

## What it does not establish

- The ratio is peak kW over nameplate kVA, so it omits power factor.
- The statistic is the mode, not a median or mean.
- It covers banks of all ages, not first-year loading.
- It is one utility's 2018 data, apart from small Duke and Toronto samples.
- No weather or feeder breakdown is given.

## What else it holds, unread

The charts' axes and labels, which the broken fonts hide.

## Defects

- **The capture is truncated.** The Wayback copy holds 1,048,576 bytes against a crawler-recorded length of 1,301,988. The PDF has no trailer and some objects are out of range. The text layer still extracts for all 44 slides, but rendered slides lose their text.
- Slide 25's text layer interleaves the three panel labels, so the per-type ranges are read from slide 26's summary instead.
- The text layer drops doubled letters ("Anual", "Comercial").

## Access constraints

Public IEEE committee posting, read from a truncated Wayback capture. No complete copy is held.

## Currency

The data are from 2018 and the session was in 2020.
