"""Separate N-tier and P-tier gate envelopes with independent dimensions."""
def gate_envelope(name,layer,x_extent_nm,y_extent_nm,z_extent_nm):
    if any(len(v)!=2 or v[1]<=v[0] for v in (x_extent_nm,y_extent_nm,z_extent_nm)):
        raise ValueError("each extent must be an increasing pair")
    return {"name":name,"layer":layer,"bounds_nm":{"x":list(map(float,x_extent_nm)),
      "y":list(map(float,y_extent_nm)),"z":list(map(float,z_extent_nm))}}
def build_independent_gates(n_gate,p_gate):
    if n_gate["name"]==p_gate["name"]: raise ValueError("N and P gate names must differ")
    return {"n_gate":n_gate,"p_gate":p_gate,"electrically_independent":True,
      "note":"independence is a layout intent; isolation and connectivity must be verified"}
