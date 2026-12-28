"""Inner-spacer dimensional checks for rectangular 3D regions."""
def measure_spacer(region):
    b=region["bounds_nm"]
    dims={a:float(b[a][1])-float(b[a][0]) for a in ("x","y","z")}
    if any(v<=0 for v in dims.values()): raise ValueError("invalid spacer bounds")
    return {"name":region.get("name",""),"length_x_nm":dims["x"],"width_y_nm":dims["y"],"height_z_nm":dims["z"]}
def check_spacers(regions,expected_x_nm,tolerance_nm):
    if expected_x_nm<=0 or tolerance_nm<0: raise ValueError("invalid target or tolerance")
    results=[]
    for r in regions:
        m=measure_spacer(r); error=abs(m["length_x_nm"]-expected_x_nm)
        results.append({**m,"x_error_nm":error,"pass":error<=tolerance_nm})
    return {"passed":all(x["pass"] for x in results),"count":len(results),"results":results}
