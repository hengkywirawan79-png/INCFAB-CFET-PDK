# INCFAB verification prototypes

The current DRC and LVS tools are limited research prototypes.

- `run_drc.py`: rectangular minimum-width and same-layer spacing checks.
- `run_lvs.py`: declared terminal-list comparison, not polygon extraction.

Run unit tests with:
```bash
python -m unittest tests/unit/test_batch49_verification.py -v
```

Do not use these reports for foundry signoff or tapeout approval.
