import numpy as np
from models.tcad.fermi_dirac import fermi_dirac_half
from models.tcad.bandgap_narrowing import bandgap_narrowing_ev
from models.tcad.incomplete_ionization import ionized_dopants
from models.tcad.mobility_models import caughey_thomas_mobility,matthiessen_mobility
from models.tcad.velocity_saturation import effective_mobility
from models.tcad.scattering_models import phonon_limited_mobility
from models.tcad.interface_trap_occupancy import occupancy,trap_sheet_charge_c_m2
from models.tcad.quantum_confinement import infinite_well_energy_ev
from models.tcad.material_temperature import silicon_bandgap_ev

def test_fd_half_positive_and_monotonic():
    assert fermi_dirac_half(0)>0
    assert fermi_dirac_half(1)>fermi_dirac_half(0)

def test_bandgap_narrowing_increases():
    assert bandgap_narrowing_ev(1e19)>bandgap_narrowing_ev(1e17)

def test_incomplete_ionization_bounded():
    x=ionized_dopants(1e18,0.045,300)
    assert 0<=x<=1e18

def test_mobility_models():
    assert caughey_thomas_mobility(1e18,0.05,0.14,1e17,1)>0
    assert matthiessen_mobility(0.1,0.2)<0.1

def test_velocity_saturation():
    assert effective_mobility(0.1,1e8,1e5)<0.1

def test_phonon_mobility_decreases_with_temperature():
    assert phonon_limited_mobility(400,0.1)<phonon_limited_mobility(300,0.1)

def test_trap_occupancy_and_charge():
    f=occupancy(0.0,0.0,300)
    q=trap_sheet_charge_c_m2(1e12,f)
    assert np.isclose(f,0.5) and q<0

def test_quantum_energy_scales_as_inverse_thickness_squared():
    a=infinite_well_energy_ev(5e-9,0.19)
    b=infinite_well_energy_ev(10e-9,0.19)
    assert np.isclose(a/b,4)

def test_bandgap_temperature_trend():
    assert silicon_bandgap_ev(400)<silicon_bandgap_ev(300)
