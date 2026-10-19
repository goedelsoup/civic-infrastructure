---
name: "Rajani and Kleiner 2007 — Quantifying effectiveness of cathodic protection in water mains: case studies (accepted manuscript)"
description: Accepted manuscript of a Journal of Infrastructure Systems paper fitting multicovariate exponential break models to five homogeneous 150 mm cast and ductile iron groups in Ottawa and Scarborough, with ageing coefficients by material, vintage and cathodic-protection history.
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260409055659/https://nrc-publications.canada.ca/eng/view/accepted/?id=b347fc74-4ad4-4a4f-9cb7-b0d3168034eb
    description: the identifier this entry was added by
artifacts:
  - sha256: 729376e3b16df873b9d1670e7052f5d3458d45189197de6d2705931a8ccc1207
    bytes: 761113
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
---

# Rajani and Kleiner 2007 — Quantifying effectiveness of cathodic protection in water mains: case studies (accepted manuscript)

## What it is

Rajani, B. and Kleiner, Y., "Quantifying effectiveness of cathodic protection in water mains:
case studies", the authors' accepted manuscript. The authors were at the Institute for
Research in Construction, National Research Council Canada, and the copy is held in the NRC
Publications Archive. The publisher's version is *Journal of Infrastructure Systems* 13(1),
2007, doi:10.1061/(ASCE)1076-0342(2007)13:1(1). It is the companion to Kleiner and Rajani's
2004 theory paper. The PDF has 47 pages: a two-page NRC cover, then the manuscript, tables and
figures.

## What was read

The Wayback capture of 2026-04-09 (20260409055659), 761,113 bytes, sha256 729376e3…, ending
in `%%EOF`. It was read through `pdftotext -layout`:
- the data and grouping sections and both breakage analyses, manuscript pp. 7–14;
- Tables 1–3 (pp. 23–24).

Tables 1 and 2 were checked against their rendered page images (PDF pages 25–26).

## What it establishes

The two utilities' records:
- **Ottawa:** 16,383 pipe records, 2,200 km, with breaks 1972–2001.
- **Scarborough (Toronto):** 6,879 records, 1,155 km, mostly in silty clay, with breaks
  1962–2003.

The groups are homogeneous by material, diameter and vintage. They were fitted with D-WARP,
using the multicovariate exponential model of Kleiner and Rajani, with covariates for ageing,
freezing index, rain deficit and hot-spot CP. Tables 1–2:

| Sub-group | Material | Dia. mm | Vintage | Retrofit | km | Breaks | Avg /100 km/yr | Ageing | Adj. r² |
|---|---|---|---|---|---|---|---|---|---|
| OT-1a | cast iron (spun) | 150 | 1954–74 | no | 208 | 1,083 | 18 | 0.053 | 0.558 |
| OT-1b | cast iron (spun) | 150 | 1954–74 | yes, from 1994 | 19 | 241 | 44 | 0.082 | 0.316 |
| SC-1 | cast iron (pit) | 150 | 1921–40 | no | 59 | 435 | 17 | 0.012 | −0.099 |
| SC-3a | ductile iron | 150 | 1960–96 | no | 50 | 247 | 11 | 0.133 | 0.524 |
| SC-3b | ductile iron | 150 | 1960–96 | yes, from 1986 | 96 | 1,201 | 28 | 0.172 | 0.780 |

How the authors read these:
- **OT-1a.** The 0.053 means breaks per km "increased about 5.3% annually".
- **SC-1.** It shows no coherent ageing (r² −0.099). Its thick-walled pre-1957 pit cast
  iron may still be in the bathtub curve's "in-usage" phase, at a "constant" 0.1–0.3
  breaks/km/yr.
- **SC-3a.** The 0.133 is "extremely high compared to the groups of mains discussed earlier".
- **Pooled analysis.** Pooling breaks by years relative to retrofit gives lower pre-retrofit
  ageing rates: 0.053 against 0.082 for OT-1b, and 0.063 against 0.172 for SC-3b. The
  authors attribute this to hot-spot CP having already depressed pre-retrofit breaks.

Table 3 gives the economic inputs to the life-cycle examples. Both cities use $500/m
replacement construction; break repair is $5,000 in Ottawa and $4,500 in Scarborough. These
are the paper's inputs. Their price-year and basis are not stated.

## What it does not establish

- A single-variate Shamir–Howard A. Each ageing coefficient is fitted alongside climate and
  CP covariates.
- Any group outside 150 mm, or any material other than cast and ductile iron.
- The fitted N(x_t0) of any group.
- A unit for the ageing coefficient in Table 2. The text reads them as fractions per year.

## What else it holds, unread

The life-cycle cost and renewal-planning sections (pp. 14–19), Figures 1–12, and the other
Ottawa and Scarborough groups the authors say they formed but do not report.

## Defects

- The text calls OT-1 "lined cast iron", where Table 1 says "cast iron (spun)".
- The text gives SC-1's ageing rate "0.012 (breaks/km)", a unit slip.
- The text says SC-3b's overall break rate is "an order of magnitude higher" than Group
  SC-3's, but Table 1 gives 28 against 11 /100 km/yr for SC-3a.
- It calls 0.172 "about 25% higher" than 0.133. It is about 29% higher.

## Access constraints

NRC Publications Archive terms (https://nrc-publications.canada.ca/eng/copyright). The
archive's copy is not a licence to redistribute it.

## Currency

The snapshot is fixed. The accepted manuscript may differ from the published version.
