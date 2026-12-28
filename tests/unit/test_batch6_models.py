import pytest
from models.analytical.incfab_cfet_electrostatics import ElectrostaticGeometry, coupling_factor
from models.analytical.incfab_cfet_quantum import QuantumParameters, threshold_shift_v
from models.analytical.incfab_cfet_threshold import ThresholdCoupling, coupled_thresholds
from models.analytical.incfab_cfet_parasitics import ParasiticGeometry, interdevice_capacitance_f
from models.analytical.incfab_cfet_resistance import ContactNetwork, branch_resistances
from models.analytical.incfab_cfet_thermal_rc import solve_steady_state
from models.analytical.incfab_cfet_variability import sample_correlated_pair

def test_electrostatic_coupling_decreases_with_gap():
    a = ElectrostaticGeometry(1e-9, 2e-9, 20e-9)
    b = ElectrostaticGeometry(1e-9, 4e-9, 20e-9)
    assert coupling_factor(a) > coupling_factor(b)

def test_quantum_shift_positive():
    assert threshold_shift_v(QuantumParameters(1e-18, 5e-9)) > 0

def test_threshold_shift_is_bounded():
    c = ThresholdCoupling(1.0, 1.0, 0.1)
    n, p = coupled_thresholds(.3, .3, 2, -2, c)
    assert n == pytest.approx(.4)
    assert p == pytest.approx(.2)

def test_parasitic_capacitance_positive():
    g = ParasiticGeometry(1e-14, 10e-9, 3.9)
    assert interdevice_capacitance_f(g) > 0

def test_contact_network():
    r = branch_resistances(ContactNetwork(10, 12, 3, 2, 4))
    assert r["n_total_ohm"] == 15
    assert r["p_total_ohm"] == 19

def test_thermal_rc_two_nodes():
    t = solve_steady_state(300, [[100, 10], [10, 120]], [0.01, 0.02])
    assert t == pytest.approx([301.2, 302.5])

def test_correlated_sampling_reproducible():
    a = sample_correlated_pair(0, 1, 0, 1, .5, 5, seed=7)
    b = sample_correlated_pair(0, 1, 0, 1, .5, 5, seed=7)
    assert a == b
