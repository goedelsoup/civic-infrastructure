---
name: "EIA Form EIA-861 detailed data files, 2024 — reliability workbook read"
description: "Utility-level 2024 SAIDI/SAIFI/CAIDI by state: 747 utility-state rows report under IEEE 1366 (129.9M customers) and 224 under another standard (25.7M), including Oncor and Con Edison."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20261008171134/https://www.eia.gov/electricity/data/eia861/zip/f8612024.zip
    description: the identifier this entry was added by
artifacts:
  - sha256: 77ce49c60ac5a6bad50c442fc401aad5404a21da875dc5cbaba353af5ede54de
    bytes: 4568208
    media_type: application/x-zip-compressed
    retrieved: 2026-10-20
    from: 0
---

# EIA Form EIA-861 detailed data files, 2024 — reliability workbook read
## What it is

EIA's Form EIA-861 detailed data files for data year 2024: a zip of 20 workbooks plus the form and its instructions. It was read from the Wayback capture of 2026-10-08, and the archive passes a zip integrity test.

## What was read

`Reliability_2024.xlsx` only, converted from its sheet XML with the Python standard library. It has three sheets:
- Reliability_States: 971 utility–state rows and a notes row.
- Reliability_Territories: 4 rows.
- State Totals: 52 rows.

## What it establishes

Each utility–state row reports SAIDI, SAIFI and CAIDI under either the "IEEE Standard" or the "Other Standard", with and without major event days. Each also gives a customer count, the highest distribution voltage and whether outages are recorded automatically. No row reports under both standards. Tallied from the rows:

| Ownership | IEEE rows | IEEE customers | Other rows | Other customers |
|---|---|---|---|---|
| Investor owned | 143 | 100,068,944 | 28 | 17,659,957 |
| Cooperative | 370 | 16,112,034 | 97 | 2,725,077 |
| Municipal | 208 | 10,383,244 | 79 | 3,162,860 |
| Political subdivision | 24 | 3,097,009 | 13 | 952,128 |
| State | 2 | 220,942 | 6 | 1,202,123 |
| Retail power marketer | 0 | 0 | 1 | 1,207 |
| **All** | **747** | **129,882,174** | **224** | **25,703,353** |

So IEEE reporters hold 83.5% of the customers in the reliability file.

The largest Other Standard reporters are:

| Utility | State | Customers | SAIDI, all events (min) | SAIDI, without MED (min) |
|---|---|---|---|---|
| Oncor Electric Delivery | TX | 4,013,062 | 532.48 | 67.28 |
| Consolidated Edison Co-NY | NY | 3,686,348 | 27.785 | 14.951 |
| Virginia Electric & Power | VA | 2,635,267 | 172.1 | 131.3 |
| Alabama Power | AL | 1,518,035 | 334.2 | 116.9 |
| Long Island Power Authority | NY | 1,151,740 | 63.46 | 59.29 |

Outages are recorded automatically for 569 of 747 IEEE rows and 124 of 224 Other rows.

The territories sheet gives Puerto Rico Electric Power Authority 4,415.05 minutes with major event days and 1,811.43 without, under IEEE, for 1,468,223 customers.

## What it does not establish

- What method each Other Standard utility uses to set its major events apart. The file records only that the method is not IEEE.
- Whether the split is stable across years. Only 2024 was read.

## What else it holds, unread

The other 19 workbooks (sales, meters, net metering, operational data and others), the instructions PDF, and the State Totals sheet's values.

## Defects

The CAIDI headers for the Other Standard columns read "CAIDI With MED" and "CAIDI Without MED", where the IEEE columns read "CAIDI (minutes per interruption)".

## Access constraints

A public EIA data release, read from the Wayback capture.

## Currency

Data year 2024.
