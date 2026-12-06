"""Write predictions.json for people_cause_mid. Run from the repo root."""
import json
from pathlib import Path

HERE = Path(__file__).parent
HERE.joinpath("predictions.json").write_text(
    json.dumps({"bars": {"c1_formula": 1e-9, "h1_free": 1e-9, "h2_positive": 1e-9}}, indent=1) + "\n"
)
print("wrote", HERE / "predictions.json")
