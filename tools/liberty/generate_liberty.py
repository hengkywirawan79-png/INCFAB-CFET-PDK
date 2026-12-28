#!/usr/bin/env python3
"""Generate a conservative Liberty skeleton from INCFAB cell JSON.

Only structural/function metadata is emitted by default. Timing tables are
emitted only when explicitly supplied as characterized numeric data.
"""
import argparse
import json
from pathlib import Path

def q(value):
    return '"' + str(value).replace('\\', '\\\\').replace('"', '\\"') + '"'

def scalar(name, value, indent=4):
    pad = " " * indent
    if isinstance(value, bool):
        value = "true" if value else "false"
    elif isinstance(value, (int, float)):
        value = str(value)
    else:
        value = q(value)
    return f"{pad}{name} : {value};"

def pin_block(pin):
    lines = ["    pin (" + q(pin["name"]) + ") {"]
    lines.append(scalar("direction", pin["direction"], 8))
    if pin.get("function") is not None:
        lines.append(scalar("function", pin["function"], 8))
    if pin.get("capacitance") is not None:
        lines.append(scalar("capacitance", pin["capacitance"], 8))
    lines.append("    }")
    return lines

def timing_block(arc):
    lines = ["        timing () {"]
    lines.append(scalar("related_pin", arc["related_pin"], 12))
    lines.append(scalar("timing_type", arc["timing_type"], 12))
    if arc.get("timing_sense"):
        lines.append(scalar("timing_sense", arc["timing_sense"], 12))
    # Tables are accepted only as explicit characterized evidence.
    for key in ("cell_rise", "cell_fall", "rise_transition", "fall_transition"):
        table = arc.get(key)
        if table:
            lines.append(f"            {key} (template_1) {{")
            lines.append(scalar("index_1", ", ".join(map(str, table["index_1"])), 16))
            if table.get("index_2"):
                lines.append(scalar("index_2", ", ".join(map(str, table["index_2"])), 16))
            rows = ", ".join('"' + ", ".join(map(str, row)) + '"' for row in table["values"])
            lines.append(scalar("values", rows, 16))
            lines.append("            }")
    lines.append("        }")
    return lines

def generate(data):
    lib = data["library"]
    lines = [f"library ({q(lib['name'])}) {{",
             scalar("technology", lib.get("technology", "cmos"), 4),
             scalar("delay_model", lib.get("delay_model", "table_lookup"), 4)]
    for key in ("time_unit", "voltage_unit", "current_unit", "pulling_resistance_unit",
                "capacitive_load_unit"):
        if key in lib:
            val = lib[key]
            if isinstance(val, list):
                lines.append("    " + key + " (" + ", ".join(map(str, val)) + ");")
            else:
                lines.append(scalar(key, val, 4))
    if "nom_voltage" in lib:
        lines.append(scalar("nom_voltage", lib["nom_voltage"], 4))
    if "nom_temperature" in lib:
        lines.append(scalar("nom_temperature", lib["nom_temperature"], 4))
    if "operating_conditions" in lib:
        oc = lib["operating_conditions"]
        lines.append(f"    operating_conditions ({q(oc['name'])}) {{")
        for k in ("process", "voltage", "temperature"):
            if k in oc: lines.append(scalar(k, oc[k], 8))
        lines.append("    }")
        lines.append(scalar("default_operating_conditions", oc["name"], 4))
    lines.append("    lu_table_template (template_1) {")
    lines.append(scalar("variable_1", "input_net_transition", 8))
    lines.append(scalar("index_1", ", ".join(map(str, lib.get("slew_axis", [0.01, 0.1, 1.0]))), 8))
    lines.append("    }")
    for cell in data["cells"]:
        lines.append(f"    cell ({q(cell['name'])}) {{")
        lines.append(scalar("area", cell.get("area", 0.0), 8))
        for k in ("dont_use", "is_macro_cell"):
            if k in cell: lines.append(scalar(k, cell[k], 8))
        for pin in cell.get("pins", []):
            lines.extend(pin_block(pin))
        seq = cell.get("ff")
        if seq:
            lines.append(f"        ff ({q(seq['next_state'])}, {q(seq['clocked_on'])}) {{")
            if seq.get("clear"): lines.append(scalar("clear", seq["clear"], 12))
            if seq.get("preset"): lines.append(scalar("preset", seq["preset"], 12))
            lines.append("        }")
        for arc in cell.get("timing", []):
            lines.extend(timing_block(arc))
        lines.append("    }")
    lines.append("}")
    return "\n".join(lines) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    args = ap.parse_args()
    data = json.loads(args.input.read_text())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(generate(data))
if __name__ == "__main__":
    main()
