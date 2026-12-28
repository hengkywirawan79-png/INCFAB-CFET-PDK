"""Run core compact-model smoke checks without third-party dependencies."""
from models.analytical.incfab_cfet_compact import CompactParams, evaluate, terminal_charges
from models.analytical.incfab_cfet_charge_tools import conservation_residuals, project_conservative_matrix

def run():
    p = CompactParams()
    operating_points = [(0.2,0.1), (0.5,0.5), (0.8,0.8), (1.0,0.5)]
    rows = []
    for vg, vd in operating_points:
        result = evaluate(p, vg, vd, -vg, -vd)
        q = terminal_charges(p, vg, vd, -vg, -vd)
        rows.append({"vgn_v":vg, "vdn_v":vd, **result,
                     "n_charge_sum_c":sum(q["n"].values()),
                     "p_charge_sum_c":sum(q["p"].values())})
    raw = [[2.0,-1.0,0.0],[-1.0,2.0,-1.0],[0.0,-1.0,2.0]]
    projected = project_conservative_matrix(raw)
    residuals = conservation_residuals(projected)
    return {"operating_points":rows, "projected_matrix_residuals":residuals}

if __name__ == "__main__":
    result = run()
    for row in result["operating_points"]:
        print(row)
    print("matrix_residuals:", result["projected_matrix_residuals"])
