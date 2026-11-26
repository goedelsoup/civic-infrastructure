# Failure Mode

A failure mode is a pathway from load, age and condition to a loss of service in an asset type — a main break, pavement serviceability loss, transformer insulation aging. It is a disposition the asset carries before any failure happens; recorded failures are findings, not failure modes. Structured `effects` give each driver's sign and, where known, magnitude. Each entry carries its own `claim_tag`, which grades that effect and not the pathway, and a magnitude or source that is unknown is left out rather than written as null (decision [`failure-mode-effects`](../../decisions/failure-mode-effects.yml)).

Class definition: [failure-mode.ont.yml](../failure-mode.ont.yml).
