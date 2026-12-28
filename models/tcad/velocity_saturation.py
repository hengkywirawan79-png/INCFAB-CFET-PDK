"""Smooth empirical high-field velocity-saturation mobility/current helpers."""
import numpy as np

def effective_mobility(mu0_m2_vs, field_v_m, saturation_velocity_m_s, beta=2.0):
    if mu0_m2_vs<=0 or saturation_velocity_m_s<=0 or beta<=0:
        raise ValueError("mobility, saturation velocity and beta must be positive")
    e=np.abs(np.asarray(field_v_m,float))
    ratio=mu0_m2_vs*e/saturation_velocity_m_s
    out=mu0_m2_vs/(1+ratio**beta)**(1/beta)
    return float(out) if out.ndim==0 else out

def drift_velocity(mu0_m2_vs, field_v_m, saturation_velocity_m_s, beta=2.0):
    return effective_mobility(mu0_m2_vs,field_v_m,saturation_velocity_m_s,beta)*np.asarray(field_v_m)
