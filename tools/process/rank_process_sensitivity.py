"""Rank local sensitivity magnitudes from a saved sensitivity report."""
import argparse,json
from pathlib import Path

def rank(report,absolute=True):
 items=[]
 for name,item in report.get("sensitivities",{}).items():
  value=item.get("normalized")
  if value is None:value=item.get("derivative")
  if value is None:continue
  items.append({"parameter":name,"score":abs(value) if absolute else value,"source_value":value})
 items.sort(key=lambda x:x["score"],reverse=True)
 return {"ranking":items,"metric":"absolute_normalized_sensitivity_else_derivative","warning":"local ranking depends on response function, operating point and finite-difference step"}
def main():
 p=argparse.ArgumentParser();p.add_argument("report");p.add_argument("--output",default="sensitivity_ranking.json");a=p.parse_args()
 result=rank(json.loads(Path(a.report).read_text()));Path(a.output).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=="__main__":main()
