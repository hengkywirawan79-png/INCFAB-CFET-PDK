#!/usr/bin/env python3
"""Extract exploratory 50%-threshold timing from ngspice wrdata traces.

Expected input is generated with 'set wr_singlescale' and 'set wr_vecnames'.
The parser accepts ngspice vector headers such as v(clk) or v_CLK.
This tool reports waveform observations only; it does not infer pass/fail limits.
"""
import argparse
import csv
from pathlib import Path

ALIASES = {"time":"time", "v(clk)":"v_CLK", "v(d)":"v_D",
           "v(rst_n)":"v_RST_N", "v(q)":"v_Q", "v(qb)":"v_QB"}

def read_trace(path):
    with Path(path).open() as stream:
        rows=list(csv.reader(stream, delimiter=" ", skipinitialspace=True))
    rows=[[v.strip() for v in row if v.strip()] for row in rows if row and any(v.strip() for v in row)]
    if len(rows)<3:
        raise ValueError("trace must contain a header and at least two samples")
    raw_header=rows[0]
    header=[ALIASES.get(h.lower(), h) for h in raw_header]
    data=[]
    for row in rows[1:]:
        try:
            values=[float(v) for v in row]
        except ValueError:
            continue
        if len(values)==len(header):
            data.append(dict(zip(header,values)))
    if not data:
        raise ValueError("no numeric samples matched trace header")
    required={"time"}
    if not required.issubset(data[0]):
        raise ValueError("trace header must include time; use ngspice wr_singlescale")
    return data

def crossing(data, signal, threshold, direction, start=0.0):
    previous=None
    for row in data:
        current=(row["time"],row[signal])
        if current[0] < start:
            previous=current
            continue
        if previous is not None:
            t0,v0=previous; t1,v1=current
            hit=(v0 < threshold <= v1) if direction=="rise" else (v0 > threshold >= v1)
            if hit:
                return t1 if v1==v0 else t0+(threshold-v0)*(t1-t0)/(v1-v0)
        previous=current
    raise ValueError(f"{signal} {direction} crossing at {threshold:g} V not found")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("trace")
    parser.add_argument("--vdd",type=float,default=0.8)
    parser.add_argument("--kind",choices=("clock-to-q-rise","clock-to-q-fall","setup","hold","recovery","removal"),required=True)
    args=parser.parse_args()
    data=read_trace(args.trace); half=args.vdd/2
    if args.kind.startswith("clock-to-q"):
        tc=crossing(data,"v_CLK",half,"rise")
        direction="rise" if args.kind.endswith("rise") else "fall"
        tq=crossing(data,"v_Q",half,direction,tc)
        value=tq-tc
    elif args.kind in ("setup","hold"):
        td=crossing(data,"v_D",half,"rise" if args.kind=="setup" else "fall")
        tc=crossing(data,"v_CLK",half,"rise")
        value=(tc-td) if args.kind=="setup" else (td-tc)
    else:
        tr=crossing(data,"v_RST_N",half,"rise")
        tc=crossing(data,"v_CLK",half,"rise")
        value=(tc-tr) if args.kind=="recovery" else (tr-tc)
    print(f"{args.kind}_s={value:.12g}")
    print("NOTE: exploratory surrogate measurement; not a production timing constraint.")

if __name__=="__main__":
    main()
