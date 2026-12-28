"""Finite-volume divergence and steady carrier continuity residuals on uniform grids."""
import numpy as np
def flux_divergence_3d(edge_fluxes,spacing_m):
    spacings=tuple(float(v) for v in spacing_m)
    if len(spacings)!=3 or any(v<=0 for v in spacings): raise ValueError("three positive grid spacings required")
    fx,fy,fz=(np.asarray(edge_fluxes[k],float) for k in ("x","y","z"))
    nx,ny,nz=fx.shape[0]+1,fy.shape[1]+1,fz.shape[2]+1
    if fx.shape!=(nx-1,ny,nz) or fy.shape!=(nx,ny-1,nz) or fz.shape!=(nx,ny,nz-1): raise ValueError("inconsistent edge-flux dimensions")
    div=np.zeros((nx,ny,nz))
    div[:-1,:,:]-=fx/spacings[0]; div[1:,:,:]+=fx/spacings[0]
    div[:,:-1,:]-=fy/spacings[1]; div[:,1:,:]+=fy/spacings[1]
    div[:,:,:-1]-=fz/spacings[2]; div[:,:,1:]+=fz/spacings[2]
    return div
def continuity_residual_3d(edge_fluxes,spacing_m,generation_m3_s,recombination_m3_s):
    g=np.asarray(generation_m3_s,float); r=np.asarray(recombination_m3_s,float)
    div=flux_divergence_3d(edge_fluxes,spacing_m)
    if g.shape!=div.shape or r.shape!=div.shape: raise ValueError("generation/recombination arrays must match node grid")
    return div-(g-r)
