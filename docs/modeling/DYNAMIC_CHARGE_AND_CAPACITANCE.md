# Dynamic charge and capacitance framework

Batch 8 adds finite-difference terminal capacitance and displacement-current
utilities. The matrix is formed as C_ij = dQ_i/dV_j and currents as
I_i = sum_j C_ij*dV_j/dt. The underlying Batch 7 charge partition is still
heuristic; consequently the matrix is not suitable for signoff. Validate
charge conservation, row/column sums under the chosen convention, reciprocity
where physically applicable, and numerical stability over bias sweeps.
