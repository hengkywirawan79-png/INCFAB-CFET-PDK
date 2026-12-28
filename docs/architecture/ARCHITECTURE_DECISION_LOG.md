# Architecture Decision Log

## ADR-0001 — Research-first PDK
Status: Accepted. Deliverables remain research specifications until evidence supports stronger claims. Consequence: assumptions, provenance, validation status must be recorded.

## ADR-0002 — Polarity-specific model branches
Status: Accepted. nFET and pFET behavior/parameters are represented separately. Consequence: separate namespaces and polarity tests.

## ADR-0003 — Explicit stack parasitics and thermal coupling
Status: Accepted. These effects are not hidden in intrinsic parameters. Consequence: model layers and testbenches state coupling assumptions.