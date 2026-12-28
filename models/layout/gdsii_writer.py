"""Minimal GDSII stream writer for rectangular boundary geometry."""
import struct

def _record(record_type,data_type,payload=b""):
    length=4+len(payload)
    if length%2: payload+=b"\0"; length+=1
    return struct.pack(">HBB",length,record_type,data_type)+payload
def _i2(*v): return struct.pack(">"+("h"*len(v)),*v)
def _i4(*v): return struct.pack(">"+("i"*len(v)),*v)
def _real8(value):
    value=float(value)
    if value==0: return b"\0"*8
    sign=0x80 if value<0 else 0; value=abs(value); exponent=0
    while value>=1: value/=16; exponent+=1
    while value<1/16: value*=16; exponent-=1
    exp=exponent+64
    if not 0<=exp<=127: raise ValueError("GDS real8 exponent out of range")
    return bytes([sign|exp])+int(value*(1<<56)).to_bytes(7,"big")
def write_gds(cell_name,rectangles,layer_map,dbu_nm=1.0,path=None):
    if not cell_name or len(cell_name)>32: raise ValueError("cell name must be 1..32 chars")
    if dbu_nm<=0: raise ValueError("dbu_nm must be positive")
    records=[_record(0x00,0x02,_i2(600)),
      _record(0x01,0x02,_i2(2026,1,1,0,0,0,2026,1,1,0,0,0)),
      _record(0x02,0x06,b"INCFAB_CFET"),
      _record(0x03,0x05,_real8(1.0)+_real8(dbu_nm*1e-9)),
      _record(0x05,0x02,_i2(2026,1,1,0,0,0,2026,1,1,0,0,0)),
      _record(0x06,0x06,cell_name.encode("ascii"))]
    for r in rectangles:
        layer=r["layer"]
        if layer not in layer_map: raise ValueError(f"unmapped layer: {layer}")
        x1,y1,x2,y2=(float(r[k]) for k in ("x1","y1","x2","y2"))
        if x2<=x1 or y2<=y1: raise ValueError("rectangle must have positive area")
        coords=[round(x1/dbu_nm),round(y1/dbu_nm),round(x2/dbu_nm),round(y1/dbu_nm),
          round(x2/dbu_nm),round(y2/dbu_nm),round(x1/dbu_nm),round(y2/dbu_nm),
          round(x1/dbu_nm),round(y1/dbu_nm)]
        if any(v<-(2**31) or v>2**31-1 for v in coords): raise ValueError("coordinate exceeds GDS int32")
        ln,dt=layer_map[layer]
        records += [_record(0x08,0),_record(0x0D,2,_i2(int(ln))),
          _record(0x0E,2,_i2(int(dt))),_record(0x10,3,_i4(*coords)),_record(0x11,0)]
    records += [_record(0x07,0),_record(0x04,0)]
    data=b"".join(records)
    if path is not None:
        with open(path,"wb") as f: f.write(data)
    return data
