"""Numerical utilities for checking/projecting terminal capacitance matrices.

Projection enforces zero row and column sums (gauge invariance and charge
conservation) on a supplied matrix. It does not make an inaccurate physical
matrix accurate; use only as a numerical diagnostic.
"""
def project_conservative_matrix(matrix):
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be non-empty and square")
    if any(not isinstance(x, (int, float)) for row in matrix for x in row):
        raise ValueError("Matrix entries must be numeric")
    row_means = [sum(row)/n for row in matrix]
    col_means = [sum(matrix[i][j] for i in range(n))/n for j in range(n)]
    grand = sum(row_means)/n
    return [[matrix[i][j]-row_means[i]-col_means[j]+grand
             for j in range(n)] for i in range(n)]

def conservation_residuals(matrix):
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be non-empty and square")
    row = [sum(r) for r in matrix]
    col = [sum(matrix[i][j] for i in range(n)) for j in range(n)]
    return {"max_row_sum_abs": max(abs(x) for x in row),
            "max_column_sum_abs": max(abs(x) for x in col)}

def displacement_currents(matrix, voltage_rates):
    n = len(matrix)
    if len(voltage_rates) != n or any(len(r) != n for r in matrix):
        raise ValueError("Matrix and voltage-rate dimensions do not match")
    return [sum(matrix[i][j]*voltage_rates[j] for j in range(n))
            for i in range(n)]
