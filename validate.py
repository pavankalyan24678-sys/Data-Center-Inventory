import json
from pathlib import Path

def validate(inv):
    issues = []
    used = {}
    serials = set()
    endpoints = set()
    for dev in inv["devices"]:
        if dev["serial"] in serials:
            issues.append("Duplicate serial: " + dev["serial"])
        serials.add(dev["serial"])
        for unit in range(dev["start_u"], dev["start_u"] + dev["height_u"]):
            if unit < 1 or unit > inv["rack_units"]:
                issues.append("Out of range rack unit: " + str(unit))
            if unit in used:
                issues.append(f"Rack U{unit} collision: {used[unit]} vs {dev['id']}")
            used[unit] = dev["id"]
        for port in dev.get("ports", []):
            endpoints.add(f"{dev['id']}:{port}")
    for cable in inv.get("cables", []):
        for side in ("from", "to"):
            if cable[side] not in endpoints:
                issues.append("Unknown endpoint: " + cable[side])
    return issues

if __name__ == "__main__":
    data = json.loads((Path(__file__).parent / "inventory.json").read_text())
    issues = validate(data)
    print("Validation PASS: no issues" if not issues else "\n".join(issues))
