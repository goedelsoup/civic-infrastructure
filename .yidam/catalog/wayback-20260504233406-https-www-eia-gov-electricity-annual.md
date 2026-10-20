---
name: "EIA Electric Power Annual 2024 — Table 11.3, reliability metrics using any method, by state, 2024 and 2023"
description: "SAIDI, SAIFI and CAIDI with and without major events by state, 2023 and 2024, mixing IEEE 1366 and self-determined major-event methods; US total SAIDI 611.3 min (2024) and 342 min (2023)."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260504233406/https://www.eia.gov/electricity/annual/table.php?t=epa_11_03.html
    description: the identifier this entry was added by
artifacts:
  - sha256: d74b4961da418ab06ffd8f0d5d46a4dc8685db47ad1efff1d995867938d48178
    bytes: 145722
    media_type: text/html
    retrieved: 2026-10-20
    from: 0
---

# EIA Electric Power Annual 2024 — Table 11.3, reliability metrics using any method, by state, 2024 and 2023
## What it is

EIA Electric Power Annual, Table 11.3, "Reliability Metrics Using Any Method of U.S. Distribution System by State, 2024 and 2023". It is from the edition with data for 2024, released October 16, 2025, and its source is Form EIA-861. Read from the Wayback capture of 2026-05-04.

## What was read

The table's HTML text, all rows, and its notes. The rows for the US total, the District of Columbia, Florida, South Carolina, Texas and Hawaii were extracted cell by cell.

## What it establishes

| Row | Year | % of customers reported | SAIDI, all events (min) | SAIFI, all events | SAIDI, no major events (min) | SAIFI, no major events |
|---|---|---|---|---|---|---|
| U.S. Total | 2024 | 95.0% | 611.3 | 1.521 | 126 | 1.043 |
| U.S. Total | 2023 | 94.8% | 342 | 1.333 | 118.4 | 0.999 |
| South Carolina | 2024 | 96.5% | 3136.5 | 2.365 | 117.8 | 1.207 |
| Florida | 2024 | 100.4% | 1321.5 | 1.77 | 66.4 | 0.762 |
| Florida | 2023 | 100.2% | 160.1 | 1.015 | 69.2 | 0.823 |
| District of Columbia | 2024 | 98.9% | 32.6 | 0.271 | 26.4 | 0.246 |

The notes define the method. "Any method combines data from utilities that use IEEE standard with data from utilities that do not." For IEEE utilities, a Major Event Day is a day whose SAIDI exceeds Tmed, which is computed from the past five years of daily SAIDI. "For utilities not using IEEE methods, Major Events are self-determined by the reporting utility." Percent of customers reported compares meters on the reliability schedule with customers on the sales schedule, and "it is possible, in some instances, for this metric to exceed 100%".

## What it does not establish

- Reliability for the customers not covered, about 5% nationally.
- The IEEE-only figures. EIA's other reliability tables split them out, and they were not read.
- Years before 2023.

## What else it holds, unread

All the other state and census-division rows, which were extracted but not checked here.

## Defects

None found.

## Access constraints

A public EIA page, read from the Wayback capture.

## Currency

Data years 2023 and 2024, released October 2025.
