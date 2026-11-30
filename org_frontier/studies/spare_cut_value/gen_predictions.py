"""Regenerate predictions.json from laws.py (no PyPhi)."""
import json
from pathlib import Path
from org_frontier.studies.spare_cut_value import laws

HERE = Path(__file__).parent
pred = dict(bars=dict(phi_tol=1e-6, cut_tol=1e-6, twin_tol=1e-6), predictions=laws.predictions())
(HERE / "predictions.json").write_text(json.dumps(pred, indent=2) + "\n")
print("wrote", HERE / "predictions.json")
