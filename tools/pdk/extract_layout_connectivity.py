"""Create a connectivity graph from explicit labels; no LVS inference is attempted."""
import argparse,json
from pathlib import Path
def extract(layout):
    terminals=[{"name":n,"net":n} for n in layout.get("independent_gate_nets",[])]
    terminals += [{"name":"D_N","net":"D_N"},{"name":"S_N","net":"S_N"},{"name":"D_P","net":"D_P"},{"name":"S_P","net":"S_P"}]
    return {"cell":layout["cell"],"terminals":terminals,
      "connectivity_method":"explicit_logical_terminal_labels",
      "warning":"No polygon overlap, via stack, conductor continuity or extracted LVS equivalence is computed."}
def main():
    a=argparse.ArgumentParser();a.add_argument("layout_json");a.add_argument("--output",default="cfet_connectivity.json");x=a.parse_args()
    o=extract(json.loads(Path(x.layout_json).read_text()));Path(x.output).write_text(json.dumps(o,indent=2))
if __name__=="__main__":main()
