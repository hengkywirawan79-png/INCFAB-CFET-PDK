# INCFAB Liberty Research Library

This directory contains source metadata for generating a structural Liberty
skeleton. The current JSON intentionally separates cell logic metadata from
characterization evidence. Do not use placeholder area/capacitance values for
physical design or signoff.

Generate:
```bash
python tools/liberty/generate_liberty.py pdk/liberty/incfab_research_library.json \
  --output build/liberty/INCFAB_CFET_RESEARCH.lib
```
