"""Write predictions.json for mixed_effect_any_quota. Run from the repo root."""
import json
from pathlib import Path

HERE = Path(__file__).parent
HERE.joinpath("predictions.json").write_text(
    json.dumps(
        {
            "bars": {
                "c1_pieces": 1e-9,
                "c2_formula": 1e-9,
                "h1_add": 1e-9,
            }
        },
        indent=1,
    )
    + "\n"
)
print("wrote", HERE / "predictions.json")
