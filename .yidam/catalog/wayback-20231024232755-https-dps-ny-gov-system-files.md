---
name: "NY DPS 2022 — Electric Reliability Performance Report"
description: "New York PSC staff's 2022 reliability report: SAIFI and CAIDI are the primary metrics, a major storm under 16 NYCRR 97.1 interrupts at least 10% of an operating area's customers or lasts 24 hours or more, and Con Edison's 2022 duration per customer served was 0.36 h excluding major storms."
type: document
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20231024232755/https://dps.ny.gov/system/files/documents/2023/08/electric-service-reliability-report-2022.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 49862af07256021a7b705dd35ac6174e5a5aa450c18c3445f0bc20d0496a2979
    bytes: 1993370
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# NY DPS 2022 — Electric Reliability Performance Report
## What it is

The New York State Department of Public Service staff's "2022 Electric Reliability Performance Report", Case 23-E-0113. It covers the state's six regulated electric utilities and PSEG Long Island. It is 58 pages, read from the Wayback capture of 2023-10-24 (sha256 49862af0…).

## What was read

All through the text layer:

- The executive summary and its footnotes (pp. 1–3).
- The statewide sections (pp. 6–9).
- The Con Edison section (pp. 12–14).
- The PSEG-LI note on SAIDI.
- The appendix definitions and the Con Edison system tables.

## What it establishes

- **Metrics.** The Commission "primarily relies on" SAIFI and CAIDI, not SAIDI (p. 1). PSEG-LI's operating agreement uses SAIDI, with a 59-minute target, against which it achieved 56 minutes.
- **Definitions (appendix).**
  - An interruption is "the loss of service for five minutes or more".
  - SAIFI is customers affected divided by customers served at the end of the previous year.
  - CAIDI is customer hours divided by customers affected.
  - SAIDI, labelled "Availability", is customer hours divided by customers served at the end of the year, "Mathematically ... SAIFI multiplied by CAIDI".
- **Major storm.** "16 NYCRR 97.1 defines a Major Storm as any storm which causes service interruptions of at least ten percent of customers in an operating area, or if the interruptions last for 24 hours or more" (p. 2, fn. 5). An operating area is a region, division or district of a utility's territory. Major storm interruptions are excluded from the data used for service standards and reliability performance mechanisms (p. 6).
- **Statewide, 2022, excluding major storms.** SAIFI was 0.64 and CAIDI 1.90 hours. Without Con Edison they were 1.03 and 1.83 hours. There were 34 major storm events in 2022 (pp. 2–7).
- **Con Edison.** It has about 3.5 million customers: 2.6 million on underground network systems and 900,000 radial, with separate targets for each (p. 12). For the system in 2022:

  | Con Edison system, 2022 | Excluding major storms | Including major storms |
  |---|---|---|
  | Customer-hours | 1,264,095 | 1,354,787 |
  | Customers served | 3,563,455 | 3,563,455 |
  | SAIFI | 0.14 | 0.14 |
  | CAIDI | 2.58 h | 2.65 h |
  | Average duration per customer served | 0.36 h | 0.39 h |

  Including major storms, the per-customer duration was 6.04 hours in 2020 and 3.38 hours in 2018.

## What it does not establish

- How Con Edison or any other New York utility reports to EIA, or whether it uses this definition there.
- Data for any year other than 2018–2022.

## What else it holds, unread

The other utilities' sections, cause-code tables and operating-area tables.

## Defects

The text layer prints some values garbled, such as "0.0.174" for 0.0174 and "0.0.467", and runs some words together.

## Access constraints

A public regulatory report, read from the Wayback capture.

## Currency

Data year 2022. The report was posted in August 2023.
