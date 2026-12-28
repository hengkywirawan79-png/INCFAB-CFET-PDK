import numpy as np
from models.process.epitaxy_model import EpitaxyRecipe
from models.process.n_p_epitaxy_profiles import tier_profile
from models.process.nanosheet_variation import sample_thickness,summarize
from models.process.gate_stack_deposition import gate_stack
from models.process.workfunction_engineering import effective_workfunction_ev
from models.process.inner_spacer_process import spacer_dimensions
from models.process.contact_resistance import contact_resistance_ohm
from models.process.process_variability import sample_process_parameters
from models.process.yield_estimator import estimate_yield

def test_epitaxy_thickness():
    r=EpitaxyRecipe(900,1000,2,10,0.95)
    assert r.predicted_thickness_nm()==20

def test_tier_profile():
    assert tier_profile("n",8)["tier"]=="n"

def test_variation_seed_reproducible():
    a=sample_thickness(8,0.2,20,seed=3)
    b=sample_thickness(8,0.2,20,seed=3)
    assert np.allclose(a,b) and summarize(a)["mean_nm"]>0

def test_gate_stack():
    assert gate_stack(2,0.5,1,3)["effective_sidewall_high_k_nm"]==2

def test_workfunction_weighted():
    assert effective_workfunction_ev([4,5],[1,1])==4.5

def test_spacer_etchback():
    assert spacer_dimensions(5,2,1)["residual_spacer_nm"]==2

def test_contact_resistance_units():
    assert np.isclose(contact_resistance_ohm(1e-9,100),1000)

def test_correlated_process_sampler():
    x=sample_process_parameters([1,2],[[1,0],[0,1]],100,seed=1)
    assert x.shape==(100,2)

def test_yield_interval():
    y=estimate_yield([1,1,1,0,1])
    assert 0<=y["wilson_low"]<=y["yield_fraction"]<=y["wilson_high"]<=1
