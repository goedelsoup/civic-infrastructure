---
name: "Kleiner and Rajani 2004 — Quantifying effectiveness of cathodic protection in water mains: theory (accepted manuscript)"
description: Accepted manuscript of a Journal of Infrastructure Systems paper that generalises the Shamir–Howard exponential break model to time-dependent covariates and models hotspot and retrofit cathodic protection, with one fitted cast-iron ageing coefficient from a Southern Ontario utility.
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260409064949/https://nrc-publications.canada.ca/eng/view/accepted/?id=eb750ae5-daec-4d2b-ace9-ca68af258eb2
    description: the identifier this entry was added by
artifacts:
  - sha256: d6e1529c056a5b1cb1aaee5ff1d0763e5f3d2da03f2d8c84846d7f35d813bf01
    bytes: 839146
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
---

# Kleiner and Rajani 2004 — Quantifying effectiveness of cathodic protection in water mains: theory (accepted manuscript)

## What it is

Kleiner, Y. and Rajani, B. B., "Quantifying effectiveness of cathodic protection in water
mains: theory", the authors' accepted manuscript. It is held in the NRC Publications Archive
(National Research Council Canada). The publisher's version is *Journal of Infrastructure
Systems* 10(2), 43–51, June 2004, doi:10.1061/(ASCE)1076-0342(2004)10:2(43). The PDF has
34 pages: a two-page NRC cover, then the manuscript with its tables and figures. Its metadata
names Microsoft Excel as creator, but the text is a typeset manuscript with a usable text
layer.

## What was read

The Wayback capture of 2026-04-09 (20260409064949), 839,146 bytes, sha256 d6e1529c…, ending
in `%%EOF`. It was read through `pdftotext -layout`:
- the model section, manuscript pp. 4–5;
- the hotspot CP model and the Utility A example, pp. 10–13;
- the parameter table after Figure 10.

The page holding the fitted value (manuscript p. 13, PDF page 15) was checked against its
rendered image.

## What it establishes

- **The model.** Shamir and Howard 1979 "proposed a two-parameter (single variate – age)
  exponential function". Kleiner and Rajani 2000 and 2002 generalise it to multiple,
  possibly time-dependent covariates: N(x_t) = N(x_t0)·e^{a·x_t}, Eq. 1. Here N is
  breaks per unit length (km⁻¹ year⁻¹), and the parameters are found by least squares or
  maximum likelihood.
- **One fit (p. 13).** "Utility A" in Southern Ontario: 84.4 km of cast iron, 100 to 300 mm,
  installed 1950–1970, never retrofitted with CP, with breaks for 1965–1998. The covariates
  were background ageing, freezing index, rain deficit and hotspot CP, which began in 1979.
  The fit gives:
  - background ageing coefficient a1 = 0.043/year, "which means that if conditions were to
    remain static, breakage rate would increase approximately 4.3% a year";
  - HS CP coefficient a2 = −0.054/year;
  - effectiveness parameter k = 0.05.

  Goodness of fit is "not discussed in this illustrative example".
- **Assumed, not fitted.** Several values are inputs, not results:
  - break repair at $5,000, anodes at $250 and replacement at $300,000/km;
  - in the retrofit example's table, N(t0) = 0.1 /km, a1 = 0.04 Year⁻¹, protected ageing
    0.02 and a replacement-pipe ageing rate of 0.02;
  - in the life-cycle example, a1 = 0.025 and 0.015/year.

## What it does not establish

- A single-variate Shamir–Howard A. Its a1 is fitted alongside three other covariates, so it
  is the age term of a richer model.
- Goodness of fit, the fitted N(x_t0), or which utility Utility A is.
- Any cost as data. Its costs are illustrative assumptions.

## What else it holds, unread

The retrofit CP model's derivation (pp. 13–18), the theoretical-issues section, and most
figures. The companion case-study paper (Rajani, Kleiner and McDonald 2003) is not held.

## Defects

The PDF metadata names Excel as creator and titles the file only "…: theory". Neither affects
the text.

## Access constraints

NRC Publications Archive terms (https://nrc-publications.canada.ca/eng/copyright). The
archive's copy is not a licence to redistribute it.

## Currency

The snapshot is fixed. The accepted manuscript may differ from the published version in
wording and layout.
