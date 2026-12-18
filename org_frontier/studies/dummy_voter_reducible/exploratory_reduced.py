"""Exploratory (post hoc, after H5 was scored): in the dummy systems where the minimum without the short circuit is negative,
is it the Phi of the reduced table (dummies deleted) at the same eta and state?"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.dummy_voter_reducible import study as S
A, B, C, D = S.sets()
res = json.load(open(Path(__file__).parent / "results" / "results.json"))
byname = {d["name"]: d for d in A + B}
out = []
for r in res["H5"]:
    d = byname[r["name"]]
    n, t = d["n"], tuple(d["table"])
    keep = [i for i in range(n) if i not in S.dummies(t, n)]
    m = len(keep)
    red = tuple(t[sum(1 << keep[j] for j in range(m) if (y >> j) & 1)] for y in range(2 ** m))
    rr = S.cached(f"E1_{r['name']}_{r['eta']}", lambda: S.sia_record(S.net_for(red, m, r["eta"]), (0,) * (m + 1), m)) if m >= 1 else None
    out.append(dict(name=r["name"], eta=r["eta"], phi_no_circuit=r["phi"], reduced_voters=m, phi_reduced=None if rr is None else rr["phi"]))
    print(out[-1], flush=True)
neg = [o for o in out if o["phi_no_circuit"] < -S.TOL]
print("negative without circuit:", len(neg), "of", len(out), "; equal to reduced Phi within 1e-9:", sum(1 for o in neg if o["phi_reduced"] is not None and abs(o["phi_reduced"] - o["phi_no_circuit"]) < 1e-9))
zero = [o for o in out if abs(o["phi_no_circuit"]) <= S.TOL]
print("zero without circuit:", len(zero), "; reduced Phi >= 0 in all of them:", all(o["phi_reduced"] is None or o["phi_reduced"] >= -S.TOL for o in zero))
json.dump(out, open(Path(__file__).parent / "results" / "exploratory_reduced.json", "w"), indent=1)
