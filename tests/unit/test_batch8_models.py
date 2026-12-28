import pytest
from models.analytical.incfab_cfet_leakage import subthreshold_current_a, gidl_current_a
from models.analytical.incfab_cfet_nqs import nqs_state, nqs_displacement_current_a
from models.analytical.incfab_cfet_temperature import threshold_at_temperature, mobility_factor

def test_subthreshold_increases_with_gate_voltage():
    a = subthreshold_current_a(.1,.5,.3,.05,1e-12)
    b = subthreshold_current_a(.2,.5,.3,.05,1e-12)
    assert b > a

def test_gidl_zero_below_field_threshold():
    assert gidl_current_a(.2,.3,1e-9) == 0

def test_nqs_state_moves_toward_target():
    x = nqs_state(10,0,1e-9,1e-9)
    assert 0 < x < 10

def test_nqs_current():
    assert nqs_displacement_current_a(2e-15,1e-15,1e-9) == pytest.approx(1e-6)

def test_threshold_temperature_coefficient():
    assert threshold_at_temperature(.3,350) < .3

def test_mobility_falls_as_temperature_rises():
    assert mobility_factor(350) < mobility_factor(300)
