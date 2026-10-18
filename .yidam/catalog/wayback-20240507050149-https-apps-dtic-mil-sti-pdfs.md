---
name: Shahin & Walther 1990 — Pavement Maintenance Management for Roads and Streets Using the PAVER System (USACERL TR M-90/05)
description: US Army CERL technical report (July 1990, public release) defining the Pavement Condition Index — its 0–100 scale and rating bands, deduct-value computation, section averaging — and the Critical PCI used in PAVER maintenance planning.
type: report
obtained: true
retrieved: 2026-10-18
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20240507050149/https://apps.dtic.mil/sti/pdfs/ADA227464.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 180736593142d2176098651a92dc1c6fe3f843b0d2adc0a821f35cc96cb99659
    bytes: 11396437
    media_type: application/pdf
    retrieved: 2026-10-18
    from: 0
---

# Shahin & Walther 1990 — Pavement Maintenance Management for Roads and Streets Using the PAVER System (USACERL TR M-90/05)

## What it is

M. Y. Shahin and J. A. Walther, *Pavement Maintenance Management for Roads and Streets Using
the PAVER System*, USACERL Technical Report M-90/05, US Army Construction Engineering Research
Laboratory, Champaign IL, July 1990. DTIC accession AD-A227 464. It runs to 282 PDF pages. It
consolidates earlier CERL reports on PAVER and the Pavement Condition Index (PCI), which CERL
developed, into one reference. The file is the DTIC scan as Wayback captured it on 2024-05-07.

## What was read

The PDF's OCR text layer, checked against the page layout where values matter. Read: the
title page and report documentation page; Chapter 1 (introduction, adoption); Chapter 2
(approaches, and Figures 1 and 3); in Chapter 4, "Calculating the PCI" (sample unit, section,
Eq. 2); and the Chapter 6 passage defining the Critical PCI.

## What it establishes

- **The PCI.** "A numerical index from 0 to 100 that gives an indication of a pavement's
  structural integrity and operational condition". It is based on the type, severity and
  quantity of distress found in a condition survey, and was developed at USACERL.
- **Rating bands (Figure 3).** Excellent 85–100, very good 70–85, good 55–70, fair 40–55,
  poor 25–40, very poor 10–25, failed 0–10.
- **Computation.**
  - Density: each distress type and severity is summed over a sample unit and divided by the
    unit's area. For concrete it is the share of slabs affected.
  - Deduct values: each density gives a deduct value from type-specific curves.
  - Correction: the deducts are summed and corrected for multiple distresses using curves
    indexed by q, the number of deducts above 5. If any single deduct exceeds the corrected
    value, the corrected value is set to that deduct.
  - Result: PCI = 100 − CDV.
  - Section PCI: the mean over random samples. Where additional non-random units were
    inspected, it is the weighted mean [(N−A)·PCI₁ + A·PCI₂]/N.
- **Critical PCI.** "The PCI value below which the pavement shows a significant increase in
  both the rate of deterioration and preventive maintenance cost". It is "usually between 55
  and 70", with 55 "most likely to be selected" unless preventive maintenance cost near 55 is
  unreasonable. Localized preventive maintenance policies apply only above it.
- **Adoption, as of 1990.** The US Air Force mandated the PCI on all airfields. FAA Advisory
  Circular 150/5380-6 (1982) details PCI airfield surveys. PAVER was used at over 60 military
  installations. APWA adopted Micro PAVER and helped implement it at over 45 municipalities.

## What it does not establish

Its standardisation as ASTM D6433, which postdates the report. Current municipal practice or
how widely PCI is used in it. The life-cycle cost ratio sketched in Figure 1 (a 40% drop in
quality at 75% of life, after which renovation costs $4–5 for each $1 spent earlier): the
figure is a schematic without data, and its OCR is garbled.

## What else it holds, unread

The distress definitions and deduct-value curves (Appendixes A–B), which are needed to compute
a PCI but are not reproduced here. Also unread: sampling rates; the condition-prediction
methods; the reports, work-planning and project-selection chapters, including cost examples;
and the unsurfaced-road material.

## Defects

A scanned document whose text is OCR. Character errors are frequent ("repealable" for
repeatable, "bidgct", "Figuces"), and charts and curves do not survive as text. The Figure 3
bands were read from their OCR'd labels (100, 85, 70, 55, 40, 25, 10, 0, with the band names),
which are unambiguous. Each quotation above was checked for sense.

## Access constraints

"Approved for public release; distribution is unlimited." It is a US Government work.

## Currency

The snapshot is fixed. The PCI procedure has since been standardised by ASTM (D6433 for roads
and parking lots, D5340 for airfields), and PAVER continues as a supported product. Both are
[inference] here, since neither is catalogued.
