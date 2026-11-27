---
name: "Iowa SUDAS 2019 — Design Manual Section 5F-1, Pavement Thickness Design"
description: Iowa Statewide Urban Design and Specifications (SUDAS) Design Manual section setting the AASHTO 1993 inputs for city streets by street class — terminal serviceability, reliability, standard deviation, a 50-year analysis period, subgrade modulus from CBR, three urban truck mixes with composite truck factors, a growth-factor table and thickness tables.
type: report
obtained: true
retrieved: 2026-11-11
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250626082346/https://www.intrans.iastate.edu/wp-content/uploads/sites/15/2020/03/5F-1.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 7559947ca9cbb459600754cde2ae4695451c0a795b27a684b01483802e322ec3
    bytes: 464385
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 0
---

# Iowa SUDAS 2019 — Design Manual Section 5F-1, Pavement Thickness Design

## What it is

Section 5F-1, "Pavement Thickness Design", of Chapter 5 (Roadway Design) of the Iowa SUDAS
Design Manual, footed "Revised: 2019 Edition". SUDAS is Iowa's Statewide Urban Design and
Specifications program, and the manual is written for city streets: its tables are by "Street
Classification", and its truck mixes are "for Urban Roadways". It is 28 pages. The PDF's
metadata gives it as created 2020-11-12 and modified 2020-12-02. The copy read is the Wayback
capture of 2025-06-26 of the file on Iowa State University's Institute for Transportation
(InTrans) site, which hosts SUDAS.

## What was read

The PDF's text layer, which is born-digital, not OCR, read in layout mode. Read in full:
- §A, General (pp. 1–2);
- §B.1–B.3a, serviceability, analysis period, design traffic, reliability, standard deviation
  and soil resilient modulus (pp. 3–5);
- §C, ESAL calculation, with Table 5F-1.06 and its assumptions (pp. 11–14);
- Table 5F-1.11, growth factor, with its formula (p. 19);
- §D and Table 5F-1.12, parameter assumptions (pp. 20–21);
- Example #1 of §E.

The other examples were read only for their inputs.

## What it establishes

- **Terminal serviceability by street class (Table 5F-1.02).** Pt is:
  - 2.00 for "Secondary Roads and Local Residential Streets";
  - 2.25 for "Minor Collectors, Industrial, and Commercial Streets";
  - 2.50 for "Major Collectors and Arterials".

  Pt is "the PSI that represents the lowest acceptable level before resurfacing or
  reconstruction becomes necessary". The thickness tables assume "Local Roads = 2.00",
  "Collector Roads = 2.25" and "Arterials = 2.50" (Table 5F-1.12).
- **Initial serviceability.** Po is 4.2 for flexible and 4.5 for rigid pavement, "listed in the
  1993 AASHTO Design Guide".
- **Reliability by street class (Table 5F-1.03).** It is 80% for local streets, 88% for collector
  streets and 95% for arterial streets, for both flexible and rigid pavement. The reason given is
  that "higher roadway classification facilities are considered more critical to the
  transportation network".
- **Overall standard deviation (Table 5F-1.04).** For flexible pavement the range is 0.40–0.50,
  and 0.45 is used. For rigid it is 0.30–0.40, and 0.35 is used.
- **Analysis period (§B.2a).** "The recommended analysis period is 50 years for both concrete and
  asphalt pavements."
- **Subgrade (§B.3a).** It is MR = 1,500 × CBR. The tables use CBR 3 and 5, so MR is 4,500 and
  7,500, and "it is critical to not use subgrade support values higher than a CBR of 3 or 5"
  without stabilization. For flexible design, the effective MR follows AASHTO Wet-Freeze Zone
  III, with three seasonal assumptions:
  - frozen for half of December and all of January and February;
  - 30% of normal for March and half of April;
  - 67% of normal for half of April, all of May, October and November, and half of December.

  The unit is not printed beside the values. That it is psi, AASHTO's unit for MR, is a reading.
