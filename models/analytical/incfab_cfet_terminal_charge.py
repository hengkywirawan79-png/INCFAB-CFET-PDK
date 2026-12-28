"""Four-terminal N/P charge vectors and numerical capacitance matrices."""
from models.analytical.incfab_cfet_compact import terminal_charges
TERMINALS=("g","d","s","b")
def terminal_charge_vector(params,device,bias):
    if device not in ("n","p"): raise ValueError("device must be n or p")
    if device=="n":
        q=terminal_charges(params,bias["g"]-bias["s"],bias["d"]-bias["s"],0.0,0.0)["n"]
    else:
        q=terminal_charges(params,0.0,0.0,bias["g"]-bias["s"],bias["d"]-bias["s"])["p"]
    return [q["qg_c"],q["qd_c"],q["qs_c"],q["qb_c"]]
def capacitance_matrix(params,device,bias,step_v=1e-5):
    if step_v<=0: raise ValueError("step_v must be positive")
    base={k:float(bias[k]) for k in TERMINALS}; matrix=[]
    for term in TERMINALS:
        plus,minus=dict(base),dict(base); plus[term]+=step_v; minus[term]-=step_v
        qp=terminal_charge_vector(params,device,plus); qm=terminal_charge_vector(params,device,minus)
        matrix.append([(a-b)/(2*step_v) for a,b in zip(qp,qm)])
    # Columns above are perturbation vectors; transpose to C[row charge][column voltage].
    return [list(row) for row in zip(*matrix)]
def charge_conservation_report(matrix):
    if len(matrix)!=4 or any(len(r)!=4 for r in matrix): raise ValueError("expected 4x4 capacitance matrix")
    rows=[sum(r) for r in matrix]; cols=[sum(matrix[i][j] for i in range(4)) for j in range(4)]
    return {"max_row_sum_f":max(map(abs,rows)),"max_column_sum_f":max(map(abs,cols))}
