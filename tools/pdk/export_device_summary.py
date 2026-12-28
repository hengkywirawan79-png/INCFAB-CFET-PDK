"""Export an EDA-neutral summary of all logical device definitions."""
import argparse,json
from pathlib import Path
FILES=("pdk/devices/nfet_nanosheet.json","pdk/devices/pfet_nanosheet.json","pdk/devices/cfet_complementary_stack.json")
def export(root):
    root=Path(root);items=[]
    for rel in FILES:
        obj=json.loads((root/rel).read_text(encoding="utf-8"))
        items.append({"source":rel,"device_id":obj["device_id"],"device_class":obj["device_class"],
          "polarity":obj["polarity"],"terminal_order":obj["terminal_order"],
          "qualification":obj.get("qualification","unspecified"),
          "parameter_status":obj.get("parameter_status","unspecified")})
    return {"library":"INCFAB_CFET_RESEARCH_LIB","device_count":len(items),
      "format":"eda_neutral_summary","devices":items}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");p.add_argument("--output",default="device_library_summary.json");a=p.parse_args()
    Path(a.output).write_text(json.dumps(export(a.root),indent=2),encoding="utf-8")
if __name__=="__main__":main()
