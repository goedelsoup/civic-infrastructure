---
name: FHWA NHI-05-037 — Geotechnical Aspects of Pavements, Reference Manual (2006)
description: FHWA/NHI reference manual (May 2006) restating the AASHTO 1972/1986/1993 pavement design equations, their Road Test basis and limits, and 1993 Guide design inputs; a public-domain secondary for the copyrighted AASHTO guide.
type: report
obtained: true
retrieved: 2026-10-18
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20080922204929/http://www.fhwa.dot.gov/engineering/geotech/pubs/05037/05037.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 5246c1143af08f08168c5935c035f9c967dbe72b391b0bf6853a01d3775379ec
    bytes: 15993444
    media_type: application/pdf
    retrieved: 2026-10-18
    from: 0
---

# FHWA NHI-05-037 — Geotechnical Aspects of Pavements, Reference Manual (2006)

## What it is

*Geotechnical Aspects of Pavements*, Reference Manual, FHWA NHI-05-037, National Highway
Institute course 132040, Federal Highway Administration, May 2006, 598 pages. It is a
training manual. It is not a standard, and FHWA's own notice says so. It is catalogued as a
public-domain restatement of the AASHTO *Guide for Design of Pavement Structures* (1993),
which is a copyrighted AASHTO publication not held here. Wayback has captured the same digest
of this file from 2008 to 2025 at two FHWA addresses.

## What was read

Text extracted from the PDF itself (not OCR). Read: Chapter 3 §3.5 on the history of the
AASHTO guides (1972, 1986 and 1993 Guides, the 1998 supplement and the NCHRP 1-37A
limitations); Table 3-5, the baseline inputs for the 1986 flexible sensitivity study; and
Appendix C §§C.1–C.2 through Table C-2, covering the 1993 flexible design equation, the
definition of SN, and the guidance on reliability and S₀. A second reading took in Chapter 6
§6.2, the baseline designs: the scenario assumptions, Table 6-1 (unit costs), Table 6-2 and
its notes (flexible inputs), the paragraph on initial service life, and the §6.2.3 summary;
and the passage in §4 on Finnish layer-life practice. A third reading took in the rest of
Appendix C §C.2 (Tables C-1 and C-3, the serviceability and resilient-modulus guidance, Figure
C-1's caption and the worked flexible design), the §6.2.1 flexible design outputs and Table
6-2's notes, and the opening of §5.4.5 on what a structural layer coefficient is. A fourth
reading took in Appendix B §§B.1, B.3–B.4 and Table B-7 (the Main Highway project's design
traffic), Appendix C's traffic passage with Eq. C.4, and the rigid section's note on the truck
factor. A fifth reading took in Appendix C's design-input passages whole: the analysis-period
paragraph and Table C-1, the reliability paragraph with every row of Tables C-2 and C-3, and
the subgrade resilient modulus paragraph. It also took in Table 6-2's notes, Table 5-35
(NCHRP 1-37A default M_R by soil class), the §6.2 poor-drainage scenario and §6.3.1's soft
subgrade design.

## What it establishes

- **The 1993 flexible equation.** log₁₀W₁₈ = Z_R·S₀ + 9.36·log₁₀(SN+1) − 0.20 +
  log₁₀(ΔPSI/(4.2−1.5)) / (0.40 + 1094/(SN+1)^5.19) + 2.32·log₁₀M_R − 8.07 (Eq. C.2). Here
  SN = a₁D₁ + a₂D₂m₂ + a₃D₃m₃, with D in inches (Eq. C.3). The equation is solved implicitly
  for SN.
- **Lineage.** This form came in with the 1986 Guide (Eq. 3.8). The 1993 Guide's major
  additions were overlay rehabilitation design, and "all other geotechnical aspects are
  identical to those in the 1986 Guide". The original AASHO Road Test equation (Eq. 3.1)
  lacks the reliability and M_R terms.
- **Layer coefficients.** a₁ = 0.44, a₂ = 0.14 and a₃ = 0.11 were "determined … for the
  materials used in the majority of the flexible pavement sections at the AASHO Road
  Test". They are Road Test values, not generic ones. Other materials get a₂ and a₃ from
  correlations with resilient modulus, which are "largely empirical … based primarily on
  engineering judgment with only limited amounts of data".
- **What a layer coefficient is (§5.4.5).** "Structural layer coefficients are not
  fundamental engineering properties for a material", and none can be measured directly. They
  "were originally defined as simple substitution ratios": how much granular base at a
  reference stiffness must replace a unit thickness of asphalt to keep the same surface
  deflection. A material's value depends on its position in the structure as well as its
  stiffness. The manual gives the coefficients no unit anywhere it was read.
- **Typical a₁.** "Values of a1 between 0.4 and 0.44 are typically used for dense graded
  asphalt concrete" (§C.2, with Figure C-1, AASHTO's chart of a₁ against modulus at 68 °F).
- **Drainage coefficients.** m_i values range from 0.4 to 1.4.
- **S₀ for flexible pavements.** It "typically range[s] between 0.35 and 0.50, with a value of
  0.45 commonly used for design".
- **Reliability.** "Design reliability is defined as the probability that a pavement section
  will perform satisfactorily over the design period". The level R "is used to determine the
  standard normal deviate ZR" and does not enter the equations directly.
- **Reliability levels (Table C-2, AASHTO 1993).** "Suggested levels of reliability for various
  functional classifications", in percent, urban then rural: interstate and other freeways
  85–99.9 and 80–99.9; principal arterials 80–99 and 75–95; collectors 80–95 and 75–95; local
  50–80 and 50–80. The table's note: "Results base on a survey of AASHTO Pavement Design Task
  Force."
- **Z_R by level (Table C-3).** 50%, 0.000; 60, −0.253; 70, −0.524; 75, −0.674; 80, −0.841;
  85, −1.037; 90, −1.282; 91, −1.340; 92, −1.405; 93, −1.476; 94, −1.555; 95, −1.645; 96,
  −1.751; 97, −1.881; 98, −2.054; 99, −2.327; 99.9, −3.090; 99.99, −3.750.
- **Analysis periods (Table C-1, AASHTO 1993).** High-volume urban 30–50 years, high-volume
  rural 20–50, low-volume paved 15–25, low-volume aggregate surface 10–20. "Analysis period in
  this context is synonymous with design life in the 1993 AASHTO Guide." Where rehabilitation
  is planned within it, it "may encompass multiple performance periods"; a performance period
  is the time a pavement takes to fall from its initial to its terminal serviceability. The
  manual gives no volume that divides high from low.
- **Subgrade resilient modulus.** The 1993 Guide takes "a seasonally averaged value for use in
  design" (§C.2). Table 6-2 gives 7,500 psi for the baseline's silty clay (AASHTO A-7-5, USCS
  MH). Its note 5 calls this "Consistent with the Level 3 default input for this soil class in
  the NCHRP 1-37A design after adjustment for seasonal effects". §6.3.1 designs a soft subgrade,
  a high-plasticity clay (A-7-6, CH), by "a reduction of the seasonally-adjusted subgrade
  resilient modulus MR from 7,500 to 3,800 psi". That design needs SN = 5.76 and 7.9 in of AC,
  against 5.3 in for the baseline. The §6.2 poor-drainage scenario takes the same 3,800 psi,
  7,500 "reduced by about 50%", and adds "all MR values are after seasonal adjustment".
