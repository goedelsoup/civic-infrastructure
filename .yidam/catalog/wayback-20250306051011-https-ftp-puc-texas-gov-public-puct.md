---
name: "PUCT Service Quality Report form (ES_SQR.xls), 2022 reporting year"
description: "The Texas PUC's annual Service Quality Report workbook under 16 TAC §25.81, which takes monthly system SAIFI and SAIDI by forced, scheduled, outside-cause and major-event class, and feeder indices for forced interruptions."
type: document
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250306051011/https://ftp.puc.texas.gov/public/puct-info/industry/electric/forms/sqr/ES_SQR.xls
    description: the identifier this entry was added by
artifacts:
  - sha256: bf443d4c458acf2abb192849551bd397b9cc8ea8cc50609826681b540d9b8160
    bytes: 85504
    media_type: application/vnd.ms-excel
    retrieved: 2026-10-20
    from: 0
---

# PUCT Service Quality Report form (ES_SQR.xls), 2022 reporting year
## What it is

The Public Utility Commission of Texas's Excel workbook for the annual Service Quality Report under 16 TAC §25.81. It covers the 2022 reporting year, Project 54467, and is due February 14, 2023 [verified].

## What was read

No spreadsheet reader was available, so the text was read only by extracting the workbook's string table. The labels and their order were read. The cell layout, formulas and any example values were not. The text read includes:
- the sheet names (Instructions, Cover, System-SAIFI, System-SAIDI, Feeder-SAIFI, Feeder-SAIDI, Causes);
- the month labels;
- the interruption classes "Forced", "Scheduled", "Outside Causes" and "Major Events";
- the cause list under "Causes of Forced Interruptions";
- the feeder headings ("Distribution Feeder Indices for Forced Interruptions", "With 10 or more Customers", the 2022 and 2021 SAIFI and SAIDI rankings);
- the quoted applicability text from §25.52 and PURA §31.002.

## What it establishes

A Texas electric utility or transmission and distribution utility reports system SAIFI and SAIDI to the PUCT by month. Each figure is broken out under four interruption classes, forced, scheduled, outside causes and major events [verified]. Feeder indices and their rankings cover forced interruptions only. The cause breakdown applies to forced interruptions [verified]. Municipally owned utilities and electric cooperatives are outside the rule's definition of electric utility [verified].

## What it does not establish

It holds no utility's data. It does not say which classes a utility combines when it reports a "without major events" figure to the EIA on Form EIA-861. Because the layout was not seen, it does not show whether the form has a total row across classes [inference].

## What else it holds, unread

Cell formulas, formatting, and any instructions held outside the string table.

## Defects

The text was read by string extraction, not in a spreadsheet application. The order of labels is the order of the shared-string table, which is not necessarily the order on the sheet.

## Access constraints

The filed reports themselves sit on PUC Interchange, under control numbers listed on the PUCT's SQR page. They are not on the Wayback Machine.

## Currency

Workbook last saved January 2023, for the 2022 reporting year. Later versions of the form are [open].
