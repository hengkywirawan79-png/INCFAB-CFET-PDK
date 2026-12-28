# Model compatibility matrix

| Artifact | Interface maturity | Qualification |
|---|---|---|
| Python analytical models | Research APIs; evolving | Not calibrated |
| Integrated compact model | Preliminary | Regression pending |
| Dynamic Python helpers | Experimental | Numerical validation pending |
| Verilog-A static | Preliminary stub | Simulator compile pending |
| Verilog-A dynamic | Preliminary stub | Simulator compile pending |
| JSON schemas | Draft research schema | Schema validation pending |
| Geometry YAML | Placeholder database | Not fabrication rules |
| Terminal map | Logical terminal definition | Not layout-qualified |

Do not mix model-card versions without checking parameter names, units, polarity,
and terminal conventions. Every published result should record the exact
commit, model version, card hash, simulator version and operating conditions.
