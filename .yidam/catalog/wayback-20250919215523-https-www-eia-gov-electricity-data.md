---
name: "EIA Form EIA-861 detailed data files, 2023 — reliability workbook read"
description: "Utility-level 2023 reliability by state: 734 utility-state rows under IEEE 1366 (126.8M customers) and 233 under another standard (26.5M); 18 of 953 pairs changed method by 2024."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250919215523/https://www.eia.gov/electricity/data/eia861/zip/f8612023.zip
    description: the identifier this entry was added by
artifacts:
  - sha256: 0acd67ab84cdaef09fd47b4449f2c944f8731c2b3c695ec3a97bb6c0690a4d61
    bytes: 4604583
    media_type: application/x-zip-compressed
    retrieved: 2026-10-20
    from: 0
---

# EIA Form EIA-861 detailed data files, 2023 — reliability workbook read
## What it is

EIA's Form EIA-861 detailed data files for data year 2023. Read from the Wayback capture of 2025-09-19; the archive passes a zip integrity test. The 2024 release is catalogued separately ([EIA-861 2024](wayback-20261008171134-https-www-eia-gov-electricity-data.md)).

## What was read

`Reliability_2023.xlsx` only, converted from its sheet XML with the Python standard library. It has the same three sheets and the same columns as the 2024 workbook. Its Reliability_States sheet has 967 utility–state rows.

## What it establishes

- **2023 split:** 734 utility–state rows report under the IEEE standard, covering 126,842,514 customers. 233 report under another standard, covering 26,455,787. No row reports under both.
- **Matched against 2024:** 953 utility–state pairs appear in both years. 18 changed method:
  - 13 moved from another standard to IEEE, among them United Illuminating (CT, 345,159 customers in 2024), Central Hudson Gas & Electric (NY, 321,537), Chugach Electric (AK, 113,704) and Montana-Dakota Utilities in three states.
  - 5 moved the other way, the largest being the City of Homestead, FL (26,961).
  - The utilities that changed method held 1,244,631 customers in 2024.
- 14 pairs appear only in 2023 and 18 only in 2024.
- The largest non-IEEE reporters of 2024 reported the same way in 2023: Oncor, Consolidated Edison, Virginia Electric & Power (VA and NC) and Alabama Power.

## What it does not establish

- What method each non-IEEE utility uses.
- Why a utility changed method.
- Years before 2023.

## What else it holds, unread

The other workbooks, the instructions, and the State Totals and Territories sheets.

## Defects

None found beyond those of the 2024 workbook, whose layout it shares.

## Access constraints

A public EIA data release, read from the Wayback capture.

## Currency

Data year 2023.
