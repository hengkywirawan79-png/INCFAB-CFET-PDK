import unittest,math
from models.reliability.aging_models import bti_threshold_shift,hci_damage
from models.reliability.dielectric_tddb import weibull_failure_probability,weibull_quantile
from models.reliability.electromigration import black_mttf_seconds
from models.reliability.thermal_reliability import two_tier_temperature
from models.reliability.lifetime_screen import reliability_summary
class ReliabilityTests(unittest.TestCase):
 def test_bti_zero_time(self):self.assertEqual(bti_threshold_shift(0,400,1e-4,.2,.1),0)
 def test_hci_positive(self):self.assertGreater(hci_damage(1000,400,1e-5,.2,.1),0)
 def test_weibull(self):self.assertAlmostEqual(weibull_failure_probability(weibull_quantile(.5,100,2),100,2),.5)
 def test_em_positive(self):self.assertGreater(black_mttf_seconds(1e8,400,1e-20,2,0.7),0)
 def test_tier_thermal(self):self.assertGreater(two_tier_temperature(1,1,300,2,2,.5)['n_tier_temperature_k'],300)
 def test_series_reliability(self):self.assertAlmostEqual(reliability_summary(.1,[.2])['combined_failure_probability'],.28)
if __name__=="__main__":unittest.main()
