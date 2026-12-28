"""Assemble Poisson/electron/hole residual blocks with explicit scaling."""
import numpy as np
def assemble_residual_3d(poisson,electron,hole,scales=(1.0,1.0,1.0)):
    blocks=[np.asarray(v,float).ravel() for v in (poisson,electron,hole)]
    if any(b.size==0 for b in blocks): raise ValueError("residual blocks cannot be empty")
    if len(scales)!=3 or any(float(s)<=0 for s in scales): raise ValueError("three positive residual scales required")
    return np.concatenate([b/float(s) for b,s in zip(blocks,scales)])
def charge_density_c_m3(donor_m3,acceptor_m3,electron_m3,hole_m3,trap_charge_c_m3=0.0):
    nd,na,n,p=np.broadcast_arrays(*[np.asarray(v,float) for v in (donor_m3,acceptor_m3,electron_m3,hole_m3)])
    if any(np.any(v<0) for v in (nd,na,n,p)): raise ValueError("carrier and dopant concentrations must be nonnegative")
    q=1.602176634e-19
    return q*(nd-na+p-n)+np.asarray(trap_charge_c_m3,float)
def pack_state_3d(potential,electron_density,hole_density):
    arrays=[np.asarray(v,float) for v in (potential,electron_density,hole_density)]
    if any(a.shape!=arrays[0].shape for a in arrays): raise ValueError("state arrays must have identical shapes")
    return np.concatenate([a.ravel() for a in arrays])
def unpack_state_3d(state,shape):
    u=np.asarray(state,float); count=int(np.prod(shape))
    if u.size!=3*count: raise ValueError("state length must be 3 times grid size")
    return tuple(u[i*count:(i+1)*count].reshape(shape) for i in range(3))
