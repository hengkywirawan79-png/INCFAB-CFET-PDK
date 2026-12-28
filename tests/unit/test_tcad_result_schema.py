import json
from pathlib import Path

def test_result_schema_has_required_provenance_and_metrics():
    schema=json.loads(Path("models/tcad/result_schema.json").read_text(encoding="utf-8"))
    assert {"run_id","tool","tool_version","input_commit","status","bias","metrics"} <= set(schema["required"])
    assert schema["properties"]["status"]["enum"] == ["not_run","converged","not_converged","failed"]
