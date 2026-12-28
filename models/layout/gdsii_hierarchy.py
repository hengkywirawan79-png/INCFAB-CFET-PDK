"""GDSII SREF/AREF element encoders for hierarchical layout structures."""
import struct
from models.layout.gdsii_writer import _record,_i2,_i4,_real8

def _xy(points,dbu_nm):
    vals=[]
    for x,y in points:
        vals.extend((round(float(x)/dbu_nm),round(float(y)/dbu_nm)))
    if any(v<-(2**31) or v>2**31-1 for v in vals): raise ValueError("coordinate overflow")
    return _i4(*vals)

def encode_sref(cell_name,origin_nm,dbu_nm=1.0,rotation_deg=0.0,reflect_x=False):
    if not cell_name or len(cell_name)>32: raise ValueError("invalid referenced cell name")
    if dbu_nm<=0: raise ValueError("dbu_nm must be positive")
    records=[_record(0x0A,0),_record(0x12,6,cell_name.encode("ascii"))]
    if reflect_x or rotation_deg:
        records.append(_record(0x1A,1,_i2(0x8000 if reflect_x else 0)))
        if rotation_deg: records.append(_record(0x1C,5,_real8(rotation_deg)))
    records += [_record(0x10,3,_xy([origin_nm],dbu_nm)),_record(0x11,0)]
    return b"".join(records)

def encode_aref(cell_name,origin_nm,column_end_nm,row_end_nm,columns,rows,dbu_nm=1.0):
    if not cell_name or len(cell_name)>32: raise ValueError("invalid referenced cell name")
    if not isinstance(columns,int) or not isinstance(rows,int) or not 1<=columns<=32767 or not 1<=rows<=32767:
        raise ValueError("columns and rows must be positive GDS int16 values")
    if dbu_nm<=0: raise ValueError("dbu_nm must be positive")
    records=[_record(0x0B,0),_record(0x12,6,cell_name.encode("ascii")),
      _record(0x13,2,_i2(columns,rows)),
      _record(0x10,3,_xy([origin_nm,column_end_nm,row_end_nm],dbu_nm)),
      _record(0x11,0)]
    return b"".join(records)
