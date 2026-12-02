---
pin: ff10b3d8            # city-engine main as read; its schema last moved at 10ed2314
status: draft            # not an ask under .yidam/asks/: city-engine is not a corpus this one depends on
---
# Draft for city-engine: a unit for a stock of money

**For:** city-engine's maintainer, to carry over, rewrite in the engine's voice, or drop.
civic-infrastructure never writes to city-engine.
**Read against:** civic-infrastructure at `9021126` (its pack generated at `6024615`):
`revenue-instrument/fort-worth-property-tax.yml`, `.yidam/capabilities/engine-pack.py` and the
decision `.yidam/decisions/engine-pack.yml`; city-engine `schema/engine-pack.schema.json` at
`ff10b3d8`, `$defs/unit`, `$defs/moneyUnit` and `$defs/designPoint`.
**Status:** drafted in civic-infrastructure after its class-factor-go-export Extraction. Not yet
carried over. Nothing in it is a claim about cities, and no engine output is cited: the question
is about what the pack's schema lets the corpus carry.

---

## What the corpus holds

The Fort Worth property-tax instrument node holds, from the city's FY2025 ACFR:

- $826,890,000 of governmental general-obligation bonds outstanding at September 30, 2025,
  $120,605,000 of it due within the year (p. 94) `[verified]`;
- $101,290,000 of certificates of obligation and $145,735,000 of tax notes beside them, also
  serviced from the Debt Service Fund (pp. 94, 96) `[verified]`;
- the GO principal schedule: $120,605,000 in FY2026; $63,525,000, $54,870,000, $48,665,000 and
  $49,840,000 in FY2027–30; $227,640,000 over 2031–35; $188,245,000 over 2036–40; $73,500,000
  over 2041–45; and $232,681,000 of interest over the whole schedule (p. 101) `[verified]`;
- the same schedule for the certificates of obligation, $4,160,000 in FY2026 to $18,720,000 over
  2041–45, with $41,439,000 of interest, and for the tax notes, $22,235,000 in FY2026,
  $66,535,000 in FY2027 and none after 2035, with $13,266,000 of interest (p. 101)
  `[verified]`; each schedule sums to its balance;
- $337,320,000 of special tax revenue debt, also paid from the Debt Service Fund, falling due
  from $7,205,000 in FY2026 to $36,200,000 over 2051–55, with $249,354,000 of interest (p. 101)
  `[verified]`. For the 2017 and 2023 venue bonds within it, $190,145,000 (p. 95), the Series 2023A/B official
  statement names the pledge: hotel occupancy tax, airport revenue sharing and the Chapter 334
  venue taxes, and no ad valorem tax `[verified]`. The two 2025 issues, $147,175,000, postdate it,
  so their pledge is `[open]`;
- the Government Code §1331.051 limit for FY2025, $12,192 million, and a margin of
  $8,798 million (p. 215) `[verified]`, the margin's size being `[open]` because the table's net
  debt does not reconcile with the bonds the notes list.

## What the pack does now

From `3b94bbe`, and unchanged in content at `80d0e96`, the ad-valorem revenue line carries the debt's terms as design points:
`go_coupon_low` and `go_coupon_high` (2.0 and 5.0 `%/yr`, verified), `go_series_2025_coupon`
(5.00 `%/yr`, verified) and `go_term` (20 `yr`, inference), each sourced to the instrument node
and given `year: FY2025`. None of the figures above is carried. The generator's comment and the
decision give the one reason: no unit in the schema is a stock of money.

- `$defs/moneyUnit` is always money *per* something (`lane-mi*in`, `lane-mi`, `ft`, `mi`,
  `dwelling`, `ft^2`).
- `$defs/unit` has `1000 USD1990`, thousands of 1990 dollars as a household's income, and no
  other year's money alone.
- `count` or `thousands` would carry the number and lose that it is money, so the corpus
  declined them as a false unit.

## What the corpus asks

1. **A unit for money alone, in one year's dollars.** Would the schema take `USD<year>` and
   `1000 USD<year>` for any price year, by the pattern `moneyUnit` already uses, without the
   `/…` per-part? The loader would convert the thousands (×1000) and never the year, as it does
   for `1000 USD1990`. Would such a unit be allowed in `designPoint.unit`? With it the
   ad-valorem line could carry `go_outstanding` (826,890,000 `USD2025`), `go_due_within_year`
   (120,605,000), `co_outstanding`, `tax_notes_outstanding`, `debt_limit` and `debt_margin`,
   the last at `open`.

2. **What price year a contractual amount has.** The outstanding stock is a balance at
   September 30, 2025, and reading it in 2025 dollars is defensible `[inference]`. The principal
   falling due in 2036–40 is not in 2025 dollars, nor in 2036's: it is a nominal sum fixed by
   the indenture, and the engine "holds no price index", so neither year's label converts it to
   anything. Would the engine rather have a nominal-money unit with no price year (`USD`, as
   `1/(cents/1000 dollars)` carries none), dated only by the point's `year`? Or would it rather
   leave the schedule out? The corpus would export the schedule only under a unit that does not
   claim a price year it does not have.

3. **Where a schedule goes.** Each of the three schedules is a set of amounts by maturity
   period, of unequal width: single years to FY2030, then five-year bands. As design points it would be
   keys such as `go_principal_fy2026` and `go_principal_2031_2035`, with the period in the key.
   Is that how the engine would read it, or would it prefer a keyed field on the line, as the
   blocks of a volume rate are? The corpus holds every row of all three as p. 101 prints them,
   and each schedule's principal sums to its balance: $826,890,000 GO, $101,290,000 CO and
   $145,735,000 tax notes. The special tax revenue debt's schedule is held too, to 2055, but
   the corpus holds it as secured by no ad valorem tax, `[verified]` for the 2017 and 2023 series
   and `[open]` for the 2025 issues, and would not put it on the ad-valorem line. Keys would follow the same shape, `co_principal_fy2026`,
   `tax_notes_principal_2031_2035`.

## What the corpus will do when this is answered

If the schema takes a stock-of-money unit, the corpus would add the points under question 1 to
the ad-valorem line, sourced to the instrument node, regenerate the pack, and record it by a
`decide:` that supersedes the part of the engine-pack decision that kept the stock out. The
schedules would follow only on an answer to question 2. Until then the debt stays in the node,
and nothing in the pack changes.
