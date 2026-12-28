# Small-signal extraction

The Python reference estimates gm = dId/dVg and gds = dId/dVd using central
finite differences. Results are local derivatives at the selected bias point.
The numerical step must be swept to establish derivative stability. Compare
against simulator operating-point derivatives after Verilog-A implementation.
For pFETs, preserve the declared terminal polarity convention when interpreting
signs. These derivatives are not measured device parameters.
