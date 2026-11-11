---
name: "FHWA 2005 — Highway Economic Requirements System, State Version: Technical Report"
description: FHWA's August 2005 technical report for HERS-ST, the state version of the model behind the Conditions and Performance reports, giving its pavement improvement-selection rule, deficiency and reconstruction PSR levels, post-improvement PSR, thickness and SN defaults, and its lane-mile improvement costs in 2002 dollars.
type: report
obtained: true
retrieved: 2026-11-04
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260116150128/https://rosap.ntl.bts.gov/view/dot/72703/dot_72703_DS1.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 3c6d57f826fbe3fc4688a07347da5eb03532fc7ed79ae613dd1531e37048111c
    bytes: 41400551
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 0
---

# FHWA 2005 — Highway Economic Requirements System, State Version: Technical Report

## What it is

*Highway Economic Requirements System – State Version: Technical Report*, U.S. Department of
Transportation, Federal Highway Administration, August 2005. It is a 374-page report on the
model's structure, its improvement-design rules, its deterioration and user-cost equations and
its capital costs, with default deficiency tables in Appendix A. HERS is the model FHWA uses for
the highway investment analysis in its Conditions and Performance reports; HERS-ST is the
version a state runs on its own HPMS data. The copy read is the Wayback capture of 2026-01-16 of
the PDF in the National Transportation Library's ROSA P repository (dot/72703). The PDF's
metadata gives a 2009 creation date and a 2023 modification by Acrobat's Paper Capture plug-in.

## What was read

The text layer, which is OCR of a scan. Read: the deficiency-level roles and defaults
(§4.2.1–4.2.2, pp. 4-7–4-9); the pavement-option rule (§4.2.3.3, Figure 4-2); pavement
thickness after improvement (Table 4-9, p. 4-24); the effect of improvements on SN and PSR
(§4.2.4.2–4.2.4.3, Eq. 4.1, Tables 4-10 to 4-12, pp. 4-24–4-25); the pavement deterioration
defaults (Table 5-3); the capital-cost section (§6.2, Eq. 6.3 and 6.15, Table 6-1, pp. 6-2–6-3);
and Table A-1 (p. A-2). The pages holding Tables 4-9 to 4-12, 6-1 and A-1 were checked against
the pages rendered as images, and every value quoted here matches.

A second reading took the rest of chapter 6 (pp. 6-1–6-9): the improvement lengths (§6.1,
Eq. 6.1–6.2), every pavement and widening cost equation (§6.2.1–6.2.9, Eq. 6.3–6.20), the
alignment cost (§6.3, Eq. 6.21), the total (§6.4, Eq. 6.22), the split between preservation and
capacity (§6.5) and the state cost factors (§6.6, Table 6-2). Table 6-1's column headings are not
in the text layer; they and every urban value in columns A–I were read from page 6-3 rendered as
an image, and the text layer's values match it.

## What it establishes

- **The pavement option rule (Figure 4-2).** Reconstruct if PSR at the beginning of the funding
  period is less than the reconstruction PSR (or for certain low-type and unpaved surfaces).
  Otherwise resurface if PSR at the end of the funding period is deficient, or a widening option
  is identified. The reconstruction level is set by the user.
- **Deficiency levels (§4.2.1).** If the deficiency level (DL) of a characteristic is violated,
  HERS analyses the benefits and costs of improvements that would correct it, and may select one
  whose benefit/cost ratio is high enough. The unacceptable level (UL) makes an improvement
  mandatory only if the user asks for that; mandatory improvements are not used for the C&P
  report (§4.2.2.3). The levels sit in an external file (DLTBLS.DAT) the user can change.
- **Default pavement criteria, PSR (Table A-1).** For urban sections, as UL / RL / DL:
  Interstate 2.0 / 2.3 / 3.4; other freeway and expressway 1.8 / 2.3 / 3.2; other principal
  arterial 1.6 / 2.3 / 3.0; minor arterial 1.0 / 2.0 / 2.6; collector 0.8 / 1.5 / 2.4. Rural rows
  run by class, AADT and terrain, from 1.8 / 2.3 / 3.2 (Interstate) to 0.6 / 1.5 / 2.2 (collectors
  under 400 AADT).
