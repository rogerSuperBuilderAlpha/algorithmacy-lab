"""Score the addendum (H8-H12) from results/results_ring.json. Run from the repo root:
python org_frontier/studies/flag_beyond_family/score_ring.py [--write]"""
import json, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
R = json.loads((HERE / "results" / "results_ring.json").read_text())
EPS = 1e-9
dirs = defaultdict(dict)
for d in R["directs"]:
    dirs[d["k"]][d["perm"]] = d["phi_default"]
fl = R["flags"]
app = [f for f in fl if not f["effect_ties"]]
chk = vm = pm = 0
for f in app:
    for pi, dphi in dirs.get(f["k"], {}).items():
        chk += 1
        vm += (dphi > EPS) == (f["flag_phi"][pi] > EPS)
        pm += abs(dphi - f["flag_phi"][pi]) <= 1e-6
sens = [f for f in app if f["flag"]["sensitive"]]
counts = sorted(f["flag"]["binds_count"] for f in sens)
out = dict(
    networks=len(fl), applicable=len(app),
    bind_some=sum(1 for f in app if f["phi_some"] > EPS),
    sensitive=len(sens), picked=len(R["relay_direct_picked"]),
    checks=chk, verdict_match=vm, phi_match=pm,
    t_flag=R["t_flag"], t_direct=R["t_direct"],
    sensitive_binds_counts=counts,
    sensitive_counts_all_even=all(c % 2 == 0 for c in counts),
    never_bind_default=sum(1 for f in app if f["flag"]["binds_count"] == 0),
    always_bind_default=sum(1 for f in app if f["flag"]["binds_count"] == f["flag"]["total"]),
    picked_sensitive=sum(1 for k in R["relay_direct_picked"] if any(f["k"] == k and f["flag"]["sensitive"] for f in app)),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score_ring.json").write_text(json.dumps(out, indent=1))
