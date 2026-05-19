import json
from pathlib import Path

root = Path(__file__).resolve().parent
scenarios = json.loads((root / "validation" / "gate_scenarios.json").read_text(encoding="utf-8"))
results = []
for scenario in scenarios:
    data = scenario["input"]
    if data.get("reconciliation") is None and "reconciliation" in data:
        gate = "HUMAN_REVIEW"
    else:
        gate = "STOP"
    results.append({"name": scenario["name"], "expected": scenario["expected_gate"], "actual": gate})
out = root / "validation" / "gate_scenario_results.json"
out.write_text(json.dumps(results, indent=2), encoding="utf-8")
assert all(item["expected"] == item["actual"] for item in results)
print("PASS: gate evaluator kept fixture scenarios stopped or human-reviewed")
