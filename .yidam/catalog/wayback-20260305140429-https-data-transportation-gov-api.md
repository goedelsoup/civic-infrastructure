---
name: "FHWA National Highway Construction Cost Index (NHCCI), quarterly, data.transportation.gov dataset r94d-n4f9"
description: "FHWA's National Highway Construction Cost Index as published on data.transportation.gov: the quarterly index from 2003 Q1 to 2025 Q2, its seasonally adjusted series and the component contributions to each quarter's change, read from the dataset's JSON export as captured on 2026-03-05."
type: dataset
obtained: true
retrieved: 2026-11-11
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260305140429/https://data.transportation.gov/api/views/r94d-n4f9/rows.json?accessType=DOWNLOAD
    description: the identifier this entry was added by
artifacts:
  - sha256: 63380422f75133a51a81824061b854751ef088390801c3c846dbf6ca57772e02
    bytes: 213473
    media_type: application/json
    retrieved: 2026-11-11
    from: 0
---

# FHWA National Highway Construction Cost Index (NHCCI), quarterly

## What it is

The JSON export of the dataset "NHCCI" (`r94d-n4f9`) on data.transportation.gov, read from the Wayback capture of 2026-03-05. Its metadata names its publisher "Federal Highway Administration" and its contact "Office of Transportation Policy Studies". It also gives "attribution": "FHWA", "provenance": "official", and an update frequency of "R/P3M", which is every three months. Its "rowsUpdatedAt" is 1767726710, 2026-01-06 UTC. The dataset was created on 2024-06-06 and published on 2024-08-13.

FHWA's NHCCI page (`https://www.fhwa.dot.gov/policy/otps/nhcci/`, Wayback capture of 2026-09-07, looked at while finding this one and not catalogued) gives no table of values. It links this dataset and a dashboard as the "NHCCI Data Download".

## What was read

The whole export: the `meta.view` block (name, description, column names and descriptions, custom fields) and all 90 rows of `data`. For each row, the columns `quarter`, `nhcci` and `nhcci_seasonally_adjusted` were read. The component columns were read for their names only.

## What it establishes

The dataset's description: "The National Highway Construction Cost Index (NHCCI) is a price index that can be used both to track price changes associated with highway construction costs, and to convert current dollar expenditures on highway construction to real or constant dollar expenditures. This dataset contains the quarterly NHCCI estimates as well as the Seasonally Adjusted NHCCI and Component Contributions to Changes in NHCCI."

The columns:

- `quarter`, "The quarter for each observation", text such as "2003 Q1".
- `nhcci`, column name "NHCCI", "Index of highway construction cost".
- `nhcci_seasonally_adjusted`, column name "NHCCI-Seasonally-Adjusted", "Index of highway construction cost, seasonally adjusted".
- The component columns, in three groupings, `grp9_*`, `grp13_*` and `grp25_*`. Each is "The percentage point contribution of the component to the percent change in NHCCI for the quarter", and the groupings are by 9, 13 and 25 categories.

The 90 rows run from "2003 Q1" to "2025 Q2", one per quarter, with no quarter missing. Every value is a JSON string. `nhcci` is "1" at 2003 Q1. It is printed to six decimal places through 2019 Q1 ("1.849188") and to nine from 2019 Q2 ("1.954851097"). Some selected rows, `quarter`, `nhcci`:

- 2003 Q1 1; 2003 Q4 1.021636
- 2014 Q1 1.627779; 2014 Q4 1.693793
- 2016 Q1 1.631144; 2016 Q2 1.677906; 2016 Q3 1.679756; 2016 Q4 1.653447
- 2024 Q4 3.232646078; 2025 Q1 3.161756444; 2025 Q2 3.208245619

The seasonally adjusted series is not 1 at 2003 Q1. It is "1.004952937" there.

## What it does not establish

- A base. Neither the description nor any column says which period the index equals 1 on. The value 1 at 2003 Q1 is the only sign of one.
- An annual value. The dataset prints quarters only. No annual average, January value or month is printed, so no year's average is given here, 2025 included.
- Anything before 2003. In particular, it has no value for 2002, the price year of HERS-ST's costs.
- What the index prices, beyond "highway construction cost". The method is referenced ("References": `https://www.fhwa.dot.gov/policy/otps/nhcci/methodology.cfm`) and not read.
- Which edition of the index the values are. FHWA's C&P reports speak of NHCCI 1.0 and 2.0, and the dataset names no version.
- That a value printed here will not change. See Currency.

## What else it holds, unread

The seasonally adjusted series, beyond its first value, and the 49 component-contribution columns. The methodology page and the dashboard are not read.

## Defects

None found in the rows read. In the metadata, the custom field key "Update Frequency" carries a trailing tab character.

## Access constraints

"Public Domain U.S. Government" (`USGOV_WORKS`); a US government work.

## Currency

The series is revised as quarters are added. A capture of the dataset's `resource/r94d-n4f9.json` endpoint of 2025-08-27, seen while finding this one and not catalogued, ended at 2024 Q4 and printed 2024 Q4 as "3.232905682" where this capture prints "3.232646078". A later release will add quarters from 2025 Q3 and may revise earlier ones.
