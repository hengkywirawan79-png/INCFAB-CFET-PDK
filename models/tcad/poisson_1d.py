"""1-D finite-difference Poisson kernel; research prototype, SI units."""
from __future__ import annotations
import numpy as np
Q = 1.602176634e-19
EPS0 = 8.8541878128e-12

def solve_poisson(x_m, rho_c_m3, epsilon_r, phi_left_v, phi_right_v):
    x = np.asarray(x_m, dtype=float); rho = np.asarray(rho_c_m3, dtype=float)
    if x.ndim != 1 or len(x) < 3 or rho.shape != x.shape:
        raise ValueError("x and rho must be equal-length 1-D arrays with at least 3 nodes")
    if np.any(np.diff(x) <= 0) or epsilon_r <= 0:
        raise ValueError("coordinates must increase and epsilon_r must be positive")
    n = len(x); A = np.zeros((n-2, n-2)); b = np.zeros(n-2)
    eps = EPS0 * float(epsilon_r)
    for j in range(1, n-1):
        h0, h1 = x[j]-x[j-1], x[j+1]-x[j]
        k = j-1
        A[k,k] = -(1/h0 + 1/h1)
        if k > 0: A[k,k-1] = 1/h0
        else: b[k] -= phi_left_v/h0
        if k < n-3: A[k,k+1] = 1/h1
        else: b[k] -= phi_right_v/h1
        b[k] -= rho[j] / eps * (h0+h1)/2
    phi = np.empty(n); phi[0] = phi_left_v; phi[-1] = phi_right_v
    phi[1:-1] = np.linalg.solve(A,b)
    return phi
