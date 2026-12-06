"""POST HOC (written after seeing score.json and score_ring.json): shape of the numbering-sensitive networks.
Run from the repo root: python org_frontier/studies/flag_beyond_family/posthoc.py [--write]"""
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
A = json.loads((HERE / "results" / "results.json").read_text())["flags"]
B = json.loads((HERE / "results" / "results_ring.json").read_text())["flags"]
out = {}
for kind in ("rand3", "rand4"):
    fs = [f for f in A if f["kind"] == kind]
    s = [f for f in fs if f["flag"]["sensitive"]]
    out[kind] = dict(sensitive=len(s), counts=sorted(f["flag"]["binds_count"] for f in s), total=fs[0]["flag"]["total"],
                     all_counts_even=all(f["flag"]["binds_count"] % 2 == 0 for f in s),
                     never_bind=sum(1 for f in fs if f["flag"]["binds_count"] == 0),
                     always_bind=sum(1 for f in fs if f["flag"]["binds_count"] == f["flag"]["total"]),
                     tied_state_networks=sum(1 for f in fs if f["tied_states"] > 0),
                     sensitive_phi_some=sorted(round(f["phi_some"], 4) for f in s))
s = [f for f in B if f["flag"]["sensitive"]]
out["ring"] = dict(sensitive=len(s), counts=[f["flag"]["binds_count"] for f in s], h_ids=[f["id"] for f in s],
                   total=B[0]["flag"]["total"], phi_some=[round(f["phi_some"], 4) for f in s],
                   binders_phi_some=Counter(round(f["phi_some"], 4) for f in B if f["phi_some"] > 1e-9).most_common())
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
