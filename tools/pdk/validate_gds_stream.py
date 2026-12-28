"""CLI wrapper around the basic GDSII record-framing inspector."""
import argparse,json
from pathlib import Path
from models.layout.gdsii_inspect import inspect_gds

def main():
    p=argparse.ArgumentParser();p.add_argument("gds");a=p.parse_args()
    result=inspect_gds(Path(a.gds).read_bytes());print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["valid_record_framing"] else 1)
if __name__=="__main__":main()
