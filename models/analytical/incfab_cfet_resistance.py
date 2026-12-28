"""Series contact/via resistance network; parameters must be extracted."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ContactNetwork:
    n_contact_ohm: float
    p_contact_ohm: float
    shared_via_ohm: float = 0.0
    n_access_ohm: float = 0.0
    p_access_ohm: float = 0.0

    def validate(self):
        if min(self.n_contact_ohm, self.p_contact_ohm, self.shared_via_ohm,
               self.n_access_ohm, self.p_access_ohm) < 0:
            raise ValueError("Resistance values cannot be negative")

def branch_resistances(network: ContactNetwork):
    network.validate()
    return {
        "n_total_ohm": network.n_contact_ohm + network.n_access_ohm + network.shared_via_ohm,
        "p_total_ohm": network.p_contact_ohm + network.p_access_ohm + network.shared_via_ohm,
    }

def voltage_drop_v(current_a, resistance_ohm):
    if resistance_ohm < 0:
        raise ValueError("Resistance cannot be negative")
    return current_a * resistance_ohm
