"""Write predictions.json for people_cause_s3_off. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_s3_off import laws

HERE = Path(__file__).parent
BAR = laws.BAR
n_c1 = n_free = n_k3 = n_k2 = 0
for m, k, p10, p01, q10, q01 in laws.cells():
    if k == 1:
        n_c1 += 1
    elif laws.is_free(k):
        n_free += 1
    elif k == 3:
        n_k3 += 1
    elif k == 2:
        n_k2 += 1
payload = dict(
    bars=dict(c1_formula=BAR, h1_free=BAR, h2_k3=BAR, h3_k2=BAR),
    n=len(laws.cells()),
    n_c1=n_c1,
    n_free=n_free,
    n_h2=n_k3,
    n_h3=n_k2,
)
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
