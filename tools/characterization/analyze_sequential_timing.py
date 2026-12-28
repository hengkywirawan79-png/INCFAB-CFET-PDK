#!/usr/bin/env python3
"""Extract exploratory 50%-threshold timing from ngspice wrdata traces.

Expected input: wrdata produced with 'set wr_singlescale' and 'set wr_vecnames'.
This tool reports waveform observations only; it does not infer pass/fail limits.
"""
import argparse
import csv
from pathlib import Path

def read_trace(path):
    with Path(path).open() as stream:
        rows=list(csv.reader(stream, delimiter=" ", skipinitialspace=True))
    rows=[ [v for v in row if v] for row in rows if row and any(v.strip() for v in row)]
    if len(rows)<3:
        raise ValueError("trace must contain a header and at least two samples")
    header=rows[0]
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
                if v1==v0:
                    return t1
                return t0+(threshold-v0)*(t1-t0)/(v1-v0)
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