- **Thickness after improvement (Table 4-9, inches, by forecast ESALs over design life).**
  Flexible: 1.5 (≤ 50,000), 2.5 (50,001–150,000), 3.0 (150,001–500,000), 4.0 (500,001–2,000,000),
  5.0 (2,000,001–7,000,000), 5.5 (> 7,000,000). Rigid: 6.5, 6.5, 6.5, 8.0, 9.5, 10.5. The
  flexible column cites the 1986 AASHTO Guide; its thicknesses are also used for a flexible
  overlay. HERS assumes resurfacing is always a flexible overlay (§4.2.4.1.2).
- **SN after improvement (Eq. 4.1).** SN = NEWSNC1 + NEWSNC2 × D_f, defaults 1.5 and 0.75, with
  D_f "Pavement thickness, in inches". The equation approximates the SN–thickness table of the
  HPMS Field Manual. If the result is below the section's coded SN, SN keeps the coded value:
  improvement never reduces SN.
- **PSR after improvement (Tables 4-10 to 4-12).** After reconstruction PSR is set to 4.6 (high
  flexible and high rigid), 4.4 (intermediate) or 4.2 (low), rural and urban alike. Resurfacing
  adds 1.8 to the PSR at the time of the improvement, capped at 4.3 (high flexible and rigid),
  4.2 (intermediate) or 4.0 (low). The user may change all three (PSRREC, PSRINC, PSRRMX).
- **Default SN where none is coded (Table 5-3).** Flexible SN 5.3 (heavy section), 3.8 (medium),
  2.3 (light).
- **Capital costs (§6.2, Table 6-1).** "Elemental Capital Improvement Costs (Thousands of 2002
  Dollars per Lane-Mile)", national averages that "include both improvement and right-of-way
  (ROW) costs, but do not include costs such as unusual cut and fill operations, excessive number
  of structures, or non-construction costs." Resurfacing costs IMPLEN × XLANES × column D
  (Eq. 6.3); reconstruction uses column B. Urban rows, column D (resurface) and B (reconstruct):
  - Interstate, other freeways and expressways: small urban 334 / 1,376; small urbanized
    395 / 1,388; large urbanized 530 / 2,272.
  - Other principal arterials: 280 / 1,169; 331 / 1,183; 416 / 1,734.
  - Minor arterials and collectors: 205 / 883; 233 / 893; 286 / 1,194.
- **The nine elemental costs (§6.2, Table 6-1).** "HERS distinguishes nine elemental improvement
  costs, two of which are for improved alignment." The columns are A Reconstruct and Widen
  Lanes, B Reconstruct Pavement, C Resurface and Widen Lanes, D Resurface Pavement, E Improve
  Shoulders, F Add Lane at Normal Cost, G Add Lane at High Cost, H Re-Align Pavement at Normal
  Cost, I Re-Align Pavement at High Cost. All are per lane-mile except E, which Eq. 6.4 calls
  "the center-line mile cost to improve the shoulder on one side of the highway". Urban rows,
  as small urban / small urbanized / large urbanized:
  - Interstate, other freeways and expressways: A 1,987 / 2,136 / 3,407; C 1,566 / 1,620 /
    2,509; E 61 / 81 / 306; F 3,116 / 3,405 / 5,699; G 11,094 / 12,121 / 60,000; H 5,235 /
    5,720 / 9,574; I 13,290 / 14,939 / 60,000.
  - Other principal arterials: A 1,732 / 1,853 / 2,647; C 1,433 / 1,498 / 2,192; E 62 / 83 /
    267; F 2,649 / 2,870 / 4,200; G 9,430 / 10,218 / 14,953; H 4,450 / 4,822 / 6,216; I 11,131 /
    12,401 / 14,288.
  - Minor arterials and collectors: A 1,276 / 1,337 / 1,800; C 1,084 / 1,094 / 1,496; E 45 /
    55 / 150; F 1,956 / 2,061 / 2,858; G 6,964 / 7,338 / 10,173; H 3,287 / 3,463 / 4,801;
    I 8,929 / 10,003 / 11,179.
