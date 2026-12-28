"""Check PDK library manifest references and device terminal consistency."""
import argparse,json
from pathlib import Path
def validate(root):
    root=Path(root);errors=[]
    def read(rel):
        try:return json.loads((root/rel).read_text(encoding="utf-8"))
        except Exception as e:errors.append(f"{rel}: {e}");return {}
    m=read("pdk/library/library_manifest.json")
    for group in ("cells","symbols","devices"):
        for item in m.get(group,[]):
            key="definition" if group=="cells" else ("terminal_map" if group=="symbols" else "definition")
            if key in item and not (root/item[key]).is_file():errors.append("missing "+item[key])
    devs=[read("pdk/devices/nfet_nanosheet.json"),read("pdk/devices/pfet_nanosheet.json"),read("pdk/devices/cfet_complementary_stack.json")]
    for d in devs:
        if d and len(d.get("terminal_order",[]))!=len(set(d.get("terminal_order",[]))):errors.append("duplicate terminal in "+d.get("device_id","unknown"))
    return {"ok":not errors,"errors":errors,"cells":len(m.get("cells",[])),"symbols":len(m.get("symbols",[])),"devices":len(m.get("devices",[])),"qualification":"manifest_reference_checks_only"}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");a=p.parse_args();r=validate(a.root);print(json.dumps(r,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
