"""Stop position and disagreement: the pre-registered test (hypotheses.md, predictions.json) on fresh 3- and 4-node random networks.

Run from the repo root: python org_frontier/studies/stop_position_matters/run.py [--quick] [--write] [--jobs N] [--from-results]
"""
import argparse
import json
import math
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from org_frontier.studies.disagreement_predictor_v2 import laws as v2  # noqa: E402
from org_frontier.studies.stop_position_matters import gen, laws  # noqa: E402

HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
MOD = PRED["models"]


def kcount(r):
    return sum(1 for c in r["cut_scores"] if c <= 0)


def acc_ll(pr, y):
    pr = np.clip(np.asarray(pr, float), 1e-12, 1 - 1e-12)
    y = np.asarray(y, bool)
    return float(((pr > 0.5) == y).mean()), float(-np.mean(np.where(y, np.log(pr), np.log(1 - pr))))


def v2_acc(rows, cols):
    X = np.array([v2.features(r["stop"], r["n_cuts"], r["n_reported"], r["n"], r["pyphi_score"]) for r in rows])
    y = np.array([r["disagree"] for r in rows], bool)
    return X, y, X, cols


def v2_pred(X):
    return (v2.INTERCEPT + X @ np.asarray(v2.COEF)) > 0


def analyze(rows3, rows4):
    sc = {}
    allrows = rows3 + rows4
    valid = [r for r in allrows if r["valid"]]
    stopped = [r for r in valid if r["stop"] is not None]
    nostop = [r for r in valid if r["stop"] is None]
    s3, s4 = laws.scored(rows3), laws.scored(rows4)
    sc["counts"] = dict(n3=len(rows3), n4=len(rows4), invalid=len(allrows) - len(valid), stopped3=sum(1 for r in rows3 if r["valid"] and r["stop"] is not None), stopped4=sum(1 for r in rows4 if r["valid"] and r["stop"] is not None),
                        scored3=len(s3), scored4=len(s4), disagree3=sum(r["disagree"] for r in s3), disagree4=sum(r["disagree"] for r in s4))
    # H0
    bad = 0
    pos2mat, mat2pos = {}, {}
    conflict = 0
    for r in stopped:
        cs = r["cut_scores"]
        first = next(i for i, c in enumerate(cs) if c <= 0)
        if first != r["stop"] or abs(cs[r["stop"]] - r["pyphi_score"]) > 1e-9:
            bad += 1
        a = pos2mat.setdefault((r["n"], r["stop"]), r["cut_matrix"])
        b = mat2pos.setdefault((r["n"], r["cut_matrix"]), r["stop"])
        conflict += int(a != r["cut_matrix"] or b != r["stop"])
    sc["H0"] = dict(stopped=len(stopped), stop_not_first_nonpositive_or_score_mismatch=bad, position_matrix_conflicts=conflict)
    # H1
    k1 = {n: [r for r in s if kcount(r) == 1] for n, s in ((3, s3), (4, s4))}
    sc["H1"] = {f"n{n}": dict(k1_networks=len(v), k1_disagree=sum(r["disagree"] for r in v)) for n, v in k1.items()}
    # H2
    h2 = {}
    for n, s, ma, mb in ((3, s3, "A3", "B3"), (4, s4, "A4", "B4")):
        y = np.array([r["disagree"] for r in s], bool)
        Xb = np.array([laws.feat_b(r) for r in s])
        a_acc, a_ll = acc_ll([laws.lin_prob(MOD[ma], x) for x in Xb], y)
        b_acc, b_ll = acc_ll([laws.lin_prob(MOD[mb], x) for x in Xb], y)
        h2[f"n{n}"] = dict(n=len(s), A_acc=a_acc, B_acc=b_acc, gain_points=100 * (b_acc - a_acc), A_logloss=a_ll, B_logloss=b_ll, logloss_gain=a_ll - b_ll)
    sc["H2"] = h2
    # H3 / C2 / C3 on pooled scored, frozen v2
    sp = s3 + s4
    X = np.array([v2.features(r["stop"], r["n_cuts"], r["n_reported"], r["n"], r["pyphi_score"]) for r in sp])
    y = np.array([r["disagree"] for r in sp], bool)
    base = float((v2_pred(X) == y).mean())
    rng = np.random.default_rng(laws.PERM_SEED)

    def perm_drop(cols_groups):
        accs = []
        for _ in range(laws.N_PERM):
            Xp = X.copy()
            idx = rng.permutation(len(X))
            for c in cols_groups:
                Xp[:, c] = X[idx, c]
            accs.append(float((v2_pred(Xp) == y).mean()))
        return 100 * (base - float(np.mean(accs)))

    d1, d4, dj, dscore = perm_drop([0]), perm_drop([3]), perm_drop([0, 3]), perm_drop([2])
    sc["H3"] = dict(n=len(sp), v2_acc=base, corr_x1_x4=float(np.corrcoef(X[:, 0], X[:, 3])[0, 1]), drop_x1_points=d1, drop_x4_points=d4, drop_joint_points=dj, joint_minus_larger_single=dj - max(d1, d4))
    sc["C2"] = dict(drop_score_points=dscore, min_bar=BARS["C2_score_drop_min"])
    strata = {}
    for i, r in enumerate(sp):
        strata.setdefault((r["n"], r["stop"]), []).append(i)
    Xs = X.copy()
    for idxs in strata.values():
        p = rng.permutation(idxs)
        Xs[idxs, 0], Xs[idxs, 3] = X[p, 0], X[p, 3]
    sc["C3"] = dict(abs_difference=abs(float((v2_pred(Xs) == y).mean()) - base))
    sc["C1"] = dict(ok=sum(1 for r in nostop if not r["disagree"]), of=len(nostop))
    # H4
    bins = {"1-2": (1, 2), "3-4": (3, 4), "5-8": (5, 8)}
    shares = {}
    for nm, (lo, hi) in bins.items():
        b = [r for r in s3 if lo <= r["stop"] <= hi]
        shares[nm] = dict(n=len(b), k1_share=float(np.mean([kcount(r) == 1 for r in b])) if b else None, disagree_rate=float(np.mean([r["disagree"] for r in b])) if b else None)
    b0 = [r for r in s3 if r["stop"] == 0]
    b9 = [r for r in s3 if r["stop"] >= 9]
    shares["0"] = dict(n=len(b0), k1_share=float(np.mean([kcount(r) == 1 for r in b0])) if b0 else None, disagree_rate=float(np.mean([r["disagree"] for r in b0])) if b0 else None)
    shares["9+"] = dict(n=len(b9), k1_share=float(np.mean([kcount(r) == 1 for r in b9])) if b9 else None, disagree_rate=float(np.mean([r["disagree"] for r in b9])) if b9 else None)
    sc["H4"] = dict(bins=shares, bar_12_max=BARS["H4_k1_share_bin_1_2_max"], bar_58_min=BARS["H4_k1_share_bin_5_8_min"])
    # H5
    y3 = np.array([r["disagree"] for r in s3], bool)
    y4 = np.array([r["disagree"] for r in s4], bool)
    o3 = float(np.mean([(kcount(r) >= 2) == r["disagree"] for r in s3]))
    o4 = float(np.mean([(kcount(r) >= 2) == r["disagree"] for r in s4]))
    sc["H5"] = dict(oracle3=o3, B3=h2["n3"]["B_acc"], diff3_points=100 * (o3 - h2["n3"]["B_acc"]), oracle4=o4, A4=h2["n4"]["A_acc"], over_A4_points=100 * (o4 - h2["n4"]["A_acc"]))
    # H6
    h6 = {}
    for K in (1, 2, 3, 4):
        st = [r["stop"] for r in s3 if kcount(r) == K]
        pred = (22 - K) / (K + 1)
        h6[str(K)] = dict(n=len(st), mean_stop=float(np.mean(st)) if st else None, predicted_uniform=pred, ratio=float(np.mean(st)) / pred if st else None)
    sc["H6"] = dict(per_k=h6, ratio_max=BARS["H6_ratio_max"])
    # H7
    Xc = np.array([laws.feat_c(r) for r in s3])
    c_acc, c_ll = acc_ll([laws.lin_prob(MOD["C3"], x) for x in Xc], y3)
    sc["H7"] = dict(C3_acc=c_acc, B3_acc=h2["n3"]["B_acc"], diff_points=100 * (c_acc - h2["n3"]["B_acc"]), bar_points=BARS["H7_c3_vs_b3_points"])
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--from-results", action="store_true")
    a = ap.parse_args()
    c3 = gen.make_cases(3, laws.SEEDS["test3"], laws.COUNTS["test3"])
    c4 = gen.make_cases(4, laws.SEEDS["test4"], laws.COUNTS["test4"])
    if a.quick:
        for c in (c3[1], c4[1]):
            r = gen.run_case(c)
            print(f"n={r['n']} i={r['i']} stop_position={r['stop']} K={kcount(r)} disagree={r.get('disagree')}")
        return
    if a.from_results:
        d = json.loads((HERE / "results" / "results.json").read_text())
        rows3, rows4 = d["rows3"], d["rows4"]
    else:
        if a.jobs > 1:
            from concurrent.futures import ProcessPoolExecutor
            with ProcessPoolExecutor(a.jobs) as ex:
                rows3 = list(ex.map(gen.run_case, c3, chunksize=8))
                rows4 = list(ex.map(gen.run_case, c4, chunksize=2))
        else:
            rows3 = [gen.run_case(c) for c in c3]
            rows4 = [gen.run_case(c) for c in c4]
        if a.write:
            (HERE / "results").mkdir(exist_ok=True)
            (HERE / "results" / "rows_checkpoint.json").write_text(json.dumps(dict(rows3=rows3, rows4=rows4), separators=(",", ":")))
    sc = analyze(rows3, rows4)
    print(json.dumps(sc, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, rows3=rows3, rows4=rows4), separators=(",", ":")))
        (HERE / "results" / "rows_checkpoint.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
