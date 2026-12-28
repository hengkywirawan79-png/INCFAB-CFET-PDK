"""Residual/state scaling utilities for coupled electrostatic and carrier systems."""
import numpy as np
def scale_residual_blocks(poisson,electron,hole,characteristic_scales):
    arrays=[np.asarray(v,float).ravel() for v in (poisson,electron,hole)]
    scales=np.asarray(characteristic_scales,float)
    if scales.shape!=(3,) or np.any(scales<=0): raise ValueError("three positive characteristic scales required")
    return np.concatenate([a/s for a,s in zip(arrays,scales)])
def scale_state_blocks(potential_v,electron_m3,hole_m3,voltage_scale_v,density_scale_m3):
    arrays=[np.asarray(v,float) for v in (potential_v,electron_m3,hole_m3)]
    if any(a.shape!=arrays[0].shape for a in arrays) or voltage_scale_v<=0 or density_scale_m3<=0:
        raise ValueError("state shapes and characteristic scales invalid")
    return np.concatenate([(arrays[0]/voltage_scale_v).ravel(),
                           (arrays[1]/density_scale_m3).ravel(),
                           (arrays[2]/density_scale_m3).ravel()])
