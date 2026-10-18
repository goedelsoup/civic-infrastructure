# census-govfin

**Kind:** connector (stub — declared at bootstrap, not built).

**Source:** US Census Bureau, Annual Survey of State and Local Government Finances. Census data API; an API key is optional and rate-limited without one.

**Feeds:** revenue-instrument, finding.

**Returns:** Revenue by source (taxes, charges, utility revenue, intergovernmental) by government unit and fiscal year.

The retrieval interface is defined in [src/lib.rs](src/lib.rs). Nothing implements it yet;
the first implementation must add an offline mode that reads committed fixtures, so tests
and analysis stay hermetic, and must record each fetch as an `extract:` commit.
