"""Extract dimensional summaries from abstract 3D region records."""
def extract_region_metrics(region):
    b=region["bounds_nm"]; dims={k:float(b[k][1])-float(b[k][0]) for k in ("x","y","z")}
    if any(v<=0 for v in dims.values()): raise ValueError("region has non-positive extent")
    return {"name":region.get("name",""),"layer":region.get("layer",""),
      "x_length_nm":dims["x"],"y_width_nm":dims["y"],"z_height_nm":dims["z"],
      "bbox_volume_nm3":dims["x"]*dims["y"]*dims["z"],
      "center_nm":{k:(float(b[k][0])+float(b[k][1]))/2 for k in ("x","y","z")}}
def extract_layout(regions):
    return {"region_count":len(regions),"regions":[extract_region_metrics(r) for r in regions],
      "geometry_basis":"axis_aligned_bounding_boxes"}
