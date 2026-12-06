"""Permutation controls for predictor v2 on a fresh random set (pre-registered in hypotheses.md / predictions.json).

Run from the repo root: python org_frontier/studies/predictor_permutation_control/run.py [--quick] [--write] [--jobs N] [--from-results]
--from-results re-does the permutation analysis from the stored results/results.json (numpy only, no PyPhi).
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

from org_frontier.studies.disagreement_predictor_v2.fit_v2 import features as train_features, fit, predict  # noqa: E402
from org_frontier.studies.predictor_permutation_control import laws  # noqa: E402

HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
TRAIN = ROOT / "org_frontier/studies/disagreement_predictor/results/results.json"


def run_case(case):
    from org_frontier.studies.disagreement_predictor_v2.run import run_case as v2_run_case
    return v2_run_case(case)


def perm_counts(pred, y, n_perm, seed):
    """Accuracy of fixed predictions against n_perm permutations of the labels; returns the array."""
    rng = np.random.default_rng(seed)
    yy = rng.permuted(np.tile(y, (n_perm, 1)), axis=1)
    return (pred[None, :] == yy).mean(1)


def analyze(res):
    sc = {}
    valid = [r for r in res if r["valid"]]
    nostop = [r for r in valid if r["stop"] is None]
    st = [r for r in valid if r["stop"] is not None]
    scored = [r for r in st if r["pyphi_score"] < -laws.SCORE_EPS]
    sc["counts"] = dict(networks=len(res), invalid=len(res) - len(valid), not_stopped=len(nostop), stopped=len(st), stopped_scored=len(scored), stopped_not_scored=len(st) - len(scored))
    sc["C1"] = dict(ok=sum(1 for r in nostop if not r["disagree"]), of=len(nostop))
    for r in scored:
        x = laws.features(r["stop"], r["n_cuts"], r["n_reported"], r["n"], r["pyphi_score"])
        r["_x"] = x
        r["_v2"] = bool(laws.v2_predict(x))
        r["_r"] = bool(laws.rule_r(r["n_reported"], laws.n_min(r["n"])))
    s34 = [r for r in scored if r["n"] in (3, 4)]
    s5 = [r for r in scored if r["n"] == 5]
    y = np.array([r["disagree"] for r in s34], bool)
    p2 = np.array([r["_v2"] for r in s34], bool)
    pr = np.array([r["_r"] for r in s34], bool)
    acc2, accr = float((p2 == y).mean()), float((pr == y).mean())
    sc["by_size"] = {str(n): dict(scored=sum(r["n"] == n for r in scored), disagree=sum(r["disagree"] for r in scored if r["n"] == n), v2_correct=sum(r["_v2"] == r["disagree"] for r in scored if r["n"] == n)) for n in (3, 4, 5)}
    sc["H1"] = dict(ok=int((p2 == y).sum()), of=len(y), acc=acc2, bar=BARS["H1_accuracy_random_3_4"], disagree_share=float(y.mean()), rule_r_acc=accr)
    null = perm_counts(p2, y, laws.N_PERM, laws.PERM_SEED)
    sc["H2"] = dict(v2_acc=acc2, n_perms=laws.N_PERM, n_at_least_v2=int((null >= acc2 - 1e-12).sum()), max_bar=BARS["H2_max_perms_at_least_v2"], null_mean=float(null.mean()), null_sd=float(null.std()), null_p99=float(np.percentile(null, 99)), null_max=float(null.max()))
    # refit null
    src = [x for x in json.loads(TRAIN.read_text())["rows"] if x["family"] == "random" and x["stop"] is not None and x["valid"]]
    Xtr, ytr = [train_features(x) for x in src], [bool(x["disagree"]) for x in src]
    Xte = np.array([r["_x"] for r in s34])
    accs = []
    for seed in laws.REFIT_SEEDS:
        b, w = fit(Xtr, ytr, shuffle_seed=seed)
        accs.append(float(((b + Xte @ np.asarray(w) > 0) == y).mean()))
    accs = np.array(accs)
    sc["H3"] = dict(v2_acc=acc2, n_refits=len(accs), below_v2=int((accs < acc2 - 1e-12).sum()), equal_v2=int((np.abs(accs - acc2) <= 1e-12).sum()), min_bar=BARS["H3_min_refits_below_v2"],
                    refit_mean=float(accs.mean()), refit_sd=float(accs.std()), refit_min=float(accs.min()), refit_max=float(accs.max()), refit_p95=float(np.percentile(accs, 95)), refit_p975=float(np.percentile(accs, 97.5)), refit_p99=float(np.percentile(accs, 99)))
    sc["H4"] = dict(ok=sum(r["_v2"] == r["disagree"] for r in s5), of=len(s5), bar=BARS["H4_accuracy_random_5"], testable=len(s5) >= BARS["H4_min_stopped_5"])
    # feature permutation importance
    rng = np.random.default_rng(laws.IMPORTANCE_SEED)
    imp = {}
    names = ["stop/n_cuts", "N_reported/(n-1)", "log10(-score)", "log10(stop+1)"]
    for j, nm in enumerate(names):
        a = []
        for _ in range(laws.N_IMPORTANCE):
            Xp = Xte.copy()
            Xp[:, j] = rng.permutation(Xp[:, j])
            pp = (laws.v2.INTERCEPT + Xp @ np.asarray(laws.v2.COEF)) > 0
            a.append(float((pp == y).mean()))
        imp[nm] = dict(mean_acc=float(np.mean(a)), mean_drop_points=100 * (acc2 - float(np.mean(a))), sd=float(np.std(a)))
    sc["H5"] = dict(per_feature=imp, n_features_at_least=sum(v["mean_drop_points"] >= BARS["H5_mean_drop_points"] for v in imp.values()), min_features=BARS["H5_min_features"], bar_points=BARS["H5_mean_drop_points"])
    tp, pp_ = int((p2 & y).sum()), int(p2.sum())
    sc["H6"] = dict(caught=tp, disagreements=int(y.sum()), predicted=pp_, recall=tp / max(1, int(y.sum())), precision=tp / max(1, pp_), recall_bar=BARS["H6_recall"], precision_bar=BARS["H6_precision"])
    # controls
    nullr = perm_counts(pr, y, laws.N_PERM, laws.PERM_SEED + 1)
    sc["C2"] = dict(rule_r_acc=accr, n_at_least=int((nullr >= accr - 1e-12).sum()), max_bar=BARS["C2_ruleR_max_perms_at_least"])
    rng = np.random.default_rng(laws.PLACEBO_SEED)
    rej = 0
    for k in range(laws.N_PLACEBO):
        yp = rng.permutation(y)
        a = float((p2 == yp).mean())
        nl = perm_counts(p2, yp, 2000, 100000 + k)
        rej += int((nl >= a - 1e-12).mean() <= 0.05)
    sc["C3"] = dict(rejections=rej, of=laws.N_PLACEBO, min_bar=BARS["C3_placebo_rejections_min"], max_bar=BARS["C3_placebo_rejections_max"])
    sc["C4"] = dict(refit_mean=float(accs.mean()), min_bar=BARS["C4_refit_mean_min"], max_bar=BARS["C4_refit_mean_max"])
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--from-results", action="store_true")
    a = ap.parse_args()
    cases = laws.random_cases()
    if a.quick:
        for c in (cases[5], cases[505]):
            r = run_case(c)
            print(f"random n={r['n']} i={r['i']} stop_position={r['stop']} disagree={r['disagree']} v2={r.get('v2')}")
        return
    if a.from_results:
        res = json.loads((HERE / "results" / "results.json").read_text())["rows"]
    elif a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_case, cases, chunksize=2))
    else:
        res = [run_case(c) for c in cases]
    if a.write and not a.from_results:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "rows.json").write_text(json.dumps(dict(pyphi=version("pyphi"), rows=res), separators=(",", ":")))
    sc = analyze(res)
    print(json.dumps(sc, indent=1))
    if a.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, rows=[{k: v for k, v in r.items() if not k.startswith("_")} for r in res]), separators=(",", ":")))
        (out / "rows.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
