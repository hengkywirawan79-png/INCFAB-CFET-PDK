"""Minimal model-card validator; checks required fields and basic ranges."""
import json
import sys

def validate(card):
    errors = []
    for key in ("model_id", "model_version", "polarity", "geometry", "electrical", "temperature"):
        if key not in card:
            errors.append("missing top-level field: " + key)
    if errors:
        return errors
    if card["polarity"] not in ("n", "p", "complementary"):
        errors.append("invalid polarity")
    for key in ("gate_length_m", "nanosheet_width_m", "nanosheet_thickness_m"):
        if card["geometry"].get(key, 0) <= 0:
            errors.append("geometry." + key + " must be positive")
    if card["geometry"].get("stack_count", 0) < 1:
        errors.append("geometry.stack_count must be >= 1")
    for key in ("mobility_m2_vs", "cox_f_m2"):
        if card["electrical"].get(key, 0) <= 0:
            errors.append("electrical." + key + " must be positive")
    t = card["temperature"]
    if not (0 < t.get("minimum_k", 0) <= t.get("nominal_k", 0) <= t.get("maximum_k", 0)):
        errors.append("temperature must satisfy 0 < min <= nominal <= max")
    return errors

def main(path):
    with open(path, encoding="utf-8") as f:
        card = json.load(f)
    errors = validate(card)
    if errors:
        print("\n".join(errors))
        return 1
    print("Model card structure OK (not schema-engine or physics validation).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
