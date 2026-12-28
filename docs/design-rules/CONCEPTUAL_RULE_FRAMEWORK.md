# Conceptual Design-Rule Framework

**Status:** Rule categories only; no foundry DRC deck or fabrication limits.

## Categories
Geometry (gate/channel/sheet/stack); spacing (device/contact/inter-stack); enclosure/overlap; connectivity; density; electrical operating limits; thermal placement assumptions; reliability/stress envelope.

## Rule record fields
RULE_ID, category, statement, units, applicability, rationale, source, status, verification method, exceptions.

## Status vocabulary
CONCEPT: proposal. ANALYTICAL: derived with assumptions. TCAD_SUPPORTED: supported by documented simulation. MEASURED: physical evidence. FOUNDRY_QUALIFIED: reserved for official qualified collateral.

No numerical dimensions or spacing values without sourced integration assumptions.