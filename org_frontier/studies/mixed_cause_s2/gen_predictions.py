"""Write predictions.json for mixed_cause_s2. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.mixed_cause_s2 import laws

HERE = Path(__file__).parent
payload = dict(bars=dict(h1_additivity=laws.BAR), n=len(laws.cells()))
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
