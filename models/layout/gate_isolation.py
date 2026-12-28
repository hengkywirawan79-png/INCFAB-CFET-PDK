"""Independent N/P gate isolation geometry checks."""
from models.layout.solid_checks_3d import minimum_clearance,intersection_volume
def check_gate_isolation(n_gate,p_gate,min_isolation_nm):
    if min_isolation_nm<0: raise ValueError("minimum isolation must be nonnegative")
    overlap=intersection_volume(n_gate,p_gate)
    clearance=minimum_clearance(n_gate,p_gate)
    return {"overlap_volume_nm3":overlap,"clearance_nm":clearance,
      "geometric_isolation_pass":overlap==0 and clearance>=min_isolation_nm,
      "note":"geometric clearance only; dielectric integrity and breakdown are not modeled"}
