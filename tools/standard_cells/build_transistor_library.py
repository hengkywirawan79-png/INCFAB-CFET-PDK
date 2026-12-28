#!/usr/bin/env python3
"""Emit an experimental CFET standard-cell SPICE hierarchy from cell topology metadata."""
import argparse,json
from pathlib import Path

def _chain_nodes(prefix,n):
    return ["VSS"]+[f"{prefix}{i}" for i in range(1,n)]+["Y"]

def emit_nand(n):
    pins=[chr(65+i) for i in range(n)]
    out=[f".subckt INCFAB_NAND{n} {' '.join(pins)} Y VDD VSS"]
    nodes=_chain_nodes("N",n)
    for i,pin in enumerate(pins):
        # N branch is series; P branch is parallel.
        out.append(f"XCF{i+1} {nodes[i+1]} {nodes[i]} {pin} VSS Y VDD {pin} VDD INCFAB_CFET_RESEARCH")
    out.append(f".ends INCFAB_NAND{n}")
    return "\n".join(out)

def emit_nor(n):
    pins=[chr(65+i) for i in range(n)]
    out=[f".subckt INCFAB_NOR{n} {' '.join(pins)} Y VDD VSS"]
    pnodes=["VDD"]+[f"P{i}" for i in range(1,n)]+["Y"]
    for i,pin in enumerate(pins):
        # N branch is parallel; P branch is series.
        out.append(f"XCF{i+1} Y VSS {pin} VSS {pnodes[i+1]} {pnodes[i]} {pin} VDD INCFAB_CFET_RESEARCH")
    out.append(f".ends INCFAB_NOR{n}")
    return "\n".join(out)

def emit_library():
    out=["* INCFAB Batch 53 experimental transistor-topology library.",
         "* Uses paired N/P reduced-order CFET behavioral surrogate.",
         "* Not calibrated compact models, physical transistor sizing, or signoff.",
         '.include "models/spice/incfab_cfet_subckt.spice"',
         '.include "models/spice/incfab_logic_primitives.spice"',
         '.include "models/spice/incfab_sequential_cells.spice"',
         ""]
    out += [".subckt INCFAB_INV A Y VDD VSS",
            "XCF Y VSS A VSS Y VDD A VDD INCFAB_CFET_RESEARCH",
            ".ends INCFAB_INV",""]
    for n in (2,3,4):
        out += [emit_nand(n),"",emit_nor(n),""]
    out += [
      ".subckt INCFAB_BUF A Y VDD VSS",
      "XI1 A N1 VDD VSS INCFAB_INV","XI2 N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_BUF","",
      ".subckt INCFAB_AND2 A B Y VDD VSS",
      "XN A B N1 VDD VSS INCFAB_NAND2","XI N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_AND2","",
      ".subckt INCFAB_AND3 A B C Y VDD VSS",
      "XN A B C N1 VDD VSS INCFAB_NAND3","XI N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_AND3","",
      ".subckt INCFAB_OR2 A B Y VDD VSS",
      "XN A B N1 VDD VSS INCFAB_NOR2","XI N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_OR2","",
      ".subckt INCFAB_OR3 A B C Y VDD VSS",
      "XN A B C N1 VDD VSS INCFAB_NOR3","XI N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_OR3","",
      ".subckt INCFAB_XOR2 A B Y VDD VSS",
      "XN1 A B N1 VDD VSS INCFAB_NAND2","XN2 A N1 N2 VDD VSS INCFAB_NAND2",
      "XN3 B N1 N3 VDD VSS INCFAB_NAND2","XN4 N2 N3 Y VDD VSS INCFAB_NAND2",
      ".ends INCFAB_XOR2","",
      ".subckt INCFAB_XNOR2 A B Y VDD VSS",
      "XX A B N1 VDD VSS INCFAB_XOR2","XI N1 Y VDD VSS INCFAB_INV",
      ".ends INCFAB_XNOR2","",
      ".subckt INCFAB_MUX2 A B S Y VDD VSS",
      "XI S SB VDD VSS INCFAB_INV","XA A SB N1 VDD VSS INCFAB_AND2",
      "XB B S N2 VDD VSS INCFAB_AND2","XO N1 N2 Y VDD VSS INCFAB_OR2",
      ".ends INCFAB_MUX2","",
      ".subckt INCFAB_HA A B SUM COUT VDD VSS",
      "XX A B SUM VDD VSS INCFAB_XOR2","XA A B COUT VDD VSS INCFAB_AND2",
      ".ends INCFAB_HA","",
      ".subckt INCFAB_FA A B CI SUM CO VDD VSS",
      "XX1 A B N1 VDD VSS INCFAB_XOR2","XX2 N1 CI SUM VDD VSS INCFAB_XOR2",
      "XA A B N2 VDD VSS INCFAB_AND2","XA2 N1 CI N3 VDD VSS INCFAB_AND2",
      "XO N2 N3 CO VDD VSS INCFAB_OR2",
      ".ends INCFAB_FA","",
      "* Sequential wrappers are inherited from Batch 44 and are not newly validated.",
      ".ends_placeholder"
    ]
    out=[line for line in out if line!=".ends_placeholder"]
    return "\n".join(out)+"\n"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("architecture",type=Path)
    p.add_argument("--spice",type=Path,required=True)
    p.add_argument("--audit",type=Path,required=True)
    a=p.parse_args()
    data=json.loads(a.architecture.read_text())
    names=[c["name"] for c in data["cells"]]
    report={"cell_count":len(names),"duplicate_names":sorted({n for n in names if names.count(n)>1}),
            "spice_library_generated":True,"model":"reduced_order_behavioral_surrogate",
            "simulation_performed":False,"physical_signoff":False,
            "deferred_cells":["DFFS_X1","DFFRS_X1"],
            "note":"Topology and hierarchy generation only; not calibrated device physics."}
    a.spice.parent.mkdir(parents=True,exist_ok=True);a.audit.parent.mkdir(parents=True,exist_ok=True)
    a.spice.write_text(emit_library());a.audit.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
