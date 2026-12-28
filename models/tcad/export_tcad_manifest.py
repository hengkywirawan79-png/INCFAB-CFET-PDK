"""Export a neutral CFET region manifest; no proprietary deck generation."""
import argparse
import json
from pathlib import Path
from cfet_structure_generator import build_region_manifest

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("geometry_json")
    parser.add_argument("output_json")
    parser.add_argument("--materials")
    args=parser.parse_args()
    geometry=json.loads(Path(args.geometry_json).read_text(encoding="utf-8"))
    materials=json.loads(Path(args.materials).read_text(encoding="utf-8")) if args.materials else {}
    manifest=build_region_manifest(geometry,materials)
    Path(args.output_json).write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
