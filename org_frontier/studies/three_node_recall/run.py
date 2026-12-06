"""Three-node recall test (pre-registered in hypotheses.md / predictions.json): M0 (v2), M1 (refit, threshold 0.4), M2 (longer feature list) on 2,500 fresh random 3-node networks.

Run from the repo root: python org_frontier/studies/three_node_recall/run.py [--quick] [--write] [--jobs N] [--from-results]
--from-results redoes the analysis from the stored rows in results/results.json (numpy only).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from org_frontier.studies.three_node_recall import gen_data, laws  # noqa: E402

HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def m(p, y):
    p, y = np.asarray(p, bool), np.asarray(y, bool)
    tp = int((p & y).sum())
    return dict(acc=float((p == y).mean()), correct=int((p == y).sum()), recall=tp / int(y.sum()), caught=tp, precision=tp / max(1, int(p.sum())), predicted=int(p.sum()), disagree=int(y.sum()), n=len(y))


def perm_acc(pred, y, n, seed):
    rng = np.random.default_rng(seed)
    yy = rng.permuted(np.tile(y, (n, 1)), axis=1)
    return (pred[None, :] == yy).mean(1)


def analyze(rows):
    sc = {}
    valid = [r for r in rows if r["valid"]]
    nostop = [r for r in valid if r["stop"] is None]
    s = laws.scored(rows)
    sc["counts"] = dict(networks=len(rows), invalid=len(rows) - len(valid), not_stopped=len(nostop), stopped=len(valid) - len(nostop), scored=len(s), stopped_not_scored=len(valid) - len(nostop) - len(s))
    sc["C1"] = dict(ok=sum(1 for r in nostop if not r["disagree"]), of=len(nostop))
    y = np.array([r["disagree"] for r in s], bool)
    p0 = np.array([laws.m0_predict(r) for r in s], bool)
    mod = PRED["models"]
    Xe = np.array([laws.ext_features(r) for r in s])
    p1 = np.array([laws.lin_predict(mod["M1"], x) > laws.THRESH for x in Xe], bool)
    p2 = np.array([laws.lin_predict(mod["M2"], x) > laws.THRESH for x in Xe], bool)
    M0, M1, M2 = m(p0, y), m(p1, y), m(p2, y)
    sc["models"] = dict(M0=M0, M1=M1, M2=M2, always_disagree=m(np.ones(len(y), bool), y))
    sc["H1"] = dict(recall=M1["recall"], precision=M1["precision"], recall_bar=BARS["H1_recall"], precision_bar=BARS["H1_precision"])
    sc["H2"] = dict(m1_recall=M1["recall"], m0_recall=M0["recall"], margin_points=100 * (M1["recall"] - M0["recall"]), bar_points=BARS["H2_recall_margin_points"])
    sc["H3"] = dict(m1_acc=M1["acc"], m0_acc=M0["acc"], cost_points=100 * (M0["acc"] - M1["acc"]), max_points=BARS["H3_accuracy_cost_max_points"])
    sc["H4"] = dict(m2_acc=M2["acc"], m1_acc=M1["acc"], diff_points=100 * (M2["acc"] - M1["acc"]), max_points=BARS["H4_m2_vs_m1_accuracy_max_points"])
    sc["H5"] = dict(m0_recall=M0["recall"], max=BARS["H5_m0_recall_max"])
    rng = np.random.default_rng(laws.PERM_SEED)
    k = int(p1.sum())
    reach = 0
    rec_draws = []
    pos = np.where(y)[0]
    for _ in range(laws.N_PERM):
        idx = rng.choice(len(y), size=k, replace=False)
        rc = np.isin(pos, idx).sum() / len(pos)
        rec_draws.append(rc)
        reach += int(rc >= M1["recall"] - 1e-12)
    null = perm_acc(p1, y, laws.N_PERM, laws.PERM_SEED + 1)
    sc["H6"] = dict(random_matched_reach_recall=reach, n=laws.N_PERM, random_recall_mean=float(np.mean(rec_draws)), random_recall_max=float(np.max(rec_draws)), perms_at_least_acc=int((null >= M1["acc"] - 1e-12).sum()), perm_acc_mean=float(null.mean()), perm_acc_max=float(null.max()), max_bar=BARS["H6_max_perms_at_least"])
    null0 = perm_acc(p0, y, laws.N_PERM, laws.PERM_SEED + 2)
    sc["C2"] = dict(m0_acc=M0["acc"], perms_at_least=int((null0 >= M0["acc"] - 1e-12).sum()), max_bar=BARS["C2_m0_max_perms_at_least"])
    rng = np.random.default_rng(laws.PLACEBO_SEED)
    rej = 0
    for j in range(laws.N_PLACEBO):
        yp = rng.permutation(y)
        a = float((p1 == yp).mean())
        nl = perm_acc(p1, yp, 2000, 200000 + j)
        rej += int((nl >= a - 1e-12).mean() <= 0.05)
    sc["C3"] = dict(rejections=rej, of=laws.N_PLACEBO, min_bar=BARS["C3_placebo_rejections_min"], max_bar=BARS["C3_placebo_rejections_max"])
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--from-results", action="store_true")
    a = ap.parse_args()
    cases = gen_data.make_cases(laws.TEST_SEED, laws.TEST_COUNT)
    if a.quick:
        for c in (cases[1], cases[2]):
            r = gen_data.run_case(c)
            print(f"3-node i={r['i']} stop_position={r['stop']} disagree={r.get('disagree')} m0={laws.m0_predict(r) if r.get('valid') and r['stop'] is not None and r['pyphi_score'] < 0 else None}")
        return
    if a.from_results:
        rows = json.loads((HERE / "results" / "results.json").read_text())["rows"]
    elif a.jobs > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(gen_data.run_case, cases, chunksize=8))
    else:
        rows = [gen_data.run_case(c) for c in cases]
    if a.write and not a.from_results:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "rows_checkpoint.json").write_text(json.dumps(rows, separators=(",", ":")))
    sc = analyze(rows)
    print(json.dumps(sc, indent=1))
    if a.write:
        from importlib.metadata import version
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, rows=rows), separators=(",", ":")))
        (HERE / "results" / "rows_checkpoint.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
