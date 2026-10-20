---
name: "EIA Electric Power Annual 2024 — Table 11.2, reliability metrics using IEEE, by state, 2024 and 2023"
description: "State SAIDI, SAIFI and CAIDI under the IEEE 1366 method, 2023–2024; covers 79.3% of US customers in 2024."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260626151954/https://www.eia.gov/electricity/annual/table.php?t=epa_11_02.html
    description: the identifier this entry was added by
artifacts:
  - sha256: b6a0053805e2dbd54019188af417c35413568b8a0433a3597d20bfdad8456fba
    bytes: 21397
    media_type: text/html
    retrieved: 2026-10-20
    from: 0
---

# EIA Electric Power Annual 2024 — Table 11.2, reliability metrics using IEEE, by state, 2024 and 2023
## What it is

EIA Electric Power Annual, Table 11.2, "Reliability Metrics Using IEEE of U.S. Distribution System by State, 2024 and 2023". It is from the edition with data for 2024, and its source is Form EIA-861. Read from the Wayback capture of 2026-06-26.

## What was read

The notes, and the US total and South Carolina rows, extracted cell by cell.

## What it establishes

- The IEEE-method figures cover 79.3% of customers in 2024 and 78.4% in 2023, by EIA's estimate.
- US total SAIDI under the IEEE method is 662.6 minutes in 2024 and 366.6 in 2023 with major event days, and 131.6 and 123.9 without them. These match [Table 11.1](wayback-20260904171312-https-www-eia-gov-electricity-annual.md).
- South Carolina's 2024 IEEE SAIDI is 3155 minutes with major event days and 115.9 without, from 92.6% of its customers.
- The notes say "A Major Event Day is any day that exceeds a daily SAIDI threshold called Tmed", computed from five years of daily SAIDI.

## What it does not establish

- Which utilities report under IEEE. The table is aggregated by state.

## What else it holds, unread

The other state and census-division rows, and the loss-of-supply-removed columns for states.

## Defects

The capture is gzip-compressed; `gunzip -c` reads it.

## Access constraints

A public EIA page, read from the Wayback capture.

## Currency

Data years 2023 and 2024, from the edition released October 2025.
