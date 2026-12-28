"""Run catalog sampling and a geometry-limit yield screen."""
import argparse,json
from pathlib import Path
from models.process.cfet_variation_models import sample_catalog
from models.process.cfet_yield_screen import estimate_screen
from models.process.process_variation_metrics import summarize

def run(catalog,count,seed,limits):
 sampled=sample_catalog(catalog,count,seed);cols=sampled["samples"]
 rows=[{k:v[i] for k,v in cols.items()} for i in range(count)]
 return {"sampling":{"count":count,"seed":seed,"parameters":{k:summarize(v) for k,v in cols.items()}},
         "yield_screen":estimate_screen(rows,limits),"limitations":["synthetic catalog values","independent draws; no covariance unless explicitly modeled","simple hard-limit pass/fail","not calibrated to wafer data"]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--catalog",default="pdk/process/process_parameter_catalog.json");p.add_argument("--count",type=int,default=10000);p.add_argument("--seed",type=int,default=7);p.add_argument("--output",default="cfet_variation_report.json");a=p.parse_args()
 catalog=json.loads(Path(a.catalog).read_text());limits={"sheet_thickness_n":{"min":5.2,"max":6.8},"sheet_thickness_p":{"min":5.2,"max":6.8},"gate_length":{"min":16.5,"max":19.5},"intertier_dielectric":{"min":6.5},"overlay_radial_max":{"max":3.0}}
 r=run(catalog,a.count,a.seed,limits);Path(a.output).write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
if __name__=="__main__":main()
