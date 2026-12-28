"""Simple electron-affinity band-edge alignment bookkeeping."""
def band_edges_ev(electron_affinity_ev, bandgap_ev, reference_ev=0.0):
    if electron_affinity_ev<=0 or bandgap_ev<=0:
        raise ValueError("electron affinity and bandgap must be positive")
    ec=float(reference_ev)-float(electron_affinity_ev)
    ev=ec-float(bandgap_ev)
    return {"conduction_band_ev":ec,"valence_band_ev":ev,"bandgap_ev":float(bandgap_ev)}

def band_offsets_ev(material_a, material_b):
    return {"delta_ec_ev":material_b["conduction_band_ev"]-material_a["conduction_band_ev"],
            "delta_ev_ev":material_b["valence_band_ev"]-material_a["valence_band_ev"]}
