---
name: "NCDOT 2019 — Pavement Design Procedure, AASHTO 1993 Method"
description: North Carolina DOT Materials and Tests Unit (Pavement Section) design procedure of January 2019 setting the AASHTO 1993 inputs, layer coefficients per inch, reliability and serviceability levels, and the life-cycle cost analysis method and treatment schedule for all new and rehabilitated state projects.
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250805175238/https://connect.ncdot.gov/resources/Materials/MaterialsResources/Pavement%20Design%20Manual.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: d39f9f80734c25bbf88b23590c48d525352aff3429133d432d2d22eb035448db
    bytes: 713887
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
---

# NCDOT 2019 — Pavement Design Procedure, AASHTO 1993 Method

## What it is

*NCDOT Pavement Design Procedure, AASHTO 1993 Method*, NC Department of Transportation,
Materials and Tests Unit – Pavement Section, dated January 4, 2019. The PDF's own metadata
title is "INTERIM PAVEMENT DESIGN PROCEDURE"; it was created 2019-01-04 and modified
2019-02-06. It is a 25-page state agency procedure, and it says it is "to be used for the design
of all new and rehabilitated projects in North Carolina". The copy read is the Wayback capture of
2025-08-05 of the file on NCDOT's Connect site. Other captures of the address carry the same
digest.

## What was read

The PDF's text layer, which is born-digital, not OCR. Read: the introduction and design
equations (pp. 1–2), terminal serviceability (p. 4), reliability (p. 5), layer coefficients
(p. 6), the effective-structural-number overlay method (p. 13), the unit-cost item list (p. 16)
and the life-cycle cost analysis method and treatment table (pp. 17–18). The layer-coefficient
page was checked against the page rendered as an image.

## What it establishes

- **Layer coefficients are stated per inch (p. 6).** The table for new pavement is headed
  "(per inch)". It lists:
  - Superpave surface course S9.5X 0.44, intermediate I19.0C 0.44, base B25.0C 0.30;
  - permeable asphalt drainage course 0.14, aggregate base course (ABC) 0.14, cement-treated
    base course 0.23;
  - cracked-and-seated concrete 0.28, rubblized concrete 0.28, full-depth reclaimed asphalt
    0.20, each starred as subject to change from monitoring.

  A separate group is headed "(for layer)": an 8-in. (200 mm) lime-stabilized or 7-in. (175 mm)
  cement-stabilized subgrade counts 1.0 for the whole layer. For existing pavement the
  coefficients are to be decreased by surface condition, following the 1993 AASHTO Guide's
  Table 5.2. On p. 13, "The layer SN is obtained by multiplying the layer thickness by its
  assigned layer coefficient."
- **Design inputs for the 1993 flexible equation (p. 1).** The design period is 30 years, or 20
  on secondary roads under 20,000 ADT where no LCCA is needed. Inputs: po = 4.20, So = 0.45,
  and, without a measured resilient modulus, M_R = 2555·CBR^0.64. A design SN must be within
  0.10 of the required SN. Rigid design uses po = 4.50 and So = 0.30.
- **Terminal serviceability (p. 4).** On the 0–5 PSR scale, pt is 3.00 where the 20-year ADT is
  80,000 or more with high heavy-truck volume, 2.75 at 40,000 or more, and 2.50 otherwise, "the
  lowest acceptable rating for a major highway".
- **Reliability (p. 5).** 95% (Z_R −1.645) for interstates and all freeways; 90% (−1.282) for
  primary roads and secondary roads over 20,000 AADT; 85% (−1.036) for secondary roads under
  20,000.
- **Effective SN from deflection (p. 13).** Effective SN = 0.0045·D·Ep^(1/3), with D the total
  pavement depth in inches and Ep the effective modulus in psi. The overlay SN is the required
  SN less the effective SN.
- **Life-cycle cost analysis (pp. 17–18).**
  - It is required for reconstruction or new-location projects over 1 mile with initial
    traffic over 10,000 vehicles per day.
  - It is a present-worth analysis over 45 years at OMB Circular A-94's 30-year real Treasury
    rate, with a 30-year initial design for both pavement types. Salvage is the unused fraction
    of a treatment's life.
  - Agency costs within 10% are treated as equal. Between 10% and 15%, division preference may
    decide. Over 15%, the lowest alternative is used unless construction issues preclude it.
    User costs (FHWA RealCost) are kept separate and treated as equal within 20%.
  - The flexible schedule: initial construction at year 0; mill and replace 1.5 in. of surface
    and fog-seal shoulders at year 12; mill and replace 1.5 in. including shoulders at year 23;
    mill 3 in. and add structure for 20 more years at year 34; salvage of 45% of the year-34
    treatment at year 45.
  - The rigid schedule: joint reseal and 1% patching at year 17; 1% patching and an ultrathin
    bonded wearing course (10-year life) at year 30; a 5.5-in. asphalt overlay (20-year life)
    at year 40; salvage of 75% at year 45.

## What it does not establish

- **No prices.** The unit-cost page lists only pay items (tons of each mix, square yards of
  milling and so on). Their prices come from the Contract Standards and Development Unit on
  request.
- **No source for the coefficients.** That NCDOT's per-inch reading is AASHTO's own, or that the
  0.44 and 0.14 are carried over from the AASHO Road Test values. The manual does not say where
  its coefficients come from.
- **Not outcomes.** That pavements reach the treatment years in the LCCA table. The schedule is
  an assumption for the analysis, not observed performance.
- **Not current practice.** That this was still NCDOT's procedure at the capture date, or is now.

## What else it holds, unread

Traffic and ESAL loading levels (pp. 6–8); subgrade and drainage sections; overlay designs 1 and
3 in full; pavement type selection; preliminary and final design; the review committee; the
paved-shoulder policy; the flexible-design checklist.

## Defects

- **A dropped decimal point, as printed.** The rigid equation on p. 2 prints "(4.22 − 032 ∗ pt)"
  for AASHTO's (4.22 − 0.32·pt). The rendered page shows the same, so the error is the
  document's, not the text layer's. In the text layer, typeset exponents flatten into the line.
- **Stale text.** p. 1 names the "AASHTO Interim Guide for Design of Pavement Structures, 1993"
  (the Interim Guide was 1972; the 1993 one is the Guide). The LCCA page says user costs "will be
  implemented by June 30, 2015", text carried into a 2019 document.
- **A rating labelled as a threshold.** The p. 4 table labels its last row "Lowest Acceptable"
  rather than giving its ADT range.

## Access constraints

A North Carolina state government document published on NCDOT's public site. The Wayback copy
is a reading copy; nothing here licenses redistribution beyond what state public-records law
allows.

## Currency

The snapshot is fixed. NCDOT says the procedure "will be updated as necessary", so a later
version may differ. Whether one exists is not checked.