- **Default M_R by soil class (Table 5-35, NCHRP 1-37A 2004).** Ranges and typical values "at
  unsoaked optimum moisture content and density conditions", by AASHTO and USCS class. For
  example: A-1-a 38,500–42,000 psi, typical 40,000; A-4 21,500–29,000, typical 24,000; A-6
  13,500–24,000, typical 17,000; A-7-5 8,000–17,500, typical 12,000; A-7-6 5,000–13,500,
  typical 8,000. These are inputs to the mechanistic-empirical guide, before any seasonal
  adjustment.
- **Serviceability.** PSI runs from 5 to 0, but real pavements lie between about 4.5 and 1.5.
  A typical initial p₀ for flexible pavements is 4.2, and a terminal p_t of 2.5 or higher is
  recommended for major highways, so a typical ΔPSI is 1.7 (Eq. C.5). The manual writes ΔPSI
  as "pt − po", the reverse sign; the 1.7 is the magnitude.
- **Worked designs.** Two, for the same hypothetical Maryland arterial, both with Z_R = −1.282
  (90%), S₀ = 0.45, ΔPSI = 1.7, M_R = 7,500 psi, a₁ = 0.44 and m₂ = 1.0:
  - **§6.2.1, 15 years (Table 6-2):** W₁₈ = 6.1×10⁶ ESALs with an A-1-a granular base,
    a₂ = 0.18 (for a base modulus of 40,000 psi), gives SN = 4.61 and SN₁ = 2.35, so
    5.3 in of AC over 12.7 in of base.
  - **§C.2, 30 years:** W₁₈ = 11.6 million ESALs with a₂ = 0.17 gives SN = 5.07 and
    SN₁ = 2.62, so 5.95 → 6 in of AC over 14.3 → 14 in of base.
  Both a₂ values are above the Road Test's 0.14.
- **Basis and limits.** The equations derive from the AASHO Road Test (Ottawa, Illinois,
  1958–60): one climate, one subgrade, limited materials, no subdrainage, and pavements
  that "sustained slightly over 1 million axle load applications". Design for today's
  50–200 million ESALs extrapolates far beyond the data. Performance is measured as loss of
  the Present Serviceability Index, in which roughness is the dominant factor.
- **Initial service life.** The flexible baseline design uses a 15-year initial service
  life, which "is typical for flexible pavements and equal to the values used in the design
  examples in the 1993 AASHTO Guide". The manual adds that "current trends are toward longer
  life or 'perpetual' pavement designs": a 30-year life under the 1993 Guide needs 6.0 in of
  AC over 13.7 in of base, against 5.3 over 12.7 for 15 years. The rigid baseline uses 25
  years.
