"""Discrete flux conservation diagnostics for Cartesian 3-D edge fields."""
import numpy as np
from models.tcad.continuity_3d import flux_divergence_3d
def conservation_report(edge_fluxes,spacing_m,source_m3_s=None):
    div=flux_divergence_3d(edge_fluxes,spacing_m)
    net=float(np.sum(div)*np.prod(spacing_m))
    report={"net_boundary_flux_m3_s":net,"max_abs_divergence_m3_s":float(np.max(np.abs(div))),
      "integrated_divergence_m3_s":float(np.sum(div)*np.prod(spacing_m))}
    if source_m3_s is not None:
        src=np.asarray(source_m3_s,float)
        if src.shape!=div.shape: raise ValueError("source shape mismatch")
        report["integrated_source_m3_s"]=float(np.sum(src)*np.prod(spacing_m))
        report["global_balance_error_m3_s"]=report["integrated_divergence_m3_s"]-report["integrated_source_m3_s"]
    return report
