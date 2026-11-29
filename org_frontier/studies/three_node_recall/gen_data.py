"""Generates per-network data for random 3-node networks: everything PyPhi reports after its walk, plus all 22 cut scores (for the full-search label).
Used for the TRAINING set (seed 20261206, 4,000 networks) and, after freezing, the TEST set (laws.TEST_SEED). Run from the repo root:
  python org_frontier/studies/three_node_recall/gen_data.py --seed 20261206 --count 4000 --out org_frontier/studies/three_node_recall/results/train.json [--jobs 7]
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from importlib.metadata import version  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, sia_minimization_key, system_partitions  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
N = 3


def make_cases(seed, count):
    rng = np.random.default_rng(seed)
    out = []
    for i in range(count):
        tpm = rng.uniform(0.02, 0.98, size=(2 ** N, N))
        state = tuple(int(v) for v in rng.integers(0, 2, size=N))
        out.append(dict(i=i, tpm=tpm.round(6).tolist(), state=state))
    return out


def run_case(case):
    net = pyphi.Network(np.array(case["tpm"]), cm=np.ones((N, N), dtype=int), node_labels=("n0", "n1", "n2"))
    sub = pyphi.Subsystem(net, tuple(case["state"]), tuple(range(N)))
    st = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, system_state=st)
    keys, ok = [], []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        r = evaluate_partition(part, sub, st)
        keys.append(sia_minimization_key(r))
        ok.append(bool(r))
    stop = next((j for j, o in enumerate(ok) if not o), None)
    out = dict(i=case["i"], state="".join(map(str, case["state"])), n_cuts=len(keys), stop=stop, phi=float(sia.phi), ii_c=float(st.cause.intrinsic_information), ii_e=float(st.effect.intrinsic_information),
               cut_scores=[float(k[0]) for k in keys])
    part = getattr(sia, "partition", None)
    if part is None or not hasattr(part, "cut_matrix"):
        return dict(out, valid=False)
    best = min(keys)
    cm = np.array(part.cut_matrix(N)).astype(int)
    out.update(valid=True, pyphi_score=float(sia.normalized_phi), full_score=float(best[0]), disagree=bool(best < sia_minimization_key(sia)),
               cut_matrix="".join(str(v) for v in cm.flatten()), n_reported=int(cm.sum()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--count", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cases = make_cases(a.seed, a.count)
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_case, cases, chunksize=8))
    else:
        rows = [run_case(c) for c in cases]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(dict(pyphi=version("pyphi"), seed=a.seed, rows=rows), separators=(",", ":")))
    print(len(rows), sum(r.get("valid", False) for r in rows))


if __name__ == "__main__":
    main()