- **Three urban truck mixes and their composite truck factors (Table 5F-1.06).** These are ESALs
  per truck, for rigid and flexible pavement:
  - Type A, "Primarily buses and single axle trucks often found on low volume streets": 0.535
    rigid, 0.492 flexible;
  - Type B, "Predominantly single axle with some multi-axle trucks": 0.895 rigid, 0.677
    flexible;
  - Type C, "Mixed truck traffic with both single axle and multi-axle trucks": 1.302 rigid,
    0.919 flexible.

  The basis of the factors:
  - The class shares come from "Iowa DOT 2014 traffic counts using FHWA vehicle classes", and
    classes 7 and 10–13 are left out as insignificant on Iowa urban roadways.
  - Axle factors use "manufacturer's vehicle weights and typical loadings".
  - They are computed at an 8-in. concrete thickness, an asphalt structural number of 3.25 and
    a terminal serviceability index of 2.25, "with WinPas using the AASHTO equations".

  The class-by-class rows (pp. 12–14). Each mix weighs five FHWA classes by their percent of
  total trucks, Type A / B / C:

  | Class | Description in the table | A | B | C | Flexible LEF by class |
  |---|---|---|---|---|---|
  | 4 | 2-axle busses, BUS | 10% | 5% | 5% | 0.697 (C: 0.715) |
  | 5 | 2-axle, 6-tire trucks & busses, SU-2 | 75% | 55% | 30% | 0.344 (C: 0.368) |
  | 6 | 3-axle trucks, SU-3 | 5% | 10% | 10% | 0.687 |
  | 8 | 4-axle (or less) single trailer truck, Comb-4 | 5% | 5% | 10% | 1.315 |
  | 9 | 5-axle single trailer truck, Comb-5 | 5% | 25% | 45% | 1.273 |

  Each class is split into loadings with a percent of the class, a vehicle weight and per-axle
  factors. Class 4 is one loading, "Partial Load (80% capacity)" at 25,000 lb in Types A and B
  and "Fully Loaded" in Type C; class 5 is "Partial Load (50% capacity)" at 20,000 lb, and
  "Fully Loaded" in Type C. Class 6 is 50% empty at 22,000 lb and 50% fully loaded at
  46,000 lb. Classes 8 and 9 are 20% empty, 40% at half capacity and 40% fully loaded, at
  24,000, 44,000 and 64,000 lb for class 8 and 36,000, 58,000 and 80,000 lb for class 9. The
  "LEF (by Vehicle)" column is printed per loading. The class figures in the last column are
  this entry's sums of those, a reading. Each vehicle figure equals its axle factors times the
  loading's percent of class, so the column is already weighted. The class shares times the
  class sums give 0.4915, 0.6768 and 0.9192, which are the printed composites. The rigid
  composites rest on the same shares, with the rigid columns.

  How to choose: Type A is "typical for local city streets in residential or other land uses that
  do not include large trucks". Type B "would typically represent the truck mix on higher volume
  streets". Type C has "higher volumes with the truck types being larger".
- **Lane factors.** The base-year ESAL tables assume a 50/50 directional split on two-lane
  facilities, and 60% of trucks in the design lane on four-lane ones.
- **Growth factor (Table 5F-1.11).** It is [(1+r)^n − 1]/r, tabulated for 1–50 years at no growth
  and 1–5%. The value at 2% over 50 years is 84.6. The design ESALs are "the base year design lane
  ESALs" multiplied by the growth factor (§C steps 5–6). So it multiplies a year's ESALs, and is
  in years. All six worked examples assume "Annual Growth Rate = 2%" and "Design Period = 50
  years". The section recommends no growth rate.
- **Minimum thickness (§D).** On natural subgrade it is 7 in. for rigid and 8 in. for flexible
  pavement; on a granular subbase it is 6 in. for both.

## What it does not establish

- **That the classes agree across its own tables.** Table 5F-1.02 puts major collectors at 2.50.
  Table 5F-1.12 assumes a single "Collector Roads = 2.25" for the thickness tables. Its truck
  factors are all at 2.25.
- **No traffic boundary between classes.** No volume places a street in local, collector or
  arterial.
- **When a street is redesigned.** Nothing says when a street is designed again, or whether it
  is rebuilt thicker as traffic grows. The 50-year analysis period is a design input, not an
  observed life.
- **No growth rate.** The 2% of the examples is an input to an example, not a recommendation.
- **That Iowa's values hold elsewhere.** It is a state program's guidance for Iowa
  jurisdictions; the truck mixes are from Iowa counts.
- **No costs and no observed performance.**

## What else it holds, unread

- The rest of §B (the modulus of subgrade reaction and composite k, concrete properties, layer
  coefficients, drainage, load transfer, loss of support);
- the base-year ESAL tables 5F-1.07–1.10;
- the thickness tables 5F-1.13–1.18;
- the rest of the examples.

Table 5F-1.12 gives flexible layer coefficients of 0.44 for surface, intermediate and base, and
0.14 for granular subbase. It also gives drainage coefficients of 1.00 natural and 1.10 with a
subbase. These were seen, not read.

## Defects

- **The recorded artifact is gzip-encoded.** The capture serves the PDF gzip-encoded. The 464,385
  bytes recorded above (sha256 7559947c…) are that encoding, not a PDF, though the entry labels
  them `application/pdf`. Decompressed, they are the PDF that was read: 555,034 bytes, sha256
  9d28765265fa7dc0e6d1519e6861e2bc5f1abad87c0f764d075857f9dad5ab87. The fetcher recorded the
  transfer encoding, not the document.
- **A misnumbered table, as printed.** Example #2 cites "Growth Factor (from Table 5F-1.1)" for
  Table 5F-1.11.
- **An inconsistent collector serviceability.** See above.
- **Type C's class 4 and 5 rows do not add up.** Type C labels both "Fully Loaded" and prints
  flexible vehicle factors of 0.715 and 0.368. Its vehicle weights (25,000 and 20,000 lb), axle
  loads and per-axle factors are the same as Types A and B, which sum to 0.697 and 0.344 there.
  The printed composite, 0.919, uses 0.715 and 0.368. So either the loading columns were not
  updated for full load or the vehicle factors were not, and the table cannot say which. The
  rigid vehicle factors are the same in all three types.

## Access constraints

A public program document, published on the InTrans site for use by Iowa jurisdictions. The
Wayback copy is a reading copy. Nothing here licenses redistribution.

## Currency

The snapshot is fixed. SUDAS revises the manual by edition. Whether a later edition changes this
section is not checked.
