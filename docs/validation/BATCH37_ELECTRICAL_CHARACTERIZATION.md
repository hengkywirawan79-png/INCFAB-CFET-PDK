# Batch 37 — CFET electrical characterization and calibration framework

## Implemented

- Constant-current threshold extraction from transfer curves.
- Subthreshold swing from a selected log-current window.
- DIBL from two threshold extractions at distinct drain biases.
- Local gm and gds estimates on a rectangular I-V grid.
- Two-terminal resistance and linear contact-chain extraction.
- N/P tier mismatch metrics.
- Linear-in-parameters least-squares fitting for supplied basis functions.
- CSV transfer-curve analysis command and unit-test source.

## Input conventions

Transfer CSV requires columns vgs_v and id_a. Use a consistent terminal-current sign convention; threshold extraction uses absolute current. For SS, provide a current window represented by the data. DIBL requires consistent threshold extraction at both drain biases. gm/gds require a rectangular grid with ordered voltage axes.

## Calibration boundaries

The linear basis fitter is a generic numerical utility, not a complete BSIM/PSP/CFET compact-model extractor. It has no physical parameter constraints, regularization, parameter covariance, or full identifiability diagnostics. Contact-chain slope is only an apparent per-contact estimate unless test structure and parasitics are de-embedded. N/P mismatch comparisons require matched bias, temperature and geometry.

## Validation status

Tests are authored but not executed. No external I-V data were supplied or analyzed. No TCAD correlation, silicon validation, calibrated compact model, SPICE convergence or foundry qualification is claimed.
