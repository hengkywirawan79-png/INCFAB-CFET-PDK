import numpy as np
from models.tcad.schrodinger_1d import solve_schrodinger_1d
from models.tcad.schrodinger_poisson import iterate_schrodinger_poisson
from models.tcad.quantum_density import boltzmann_subband_sheet_density
from models.tcad.band_alignment import band_edges_ev,band_offsets_ev
from models.tcad.intertier_electrostatics import coupled_tier_potentials
from models.tcad.intertier_thermal import solve_two_tier_temperature
from models.tcad.electrothermal_feedback import solve_electrothermal
from models.tcad.temperature_transport import mobility_temperature,threshold_temperature_shift

def test_schrodinger_box_ground_state_positive():
    x=np.linspace(0,5e-9,101); e,w=solve_schrodinger_1d(x,np.zeros(101),0.19,2)
    assert e[0]>0 and w.shape==(101,2)

def test_schrodinger_poisson_fixed_point():
    x=np.linspace(0,5e-9,31); phi=np.zeros(31)
    r=iterate_schrodinger_poisson(x,phi,0.19,lambda e,w,p:p,states=1)
    assert r["converged"]

def test_subband_density_positive():
    n=boltzmann_subband_sheet_density([0.1,0.2],0.15,300,0.19)
    assert np.all(n>0) and n[0]>n[1]

def test_band_offsets():
    a=band_edges_ev(4.0,1.1); b=band_edges_ev(3.8,0.8)
    assert "delta_ec_ev" in band_offsets_ev(a,b)

def test_intertier_electrostatic_symmetric():
    r=coupled_tier_potentials(1,0,1e-15,1e-15,1e-15)
    assert 0<r["n_tier_potential_v"]<1

def test_intertier_thermal_positive_rise():
    r=solve_two_tier_temperature(1e-3,2e-3,300,1e3,1e3,500)
    assert r["n_tier_temperature_k"]>300 and r["p_tier_temperature_k"]>300

def test_electrothermal_converges():
    r=solve_electrothermal(lambda t:{"next_temperature_k":310},300)
    assert r["converged"] and abs(r["temperature_k"]-310)<0.01

def test_temperature_trends():
    assert mobility_temperature(0.1,400)<0.1
    assert threshold_temperature_shift(400)<0
