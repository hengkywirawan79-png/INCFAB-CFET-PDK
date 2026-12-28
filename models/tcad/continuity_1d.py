"""Finite-volume continuity residual assembly for prescribed edge particle fluxes."""
import numpy as np

def continuity_residual_1d(x_m, edge_flux_m2_s, generation_m3_s, recombination_m3_s):
    x=np.asarray(x_m,float); f=np.asarray(edge_flux_m2_s,float)
    g=np.asarray(generation_m3_s,float); r=np.asarray(recombination_m3_s,float)
    if len(x)<2 or np.any(np.diff(x)<=0) or f.shape!=(len(x)-1,) or g.shape!=x.shape or r.shape!=x.shape:
        raise ValueError("expected N nodes, N-1 edge fluxes and N generation/recombination values")
    widths=np.empty(len(x)); widths[0]=(x[1]-x[0])/2; widths[-1]=(x[-1]-x[-2])/2
    if len(x)>2: widths[1:-1]=(x[2:]-x[:-2])/2
    div=np.empty(len(x)); div[0]=f[0]/widths[0]; div[-1]=-f[-1]/widths[-1]
    if len(x)>2: div[1:-1]=(f[1:]-f[:-1])/widths[1:-1]
    return div-(g-r)
