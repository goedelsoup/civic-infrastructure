---
name: "DOE 2021 — Technical Support Document, Distribution Transformers (preliminary analysis, EERE-2019-BT-STD-0018)"
description: DOE's preliminary-analysis TSD for revised distribution transformer efficiency standards; holds the initial peak loading distribution (median 85%, 50–130% of nameplate) and annual average per-unit loads used in its analysis.
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20230112050545/https://downloads.regulations.gov/EERE-2019-BT-STD-0018-0022/content.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 81f5400c2f82053fedc83db282d733faa4559a2065db958447c52ae1381649b3
    bytes: 28637626
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# DOE 2021 — Technical Support Document, Distribution Transformers (preliminary analysis, EERE-2019-BT-STD-0018)
## What it is

U.S. Department of Energy, *Technical Support Document: Energy Efficiency Program for Commercial and Industrial Equipment: Distribution Transformers*, August 2021 (docket EERE-2019-BT-STD-0018-0022). It is the preliminary-analysis TSD for DOE's revision of the 10 CFR 431 distribution transformer efficiency standards. Read from the Wayback capture of 2023-01-12: 823 pages, sha256 81f5400c….

## What was read

- §2.8.1.1–2.8.1.3 (pp. 2-60 to 2-61). Figure 2.8.1 was checked on the page image.
- §7.2.1.2 and §7.2.1.4 (pp. 7-5 to 7-6).
- §7.3.3.2 (p. 7-12).
- §10.2.5 (p. 10-13).
- For losses by rating, read on 2026-11-11 from the text layer:
  - §1.5.1, the list of appendices (p. 1-9);
  - Table 5.5.1 (p. 5-57);
  - §5.6.1 (p. 5-59);
  - Appendix 5A's introduction, Table 5A.1.1 and its figure list (pp. 5A-1 to 5A-3).

## What it establishes

- **Definition (p. 2-61; p. 7-5).** "The initial peak loading is the ratio of the transformer's peak load in the first year of operation to the transformer's rated load", before later load growth.
- **Liquid-immersed distribution (p. 2-61).**
  - In the April 2013 final rule, DOE "selected a distribution of initial peak loadings that had a median of 85 percent, a minimum of 50 percent, and a maximum of 130 percent".
  - DOE "found these values to be consistent with peak load in the supplied utility load data" and kept them for 2021.
  - Figure 2.8.1 peaks at 75–80% and has a long tail to 130%.
  - The text explains the spread. Initial peak loading "usually is less than 100 percent" because of provision for growth. It can reach 130% because ratings come in discrete steps (the next size up is on average 50% larger) and peak load is estimated imperfectly.
  - DOE adds that "these peak loading assumptions are determined to satisfy the operations requirements on a per utility basis".
- **Dry-type (p. 7-12).** Initial peak load is uniform between 60% and 90% of nameplate for low-voltage units and between 70% and 100% for medium-voltage units.
- **Annual average per-unit load (Table 2.8.1, p. 2-60).**

  | Rep. unit | Phase | kVA | 2013 final rule | 2021 preliminary |
  |---|---|---|---|---|
  | RU1 | 1-phase | 50 | 0.340 | 0.290 |
  | RU2 | 1-phase | 25 | 0.338 | 0.273 |
  | RU3 | 1-phase | 500 | 0.339 | 0.320 |
  | RU4 | 3-phase | 150 | 0.433 | 0.295 |
  | RU5 | 3-phase | 1500 | 0.439 | 0.305 |

  The 2021 values rest on hourly loads from over 65,000 transformers. Per p. 7-6, these are more than 60,000 transformers in 152 zip codes across Virginia and parts of North Carolina, mostly in PJM's Dominion zone.
- **Load growth (p. 10-13).** 0.5% a year, capped at 50%. Beyond that DOE assumes the unit is moved to a new site at its initial peak loading. DOE cites IEEE C57.91-1995 for permissible overloading.

## What it does not establish

- The peak-loading distribution is an analysis input DOE "selected". It is not a published tabulation of measured peaks.
- The utility data behind it are not reproduced.
- The average per-unit loads come from one region's data and are not a national measurement.
- Nothing is given by utility, feeder or climate.
- **No losses by rating in a table.** Table 5.5.1 gives each representative unit's efficiency, in
  percent, at the baseline and at five efficiency levels. RU2, the 25 kVA single-phase round
  tank, is at 98.95% at the baseline. Its no-load and load losses are not printed in watts. DOE
  shows them only as scatter plots: Appendix 5A "presents scatter plots for each of the 14
  representative units, illustrating no-load losses versus manufacturer selling price (MSP);
  load losses versus MSP" (p. 1-9), and §5.6.1 points there for "watts of core and coil loss"
  (p. 5-59). So the ratio of load loss to no-load loss cannot be read for any rating from the
  text. The loss tables in watts that the document does hold are Mexico's NOM-002 and the EU's
  limits, in §3.8, not DOE's units.

## What else it holds, unread

The rest of the 823 pages, including:

- the rest of the engineering chapter, and the markups, LCC, shipments and national-impact
  chapters
- the appendices, among them Appendix 7A on the price-load model

## Defects

- The text layer garbles the mathematical symbols in §10.2.5.
- The probability axis of Figure 7.2.2 is in counts, while Figure 2.8.1 is in probabilities.

## Access constraints

A public docket document, read from the Wayback capture.

## Currency

August 2021, preliminary analysis. The final rule of 2024 may have revised these inputs, and that is not read here.
