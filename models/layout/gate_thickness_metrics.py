"""Gate-stack envelope thickness metrics; reports bounding-box shell increments."""
def envelope_thickness(inner,outer):
    values={}
    for axis in ("x","y","z"):
        il,ih=map(float,inner[axis]); ol,oh=map(float,outer[axis])
        if ih<=il or oh<=ol or ol>il or oh<ih: raise ValueError("outer envelope must contain inner envelope")
        values[axis]={"lower_nm":il-ol,"upper_nm":oh-ih}
    return values
def summarize_gate_layers(layer_record):
    channel=layer_record["channel"]; dielectric=layer_record["gate_dielectric_envelope"]
    metal=layer_record["workfunction_metal_envelope"]; fill=layer_record["gate_fill_envelope"]
    return {"dielectric_shell_nm":envelope_thickness(channel,dielectric),
      "metal_increment_nm":envelope_thickness(dielectric,metal),
      "fill_increment_nm":envelope_thickness(metal,fill),
      "metric_type":"nested_bbox_increment_not_local_conformal_thickness"}
