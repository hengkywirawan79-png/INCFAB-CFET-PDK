#!/usr/bin/env python3
"""Rank exploratory CFET sizing ratios using a deliberately simple surrogate."""
import argparse,csv,itertools,json,math
from pathlib import Path

def effective(beta,series,parallel):
    if series < 1 or parallel < 1: raise ValueError("series/parallel counts must be >= 1")
    return beta * parallel / series

def inverter_trip(vdd,vtn,abs_vtp,bn,bp):
    sn,sp=math.sqrt(bn),math.sqrt(bp)
    return (sn*vtn + sp*(vdd-abs_vtp))/(sn+sp)

def evaluate(spec):
    b=spec["baseline"]; vdd=spec["supply_v"]
    rows=[]
    for cell in spec["cells"]:
      for ns,ps in itertools.product(spec["scale_factors"],repeat=2):
        bn=b["betan"]*ns; bp=b["betap"]*ps
        bne=effective(bn,cell["n_series"],cell["n_parallel"])
        bpe=effective(bp,cell["p_series"],cell["p_parallel"])
        ratio=bpe/bne
        trip=inverter_trip(vdd,spec["thresholds"]["vthn_v"],spec["thresholds"]["abs_vthp_v"],bne,bpe)
        cap=(b["cgn_f"]*ns+b["cgp_f"]*ps)*cell["inputs"]
        # Relative drive proxy; deliberately not a delay or current prediction.
        drive=min(bne,bpe)
        load_index=spec["output_load_f"]/drive
        balance_error=abs(math.log(ratio))
        rows.append({"cell":cell["name"],"n_scale":ns,"p_scale":ps,
          "effective_betan":bne,"effective_betap":bpe,"pullup_pulldown_ratio":ratio,
          "inverter_trip_proxy_v":trip,"input_capacitance_proxy_f":cap,
          "normalized_load_over_beta":load_index,"balance_error":balance_error,
          "ranking_score":balance_error+0.05*load_index})
    return rows

def main():
 p=argparse.ArgumentParser()
 p.add_argument("spec",type=Path);p.add_argument("--json",type=Path,required=True)
 p.add_argument("--csv",type=Path,required=True);a=p.parse_args()
 spec=json.loads(a.spec.read_text()); rows=evaluate(spec)
 a.json.parent.mkdir(parents=True,exist_ok=True);a.csv.parent.mkdir(parents=True,exist_ok=True)
 result={"status":"surrogate_exploration_only","rows":len(rows),
  "best_by_cell":{},"warning":"Ranking score is heuristic; no calibrated physical or timing meaning."}
 for cell in sorted({r["cell"] for r in rows}):
  candidates=[r for r in rows if r["cell"]==cell]
  result["best_by_cell"][cell]=min(candidates,key=lambda x:x["ranking_score"])
 a.json.write_text(json.dumps(result,indent=2)+"\n")
 with a.csv.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
