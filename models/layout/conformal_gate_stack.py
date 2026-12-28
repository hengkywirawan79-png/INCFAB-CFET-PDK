"""Layered conformal-gate envelope approximation around rectangular sheets."""
def conformal_gate_layers(sheet_bounds,dielectric_nm,workfunction_metal_nm,gate_fill_nm):
    if min(dielectric_nm,workfunction_metal_nm,gate_fill_nm)<=0: raise ValueError("layer thicknesses must be positive")
    d=float(dielectric_nm); m=float(workfunction_metal_nm); f=float(gate_fill_nm)
    output=[]
    for i,b in enumerate(sheet_bounds):
        def expand(bounds,t):
            return {axis:[float(bounds[axis][0])-t,float(bounds[axis][1])+t] for axis in ("x","y","z")}
        dielectric=expand(b,d); metal=expand(dielectric,m); fill=expand(metal,f)
        output.append({"sheet_index":i,"channel":b,"gate_dielectric_envelope":dielectric,
          "workfunction_metal_envelope":metal,"gate_fill_envelope":fill,
          "geometry_note":"nested bounding boxes; not a conformal surface mesh or void-free deposition model"})
    return output
