"""Which networks have a lower score in the full search than PyPhi's reported cut: rule R and null E against PyPhi.

Run from the repo root: python org_frontier/studies/disagreement_predictor/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before any test network ran.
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

from org_frontier.studies.disagreement_predictor.laws import exchangeable_expectation, n_min, random_cases, ring_cases, rule_r  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())
BARS = PRED["bars"]


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_case(case):
    n = case["n"]
    net = pyphi.Network(np.array(case["tpm"]), cm=np.ones((n, n), dtype=int), node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, tuple(case["state"]), tuple(range(n)))
    state = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, system_state=state)
    rows = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        r = evaluate_partition(part, sub, state)
        rows.append((bool(r), sia_minimization_key(r), int(np.array(part.cut_matrix(n)).sum()), float(r.phi), float(r.normalized_phi)))
    stop = next((i for i, r in enumerate(rows) if not r[0]), None)
    part = getattr(sia, "partition", None)
    out = dict(family=case["family"], n=n, i=case["i"], state=sb(case["state"]), n_cuts=len(rows), stop=stop, phi=float(sia.phi))
    if case["family"] == "ring":
        out["q"] = case["q"]
    if part is None or not hasattr(part, "cut_matrix"):
        return dict(out, valid=False, disagree=None, n_reported=None)
    n_rep = int(np.array(part.cut_matrix(n)).sum())
    best = min(r[1] for r in rows)
    disagree = bool(best < sia_minimization_key(sia))
    return dict(out, valid=True, disagree=disagree, n_reported=n_rep, rule_r=bool(rule_r(n_rep, n_min(n))),
                null_e=(exchangeable_expectation(stop, len(rows)) if stop is not None else 0.0),
                pyphi_score=float(sia.normalized_phi), full_score=float(best[0]))


def rate(rows):
    return (sum(1 for r in rows if r["disagree"]), len(rows))


def score(res):
    sc = {}
    valid = [r for r in res if r["valid"]]
    st = [r for r in valid if r["stop"] is not None]
    nostop = [r for r in valid if r["stop"] is None]
    sc["counts"] = dict(networks=len(res), no_reported_cut=len(res) - len(valid), stopped=len(st), not_stopped=len(nostop))
    for fam in ("random", "ring"):
        for n in (3, 4, 5):
            s = [r for r in st if r["family"] == fam and r["n"] == n]
            if s:
                sc["counts"][f"{fam}{n}"] = dict(stopped=len(s), disagree=sum(r["disagree"] for r in s), predicted_disagree=sum(r["rule_r"] for r in s),
                                                  predicted_and_disagreed=sum(r["rule_r"] and r["disagree"] for r in s))
    rs = [r for r in st if r["family"] == "random" and r["n"] in (3, 4)]
    pp = [r for r in rs if r["rule_r"]]
    sc["H1"] = dict(ok=sum(r["disagree"] for r in pp), of=len(pp), bar=BARS["H1_precision_random_3_4"])
    sc["H2"] = dict(ok=sum(r["rule_r"] == r["disagree"] for r in rs), of=len(rs), bar=BARS["H2_accuracy_random_3_4"])
    exp_e, obs = sum(r["null_e"] for r in rs), sum(r["disagree"] for r in rs)
    sc["H3"] = dict(expected=exp_e, observed=obs, overshoot=(exp_e - obs) / obs if obs else None, bar=BARS["H3_null_overshoot"])
    sc["H6"] = dict(share=obs / len(rs) if rs else None, window=BARS["H6_share_window"], disagree=obs, stopped=len(rs))
    for h, fam, n in (("H4", "random", 5), ("H5", "ring", None)):
        s = [r for r in st if r["family"] == fam and (n is None or r["n"] == n) and r["rule_r"]]
        sc[h] = dict(ok=sum(r["disagree"] for r in s), of=len(s), bar=BARS[f"{h}_precision_" + ("random_5" if fam == "random" else "ring")], testable=len(s) >= BARS["min_predicted_positive_for_H4_H5"])
    sc["C1"] = dict(ok=sum(1 for r in nostop if not r["disagree"]), of=len(nostop))
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    rc, gc = random_cases(), ring_cases()
    if a.quick:
        for c in (rc[6], rc[7]):
            r = run_case(c)
            print(f"{r['family']} n={r['n']} i={r['i']} stop_position={r['stop']} reported_links={r['n_reported']} disagree={r['disagree']}")
        return
    cases = rc + gc
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_case, cases, chunksize=2))
    else:
        res = [run_case(c) for c in cases]
    sc = score(res)
    print(json.dumps(sc, indent=1))
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, rows=res), separators=(",", ":")))


if __name__ == "__main__":
    main()
