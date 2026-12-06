"""Write predictions.json for people_cause_s2_k1. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_s2_k1 import laws

HERE = Path(__file__).parent
BAR = laws.BAR
c1_ok = all(
    abs(laws.predict_s1_flip(m, p10, p01, q10, q01) - laws.predict_s1(m, p10, p01, q10, q01))
    <= BAR
    for p10, p01, q10, q01 in laws.SETTINGS
    for m in laws.MS
)
payload = dict(
    bars=dict(c1_formula=BAR, h1_match=BAR, h2_old_miss=BAR),
    c1_formula_holds=c1_ok,
    n=len(laws.cells()),
)
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
