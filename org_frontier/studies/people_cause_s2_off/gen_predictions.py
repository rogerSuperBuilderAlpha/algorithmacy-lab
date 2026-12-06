"""Write predictions.json for people_cause_s2_off. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_s2_off import laws

HERE = Path(__file__).parent
BAR = laws.BAR
n_c1 = n_free = n_pos = 0
for m, k, p10, p01, q10, q01 in laws.cells():
    if k == 1:
        n_c1 += 1
    elif laws.is_free(k):
        n_free += 1
    else:
        n_pos += 1
payload = dict(
    bars=dict(c1_formula=BAR, h1_free=BAR, h2_positive=BAR),
    n=len(laws.cells()),
    n_c1=n_c1,
    n_free=n_free,
    n_positive=n_pos,
)
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
