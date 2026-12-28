import unittest
from models.analytical.incfab_cfet_card_mapping import params_from_cards
from models.analytical.incfab_cfet_multiterminal import evaluate_multiterminal
from models.analytical.incfab_cfet_terminal_charge import terminal_charge_vector,capacitance_matrix,charge_conservation_report
from models.analytical.incfab_cfet_dynamic_terminal import displacement_currents,transient_terminal_currents
from models.analytical.incfab_cfet_intertier_parasitics import parallel_plate_capacitance,intertier_charge_current
from models.analytical.incfab_cfet_electrothermal_compact import evaluate_electrothermal
from models.analytical.incfab_cfet_process_corners import apply_corner
class Batch29Tests(unittest.TestCase):
 def setUp(self):
  self.p,self.prov=params_from_cards({"model_id":"n","polarity":"n","geometry":{"gate_length_m":20e-9,"nanosheet_width_m":30e-9,"stack_count":2},"electrical":{"vth_v":.3,"mobility_m2_vs":.025,"cox_f_m2":.02,"series_resistance_ohm":100},"temperature":{"nominal_k":300},"provenance":{"calibration_status":"uncalibrated"}},{"model_id":"p","polarity":"p","geometry":{"gate_length_m":20e-9,"nanosheet_width_m":30e-9,"stack_count":2},"electrical":{"vth_v":-.3,"mobility_m2_vs":.012,"cox_f_m2":.02,"series_resistance_ohm":150},"temperature":{"nominal_k":300},"provenance":{"calibration_status":"uncalibrated"}})
 def test_multiterminal_kcl(self):
  r=evaluate_multiterminal(self.p,{"vgn":.8,"vdn":.5,"vsn":0,"vbn":0,"vgp":-.8,"vdp":-.5,"vsp":0,"vbp":0})
  self.assertAlmostEqual(r["n_tier"]["kcl_residual_a"],0); self.assertAlmostEqual(r["p_tier"]["kcl_residual_a"],0)
 def test_charge_and_capacitance(self):
  b={"g":.8,"d":.5,"s":0.,"b":0.}
  self.assertAlmostEqual(sum(terminal_charge_vector(self.p,"n",b)),0)
  c=capacitance_matrix(self.p,"n",b); report=charge_conservation_report(c)
  self.assertLess(report["max_column_sum_f"],1e-20)
 def test_dynamic(self):
  b={"g":.8,"d":.5,"s":0.,"b":0.}; rates={"g":1e6,"d":0.,"s":0.,"b":0.}
  i=displacement_currents(self.p,"n",b,rates)
  self.assertAlmostEqual(sum(i.values()),0,delta=1e-20)
  self.assertAlmostEqual(transient_terminal_currents(self.p,"n",b,rates,1e-3)["kcl_residual_a"],0,delta=1e-15)
 def test_intertier(self):
  c=parallel_plate_capacitance(1e-14,3.9,10e-9); r=intertier_charge_current(c,1,0,1e6,0)
  self.assertGreater(c,0); self.assertAlmostEqual(r["current_n_a"],-r["current_p_a"])
 def test_thermal_and_corner(self):
  t=evaluate_electrothermal(self.p,.8,.5,-.8,-.5,1e4)
  self.assertGreaterEqual(t["temperature_k"],300)
  self.assertGreater(apply_corner(self.p,"FF").beta_n_a_v2,self.p.beta_n_a_v2)
if __name__=="__main__": unittest.main()
