"""Generate explicitly illustrative corner variants from a nominal card."""
from copy import deepcopy

# Research perturbations only; replace with foundry statistical distributions.
DEFAULT_CORNER_FACTORS = {
    "TT": {"vth": 1.00, "mobility": 1.00, "cox": 1.00},
    "SS": {"vth": 1.05, "mobility": 0.85, "cox": 0.98},
    "FF": {"vth": 0.95, "mobility": 1.15, "cox": 1.02},
    "SF": {"vth": 1.03, "mobility": 0.95, "cox": 1.00},
    "FS": {"vth": 0.97, "mobility": 1.05, "cox": 1.00}
}

def apply_corner(card, corner, factors=None):
    if corner not in DEFAULT_CORNER_FACTORS:
        raise ValueError("corner must be TT, SS, FF, SF, or FS")
    out = deepcopy(card)
    f = (factors or DEFAULT_CORNER_FACTORS)[corner]
    e = out["electrical"]
    e["vth_v"] *= f["vth"]
    e["mobility_m2_vs"] *= f["mobility"]
    e["cox_f_m2"] *= f["cox"]
    out["process_corner"] = corner
    out.setdefault("provenance", {})["corner_method"] = "illustrative deterministic factors; not foundry data"
    return out
