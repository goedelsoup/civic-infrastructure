---
name: ISO Guide for Determination of Needed Fire Flow, Edition 06-2014
description: Insurance Services Office guide (Edition 06-2014) giving the needed-fire-flow formula NFF = C·O·[1 + (X+P)], its construction and occupancy factors, NFF limits, and fixed flows for 1- and 2-family dwellings, as used in ISO Public Protection Classification.
type: standard
obtained: true
retrieved: 2026-10-18
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20250321140357/https://www.isomitigation.com/siteassets/downloads/guide-determinerequiredfireflow.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: 48033bbe07a4dc4c63f261377901cb832f5a88a10a5546052779d097d13d5677
    bytes: 471238
    media_type: application/pdf
    retrieved: 2026-10-18
    from: 0
---

# ISO Guide for Determination of Needed Fire Flow, Edition 06-2014

## What it is

*Guide for Determination of Needed Fire Flow*, Edition 06-2014, Insurance Services Office,
Inc. (Jersey City, NJ), © 2014. It is about 31 pages: a preface, eight chapters and Appendix
A. It is ISO's own publication, posted by ISO Mitigation for free download. ISO calls it "only
a guide" that "requires knowledge and experience in fire protection engineering". It
restates the needed-fire-flow section of ISO's Fire Suppression Rating Schedule (FSRS), with
excerpts from ISO's Specific Commercial Property Evaluation Schedule (SCOPES). Wayback has
captured the same digest at this address in 2020, 2022 and 2025.

## What was read

Text extracted from the PDF (not OCR): the preface; Chapter 1, the formula; Chapter 2 §5,
the limits on C; the Chapter 3 occupancy factor table; the cap on (X+P) in Chapter 4; Chapter
7 in full; Examples 1 and 3; and the head of Appendix A.

## What it establishes

- **Use.** ISO computes NFF at selected properties to grade a community's water supply. It
  compares need (NFF) against measured flow capability, and the ratio feeds FSRS credit
  points. The community's Basic Fire Flow is its fifth-highest NFF, and it sets the
  apparatus and pump capacity needed. The NFF was developed from "a review of actual
  large-loss fires".
- **Formula (non-sprinklered building).** NFF_i = C_i · O_i · [1.0 + (X + P)_i], in gpm.
- **Construction factor.** C = 18·F·√A, where A is the effective area in square feet and F is
  1.5 for frame, 1.0 for joisted masonry, 0.8 for non-combustible and masonry
  non-combustible, and 0.6 for modified fire-resistive and fire-resistive construction.
  C is rounded to the nearest 250 gpm, with a floor of 500 gpm. It is capped at 8,000 gpm for
  classes 1–2, and at 6,000 gpm for classes 3–6 or any one-storey building.
- **Occupancy factor.** C-1 noncombustible 0.75, C-2 limited combustibility 0.85, C-3
  combustible 1.00, C-4 free-burning 1.15, C-5 rapid-burning 1.25.
- **Exposure and communication.** (X + P) is capped at 0.60.
- **Limits and rounding.** NFF ranges from 500 to 12,000 gpm. It is rounded to the nearest
  250 gpm below 2,500 gpm and to the nearest 500 gpm above. A wood-shingle roof that can
  spread fire adds 500 gpm.
- **1- and 2-family dwellings of at most 2 storeys.** These use fixed flows by distance to
  the nearest building, for a duration of 1 hour: 500 gpm beyond 30 ft, 750 gpm at 21–30 ft,
  1,000 gpm at 11–20 ft, and 1,500 gpm at 0–10 ft.
- **Sprinklered buildings.** NFF is the sprinkler and hose-stream demand. The minimum is
  1,000 gpm at 20 psi for 2 hours for NFPA 13R residential occupancies, and 500 gpm at 20 psi
  for 1 hour for an NFPA 13D dwelling.

## What it does not establish

The duration required for a general (non-dwelling, non-sprinklered) NFF, or the residual
pressure at which it must be delivered. Both belong to the FSRS, which is not held here. It
also does not establish water-utility design criteria. NFF is ISO's grading measure, and
whether a utility or fire code (IFC Appendix B, AWWA M31) adopts it is a separate question.
Nor does it say whether this edition is the one ISO currently uses.

## What else it holds, unread

Chapter 2 §§1–4 (construction definitions and effective-area rules), read only in passing;
the exposure and communication tables of Chapter 4; Chapters 5–6 (separate classification,
sprinkler recognition); Examples 2; and the rest of Appendix A.

## Defects

None material. The square-root sign in C = 18F√A drops out of the extracted text in places.
It was confirmed against the worked examples (C = 18 × 1.5 × √2,250 = 1,280.72).

## Access constraints

© Insurance Services Office, Inc., 2014. It is freely downloadable from ISO, but no licence to
redistribute is stated.

## Currency

The snapshot is fixed. ISO served the same file from 2020 to 2025, so Edition 06-2014 was
current at least through March 2025 [inference]. Whether ISO has issued a later edition since
is [open].
