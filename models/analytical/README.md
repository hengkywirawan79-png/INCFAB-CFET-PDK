# Analytical Model Directory

`incfab_cfet_reference.py` implements a long-channel square-law MOSFET baseline with polarity normalization for nFET and pFET.

## Run
From repository root:

```bash
python -m unittest discover -s tests/unit -v
```

This baseline is intentionally limited. It is a software reference for sign, units, and region behavior, not a compact model suitable for PDK release.
