---
name: "Zocholl & Guzman 1999 — Thermal Models in Power System Protection"
description: Schweitzer Engineering Laboratories conference paper (WPRC 1999, re-presented at Georgia Tech 2000) restating the IEEE C57.91-1995 top-oil and hottest-spot model as a relay's thermal model, with the standard's thermal-capacity formula and the rated oil time constant computed from it.
type: document
obtained: true
retrieved: 2026-11-05
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260613154012/https://selinc.com/api/download/3678/?lang=en
    description: the identifier this entry was added by
artifacts:
  - sha256: 4a2ee60c8a0324ea056ff5ec22bc56496189db4e3ccbe31560d7c4bcddfc961f
    bytes: 122216
    media_type: application/pdf
    retrieved: 2026-11-05
    from: 0
    readings:
      - sha256: 2b900afc2d0defe59661bc54514bd49a1fe3799ea32049992213db5fb0fd8a81
        media_type: text/plain
        by: pdf-extract 0.12.1
---

# Zocholl & Guzman 1999 — Thermal Models in Power System Protection

## What it is

Stanley E. Zocholl and Armando Guzman (Schweitzer Engineering Laboratories), "Thermal Models in
Power System Protection". Originally presented at the 26th Annual Western Protective Relay
Conference, October 1999, and re-presented at the 54th Annual Georgia Tech Protective Relaying
Conference, May 3–5, 2000. Copyright SEL 1999. A vendor's technical paper, not peer reviewed in
a journal. It describes the thermal models SEL relays run for motors, transformers and overhead
lines, the transformer's "as specified by IEEE STD C57.91-1995". The file is SEL's PDF as Wayback
captured it on 2026-06-13.

## What was read

Text extracted from the PDF by `pdf-extract` (not OCR). Read: the abstract; the section
"Transformer Thermal Model", Eqs. 6–10 and the start of the hottest-spot rise; and the reference
list. The equations are typeset as images of symbols and come through the extraction scrambled.
They were read against the variable definitions printed beneath each, and against a second
extraction of SEL's live copy of the same paper with `pdftotext -layout`.

## What it establishes

- **The top-oil rise over an interval** (Eq. 6): θo = (θou − θoi)·(1 − e^(−Δt/(60·To))) + θoi,
  with To the "Oil time constant of transformer, in hours" and Δt in minutes. "The recommended
  interval is 10 minutes."
- **The ultimate top-oil rise** (Eq. 7): θou = θor·[(K²R + 1)/(R + 1)]^n, K the per-unit load and R
  the "Ratio of load loss at rated load to no-load loss".
- **The oil time constant at any load** (Eq. 8), from Tr, the "Thermal time constant at rated load
  with initial top-oil temperature equal to ambient temperature", and the initial and ultimate
  rises with the exponent n.
- **Tr from the transformer's construction** (Eq. 9): "If the Tr time constant is not known, the
  following expression determines the time constant": Tr = C·θor/Pr, where
  - C, "Transformer thermal capacity (watt-hours/degree)" = 0.06×(weight of core and coil
    assembly in pounds) + 0.04×(weight of tank and fitting in pounds) + 1.33×(gallons of oil),
    or in metric 0.0272×(kg) + 0.01814×(kg) + 5.034×(liters of oil);
  - Pr, "Total loss at rated load (watts)".
  With C in watt-hours per degree, θor in degrees and Pr in watts, Tr is in hours, as Eq. 6 takes
  To.

## What it does not establish

- C57.91-1995's own wording or equation numbers. The paper restates the standard and cites it
  as reference [3]; it does not number its equations as the standard does. Ross, Vuylsteke and
  Mathieu cite "equations (14) and (15)" of C57.91-1995 for the oil time constant; that these
  are what Eq. 9 and its C restate is a reading, not printed here.
- Which cooling classes the C coefficients apply to. The paper prints one set without naming a
  cooling class.
- Any value of C, Tr or To for a particular transformer.

## What else it holds, unread

The motor thermal model, the hottest-spot conductor rise (Eqs. 11–13 and after), the overhead
line model after IEEE Std 738, and the appendix deriving the thermal analogue circuit.

## Defects

- The section opens by saying the model "satisfies the requirements specified in ANSI standard
  C57.92-1995 [3]", while reference [3] is "IEEE Std C57.91 -1995, IEEE Guide for Loading
  Mineral-Oil-Immersed Transformers". C57.92 is the older loading guide that C57.91-1995
  superseded, so the text's number is read as a slip for C57.91.
- The equation images extract as scrambled symbol runs; each was reassembled from its
  definitions.
- The Wayback capture (122,216 bytes) and SEL's live file (about 119 KB) differ in bytes. The
  passages read here say the same in both.

## Access constraints

SEL's copyright, distributed free from its website. Quoted here in short extracts for citation.

## Currency

The snapshot is fixed. The paper is a 1999 restatement of the 1995 edition of C57.91; whether
the 2011 edition changed the thermal-capacity coefficients is not known from this source.
