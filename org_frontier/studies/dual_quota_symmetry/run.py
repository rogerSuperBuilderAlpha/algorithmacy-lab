"""Is "quota q and quota W - q + 1 give the same whole Phi" a bit-flip symmetry? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/dual_quota_symmetry/run.py --quick   # CI: OR3 and AND3 whole Phi at eta = 0.25, eps = 0.43, seconds
  python org_frontier/studies/dual_quota_symmetry/run.py --write   # full run
"""
import argparse
import json
import os
import random
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "9b667aed2cc4a07ac4677e772f139ccf68014034"
POINTS = ((0.25, 0.43), (0.15, 0.30))
FAMILY = [((1, 1, 1), "w111"), ((2, 1, 1), "w211"), ((3, 1, 1), "w311"), ((2, 2, 1), "w221"), ((1, 1, 1, 1), "w1111"), ((2, 1, 1, 1), "w2111")]
SEED = 20261128
TOL_PHI, TOL_TPM = 1e-9, 1e-12


def tpm_of(table, n, eta, eps, onesided=False):
    t = input_tpm(table, n, eta)
    if onesided:
        t[:, 1:] = t[:, 1:] * (1 - eps)  # party copies S; an S = 1 is lost with probability eps, an S = 0 never flips
    else:
        t[:, 1:] = t[:, 1:] * (1 - eps) + (1 - t[:, 1:]) * eps
    return t


def dual_table(table, n):
    m = 2 ** n - 1
    return tuple(1 - table[m ^ x] for x in range(2 ** n))


def conj(t):
    m = t.shape[0] - 1
    return 1 - t[[m ^ s for s in range(t.shape[0])]]


def whole_of(tpm, n):
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best = None
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
        best = v if best is None or v > best else best
    return best


def _job(a):
    table, n, eta, eps, one = a
    return whole_of(tpm_of(table, n, eta, eps, one), n)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for name, q in (("OR3", 1), ("AND3", 3)):
            print(f"{name} eta=0.25 eps=0.43 whole={_job((table_of((1, 1, 1), q), 3, 0.25, 0.43, False)):.6f}")
        return
    m3 = table_of((1, 1, 1), 2)
    same = float(np.abs(tpm_of(m3, 3, 0.25, 0.43) - noisy_tpm((1, 1, 1), 2, 0.25, 0.43)).max())
    c_whole = _job((m3, 3, 0.25, 0.43, False))
    print(f"control: table-built vs noisy_tpm max diff {same:.2e}; MAJ3 P1 whole {c_whole:.6f} (stored 0.025077)")
    if same > 1e-15 or abs(c_whole - 0.025077) > 1e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    # rules and jobs
    rules = []  # (key, weights, q, W, n, table)
    for w, key in FAMILY:
        W = sum(w)
        for q in range(1, W + 1):
            rules.append((f"{key} q={q}", w, q, W, len(w), table_of(w, q)))
    jobs = {}
    def need(table, n, pt, one=False):
        jobs.setdefault((table, n, pt[0], pt[1], one), None)
    for _, w, q, W, n, tb in rules:
        for pt in POINTS:
            need(tb, n, pt)
    rng = random.Random(SEED)
    rand_tables = []
    while len(rand_tables) < 12:
        tb = tuple(rng.randint(0, 1) for _ in range(8))
        if tb != dual_table(tb, 3) and len(set(tb)) > 1 and tb not in rand_tables:
            rand_tables.append(tb)
    for tb in rand_tables:
        for pt in POINTS:
            need(tb, 3, pt)
            need(dual_table(tb, 3), 3, pt)
    one_cases = [(( (1, 1, 1), 1), ((1, 1, 1), 3)), (((2, 1, 1), 2), ((2, 1, 1), 3))]
    for (a, b) in one_cases:
        for (w, q) in (a, b):
            need(table_of(w, q), 3, POINTS[0], True)
    keys = list(jobs)
    with Pool(8) as pool:
        vals = pool.map(_job, keys)
    jobs = dict(zip(keys, vals))
    def phi(table, n, pt, one=False):
        return jobs[(table, n, pt[0], pt[1], one)]
    S = {}
    # H1
    bad1, tot1, worst = [], 0, 0.0
    for key, w, q, W, n, tb in rules:
        qd = W - q + 1
        for pt in POINTS:
            tot1 += 1
            t_ok = table_of(w, qd) == dual_table(tb, n)
            diff = float(np.abs(tpm_of(table_of(w, qd), n, *pt) - conj(tpm_of(tb, n, *pt))).max())
            worst = max(worst, diff)
            if not t_ok or diff > TOL_TPM:
                bad1.append((key, pt, t_ok, diff))
    S["H1"] = (not bad1, f"{tot1 - len(bad1)} of {tot1} (rule, quota, point) cases; largest table difference {worst:.2e}" + ("" if not bad1 else f"; failures {bad1[:3]}"))
    # H2
    pairs, bad2, worst2 = 0, [], 0.0
    for w, key in FAMILY:
        W, n = sum(w), len(w)
        for q in range(1, W + 1):
            qd = W - q + 1
            if q < qd:
                for pt in POINTS:
                    pairs += 1
                    a, b = phi(table_of(w, q), n, pt), phi(table_of(w, qd), n, pt)
                    worst2 = max(worst2, abs(a - b))
                    if abs(a - b) > TOL_PHI:
                        bad2.append((key, q, qd, pt, a, b))
    S["H2"] = (not bad2, f"{pairs - len(bad2)} of {pairs} dual pairs equal; largest difference {worst2:.2e}" + ("" if not bad2 else f"; first failures {bad2[:3]}"))
    # H3
    bad3, worst3 = [], 0.0
    for tb in rand_tables:
        for pt in POINTS:
            a, b = phi(tb, 3, pt), phi(dual_table(tb, 3), 3, pt)
            worst3 = max(worst3, abs(a - b))
            if abs(a - b) > TOL_PHI:
                bad3.append((tb, pt, a, b))
    S["H3"] = (not bad3, f"{24 - len(bad3)} of 24 (table, point) cases equal; largest difference {worst3:.2e}" + ("" if not bad3 else f"; first failures {bad3[:3]}"))
    # H4
    d4 = []
    for (a, b) in one_cases:
        pa = phi(table_of(*a[:1], a[1]), 3, POINTS[0], True)
        pb = phi(table_of(*b[:1], b[1]), 3, POINTS[0], True)
        d4.append((a, b, pa, pb, abs(pa - pb)))
    S["H4"] = (all(x[4] > 1e-6 for x in d4), "; ".join(f"{x[0]} vs {x[1]}: {x[2]:.6f} vs {x[3]:.6f}, difference {x[4]:.2e}" for x in d4))
    # H5
    tabs = {}
    for key, w, q, W, n, tb in rules:
        tabs.setdefault((n, tb), key)
    vs = sorted(phi(tb, n, POINTS[0]) for (n, tb) in tabs)
    clusters = 1 + sum(1 for i in range(1, len(vs)) if vs[i] - vs[i - 1] > 1e-6)
    S["H5"] = (clusters >= 10, f"{len(tabs)} distinct truth tables, {clusters} distinct whole-Phi values at P1 (to 1e-6)")
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(table_vs_noisy_tpm=same, maj3_p1=c_whole),
               random_tables=[list(t) for t in rand_tables],
               phi=[dict(table=list(k[0]), n=k[1], eta=k[2], eps=k[3], onesided=k[4], whole=v) for k, v in jobs.items()],
               rules=[dict(key=r[0], weights=list(r[1]), q=r[2], W=r[3], table=list(r[5])) for r in rules])
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in res["scores"].items():
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
