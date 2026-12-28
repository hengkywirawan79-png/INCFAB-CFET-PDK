import unittest,random
from models.process.cfet_variation_models import truncated_normal_positive,lognormal_from_median
from models.process.process_variation_metrics import summarize,cpk
from models.process.cfet_yield_screen import evaluate_sample,estimate_screen
from models.process.process_sensitivity import local_sensitivity
class VariationTests(unittest.TestCase):
 def test_truncated_positive(self):self.assertGreater(truncated_normal_positive(random.Random(2),1,.2,.1),.1)
 def test_lognormal_positive(self):self.assertGreater(lognormal_from_median(random.Random(3),10,1.2),0)
 def test_summary(self):self.assertAlmostEqual(summarize([1,2,3])["mean"],2)
 def test_cpk(self):self.assertGreater(cpk([4.9,5,5.1],lower=4,upper=6)["cpk"],0)
 def test_yield_fail_mode(self):self.assertFalse(evaluate_sample({"x":2},{"x":{"max":1}})["passed"])
 def test_yield_fraction(self):self.assertEqual(estimate_screen([{"x":1},{"x":3}],{"x":{"max":2}})["empirical_yield"],.5)
 def test_sensitivity(self):
  r=local_sensitivity(lambda p:p["x"]**2,{"x":3},{"x":1e-4})
  self.assertAlmostEqual(r["sensitivities"]["x"]["derivative"],6,places=3)
if __name__=="__main__":unittest.main()
