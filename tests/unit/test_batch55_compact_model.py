import importlib.util,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sp=importlib.util.spec_from_file_location("compact",ROOT/"tools/models/evaluate_compact_model.py")
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
P={"VTHN":.3,"VTHP":.3,"BETAN":.001,"BETAP":.001,"NVTN":.08,"NVTP":.08,"LAMBDAN":.02,"LAMBDAP":.02,"CGN":1e-15,"CGP":1e-15,"CINTER":0.0}
class CompactModelTests(unittest.TestCase):
 def test_zero_bias_current(self):
  self.assertAlmostEqual(m.channel_current(0,0,0,.3,.001,.08,.02),0.0,places=18)
 def test_n_current_increases_with_gate_overdrive(self):
  low=m.channel_current(.5,0,.35,.3,.001,.08,.02)
  high=m.channel_current(.5,0,.65,.3,.001,.08,.02)
  self.assertGreater(high,low)
 def test_n_current_reverses_with_drain_source(self):
  a=m.channel_current(.5,0,.7,.3,.001,.08,.02)
  b=m.channel_current(0,.5,.7,.3,.001,.08,.02)
  self.assertAlmostEqual(a,-b,places=12)
 def test_p_current_direction(self):
  i=m.evaluate({"VDN":0,"VSN":0,"VGN":0,"VBN":0,"VDP":0,"VSP":.8,"VGP":0,"VBP":.8},P)["IDP_A"]
  self.assertLess(i,0)
 def test_intertier_charge_coupling(self):
  q=m.evaluate({"VDN":0,"VSN":0,"VGN":.4,"VBN":0,"VDP":0,"VSP":.8,"VGP":.2,"VBP":.8},P)
  self.assertGreater(q["QGN_C"],0)
  self.assertLess(q["QGP_C"],0)
 def test_invalid_thermal_voltage_rejected(self):
  with self.assertRaises(ValueError):m.channel_current(1,0,1,.3,.001,0,.02)
if __name__=="__main__":unittest.main()
