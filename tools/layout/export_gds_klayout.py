# Run with: klayout -b -r tools/layout/export_gds_klayout.py
# Input/output are configured through environment variables in a wrapper,
# or edit the paths below for a local experiment.
import json
import pya

INPUT = "build/layout/INCFAB_CFET_RESEARCH_LAYOUT.json"
OUTPUT = "build/gds/INCFAB_CFET_RESEARCH.gds"
LAYER_MAP = {
    "ACTIVE_N": (1, 0), "ACTIVE_P": (2, 0), "POLY": (3, 0),
    "M1": (10, 0), "M2": (11, 0)
}
data=json.load(open(INPUT, encoding="utf-8"))
layout=pya.Layout()
layout.dbu=0.001
for cell_data in data["cells"]:
    cell=layout.create_cell(cell_data["name"])
    for shape in cell_data["shapes"]:
        layer_info=LAYER_MAP[shape["layer"]]
        li=layout.layer(*layer_info)
        x1,y1,x2,y2=shape["rect"]
        scale=1.0/layout.dbu
        box=pya.Box(round(x1*scale),round(y1*scale),
                    round(x2*scale),round(y2*scale))
        cell.shapes(li).insert(box)
import os
os.makedirs(os.path.dirname(OUTPUT),exist_ok=True)
layout.write(OUTPUT)
print("Wrote illustrative GDS:",OUTPUT)
