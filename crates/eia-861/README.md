# eia-861

**Kind:** connector (stub — declared at bootstrap, not built).

**Source:** US Energy Information Administration, Form 861 (Annual Electric Power Industry Report) reliability tables. Annual EIA-861 reliability workbook download; no API key.

**Feeds:** finding, service-level-measure.

**Returns:** SAIDI and SAIFI by utility and year, with and without major event days, as reported under IEEE 1366.

The retrieval interface is defined in [src/lib.rs](src/lib.rs). Nothing implements it yet;
the first implementation must add an offline mode that reads committed fixtures, so tests
and analysis stay hermetic, and must record each fetch as an `extract:` commit.
