import numpy as np
from models.tcad.poisson_1d import solve_poisson
from models.tcad.carrier_statistics import boltzmann_carriers
from models.tcad.drift_diffusion_1d import einstein_diffusion, particle_flux_1d
from models.tcad.newton_solver import newton_solve
from models.tcad.boundary_conditions import apply_dirichlet
from models.tcad.conservation_diagnostics import continuity_residual

def test_poisson_linear_zero_charge():
    x=np.linspace(0,1e-8,11); p=solve_poisson(x,np.zeros(11),11.7,0,1)
    assert np.allclose(p,np.linspace(0,1,11),atol=1e-10)

def test_carriers_intrinsic_at_zero():
    n,p=boltzmann_carriers(np.zeros(3),1e10,300)
    assert np.allclose(n,1e10) and np.allclose(p,1e10)

def test_einstein_and_zero_flux():
    d=einstein_diffusion(0.1,300)
    f=particle_flux_1d([0,1],[1,1],[0,0],0.1,d)
    assert d>0 and np.allclose(f,0)

def test_newton_scalar():
    x,info=newton_solve(lambda z:z*z-4,np.array([3.0]))
    assert info["converged"] and abs(x[0]-2)<1e-6

def test_dirichlet():
    a,b=apply_dirichlet(np.eye(3),np.zeros(3),{0:2.0})
    assert a[0,0]==1 and b[0]==2

def test_continuity_uniform_current():
    r=continuity_residual(np.linspace(0,1,5),np.ones(5),np.zeros(5),np.zeros(5))
    assert np.allclose(r,0)