- **Unit costs (Table 6-1, cited to MDSHA 2002).** "Typical in-place initial construction
  unit costs for paving materials in Maryland", for use in the example problems:
  hot mix asphalt $30–50/ton, typical $36/ton, or $14,250 per lane-mile-inch; PCC without
  steel $110–180/cy, typical $144/cy, or $28,200 per lane-mile-inch; graded aggregate base
  $24–60/cy, typical $42/cy, or $8,200 per lane-mile-inch.
- **Baseline initial construction cost (§6.2.3).** The flexible baseline, 5.3 in of AC over
  12.7 in of base for a hypothetical four-lane arterial near College Park, Maryland, on a
  silty clay subgrade, costs $180,000 per lane-mile from Table 6-1 ($185,000 at rounded
  thicknesses). The rigid baseline, 10.4 in of PCC over 6 in of base, costs $342,000
  ($345,000).
- **Finnish layer lives (§4).** Finnish practice presumes subgrade treatment lasts 60–100
  years, base and subbase 30–50, and surface 15–20.
- **Adoption.** About 80% of states used a 1972, 1986 or 1993 AASHTO Guide (FHWA review,
  1995–97). 65% of 35 states surveyed in 1999 used the 1993 Guide.
- **ESAL factors by vehicle class for one exercise project (Table B-7).** The Main Highway is
  the manual's hypothetical design-exercise project, the reconstruction of a county road "in the
  upper northeastern United States", in "a cold and wet climate" (§§B.1, B.3). Est. two-way
  AADT, ESAL factor and design ESALs per day, by FHWA class: 4, 90, 0.47, 21.15; 5, 297, 0.30,
  44.55; 6, 361, 1.33, 240.7; 7, 111, 3.36, 186.48; 8, 118, 0.86, 50.74; 9, 127, 1.09, 69.22;
  10, 79, 2.88, 113.76; 11–13, 0, 1.00 / 1.00 / 3.75, 0; light vehicles 4,727, 0.0008, 1.89. All
  vehicles 5,910 and 727.85. Each row's design ESALs is half its AADT times its factor. §B.4
  rounds the total to "approximately 750 ESALs per day".
- **ESALs from traffic (Eq. C.4).** "ESAL = (ADT₀)(T)(T_f)(G)(D)(L)(365)(Y)", with ADT₀ the
  average daily traffic at the start of the design period, T the percentage of trucks, T_f the
  "truck factor, or the number of 18 kip ESALs per truck", G a growth factor, D and L the
  directional and lane distribution factors and Y the design period in years. "Detailed traffic
  analysis is beyond the scope of this reference manual". It refers to AASHTO (1993) and Huang
  (2004) for the parameters. For rigid pavements, "the truck factor T_f will not in general be
  the same for rigid and flexible pavements."

## What it does not establish

What the AASHTO 1993 Guide itself says, beyond what is quoted here. This is FHWA's
restatement. It also does not establish current practice: the manual predates AASHTO's
mechanistic-empirical guide (MEPDG). Nor does it give a calibration of the equation to any particular state. Its costs are
material costs for a worked example, from one state's 2002 unit prices. They do not
establish what any agency paid for a pavement, and they include no excavation, subgrade
preparation, drainage, traffic control or engineering. Table B-7's ESAL factors are for an
exercise project. The table gives no axle loads, structural number, terminal serviceability or
data source for them, and classes 11–13 carry no traffic, so their factors do no work in it.

## What else it holds, unread

Chapters 1–2, 4 and 7–8, and most of 5 and 6 (site investigation, materials testing, the
resilient-modulus procedures of §5.4.3, drainage, ground improvement and sensitivity studies); the rigid pavement equations, except as
glimpsed; Appendix C §C.3 onward (rigid design and the rest), save its note on the truck
factor; Appendix B's other sections and tables (B.2, Tables B-1 to B-6); and the other appendices.

## Defects

§6.2.3 states the baseline costs as "per line-mile" and then, for the rounded thicknesses,
"per lane-mile". Table 6-1's units and the arithmetic (5.3 × $14,250 + 12.7 × $8,200 =
$179,665) show lane-mile is meant.

The two worked 30-year designs disagree. §C.2 says it works "in the context of the example
baseline scenario" and reaches 6 in over 14 in with a₂ = 0.17. §6.2.1 states the 30-year
section as 6.0 in over 13.7 in, without its inputs, while Table 6-2 has a₂ = 0.18. Neither
passage notes the difference, and which a₂ the 30-year §6.2.1 section used is not stated.

Equations are typeset across several lines in the extracted text. Each term above was
reassembled and checked against both Eq. 3.8 and Eq. C.2, which agree.

Table B-7's percentage column does not quite match its counts: light vehicles are 4,727 of
5,910, which is 79.98%, against the 80.19% printed. The column still sums to 100%.

## Access constraints

A US federal government work, generally in the public domain. The AASHTO Guide it restates
is copyrighted, and figures reproduced in the manual from AASHTO may carry AASHTO's terms.

## Currency

The snapshot is fixed. AASHTO's MEPDG (AASHTOWare Pavement ME) has since become the
successor method. That is [inference] here, since the successor is not catalogued.
