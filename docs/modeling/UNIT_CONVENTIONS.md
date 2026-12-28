# Unit and Sign Conventions

Use SI internally: meters, volts, amperes, farads, ohms, kelvin, seconds, joules. Human-readable prefixes are allowed if conversion is explicit.

- Terminal currents positive into the device unless interface contract states otherwise.
- KCL: terminal currents sum to zero for a charge-conserving device without internal sources.
- Voltages are potential differences with reference node stated.
- nFET/pFET signs must be verified with regression tests.
- Physical constants require declared source, adopted value, units, and precision.
- Check parameter domains; test NaN, infinity, negative geometry, and singular denominators.
- Avoid hidden unit scaling; use double precision for analytical verification.