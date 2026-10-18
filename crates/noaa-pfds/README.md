# noaa-pfds

**Kind:** connector (stub — declared at bootstrap, not built).

**Source:** NOAA Atlas 14 Precipitation Frequency Data Server (Hydrometeorological Design Studies Center). PFDS point query service; no key.

**Feeds:** load-condition (design-storm).

**Returns:** Precipitation depth or intensity by duration and average recurrence interval at a point, with confidence bounds.

The retrieval interface is defined in [src/lib.rs](src/lib.rs). Nothing implements it yet;
the first implementation must add an offline mode that reads committed fixtures, so tests
and analysis stay hermetic, and must record each fetch as an `extract:` commit.
