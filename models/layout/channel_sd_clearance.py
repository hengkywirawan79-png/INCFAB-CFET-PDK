"""Channel-to-source/drain geometric clearance report."""
from models.layout.solid_checks_3d import intersection_volume,minimum_clearance
def check_channel_sd(channel,source,drain,min_clearance_nm=0.0):
    if min_clearance_nm<0: raise ValueError("clearance must be nonnegative")
    out={}
    for label,region in (("source",source),("drain",drain)):
        volume=intersection_volume(channel,region); gap=minimum_clearance(channel,region)
        out[label]={"intersection_volume_nm3":volume,"clearance_nm":gap,
                    "pass":volume==0 and gap>=min_clearance_nm}
    out["pass"]=out["source"]["pass"] and out["drain"]["pass"]
    out["interpretation"]="bounding-box screening; intended semiconductor contact may require zero gap"
    return out
