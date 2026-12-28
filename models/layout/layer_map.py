"""Project-local conceptual GDS layer-purpose map."""
DEFAULT_LAYER_MAP={"ACTIVE_N":(1,0),"ACTIVE_P":(2,0),"GATE":(3,0),
 "CONTACT_N":(4,0),"CONTACT_P":(5,0),"VIA":(6,0),"M1":(7,0),"M2":(8,0),
 "INTERTIER_DIELECTRIC":(9,0)}
def validate_layer_map(mapping):
    seen=set()
    for name,pair in mapping.items():
        if not name or len(pair)!=2: raise ValueError("layer requires name and pair")
        layer,datatype=map(int,pair)
        if not 0<=layer<=255 or not 0<=datatype<=255: raise ValueError("layer/datatype must be 0..255")
        if (layer,datatype) in seen: raise ValueError("duplicate layer/datatype pair")
        seen.add((layer,datatype))
    return True
