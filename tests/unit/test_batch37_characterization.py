import unittest
from models.characterization.threshold_extraction import constant_current_vth
from models.characterization.subthreshold_dibl import subthreshold_swing,dibl
from models.characterization.small_signal_metrics import gm_gds_at_bias
from models.characterization.contact_extraction import contact_chain_fit
from models.characterization.tier_mismatch import compare_tiers
from models.characterization.compact_fit import fit_linear_basis
class CharacterizationTests(unittest.TestCase):
 def test_vth(self):self.assertAlmostEqual(constant_current_vth([0,1,2],[1e-9,1e-6,1e-3],1e-6)['vth_v'],1)
 def test_ss(self):self.assertAlmostEqual(subthreshold_swing([0,1,2],[1e-9,1e-8,1e-7],1e-9,1e-7)['ss_mV_dec'],1000)
 def test_dibl(self):self.assertAlmostEqual(dibl(.4,.35,.5,1)['dibl_mV_V'],100)
 def test_gm_gds(self):self.assertAlmostEqual(gm_gds_at_bias([0,1,2],[0,1,2],[[0,0,0],[1,2,3],[2,4,6]],1,1)['gm_s'],2)
 def test_contact_chain(self):self.assertAlmostEqual(contact_chain_fit([1,2,3],[10,20,30])['resistance_per_contact_ohm'],10)
 def test_mismatch(self):self.assertAlmostEqual(compare_tiers({'vth_v':.3},{'vth_v':.2})['metrics']['vth_v']['n_minus_p'],.1)
 def test_linear_fit(self):self.assertAlmostEqual(fit_linear_basis([[1,0],[1,1],[1,2]],[2,5,8])['coefficients'][1],3)
if __name__=="__main__":unittest.main()
