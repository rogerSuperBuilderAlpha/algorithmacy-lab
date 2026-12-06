"""Generates fresh random networks (n = 3 or 4) with PyPhi's walk output and all cut scores. Run from the repo root:
  python org_frontier/studies/stop_position_matters/gen.py --n 3 --seed 20261208 --count 3000 --out <path> [--jobs 7]
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, sia_minimization_key, system_partitions  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def make_cases(n, seed, count):
    rng = np.random.default_rng(seed)
    out = []
    for i in range(count):
        tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
        state = tuple(int(v) for v in rng.integers(0, 2, size=n))
        out.append(dict(n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return out


def run_case(case):
    n = case["n"]
    net = pyphi.Network(np.array(case["tpm"]), cm=np.ones((n, n), dtype=int), node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, tuple(case["state"]), tuple(range(n)))
    st = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, system_state=st)
    keys, ok = [], []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        r = evaluate_partition(part, sub, st)
        keys.append(sia_minimization_key(r))
        ok.append(bool(r))
    stop = next((j for j, o in enumerate(ok) if not o), None)
    out = dict(n=n, i=case["i"], state="".join(map(str, case["state"])), n_cuts=len(keys), stop=stop, phi=float(sia.phi), cut_scores=[round(float(k[0]), 12) for k in keys])
    part = getattr(sia, "partition", None)
    if part is None or not hasattr(part, "cut_matrix"):
        return dict(out, valid=False)
    best = min(keys)
    cm = np.array(part.cut_matrix(n)).astype(int)
    out.update(valid=True, pyphi_score=float(sia.normalized_phi), full_score=float(best[0]), disagree=bool(best < sia_minimization_key(sia)), cut_matrix="".join(str(v) for v in cm.flatten()), n_reported=int(cm.sum()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--count", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cases = make_cases(a.n, a.seed, a.count)
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_case, cases, chunksize=4))
    else:
        rows = [run_case(c) for c in cases]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(dict(pyphi=version("pyphi"), n=a.n, seed=a.seed, rows=rows), separators=(",", ":")))
    print(len(rows), sum(r.get("valid", False) for r in rows))


if __name__ == "__main__":
    main()
