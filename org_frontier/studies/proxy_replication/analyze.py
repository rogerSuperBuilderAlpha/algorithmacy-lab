"""Score the proxy-replication predictions (H1-H7) from results/*.csv and print every number used.

Run from the repo root: python org_frontier/studies/proxy_replication/analyze.py
Writes results/summary.txt.
"""
import csv, os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import numpy as np
from foundations.proxy_audit.analyze import _spearman, _auc

R = os.path.join(os.path.dirname(__file__), "results")
KEYS = ["total_correlation", "stochastic_interaction", "lz_complexity", "mean_abs_corr", "n_edges"]
SEEDS = [1, 2, 3, 4, 5]

def load(setting, seed):
    p = os.path.join(R, f"{setting}_seed{seed}.csv")
    if not os.path.exists(p):
        return None
    rows = list(csv.DictReader(open(p)))
    return {k: np.array([float(r[k]) for r in rows]) for k in ["noise", "phi_mean", "phi_max"] + KEYS}

out = []
def say(s=""):
    print(s); out.append(s)

D = {(s, k): load(s, k) for s in ["S0", "S1"] for k in SEEDS}
say("setting seed n_networks n_phi>0 | rho_TC(mean) rho_TC(max) | AUC: " + " ".join(k[:8] for k in KEYS) + " | best_AUC_proxy")
res = {}
for (s, k), d in D.items():
    if d is None:
        continue
    pos = d["phi_mean"] > 1e-6
    rho = _spearman(d["total_correlation"], d["phi_mean"])
    rhomax = _spearman(d["total_correlation"], d["phi_max"])
    aucs = {p: _auc(d[p], pos) for p in KEYS}
    best = max(aucs, key=aucs.get)
    res[(s, k)] = (rho, rhomax, aucs, best)
    say(f"{s} {k} {len(pos)} {int(pos.sum())} | {rho:+.3f} {rhomax:+.3f} | " + " ".join(f"{aucs[p]:.3f}" for p in KEYS) + f" | {best}")

def have(s, ks): return all((s, k) in res for k in ks)
say("")
if have("S0", [1]):
    r = res[("S0", 1)]
    say(f"H1 seed1 S0: rho_TC={r[0]:+.3f} (published -0.355), edge AUC={r[2]['n_edges']:.3f} (published 0.638)")
if have("S0", [2, 3, 4, 5]):
    v = [res[("S0", k)][0] for k in [2, 3, 4, 5]]
    say(f"H2 new seeds S0 rho_TC: {[round(x,3) for x in v]} mean {np.mean(v):+.3f} all negative: {all(x<0 for x in v)}")
if have("S1", SEEDS):
    v = [res[("S1", k)][0] for k in SEEDS]
    say(f"H3 S1 (DIRECTED_BI) rho_TC: {[round(x,3) for x in v]} all negative: {all(x<0 for x in v)}")
if have("S0", SEEDS):
    v = [res[("S0", k)][1] for k in SEEDS]
    say(f"H4 S0 phi_max rho_TC: {[round(x,3) for x in v]} all negative: {all(x<0 for x in v)}")
    nb = sum(res[("S0", k)][3] == "n_edges" for k in SEEDS)
    say(f"H5 edge count has best detection AUC on {nb} of 5 seeds (S0); best proxy per seed: {[res[('S0', k)][3] for k in SEEDS]}")
    P = {key: np.concatenate([D[("S0", k)][key] for k in SEEDS]) for key in ["noise", "phi_mean"] + KEYS}
    pos = P["phi_mean"] > 1e-6
    say(f"H6 pooled S0 n={len(pos)}, Phi>0 n={int(pos.sum())}: rho_TC among Phi>0 = {_spearman(P['total_correlation'][pos], P['phi_mean'][pos]):+.3f}; all networks = {_spearman(P['total_correlation'], P['phi_mean']):+.3f}")
    st = {nz: _spearman(P["total_correlation"][P["noise"] == nz], P["phi_mean"][P["noise"] == nz]) for nz in [0.0, 0.05, 0.2]}
    say("H7 pooled S0 rho_TC by noise level: " + ", ".join(f"{nz}: {v:+.3f}" for nz, v in st.items()) + f"; all negative: {all(v<0 for v in st.values())}")
    # extra, descriptive: share of Phi>0 by noise level
    say("   share with Phi>0 by noise: " + ", ".join(f"{nz}: {float((P['phi_mean'][P['noise']==nz]>1e-6).mean()):.3f}" for nz in [0.0, 0.05, 0.2]))
    say("   mean TC by noise: " + ", ".join(f"{nz}: {float(P['total_correlation'][P['noise']==nz].mean()):.3f}" for nz in [0.0, 0.05, 0.2]))
    say("   pooled rho for all proxies (S0): " + ", ".join(f"{k[:10]} {_spearman(P[k], P['phi_mean']):+.3f}" for k in KEYS))
open(os.path.join(R, "summary.txt"), "w").write("\n".join(out) + "\n")
