"""Steady-state multi-node thermal resistance network.

Temperatures = ambient + R_theta @ power. Matrix entries are K/W and powers W.
The caller must supply a physically extracted, positive-definite network matrix.
"""
def solve_steady_state(ambient_k, resistance_matrix_k_w, power_vector_w):
    n = len(power_vector_w)
    if ambient_k <= 0 or len(resistance_matrix_k_w) != n:
        raise ValueError("Invalid ambient temperature or matrix dimensions")
    if any(len(row) != n for row in resistance_matrix_k_w):
        raise ValueError("Thermal matrix must be square")
    if any(p < 0 for p in power_vector_w):
        raise ValueError("Power inputs must be non-negative")
    rise = [sum(resistance_matrix_k_w[i][j] * power_vector_w[j] for j in range(n))
            for i in range(n)]
    if any(t < 0 for t in rise):
        raise ValueError("Thermal network produced a negative temperature rise")
    return [ambient_k + t for t in rise]
