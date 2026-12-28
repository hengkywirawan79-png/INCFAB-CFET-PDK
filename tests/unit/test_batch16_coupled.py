import numpy as np
from models.tcad.scharfetter_gummel import bernoulli,sg_edge_flux
from models.tcad.continuity_1d import continuity_residual_1d
from models.tcad.coupled_system import assemble_coupled_residual,split_coupled_state
from models.tcad.gummel_iteration import gummel_iterate
from models.tcad.coupled_newton import solve_coupled_newton
from models.tcad.operating_point import evaluate_cfet_operating_point

def test_bernoulli_limits_and_zero():
    assert abs(bernoulli(0)-1)<1e-12
    assert np.isfinite(bernoulli(np.array([-1000.,-1.,1.,1000.]))).all()

def test_sg_zero_drop_equal_density():
    f=sg_edge_flux(1e-8,1e20,1e20,0,0,0.01,0.026)
    assert abs(f)<1e-6

def test_continuity_zero_flux_and_sources():
    r=continuity_residual_1d([0,1,2],[0,0],[0,0,0],[0,0,0])
    assert np.allclose(r,0)

def test_residual_blocks_and_split():
    r=assemble_coupled_residual([1,2],[3,4],[5,6])
    a,b,c=split_coupled_state(r,2)
    assert np.array_equal(c,[5,6])

def test_gummel_constant_fixed_point():
    init={"potential":np.zeros(2),"electron_density":np.ones(2),"hole_density":np.ones(2)}
    same=lambda s:s["potential"]
    same_n=lambda s:s["electron_density"]
    same_p=lambda s:s["hole_density"]
    _,info=gummel_iterate(init,same,same_n,same_p)
    assert info["converged"]

def test_coupled_newton():
    x,info=solve_coupled_newton(lambda z:z-2,np.array([0.]))
    assert info["converged"] and abs(x[0]-2)<1e-7

def test_n_p_orchestration():
    out=evaluate_cfet_operating_point(1,1,1,1,lambda g,d:{"supply_current_a":2},
                                      lambda g,d:{"supply_current_a":3})
    assert out["total_supply_current_a"]==5
