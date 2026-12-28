"""Basic structural inspector for GDSII record streams."""
import struct
def inspect_gds(data):
    if not isinstance(data,(bytes,bytearray)): raise TypeError("data must be bytes")
    i=0; records=[]; errors=[]
    while i<len(data):
        if i+4>len(data): errors.append("truncated record header"); break
        length,rt,dt=struct.unpack(">HBB",data[i:i+4])
        if length<4 or length%2: errors.append(f"invalid record length at byte {i}"); break
        if i+length>len(data): errors.append(f"truncated record at byte {i}"); break
        records.append({"offset":i,"length":length,"record_type":rt,"data_type":dt}); i+=length
    types=[r["record_type"] for r in records]
    if not all(t in types for t in [0,1,2,3,5,6,7,4]): errors.append("missing required library/structure record")
    return {"valid_record_framing":not errors,"record_count":len(records),
      "boundary_count":types.count(8),"errors":errors}
