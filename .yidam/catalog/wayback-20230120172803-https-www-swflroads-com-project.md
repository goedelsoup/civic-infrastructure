---
name: "FDOT District 1 2019 — SR 70 at Uihlein Road Intersection Control Evaluation (draft)"
description: "Draft FDOT ICE for SR 70 at Uihlein Road, Manatee County, June 2019: Stage 2 construction and ROW cost estimates for a signal, a multilane roundabout and other alternatives, from FDOT LRE cost-per-mile pay items."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20230120172803/https://www.swflroads.com/project-files/131/SR%2070%20lorraine%20to%20cr%20675%20-%20Intersection%20Control%20Evaluation%20%28Uihlein%20Road%29%20%28draft%29.pdf
    description: the identifier this entry was added by
artifacts:
  - sha256: d81f6cc6cf2cf02df8c7a134ac77c1d62d5a2bfc2bc41526f88f8046d29878a5
    bytes: 4477195
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# FDOT District 1 2019 — SR 70 at Uihlein Road Intersection Control Evaluation (draft)

## What it is

A draft Intersection Control Evaluation (ICE) for the intersection of SR 70 and Uihlein Road, in unincorporated Manatee County, Florida. It was prepared for FDOT District 1 under FPN 414506-2, the SR 70 widening from Lorraine Road to CR 675/Waterbury Road. That project widens SR 70 from two lanes undivided to four lanes divided, and is in its PD&E phase. The draft is dated June 2019, with a memorandum dated June 2019 from Christopher Benitez, PE, PTOE, of Stantec Consulting Services to David C. Turley, PE, of FDOT District 1. Every page is watermarked DRAFT.

It is one of four drafts for the corridor, and each is catalogued separately. It was read from the Wayback capture of 2023-01-20 17:28:03, which is 76 pages with sha256 d81f6cc6….

## What was read

Page 5 (Stage 2, "Costs and Benefit/Cost Ratios", and the safety table above it) was checked on the page image. The memorandum, the alternatives' key features, and Attachment E (Cost Estimates) were read through the text layer. The Synchro, HCM and SPICE output in between was not read.

## What it establishes

**Stage 2 costs (page 5, on the image).**

| Control strategy | ROW cost | Construction cost | Net present value |
|---|---|---|---|
| Signalized control (base) | $0 | $2,090,000 | Base |
| Roundabout | $30,000 | $1,750,000 | $11,947,931 |
| Displaced left-turn | $1,820,000 | $2,390,000 | $2,012,798 |
| Continuous green tee | $2,150,000 | $2,150,000 | $4,606,421 |

The form asks for a cost estimate that may include preliminary engineering, right-of-way, construction and a contingency. Delay, safety and overall B/C ratios come from the FDOT ICE Tool.

**The roundabout as designed** has two lanes on the eastbound and westbound SR 70 approaches, a two-lane Uihlein Road approach with a right-turn bypass lane, an inscribed circle diameter of about 190 ft, and minor right-of-way acquisition. It is multilane on the state road, and the SPICE crash summary models it as a "2-lane Roundabout".

**How the costs were built.** The attachment notes that the "PAY ITEM list was created based on FDOT LRE Cost per Mile: MODEL WUUA24-U-19-BB". Quantities are taken over the intersection's area of influence along SR 70 and priced at weighted average unit prices. Mobilization and maintenance of traffic are 10% each. An "INITIAL CONTINGENCY AMOUNT (DO NOT BID)" line follows, and the "Contingency covers all other items not shown". The attachment's signal estimate totals $2,088,142, which agrees with the table. The roundabout estimate's total could not be isolated from the scrambled text layer, so its construction figure rests on the Stage 2 table alone.

**The recommendation.** The roundabout is the recommended option.

## What it does not establish

- A bid or a built cost. These are planning estimates for comparing alternatives.
- A price year. None is printed. That the costs are in about mid-2019 dollars rests on the document's date and the model's "-19-" designation [inference].
- Whether "construction" includes preliminary engineering or CEI.
- Any operation, maintenance or renewal cost. The NPV comes from the ICE Tool's delay and safety benefits, not from life-cycle costs.
- The final decision on the corridor. These are drafts.

## What else it holds, unread

Synchro and HCM 2010 reports for 2025 and 2045 peak hours, the SPICE inputs and outputs, and concept drawings.

## Defects

- `pdftotext -layout` scrambles the cost sheets' columns, so the per-item amounts are not reliably paired with their items.

## Access constraints

A public FDOT project document posted on the District 1 project site (swflroads.com), read from the Wayback capture.

## Currency

As of June 2019, and a draft.
