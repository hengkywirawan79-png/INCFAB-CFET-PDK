#!/usr/bin/env python3
"""INCFAB dual-channel CFET compact-model research evaluator (not calibrated)."""
import argparse,csv,json,math
from pathlib import Path

def softplus(x):
    if x > 40.0: return x
    if x < -40.0: return math.exp(x)
    return math.log1p(math.exp(x))

def channel_current(vd,vs,vg,vth,beta,nvt,lam):
    if beta < 0 or nvt <= 0: raise ValueError("beta must be nonnegative and nvt positive")
    a=softplus((vg-vs-vth)/nvt)
    b=softplus((vg-vd-vth)/nvt)
    return 0.5*beta*nvt*nvt*(a*a-b*b)*(1.0+lam*abs(vd-vs))

def evaluate(v, p):
    # Conventional current reference directions are DN->SN and DP->SP.
    idn=channel_current(v["VDN"],v["VSN"],v["VGN"],p["VTHN"],p["BETAN"],p["NVTN"],p["LAMBDAN"])
    # P-channel source is SP; current DP->SP is negative for normal p conduction.
    idp=-channel_current(v["VSP"],v["VDP"],v["VGP"],p["VTHP"],p["BETAP"],p["NVTP"],p["LAMBDAP"])
    qgn=p["CGN"]*(v["VGN"]-v["VBN"])+p["CINTER"]*(v["VGN"]-v["VGP"])
    qgp=p["CGP"]*(v["VGP"]-v["VBP"])+p["CINTER"]*(v["VGP"]-v["VGN"])
    return {"IDN_A":idn,"IDP_A":idp,"QGN_C":qgn,"QGP_C":qgp}

def load_parameters(path):
    data=json.loads(path.read_text())
    return data["parameters"]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("parameters",type=Path)
    ap.add_argument("bias_csv",type=Path)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    params=load_parameters(args.parameters); rows=[]
    with args.bias_csv.open(newline="") as f:
        for row in csv.DictReader(f):
            bias={k:float(row[k]) for k in ["VDN","VSN","VGN","VBN","VDP","VSP","VGP","VBP"]}
            rows.append({**row,**evaluate(bias,params)})
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ["status"])
        w.writeheader()
        if rows:w.writerows(rows)
        else:w.writerow({"status":"no_bias_points_supplied"})
    print(json.dumps({"status":"research_model_evaluation_only","points":len(rows),
      "calibrated":False,"simulator_validation":False},indent=2))
if __name__=="__main__":main()
