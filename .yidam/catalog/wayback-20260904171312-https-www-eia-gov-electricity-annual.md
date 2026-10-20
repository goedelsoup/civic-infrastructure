---
name: "EIA Electric Power Annual 2024 — Table 11.1, reliability metrics of the US distribution system, 2014–2024"
description: "National SAIDI, SAIFI and CAIDI by year, 2014–2024, under the IEEE 1366 method and any method, with and without major events; IEEE SAIDI 662.6 min in 2024."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260904171312/https://www.eia.gov/electricity/annual/table.php?t=epa_11_01.html
    description: the identifier this entry was added by
artifacts:
  - sha256: 6e4f5cdeb62b55d372dfa877f274d2772349ad09877097473fbbf9d9e64e5f40
    bytes: 15006
    media_type: text/html
    retrieved: 2026-10-20
    from: 0
---

# EIA Electric Power Annual 2024 — Table 11.1, reliability metrics of the US distribution system, 2014–2024
## What it is

EIA Electric Power Annual, Table 11.1, "Reliability Metrics of U.S. Distribution System". It is the national series for 2014–2024, from the edition with data for 2024, and its source is Form EIA-861. Read from the Wayback capture of 2026-09-04.

## What was read

The whole table, with its column groups and notes, extracted cell by cell.

## What it establishes

The table has five column groups: IEEE with major event days, IEEE without them, IEEE with loss of supply removed, any method with major events, and any method without them. Each gives SAIDI (minutes a year), SAIFI and CAIDI. SAIDI, in minutes:

| Year | IEEE, all | IEEE, no MED | Any method, all | Any method, no major events |
|---|---|---|---|---|
| 2014 | 236.2 | 114.2 | 219 | 109.7 |
| 2015 | 209 | 117 | 205 | 113.1 |
| 2016 | 268.4 | 119.8 | 249.2 | 116.9 |
| 2017 | 505.9 | 117 | 473.1 | 114.4 |
| 2018 | 349.2 | 121.4 | 346.4 | 117.2 |
| 2019 | 295.5 | 122.2 | 284.6 | 118.6 |
| 2020 | 456.1 | 116 | 491.9 | 119 |
| 2021 | 475.8 | 125.7 | 440 | 121.5 |
| 2022 | 333 | 131.1 | 335.5 | 125.7 |
| 2023 | 366.6 | 123.9 | 342 | 118.4 |
| 2024 | 662.6 | 131.6 | 611.3 | 126 |

The 2024 IEEE SAIFI is 1.531 with major event days and 1.065 without. "IEEE refers to the IEEE 1366-2003 or the IEEE 1366-2012 standard." "Loss of Supply Removed excludes outages due to loss of supply from the high-voltage/bulk power system."

## What it does not establish

- How many customers each column covers. The state tables give that ([Table 11.2](wayback-20260626151954-https-www-eia-gov-electricity-annual.md)).
- Years before 2014.
- Whether earlier editions printed the same values for the same years.

## What else it holds, unread

Nothing; the whole table was read.

## Defects

The capture is gzip-compressed; `gunzip -c` reads it.

## Access constraints

A public EIA page, read from the Wayback capture.

## Currency

Data years 2014–2024, from the edition released October 2025.
