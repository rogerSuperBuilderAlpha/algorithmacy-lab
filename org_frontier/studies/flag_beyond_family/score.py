"""Score hypotheses.md from results/results.json. Run from the repo root: python org_frontier/studies/flag_beyond_family/score.py"""
import itertools, json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
R = json.loads((HERE / "results" / "results.json").read_text())
EPS = 1e-9
flags = {f["k"]: f for f in R["flags"]}
dirs = defaultdict(dict)
for d in R["directs"]:
    dirs[d["k"]][d["perm"]] = d["phi_default"]
out = {}
for kind in ["form", "rand3", "rand4", "relay"]:
    fs = [f for f in R["flags"] if f["kind"] == kind]
    app = [f for f in fs if not f["effect_ties"]]
    chk = vmatch = pmatch = 0
    for f in app:
        for pi, dphi in dirs.get(f["k"], {}).items():
            chk += 1
            vmatch += (dphi > EPS) == (f["flag_phi"][pi] > EPS)
            pmatch += abs(dphi - f["flag_phi"][pi]) <= 1e-6
    out[kind] = dict(networks=len(fs), effect_tie_networks=len(fs) - len(app),
                     sensitive=sum(1 for f in app if f["flag"]["sensitive"]),
                     binders_some=sum(1 for f in app if f["phi_some"] > EPS),
                     networks_with_tied_states=sum(1 for f in app if f["tied_states"] > 0),
                     checks=chk, verdict_match=vmatch, phi_match=pmatch)
out["t_flag"], out["t_direct"] = R["t_flag"], R["t_direct"]
out["relay_direct_picked"] = len(R["relay_direct_picked"])
(HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
