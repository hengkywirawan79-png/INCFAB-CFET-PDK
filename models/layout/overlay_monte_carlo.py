"""Reproducible N/P tier overlay Monte Carlo using Python's standard library."""
import random, math
def sample_overlay(n_samples,sigma_x_nm,sigma_y_nm,limit_nm,seed=1,mean_x_nm=0.0,mean_y_nm=0.0):
    if n_samples<1 or min(sigma_x_nm,sigma_y_nm,limit_nm)<0: raise ValueError("invalid Monte Carlo parameters")
    rng=random.Random(seed); radii=[]
    for _ in range(n_samples):
        dx=rng.gauss(mean_x_nm,sigma_x_nm); dy=rng.gauss(mean_y_nm,sigma_y_nm)
        radii.append(math.hypot(dx,dy))
    passed=sum(r<=limit_nm for r in radii)
    return {"samples":n_samples,"seed":seed,"mean_radial_overlay_nm":sum(radii)/n_samples,
      "max_radial_overlay_nm":max(radii),"pass_count":passed,"fail_count":n_samples-passed,
      "empirical_pass_fraction":passed/n_samples,"limit_nm":limit_nm,
      "warning":"statistical input assumptions are user-supplied and not process-characterized"}
