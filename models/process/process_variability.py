"""Correlated process parameter sampling using a covariance matrix."""
import numpy as np
def sample_process_parameters(means, covariance, count=1000, seed=None):
    mu=np.asarray(means,float); cov=np.asarray(covariance,float)
    if mu.ndim!=1 or cov.shape!=(mu.size,mu.size) or count<1:
        raise ValueError("mean vector and covariance dimensions must match")
    if not np.allclose(cov,cov.T,atol=1e-12) or np.linalg.eigvalsh(cov).min() < -1e-10:
        raise ValueError("covariance must be symmetric positive semidefinite")
    return np.random.default_rng(seed).multivariate_normal(mu,cov,size=int(count))
