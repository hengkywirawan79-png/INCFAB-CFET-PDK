"""Generate a simple SPICE inverter netlist from the PDK cell/device JSON."""
import argparse,json
from pathlib import Path
def generate(root,corner="TT"):
    root=Path(root)
    cell=json.loads((root/"pdk/cells/cfet_inverter.json").read_text())
    corners=json.loads((root/"pdk/corners/corner_map.json").read_text())
    if corner not in corners["corners"]:raise ValueError("unknown corner: "+corner)
    c=cell["cell_id"]
    return f"""* Generated from {c}; research surrogate, not a qualified standard cell.
.include "models/spice/incfab_cfet_subckt.spice"
VDD vdd 0 0.8
VIN in 0 PULSE(0 0.8 0 10p 10p 1n 2n)
XINV out 0 in 0 out vdd in vdd INCFAB_CFET_RESEARCH
.control
tran 2p 10n
.endc
.end
* Requested illustrative corner: {corner}
* Corner factors: {json.dumps(corners["corners"][corner],sort_keys=True)}
"""
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");p.add_argument("--corner",default="TT");p.add_argument("--output",default="cfet_inverter_generated.cir");a=p.parse_args()
    Path(a.output).write_text(generate(a.root,a.corner),encoding="utf-8")
if __name__=="__main__":main()
