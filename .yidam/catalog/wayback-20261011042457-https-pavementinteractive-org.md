---
name: "Pavement Interactive — Equivalent Single Axle Load"
description: "Pavement Interactive reference page, as captured in October 2026, tabulating AASHTO 1993 load-equivalency factors for single and tandem axles from 2,000 to 50,000 lb at SN 3.0 and terminal serviceability 2.5, with a worked three-axle truck and the truck-factor method."
type: document
obtained: true
retrieved: 2026-11-04
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20261011042457/https://pavementinteractive.org/reference-desk/design/design-parameters/equivalent-single-axle-load/
    description: the identifier this entry was added by
artifacts:
  - sha256: 93a4eb98a081c375f0aa1ec25c1f90b621366748b962255e10094844742bde3d
    bytes: 28996
    media_type: text/html
    retrieved: 2026-11-04
    from: 0
---

# Pavement Interactive — Equivalent Single Axle Load

## What it is

"Equivalent Single Axle Load", a page in the Reference Desk of Pavement Interactive
(pavementinteractive.org), under Design → Design Parameters. Unsigned and undated. The Wayback
snapshot is of 11 October 2026.

## What was read

The snapshot's HTML, decompressed and converted to text: the article body through "Estimating
ESALs", including Table 1, its assumptions, the logging-truck example and the general
observations.

## What it establishes

- **What a load-equivalency factor depends on.** "ESALs as calculated by the ESAL equations are
  dependent upon the pavement type (flexible or rigid) and the pavement structure (structural
  number for flexible and slab depth for rigid)." The 1993 Guide (Part III, Ch. 5, ¶5.2.3)
  recommends a multiplier of 1.5 to convert flexible ESALs to rigid.
- **AASHTO 1993 factors (Table 1)**, at terminal serviceability pt = 2.5, SN = 3.0 for flexible
  and D = 9.0 in for rigid. Flexible / rigid:
  - single axle: 2,000 lb 0.0003 / 0.0002; 10,000 lb 0.118 / 0.082; 14,000 lb 0.399 / 0.341;
    18,000 lb 1.000 / 1.000; 20,000 lb 1.4 / 1.57; 30,000 lb 7.9 / 8.28;
  - tandem axle: 2,000 lb 0.0001 / 0.0001; 10,000 lb 0.011 / 0.013; 14,000 lb 0.042 / 0.048;
    18,000 lb 0.109 / 0.133; 20,000 lb 0.162 / 0.206; 30,000 lb 0.703 / 1.14; 34,000 lb 1.11 /
    1.92; 40,000 lb 2.06 / 3.74; 50,000 lb 5.03 / 9.07.
- **A worked truck.** A logging truck with a 14,000-lb steering axle, a 34,000-lb tandem drive and
  a 30,000-lb tandem pole-trailer axle carries 0.47 + 1.15 + 0.79 = 2.41 ESALs, at pt = 3.0 and
  SN = 3.
- **A car against a tractor-semitrailer.** An 18,000-lb single axle "does over 3,000 times more
  damage" than a 2,000-lb one (1.000/0.0003). "Even a fully loaded large passenger van will only
  generate about 0.003 ESALs while a fully loaded tractor-semi trailer can generate up to about 3
  ESALs (depending upon pavement type, structure and terminal serviceability)."
- **The truck-factor method.** Agencies "average their LEFs over the whole state or over
  different regions within the state" and use a standard truck factor, "simply the average
  number of ESALs per truck", with "no guarantee that the assumed truck factor is an accurate
  representation of the trucks encountered on the particular roadway in question".

## What it does not establish

The load-equivalency equation itself, which the page calls "quite cumbersome" and does not
print. Factors at any SN other than 3.0, or at pt other than 2.5 (the worked truck aside).
Tridem factors. The axle loads of the "fully loaded large passenger van".

## What else it holds, unread

The rest of the page below "Estimating ESALs".

## Defects

The archived bytes are gzip-compressed HTML (the capture kept the transfer encoding), though the
artifact is recorded as `text/html`. They read normally once decompressed. The worked truck is
computed at pt = 3.0, unlike Table 1's 2.5, so its 14,000-lb steering-axle 0.47 does not match
Table 1's 0.399. The page does not remark on the difference.

## Access constraints

Pavement Interactive's own terms; the page is not a public-domain work. The factors it tabulates
are from AASHTO's copyrighted 1993 Guide.

## Currency

The snapshot is fixed. The page may be revised at its address.
