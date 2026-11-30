"""Write predictions.json for people_cause_s2. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_s2 import laws

HERE = Path(__file__).parent
BAR = laws.BAR
rows = []
for m, k, p10, p01, q10, q01 in laws.cells():
    rows.append(
        dict(
            m=m, k=k, p10=p10, p01=p01, q10=q10, q01=q01,
            pred=laws.predict(m, k, p10, p01, q10, q01, laws.S),
            known=laws.predict_known(m, p10, p01, q10, q01, laws.S) if k == m else None,
        )
    )
c1_ok = all(
    abs(r["pred"] - r["known"]) <= BAR for r in rows if r["k"] == r["m"]
)
payload = dict(
    bars=dict(c1_formula=BAR, h1_k_ge_2=BAR, h2_k1_miss=BAR),
    c1_formula_holds=c1_ok,
    n=len(rows),
)
HERE.joinpath("predictions.json").write_text(json.dumps(payload, indent=1) + "\n")
print(json.dumps(payload, indent=1))
