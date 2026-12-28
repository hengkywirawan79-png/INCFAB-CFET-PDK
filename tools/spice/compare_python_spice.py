"""Compare CSV traces with columns bias_v,current_a; does not run a simulator."""
import argparse,csv,math
def read_trace(path):
    with open(path,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    if not rows: raise ValueError("trace is empty: "+path)
    return [(float(r["bias_v"]),float(r["current_a"])) for r in rows]
def compare(reference,candidate):
    if len(reference)!=len(candidate): raise ValueError("trace lengths differ")
    errors=[]
    for (xr,yr),(xc,yc) in zip(reference,candidate):
        if not math.isclose(xr,xc,rel_tol=1e-8,abs_tol=1e-12): raise ValueError("bias grids differ")
        errors.append(abs(yr-yc))
    peak=max((abs(y) for _,y in reference),default=0.0)
    return {"points":len(errors),"max_abs_current_error_a":max(errors,default=0.0),
      "rms_current_error_a":math.sqrt(sum(e*e for e in errors)/max(len(errors),1)),
      "max_relative_to_reference_peak":max(errors,default=0.0)/max(peak,1e-30)}
def main():
    p=argparse.ArgumentParser(); p.add_argument("reference_csv"); p.add_argument("candidate_csv"); a=p.parse_args()
    print(compare(read_trace(a.reference_csv),read_trace(a.candidate_csv)))
if __name__=="__main__": main()
