# Batch 16 — Coupled solver scaffolding

This batch adds numerical building blocks and orchestration interfaces for a 1-D drift-diffusion research solver. It does not yet provide a turnkey self-consistent CFET simulator.

Use SI units for lengths, densities, fields, mobilities and diffusion coefficients. Potential and thermal voltage are in volts. The carrier statistics module from Batch 15 returns cm^-3; convert by 1e6 before using SI continuity or transport functions.

Before relying on SG fluxes, establish one consistent definition of electrostatic potential, carrier particle flux, conventional current and electron/hole signs. The test suite is source-only until executed in a configured environment.
