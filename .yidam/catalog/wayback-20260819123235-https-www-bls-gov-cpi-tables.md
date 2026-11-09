---
name: "BLS historical CPI-U, U.S. city average, all items, through December 2025"
description: "BLS's CPI-U all-items index by month, 1913–2025, and its semiannual and annual averages, on 1982-84=100, with October 2025 missing for the lapse in appropriations."
type: dataset
obtained: true
retrieved: 2026-11-09
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260819123235/https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202512.xlsx
    description: the identifier this entry was added by
artifacts:
  - sha256: 1010f74a32661f1fc70aba1871efc202ae8e7865e4776e7f894384128a12e954
    bytes: 24014
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-09
    from: 0
---

# BLS historical CPI-U, U.S. city average, all items, through December 2025
## What it is

The Bureau of Labor Statistics' supplemental file `historical-cpi-u-202512.xlsx`, read from the Wayback capture of 2026-08-19. It is a two-sheet workbook. The same file is also captured on 2026-05-16 and 2026-06-13.

## What was read

Both sheets, converted from their XML with the Python standard library.

## What it establishes

Sheet 1 is titled "Historical Consumer Price Index for All Urban Consumers (CPI-U): U.S. city average, all items, by month", 1913 to 2025.

Sheet 2 is titled "… index averages", with first-half, second-half and annual averages and percent changes. Both sheets are headed "[1982-84=100, unless otherwise noted]". The annual averages from 1990 are:

| Year | Avg | Year | Avg | Year | Avg |
|---|---|---|---|---|---|
| 1990 | 130.7 | 2002 | 179.9 | 2014 | 236.736 |
| 1991 | 136.2 | 2003 | 184.0 | 2015 | 237.017 |
| 1992 | 140.3 | 2004 | 188.9 | 2016 | 240.007 |
| 1993 | 144.5 | 2005 | 195.3 | 2017 | 245.120 |
| 1994 | 148.2 | 2006 | 201.6 | 2018 | 251.107 |
| 1995 | 152.4 | 2007 | 207.342 | 2019 | 255.657 |
| 1996 | 156.9 | 2008 | 215.303 | 2020 | 258.811 |
| 1997 | 160.5 | 2009 | 214.537 | 2021 | 270.970 |
| 1998 | 163.0 | 2010 | 218.056 | 2022 | 292.655 |
| 1999 | 166.6 | 2011 | 224.939 | 2023 | 304.702 |
| 2000 | 172.2 | 2012 | 229.594 | 2024 | 313.689 |
| 2001 | 177.1 | 2013 | 232.957 | 2025 | 321.943 |

Both sheets note: "The Oct 2025 data values are not available due to the 2025 lapse in appropriations." The 2025 annual average of 321.943 is the mean of the eleven months published, to the third decimal.

## What it does not establish

- Any regional or metropolitan CPI. This is the U.S. city average only.
- CPI-U-RS, chained CPI, or any index of what a utility or government buys.

## What else it holds, unread

Monthly values and semiannual averages are present but not tabulated here.

## Defects

- October 2025 is a dash.
- Values before 2007 carry one decimal place; from 2007, three.
- The workbook stores some values with floating-point noise (9.8000000000000007); the table above gives them as published.

## Access constraints

A US government work, in the public domain.

## Currency

BLS revises CPI-U only for errors; a newer file appends months.
