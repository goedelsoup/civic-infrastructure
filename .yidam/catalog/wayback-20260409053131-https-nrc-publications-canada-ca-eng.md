---
name: "Rajani, Kleiner and Sink 2011 — Inquiry into air and water temperature effects on water main breaks (CCWI 2011)"
description: NRC conference paper fitting a Poisson break model with temperature covariates to pipe groups in Connellsville (Pennsylvania), Ottawa and Scarborough; Connellsville's 3½-year record is fitted without an ageing term.
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20260409053131/https://nrc-publications.canada.ca/eng/view/accepted/?id=b0480b27-137b-4ae0-92b8-eacccd41b635
    description: the identifier this entry was added by
artifacts:
  - sha256: 49e3385526abb40601167658520b48b79670072ed0b3eb9dc06664cd78e1c84b
    bytes: 487469
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
---

# Rajani, Kleiner and Sink 2011 — Inquiry into air and water temperature effects on water main breaks (CCWI 2011)
## What it is

Rajani, B. B., Kleiner, Y. and Sink, J-E., "Inquiry into air and water temperature effects on water main breaks", *Computing and Control for the Water Industry 2011 (CCWI 2011)*, Exeter, UK, September 5, 2011, pp. 1–7 (NRCC-54554). Read as the NRC accepted manuscript via the Wayback capture of 2026-04-09: 10 pages, a three-page NRC cover and the paper.

## What was read

The whole paper. Table 1 was checked on the page image (p. 3).

## What it establishes

- **Model.** A non-homogeneous Poisson model, λi = exp[β0 + ψτ(gi) + βqi], with an "ageing coefficient" ψ on pipe age. Ageing is exponential if τ(gi) = gi (p. 2).
- **Table 1 (p. 3).** Six groups from three utilities:

  | Group | Utility | Material | Diameter | Vintage | Break history | km | Breaks | Avg. rate /100 km/yr |
  |---|---|---|---|---|---|---|---|---|
  | CV-3 | Connellsville, Pennsylvania | pit cast iron | 2½–12 in | ~1880s | 2005–08 | n/a | 48 | n/a |
  | CV-4 | Connellsville | galvanized steel | 2–2½ in | ~1880s | 2005–08 | n/a | 88 | n/a |
  | OT-1 | Ottawa | spun cast iron | 6 in | 1954–74 | 1972–89 | 230 | 1,033 | 25 |
  | SC-1 | Scarborough | pit cast iron | 6 in | 1921–35 | 1962–83 | 66 | 211 | 14.5 |
  | SC-2 | Scarborough | spun cast iron | 6 in | 1943–55 | 1962–83 | 424 | 1,677 | 18 |
  | SC-4 | Scarborough | ductile iron | 6 in | 1960–83 | 1970–83 | 186 | 538 | 13.1 |

- **Connellsville, no ageing term.** For CV-3 and CV-4 "the 'ageing function' was not considered ... because ageing is not likely to play a significant role when the analysis period is as short as 3½ years" (p. 4). Water temperature was measured daily downstream of the treatment plant.
- **SC-4.** Breaks in SC-4 "appear to be largely a result of ageing". The paper notes a "significantly higher ageing rate that is apparent in this group", and attributes ductile iron failures to corrosion perforation rather than fracture (p. 6).
- **OT-1.** Adding ageing raised OT-1's R² from 0.25 to 0.36 (p. 6).
- **Temperature thresholds.** Thresholds of about 0–1 °C for air and 4 °C for water fit best, with a 30-day time step.

## What it does not establish

- No value of ψ is printed for any group.
- Connellsville's network length is not given, so it has no break rate.
- The NHP ageing coefficient is not the Shamir–Howard A, though both are exponential-in-age rates.

## What else it holds, unread

The covariate definitions (§3) were skimmed. The Figure 1–2 fits were seen only through their R² legends.

## Defects

The text layer drops most mathematical symbols.

## Access constraints

Open NRC accepted manuscript, read from the Wayback capture.

## Currency

The data run 1962–2008 and the paper dates from 2011.
