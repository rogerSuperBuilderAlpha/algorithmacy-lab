"""Re-run the foundations proxy audit on a given seed under a given PyPhi setting.

Usage (from the repo root): python org_frontier/studies/proxy_replication/audit.py S0|S1 SEED [PER_CELL]
  S0 = PyPhi defaults (SYSTEM_PARTITION_TYPE SET_UNI/BI); S1 = SYSTEM_PARTITION_TYPE DIRECTED_BI.
The random-number sequence is identical to `python -m foundations.proxy_audit.run PER_CELL SEED`, so S0 seed 1
reproduces the published audit exactly and S1 evaluates the very same networks and trajectories under other cuts.
Writes results/<setting>_seed<SEED>.csv.
"""
import csv, os, sys, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import numpy as np
import pyphi
from foundations.proxy_audit import networks, proxies, exact_phi

SETTING, SEED = sys.argv[1], int(sys.argv[2])
PER_CELL = int(sys.argv[3]) if len(sys.argv) > 3 else 15
if SETTING == "S1":
    pyphi.config.SYSTEM_PARTITION_TYPE = "DIRECTED_BI"
elif SETTING != "S0":
    raise SystemExit("setting must be S0 or S1")
KEYS = ["total_correlation", "stochastic_interaction", "lz_complexity", "mean_abs_corr", "n_edges"]

rng = np.random.default_rng(SEED)
ensemble = list(networks.generate_ensemble([3, 4], PER_CELL, rng))
out = os.path.join(os.path.dirname(__file__), "results", f"{SETTING}_seed{SEED}.csv")
t0 = time.time()
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["idx", "n", "density", "noise", "phi_mean", "phi_max", "n_states_evaluated"] + KEYS)
    w.writeheader()
    for idx, (tpm, cm, meta) in enumerate(ensemble):
        res = exact_phi.evaluate_network(tpm, cm, meta["n"], rng)
        px = proxies.all_proxies(tpm, cm, meta["n"], res["trajectory"])
        w.writerow({"idx": idx, "n": meta["n"], "density": meta["density"], "noise": meta["noise"],
                    "phi_mean": res["phi_mean"], "phi_max": res["phi_max"],
                    "n_states_evaluated": res["n_states_evaluated"], **px})
        f.flush()
print(f"{SETTING} seed {SEED}: {len(ensemble)} networks in {time.time()-t0:.0f}s -> {out}")
