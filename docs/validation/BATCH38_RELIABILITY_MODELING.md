# Batch 38 — CFET reliability and degradation research models

## Implemented

- Power-law Arrhenius-form BTI threshold-shift screening.
- Power-law Arrhenius-form HCI damage-index screening.
- Weibull TDDB failure probability, survival and quantile calculations.
- Black-equation electromigration MTTF screening.
- Lumped self-heating and two-tier thermal interaction estimates.
- Independent competing-risk series-system probability combination.
- JSON-driven reliability-screen command.

## Model limitations

All coefficients must be extracted from relevant stress experiments or validated TCAD/device models. The BTI/HCI expressions are deliberately simplified and do not represent recovery, duty cycle, waveform, polarity-specific trapping, field acceleration or detailed carrier physics. TDDB requires a qualified field/voltage acceleration law and statistically meaningful breakdown data. Black's equation is empirical and requires process-specific parameters and a valid current-density/temperature range. The thermal network is lumped and does not solve spatial heat flow or tier-dependent material interfaces. Combined risks assume independence, which may be false.

## Qualification boundary

This batch does not implement a JEDEC qualification flow, accelerated-life test plan, Weibull confidence bounds, failure analysis, process-specific lifetime model, or validated operating-life prediction. Tests are authored but not executed. No INCFAB silicon stress data, TCAD correlation or reliability qualification is claimed.

## Required evidence before lifetime claims

1. Device and interconnect test structures with traceable geometry.
2. Multi-temperature and multi-bias stress data.
3. Recovery and duty-cycle characterization for BTI.
4. Multiple field/current-density conditions for TDDB and electromigration.
5. Thermal metrology and calibrated tier-coupling extraction.
6. Failure analysis, sample-size justification and confidence intervals.
7. Holdout validation across lots and device geometries.
