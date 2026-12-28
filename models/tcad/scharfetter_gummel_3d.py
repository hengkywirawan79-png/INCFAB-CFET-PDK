"""Cartesian 3-D edge fluxes using the existing stable Bernoulli function."""
import numpy as np
from models.tcad.scharfetter_gummel import bernoulli
def edge_fluxes_3d(density, potential_v, spacing_m, diffusion_m2_s, thermal_voltage_v, carrier_sign=-1):
    n=np.asarray(density,float); psi=np.asarray(potential_v,float)
    if n.shape!=psi.shape or n.ndim!=3 or min(n.shape)<2: raise ValueError("density and potential must be matching 3-D grids")
    if diffusion_m2_s<0 or thermal_voltage_v<=0 or carrier_sign not in (-1,1): raise ValueError("invalid transport parameters")
    flux=[]
    for axis,dx in enumerate(spacing_m):
        if dx<=0: raise ValueError("spacing must be positive")
        left=[slice(None)]*3; right=[slice(None)]*3; left[axis]=slice(None,-1); right[axis]=slice(1,None)
        nl,nr=n[tuple(left)],n[tuple(right)]; pl,pr=psi[tuple(left)],psi[tuple(right)]
        u=carrier_sign*(pr-pl)/thermal_voltage_v
        flux.append(diffusion_m2_s/dx*(nr*bernoulli(u)-nl*bernoulli(-u)))
    return {"x":flux[0],"y":flux[1],"z":flux[2],"units":"m^-2 s^-1","sign_convention":"documented_carrier_sign"}
