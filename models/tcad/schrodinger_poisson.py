"""Damped Schrödinger-Poisson fixed-point orchestration interface."""
import numpy as np
from models.tcad.schrodinger_1d import solve_schrodinger_1d

def iterate_schrodinger_poisson(x_m, initial_potential_ev, effective_mass_ratio,
                                update_potential, states=2, tolerance_ev=1e-6,
                                max_iter=100, damping=0.2):
    x=np.asarray(x_m,float); phi=np.asarray(initial_potential_ev,float).copy()
    if phi.shape!=x.shape or tolerance_ev<=0 or max_iter<1 or not 0<damping<=1:
        raise ValueError("invalid initial state or iteration controls")
    for k in range(1,max_iter+1):
        energies,waves=solve_schrodinger_1d(x,phi,effective_mass_ratio,states)
        proposed=np.asarray(update_potential(energies,waves,phi),float)
        if proposed.shape!=phi.shape: raise ValueError("potential updater returned wrong shape")
        new=phi+damping*(proposed-phi)
        err=float(np.max(np.abs(new-phi)))
        phi=new
        if err<tolerance_ev:
            return {"potential_ev":phi,"energies_ev":energies,"wavefunctions":waves,
                    "converged":True,"iterations":k,"update_ev":err}
    return {"potential_ev":phi,"energies_ev":energies,"wavefunctions":waves,
            "converged":False,"iterations":max_iter,"update_ev":err}
