"""Write predictions.json for people_cause_s2_off_k2. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_s2_off_k2 import laws

HERE = Path(__file__).parent
BAR = laws.BAR
payload = dict(
    bars=dict(c1_formula=BAR, h1_match=BAR, h2_old_miss=BAR),
    n=len(laws.cells()),
    n_c1=len(laws.cells()),
    n_h1=len(laws.cells()),
    n_h2=len(laws.cells()),
)
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
