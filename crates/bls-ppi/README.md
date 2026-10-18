# bls-ppi

**Kind:** connector (stub — declared at bootstrap, not built).

**Source:** US Bureau of Labor Statistics, Producer Price Index and construction input price series (BLS Public Data API). BLS Public Data API v2; a registration key raises the daily query limit.

**Feeds:** catalog price-index entries read by the price-year-conversion calculator; never a corpus node.

**Returns:** Monthly and annual index values for a named series, with the series' base period.

The retrieval interface is defined in [src/lib.rs](src/lib.rs). Nothing implements it yet;
the first implementation must add an offline mode that reads committed fixtures, so tests
and analysis stay hermetic, and must record each fetch as an `extract:` commit.
