---
name: "FHWA-HRT-21-041 — Present Serviceability Rating Computation from Reported Distresses (2021)"
description: FHWA research report (Thyagarajan, Sivaneswaran and Poon-Atkins, March 2021) on computing HPMS present serviceability rating from distress surveys for roads under 40 mph; read for the federal reporting rule, the PSR scale, and the Caltrans-recommended Mok–Smith PCI-to-PSR relations for AC and PCC pavements.
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250317031712/https://www.fhwa.dot.gov/publications/research/infrastructure/pavements/21041/21041.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: faff9352fb4c456f38b3bce625f21075b79f0031feddb20ae33cabf2d4d9e638
    bytes: 1476760
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
---

# FHWA-HRT-21-041 — Present Serviceability Rating Computation from Reported Distresses (2021)

## What it is

*Present Serviceability Rating Computation from Reported Distresses*, publication
FHWA-HRT-21-041, March 2021, 42 pages. The authors are Senthil Thyagarajan, Nadarajah
Sivaneswaran (HRDI-20) and Christy Poon-Atkins (HICP-50), of FHWA's Office of
Infrastructure Research and Development (McLean, Virginia). It is a research report covering
July 2017–December 2019. Its companion is an Excel *PSR Computation Workbook* (FHWA 2020),
which was not obtained. It is a US federal work. Wayback holds several captures of this
address, all with one digest.

## What was read

The 2025-03-17 snapshot's PDF, as text extracted from the PDF itself (not OCR). The sha256
matches an independent reading copy. Read:
- the report documentation page and Chapter 1, on the federal reporting rule and the PSR
  scale (Table 1);
- Chapter 2's introduction to rating scales;
- Chapter 3, "PCI to PSR Equations", in full, with its observations;
- the reference list.

Equation 2 was also read from page 21 rendered as an image, to check its typesetting.

## What it establishes

- **The reporting rule.** 23 CFR 490.309(b)(1)(iv) and (b)(2)(iii) let a State DOT report
  pavement condition as PSR, instead of IRI, rutting or faulting and cracking, on National
  Highway System roads with a posted speed limit under 40 mph. A State may convert another
  pavement-condition index to PSR, but FHWA must approve the method that correlates it with
  PSR.
- **The PSR scale.** PSR is subjective and "generally reflects road roughness because
  roughness largely determines ride quality". It runs from 5 (excellent) to 0 (essentially
  impassable). PSR ≥ 4.0 is Good and PSR ≤ 2.0 is Poor (Table 1, per 23 CFR 490.313).
- **The reference conversion.** As a reference scale, the study takes PCI computed under
  the San Francisco Bay Area Metropolitan Transportation Commission's (MTC) procedure.
  Caltrans recommends the PCI-to-PSR (PCI2PSR) relationship of Mok and Smith for HPMS
  reporting (*Transportation Research Record* 1592, 1997, pp. 107–115). Mok and Smith had
  raters score PSR in a windshield survey of sampled pavements, and computed PCI for the
  same pavements under MTC guidelines.
  - AC pavement (equation 2): PSR = −0.55 · ln[(100 / PCIadj) − 1] + 2.17, where PCIadj is
    PCI computed without low-severity cracking. Mok and Smith found the fit better with that
    cracking excluded, and supposed raters could not readily see it from the windshield. The
    operator "/" is a reading [inference]; see Defects.
  - PCC pavement (equation 3): PSR = 0.047 · PCI + 0.231.
- **Thresholds (Chapter 3 observations, from Figure 1).** Good (PSR ≥ 4) needs PCI above 96
  for AC and above 80 for PCC. Poor (PSR < 2) corresponds to a PCI of 40 for both. FHWA
  judges 96 a reasonable Good threshold for AC, consistent with the PM2 distress-based
  rating. A PCC PCI of 80 "may not be fully consistent" with it.
- **Caution.** The equations rest on MTC's distress definitions and thresholds, and "should
  be employed with caution" for a PCI computed under other guidelines, such as ASTM or
  PAVER.

## What it does not establish

It does not establish:
- that HPMS PSR and the AASHTO present serviceability index (PSI) are the same quantity.
  Both are 0–5 panel-based ride ratings, but the report does not relate PSR to PSI or to
  AASHTO design;
- the fit statistics, sample size or setting of Mok and Smith's data. The report gives the
  equations without them, and the 1997 paper was not read;
- that the relations hold for PCI computed under ASTM D6433 or PAVER rather than MTC;
- any deterioration rate in either index.

## What else it holds, unread

Not read:
- Chapter 2's tables mapping MTC distresses to ASTM and PAVER distresses (Tables 8–17);
- the sections on PSR from limited distress types (Figures 2–3) and on using PCI instead of
  PCIadj;
- the worked illustrations (Tables 19–21);
- the workbook instructions in the appendix.

## Defects

- **Equation 2 is typeset with "∗".** In the text layer and on the rendered page,
  equation 2 reads `PSR = −0.55 ∗ ln[(100 ∗ PCIadj) − 1] + 2.17`. As printed, it gives
  PSR ≈ −2.9 at PCIadj = 96, which is off the 0–5 scale. With "/" in place of the first "∗",
  it gives 3.92 at 96 and 1.95 at 40, matching the report's own thresholds and Figure 1. The
  intended operator is therefore "/" [inference]. The original paper was not checked.
- **"PCI of 40 in both".** Equation 3 gives 2.11 at PCI 40, not below 2, so the stated
  shared Poor threshold is approximate for PCC.
- In the extracted text, a footnote marker runs into a citation ("1(5)"), and the math
  glyphs are doubled ("𝑃𝑃𝑆𝑆𝑆𝑆"). Quoted passages were checked in context.

## Access constraints

The distribution statement reads "No restrictions. This document is available to the public
through the National Technical Information Service." It is a work of the US federal
government.

## Currency

The snapshot is fixed. The rule text it cites is 23 CFR Part 490 as of 2017. Whether that
part or the workbook has changed since is [open].
