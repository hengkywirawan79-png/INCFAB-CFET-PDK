"""Generate and inspect a conceptual GDSII stream from layout JSON."""
import argparse,json
from pathlib import Path
from models.layout.gdsii_writer import write_gds
from models.layout.gdsii_inspect import inspect_gds
def inspect(layout):
    lm={k:tuple(v) for k,v in layout["layer_map"].items()}
    data=write_gds(layout["cell"],layout["rectangles"],lm)
    result=inspect_gds(data)
    result.update({"byte_count":len(data),"layer_count":len(lm),"mask_ready":False})
    return result
def main():
    a=argparse.ArgumentParser();a.add_argument("layout_json");x=a.parse_args()
    r=inspect(json.loads(Path(x.layout_json).read_text()));print(json.dumps(r,indent=2));raise SystemExit(0 if r["valid_record_framing"] else 1)
if __name__=="__main__":main()
