import unittest
import numpy as np
from models.tcad.grid_3d import make_grid_3d,validate_uniform
from models.tcad.poisson_3d import solve_poisson_3d
from models.tcad.carrier_statistics_3d import carriers_3d
from models.tcad.scharfetter_gummel_3d import edge_fluxes_3d
from models.tcad.cfet_intertier_coupling_3d import intertier_capacitance_f_m2,coupled_tier_charge_c_m2
from models.tcad.quantum_trap_charge_3d import quantum_potential_correction_ev,interface_trap_volume_charge_c_m3
from models.tcad.electrothermal_3d import joule_power_density_w_m3,thermal_update_3d
from models.tcad.cfet_dc_operating_point_3d import solve_dc_3d
class Batch26Tests(unittest.TestCase):
 def setUp(self):
  self.g=make_grid_3d(np.linspace(0,2e-9,3),np.linspace(0,2e-9,3),np.linspace(0,2e-9,3))
 def test_grid(self): self.assertEqual(validate_uniform(self.g),(1e-9,1e-9,1e-9))
 def test_poisson_zero(self):
  phi=solve_poisson_3d(self.g,np.zeros((3,3,3)),11.7,{"x_min":0,"x_max":0,"y_min":0,"y_max":0,"z_min":0,"z_max":0})
  self.assertTrue(np.allclose(phi,0))
 def test_carriers(self):
  n,p=carriers_3d(np.zeros((3,3,3)),1e16,300)
  self.assertTrue(np.allclose(n,p))
 def test_sg(self):
  f=edge_fluxes_3d(np.ones((3,3,3))*1e20,np.zeros((3,3,3)),(1e-9,)*3,0.01,0.025)
  self.assertTrue(np.allclose(f["x"],0))
 def test_intertier(self):
  c=intertier_capacitance_f_m2(3.9,1e-9); q=coupled_tier_charge_c_m2(1,0,c)
  self.assertGreater(c,0); self.assertAlmostEqual(float(q["q_n_c_m2"]+q["q_p_c_m2"]),0)
 def test_quantum_traps(self):
  self.assertTrue(np.all(quantum_potential_correction_ev(np.ones((2,2,2))*1e20)>=0))
  self.assertTrue(np.all(interface_trap_volume_charge_c_m3(1e15,.5,1e8)<0))
 def test_thermal(self):
  p=joule_power_density_w_m3(np.ones((2,2,2)),np.ones((2,2,2)))
  self.assertTrue(np.all(thermal_update_3d(np.ones((2,2,2))*300,p,np.ones((2,2,2)),300)>300))
 def test_dc_loop(self):
  r=solve_dc_3d(lambda x:{"residual":0.0,"correction":1.0},0.0)
  self.assertTrue(r["converged"])
if __name__=="__main__": unittest.main()
