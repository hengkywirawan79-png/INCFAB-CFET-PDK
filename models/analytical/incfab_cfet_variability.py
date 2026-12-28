"""Reproducible Gaussian mismatch sampler using only the Python standard library."""
import random
from math import sqrt

def sample_correlated_pair(mean_a, sigma_a, mean_b, sigma_b, rho, count, seed=1):
    if sigma_a < 0 or sigma_b < 0 or count < 1 or not -1 <= rho <= 1:
        raise ValueError("Invalid distribution parameters")
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
        a = mean_a + sigma_a * z1
        b = mean_b + sigma_b * (rho * z1 + sqrt(max(0.0, 1-rho*rho)) * z2)
        out.append((a, b))
    return out
