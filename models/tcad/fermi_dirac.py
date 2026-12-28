"""Normalized Fermi-Dirac integrals using numerical quadrature.

F_j(eta)=1/Gamma(j+1) integral_0^inf x^j/(1+exp(x-eta)) dx.
Research helper; numerical quadrature is intentionally dependency-light.
"""
import numpy as np
from math import gamma

def fermi_dirac_half(eta, points=1200, xmax=50.0):
    if points<100 or xmax<=0: raise ValueError("invalid quadrature controls")
    x=np.linspace(1e-10,xmax,int(points))
    e=np.clip(x-float(eta),-700,700)
    integrand=np.sqrt(x)/(1+np.exp(-e))
    return float(np.trapz(integrand,x)/gamma(1.5))

def fermi_dirac_minus_half(eta, points=1200, xmax=50.0):
    if points<100 or xmax<=0: raise ValueError("invalid quadrature controls")
    x=np.linspace(1e-10,xmax,int(points))
    e=np.clip(x-float(eta),-700,700)
    integrand=1/np.sqrt(x)/(1+np.exp(-e))
    return float(np.trapz(integrand,x)/gamma(0.5))
