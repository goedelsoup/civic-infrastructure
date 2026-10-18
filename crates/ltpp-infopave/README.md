# ltpp-infopave

**Kind:** connector (stub — declared at bootstrap, not built).

**Source:** FHWA Long-Term Pavement Performance program, InfoPave data portal. InfoPave bulk data downloads; registration required.

**Feeds:** finding, model.

**Returns:** Pavement section distress, roughness (IRI), deflection and traffic observations over time.

The retrieval interface is defined in [src/lib.rs](src/lib.rs). Nothing implements it yet;
the first implementation must add an offline mode that reads committed fixtures, so tests
and analysis stay hermetic, and must record each fetch as an `extract:` commit.
