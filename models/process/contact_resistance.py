"""Specific-contact-resistivity to lumped contact resistance conversion."""
import math
def contact_resistance_ohm(specific_contact_resistivity_ohm_cm2, area_nm2,
                           spreading_resistance_ohm=0.0):
    if specific_contact_resistivity_ohm_cm2<=0 or area_nm2<=0 or spreading_resistance_ohm<0:
        raise ValueError("contact resistivity and area must be positive; spreading resistance nonnegative")
    area_cm2=area_nm2*1e-14
    return specific_contact_resistivity_ohm_cm2/area_cm2+spreading_resistance_ohm
def contact_chain_resistance(contacts, vias, r_contact_ohm, r_via_ohm):
    if min(contacts,vias)<0 or min(r_contact_ohm,r_via_ohm)<0:
        raise ValueError("counts and resistances must be nonnegative")
    return contacts*r_contact_ohm+vias*r_via_ohm
