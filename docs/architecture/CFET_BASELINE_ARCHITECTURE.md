# CFET Baseline Architecture — Conceptual

**Status:** Proposed; integration is not validated.

A CFET stacks an n-channel and p-channel FET vertically to reduce lateral footprint versus side-by-side complementary devices. This is an architecture class, not a fixed process flow.

## Abstract blocks
1. Lower transistor with selectable polarity.
2. Upper transistor of complementary polarity.
3. Gate structures with connectivity defined by circuit topology.
4. Separate source/drain terminals per device.
5. Explicit isolation/body abstraction.
6. Shared-stack thermal interaction to be evaluated.

## Naming
Use N_LOWER and P_UPPER as illustrative names only. Device terminals: D, G, S, B where applicable. Stack nodes such as VTOP, VMID, VBOT must be defined by each testbench. Parameter suffix _n/_p identifies polarity-specific values.

## Variants
- nFET bottom / pFET top; inverse stack order.
- Common-gate and independently controlled gate abstractions.
- Shared/separated contact abstractions.
- Planar, nanosheet, nanowire, or other electrostatic classes tracked independently.

## Metrics
Footprint, drive current, leakage, capacitance, delay, switching energy, thermal rise, variability sensitivity, parasitics, integration complexity.

Stack order, contacts, isolation, materials, process sequence, thermal boundaries, and rules remain open questions.