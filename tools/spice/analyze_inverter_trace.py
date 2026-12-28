"""Analyze normalized INCFAB inverter transient CSV data; does not run SPICE."""
import argparse
import csv
import json
import math
from pathlib import Path

REQUIRED = {"time_s", "vin_v", "vout_v", "ivdd_a"}

def load_trace(path):
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError("CSV columns required: " + ",".join(sorted(REQUIRED)))
        rows = [{key: float(row[key]) for key in REQUIRED} for row in reader]
    if len(rows) < 3:
        raise ValueError("at least three samples are required")
    if any(not all(math.isfinite(v) for v in row.values()) for row in rows):
        raise ValueError("trace contains non-finite values")
    if any(b["time_s"] <= a["time_s"] for a, b in zip(rows, rows[1:])):
        raise ValueError("time_s must be strictly increasing")
    return rows

def crossing_time(rows, key, level):
    hits = []
    for a, b in zip(rows, rows[1:]):
        va, vb = a[key], b[key]
        if (va - level) * (vb - level) <= 0 and va != vb:
            f = (level - va) / (vb - va)
            hits.append(a["time_s"] + f * (b["time_s"] - a["time_s"]))
    return hits

def analyze(rows, vdd):
    low = min(r["vout_v"] for r in rows)
    high = max(r["vout_v"] for r in rows)
    if high <= low:
        raise ValueError("output has no measurable voltage swing")
    midpoint = (low + high) / 2.0
    crossings = crossing_time(rows, "vout_v", midpoint)
    energy = sum(0.5 * (abs(vdd*a["ivdd_a"]) + abs(vdd*b["ivdd_a"])) *
                 (b["time_s"] - a["time_s"]) for a, b in zip(rows, rows[1:]))
    duration = rows[-1]["time_s"] - rows[0]["time_s"]
    return {
        "samples": len(rows), "output_low_v": low, "output_high_v": high,
        "output_swing_v": high-low, "midpoint_v": midpoint,
        "midpoint_crossing_times_s": crossings,
        "average_absolute_supply_power_w": energy/duration,
        "integrated_absolute_supply_energy_j": energy,
        "warning": "Behavioral-surrogate metrics; not silicon or foundry characterization."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace_csv", type=Path)
    parser.add_argument("--vdd", type=float, default=0.8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(analyze(load_trace(args.trace_csv), args.vdd), indent=2)
    if args.output:
        args.output.write_text(result + "\n", encoding="utf-8")
    print(result)

if __name__ == "__main__":
    main()