- **Added lanes are incremental.** "Three of the costs (for shoulders and the two add lanes
  costs) are incremental: that is, they are added to other improvements costs when costing the
  improvement." Every add-lane equation (Eq. 6.7–6.14, 6.17–6.20) prices the existing lanes,
  `IMPLEN x XLANES`, by a resurfacing or reconstruction column, and the added lanes,
  `IMPLEN x NCLADD` or `HCLADD`, by column F or G.
- **Re-alignment is priced over every lane after improvement (Eq. 6.21).** ALIGNcost = LNEW ×
  ALLLANES × H or I, ALLLANES being "the total number of lanes on the section after improvement
  (that is, the sum of the existing lanes and any lanes being added)", and LNEW the length
  re-aligned. HERS re-aligns only the part of a section "reported as deficient in alignment".
- **Normal or high cost.** Set by the section's widening feasibility code (HPMS item 62) and its
  functional class's override. Re-alignment is at high cost "when a section's WFEAS is one
  (meaning no widening is possible) or lanes are being added and some of those lanes are at
  high cost."
- **Preservation and capacity (§6.5).** "The cost of new lanes is allocated to capacity
  expansion"; resurfacing and reconstruction (B, D) and shoulders (E) to preservation; the
  widening increment (A − B, C − D) to capacity; re-alignment prorated by new and existing lanes.
- **State cost factors (§6.6, Table 6-2).** Derived from FHWA's *Price Trends for Federal-Aid
  Highway Construction* as a three-year rolling average and applied to all capital costs. The
  2002 C&P values are tabled (Texas 0.687, Pennsylvania 1.295); "For the 2004 C&P Report, all
  the state cost factors were set to 1.0."

## What it does not establish

- **What D_f is.** Whether Eq. 4.1's "pavement thickness" is the overlay or the whole pavement
  after improvement. The text does not say. Under a total-thickness reading a 1.5-in. section
  scores SN 2.6; the equation's intercept suggests it is not an overlay increment.
- **That the costs are any project's.** They are scaled national averages for a planning model,
  not bid prices, and not costs of resurfacing to any stated depth. Column D does not vary with
  the Table 4-9 thickness.
- **That PSR can stand in for PSI.** HERS runs the AASHTO deterioration equations on PSR. The
  report does not argue that the two are interchangeable.
- **The cost of a road where there was none.** Every improvement in chapter 6 is made to an
  existing section; none of the nine costs is for building a road on new right-of-way where no
  road was.
- **Why the large urbanized G and I are 60,000.** Both freeway-group values print as 60000
  against 9,574–14,939 in the cells beside them. The report gives no reason.
- **Current defaults.** That a later HERS-ST release, or the HERS-NI used in later C&P reports,
  keeps these values.

## What else it holds, unread

The model outline and benefit-cost procedure (chapters 2–3); widening and alignment design
(§4.3–4.4); travel-time, operating-cost, safety and emissions equations (chapter 5, except
Table 5-3); the rural rows of Table 6-1, which were transcribed by the text layer but not
checked cell by cell; the widening feasibility model (§4.3, p. 4-26) that decides normal or
high cost; Tables A-2 to A-9.

## Defects

- **OCR.** The text layer misreads parts of equations (in Eq. 5.8 the radical is garbled) and
  some words. Values here are checked against page images; equations not quoted here were not.
- **A table number that disagrees with its footnote.** §4.2.4.2 says Eq. 4.1 approximates
  Table IV-3 of the HPMS Field Manual; footnote 13 cites Table IV-2.

## Access constraints

A U.S. federal government work, published by FHWA and held by the National Transportation
Library; not subject to copyright in the United States.

## Currency

The snapshot is fixed. HERS has been revised since 2005, and later C&P reports state their costs
in later-year dollars. This report is the 2005 state version only.
