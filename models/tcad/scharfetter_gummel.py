"""Stable Bernoulli function and 1-D Scharfetter-Gummel edge fluxes."""
import numpy as np

def bernoulli(x):
    a=np.asarray(x,dtype=float); out=np.empty_like(a)
    small=np.abs(a)<1e-5
    out[small]=1-a[small]/2+a[small]**2/12-a[small]**4/720
    pos=(~small)&(a>50); neg=(~small)&(a< -50); mid=(~small)&(~pos)&(~neg)
    out[pos]=a[pos]*np.exp(-a[pos])
    out[neg]=-a[neg]
    out[mid]=a[mid]/np.expm1(a[mid])
    return float(out) if out.ndim==0 else out

def sg_edge_flux(x_m, density_left_m3, density_right_m3, psi_left_v, psi_right_v,
                 diffusion_m2_s, thermal_voltage_v, carrier_sign=-1):
    if diffusion_m2_s<0 or thermal_voltage_v<=0 or carrier_sign not in (-1,1):
        raise ValueError("invalid SG transport parameters")
    dx=float(x_m)
    if dx<=0: raise ValueError("edge length must be positive")
    dpsi=(psi_right_v-psi_left_v)/thermal_voltage_v
    return diffusion_m2_s/dx*(density_right_m3*bernoulli(carrier_sign*dpsi)-
                               density_left_m3*bernoulli(-carrier_sign*dpsi))
