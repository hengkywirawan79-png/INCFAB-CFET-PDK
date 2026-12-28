"""Generate CSV-like DC sweep rows for manual compact-model regression."""
from models.analytical.incfab_cfet_compact import CompactParams, evaluate

def rows():
    p = CompactParams()
    for vg in [i/20 for i in range(0, 21)]:
        r = evaluate(p, vg, 0.5, -vg, -0.5)
        yield (vg, r["i_n_a"], r["i_p_a"])

if __name__ == "__main__":
    print("vg_v,idn_a,idp_a")
    for row in rows():
        print(",".join(f"{x:.9e}" for x in row))
