# Capacitance matrix numerical checks

For a complete terminal-charge model, C_ij = dQ_i/dV_j. Under a consistent
terminal convention, total charge conservation implies zero column sums;
invariance to a common-mode shift implies zero row sums. Check both over a
bias grid and report maximum residuals. A projection utility is provided for
diagnostics, but projection cannot replace correct physical charge equations.
Check reciprocity only where the underlying quasi-static energy formulation
supports it. Compare finite-difference step sizes to establish numerical
stability.
