---
name: "Panton 2021 — Integrating AMI with GIS for Distribution Transformer Load Management (Kissimmee Utility Authority pilot)"
description: "Penn State capstone on a KUA (Central Florida) pilot: 2020 winter and summer AMI peak kW summed per single-phase transformer over rated kVA; 2,104 of 7,858 units over 80% (13.5% overhead, 30.6% underground), 172 over 150%."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20240413175432/https://handbook.geospatial.psu.edu/sites/default/files/capstone/Panton_Geog596Bpaper_20210401.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 9fb3dfc3f065ba8a31d8a451a67c9cea194333c251918c71f43fe20de3f4339a
    bytes: 1568887
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# Panton 2021 — Integrating AMI with GIS for Distribution Transformer Load Management (Kissimmee Utility Authority pilot)
# Panton 2021 — Integrating AMI with GIS for Electric Distribution Transformer Load Management (KUA pilot)
## What it is

Sue Ann Panton, "Integrating AMI with GIS for Electric Distribution Transformer Load Management". It is a GEOG 596B capstone paper for Penn State's online geospatial programme, summer 2021, advised by Pat Kennelly. It is 20 pages.

The author works at Kissimmee Utility Authority (KUA), a municipally owned electric utility in Osceola County, Central Florida. The paper reports a KUA pilot that compares each single-phase transformer's customer peak load in 2020 with its kVA rating. It is a student paper and is not peer reviewed.

## What was read

All 20 pages. The appendix charts (Figures 4, 5, 7 and 8, pp. 19–20) and Figure 11 (p. 13) were read from rendered page images.

## What it establishes

- **Method (pp. 5–7).**
  - The 2020 winter and summer system peak dates were found in SCADA. On those dates, peak kW readings were taken from AMI meters through the Landis+Gyr meter data system.
  - For each single-phase transformer, the readings of the service points downstream were summed with a GIS network trace.
  - Winter and summer percents are the summed peak divided by rated kVA, times 100. "Peak Percent" is the higher of the two.
  - The bands are 80–100% "Monitor", 101–150% "Evaluate" and over 151% "Immediate Action" (Table 2).
- **Coverage (pp. 3, 7).**
  - KUA has "over twelve thousand single-phase transformer banks". 74% of meters had been converted to AMI at the time.
  - Only service points related to a single consumer were included.
- **Counts (Appendix A1, image-read).** 7,858 transformers are analysed, and 2,104 of them have a peak over 80%. The totals agree across the phase, type and land-use charts.

  | Group | Transformers | Over 80% | Printed share |
  |---|---|---|---|
  | Overhead | 1,772 | 240 | 13.5% |
  | Underground | 6,086 | 1,864 | 30.6% |
  | Residential land use | 6,083 | 1,694 | 27.8% |
  | Commercial land use | 575 | 102 | 17.7% |
  | Mixed use | 922 | 282 | 30.6% |
  | Substation 12 | 486 | 262 | 53.9% |

- **Over 150% (pp. 12–13).** 24 overhead and 148 underground transformers are over 150%, 172 in all. By rating they are 2 at 10 kVA, 90 at 25 kVA, 30 at 37.5 kVA and 50 at 50 kVA (Figure 11).
- **Other findings.**
  - Units over 150% cluster in Osceola County's short-term rental overlay (p. 12).
  - Units installed 2001–05: over 13% "overloaded" and 4.3% over 150% (p. 12).
  - One 25 kVA underground unit feeding seven houses shows a summer peak of 67.91 and 272% (Figure 12).
  - The design standard is a 25 kVA unit for 2 to 3 homes on 200 A service (p. 14).

## What it does not establish

- **How the peak was taken.** It does not say whether each meter's reading is its own maximum on the system peak date or its demand at the system peak hour. A sum of each customer's own maximum overstates the transformer's coincident peak.
- **Units.** The peak is summed kW divided by rated kVA, so power factor is omitted. The Figure 12 pop-up labels the same sum "kVA Peak".
- **The percentages.** Each printed share is the over-80% count divided by the other bar count (240 / 1,772 = 13.5%). The chart legends call that other count "Count of Type", "Count of Phase" and "Count of Sub", which reads as the group's total. If it were the count not over 80%, the shares would be lower (240 / 2,012 = 11.9%). The text does not resolve which.
- **What is missing.** No median, mean or full distribution of peak percent is printed, only threshold counts. The 26% of meters not on AMI, and multi-consumer service points, are not counted, which understates load on the transformers they feed.
- **Scope and time.** It covers one year (2020) and one Central Florida utility.

## What else it holds, unread

The dashboard images (Figures 2–3) and the maps (Figures 6, 12–14) were looked at but not transcribed. Figures 9 and 10 (counts by type and by install year) were not image-read beyond the text.

## Defects

- Figure 12 shows a winter peak of 0.00 for a transformer feeding seven houses, so some readings are missing or zero.
- The text cites "Python 2.0".

## Access constraints

Public Penn State course handbook posting, read from a complete Wayback capture (sha256 9fb3dfc3…, ends in %%EOF).

## Currency

The data are from 2020 and the paper is from 2021.
