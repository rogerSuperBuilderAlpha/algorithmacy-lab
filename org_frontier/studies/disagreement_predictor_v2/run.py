"""Predictor v2 (and rule R, and a label-shuffled control) against PyPhi's full search on fresh random and structured networks.

Run from the repo root: python org_frontier/studies/disagreement_predictor_v2/run.py [--quick] [--write] [--jobs N]
Hypotheses and frozen coefficients: hypotheses.md, laws.py, predictions.json (the pre-registration commit), before any test network ran.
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

from org_frontier.studies.disagreement_predictor_v2 import laws  # noqa: E402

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
        rows.append((bool(r), sia_minimization_key(r)))
    stop = next((i for i, r in enumerate(rows) if not r[0]), None)
    part = getattr(sia, "partition", None)
    out = dict(family=case["family"], tag=case.get("tag"), n=n, i=case["i"], state=sb(case["state"]), n_cuts=len(rows), stop=stop, phi=float(sia.phi))
    if part is None or not hasattr(part, "cut_matrix"):
        return dict(out, valid=False, disagree=None)
    n_rep = int(np.array(part.cut_matrix(n)).sum())
    best = min(r[1] for r in rows)
    out.update(valid=True, disagree=bool(best < sia_minimization_key(sia)), n_reported=n_rep, pyphi_score=float(sia.normalized_phi), full_score=float(best[0]))
    if stop is not None and out["pyphi_score"] < 0:
        x = laws.features(stop, len(rows), n_rep, n, out["pyphi_score"])
        out.update(v2=bool(laws.v2_predict(x)), shuffled=bool(laws.shuffled_predict(x)), rule_r=bool(laws.rule_r(n_rep, laws.n_min(n))))
    return out


def acc(rows, key):
    return (sum(r[key] == r["disagree"] for r in rows), len(rows))


def score(res):
    sc = {}
    valid = [r for r in res if r["valid"]]
    st = [r for r in valid if r["stop"] is not None]
    pos = [r for r in st if "v2" not in r]  # stopped but reported phi not negative (cannot be scored by the score features)
    st = [r for r in st if "v2" in r]
    sc["counts"] = dict(networks=len(res), invalid=len(res) - len(valid), stopped_scored=len(st), stopped_not_scored=len(pos), not_stopped=len(valid) - len(st) - len(pos))
    fam = {}
    for r in st:
        k = r["family"] + ("" if r["family"] != "random" else str(r["n"]))
        fam.setdefault(k, []).append(r)
    sc["by_family"] = {k: dict(stopped=len(v), disagree=sum(r["disagree"] for r in v), v2_correct=acc(v, "v2")[0], r_correct=acc(v, "rule_r")[0]) for k, v in sorted(fam.items())}
    rs = [r for r in st if r["family"] == "random" and r["n"] in (3, 4)]
    d = sum(r["disagree"] for r in rs)
    sc["H1"] = dict(ok=acc(rs, "v2")[0], of=len(rs), bar=BARS["H1_accuracy_random_3_4"])
    sc["H2"] = dict(v2=acc(rs, "v2")[0], r=acc(rs, "rule_r")[0], of=len(rs), margin_bar=BARS["H2_margin_over_R"])
    tp = sum(r["v2"] and r["disagree"] for r in rs)
    pp = sum(r["v2"] for r in rs)
    sc["H3"] = dict(caught=tp, disagreements=d, predicted=pp, recall_bar=BARS["H3_recall"], precision_bar=BARS["H3_precision"],
                    r_caught=sum(r["rule_r"] and r["disagree"] for r in rs), r_predicted=sum(r["rule_r"] for r in rs))
    for h, n, bar in (("H4_n4", 4, BARS["H4_accuracy_random_4"]), ("H4_n5", 5, BARS["H4_accuracy_random_5"])):
        s = [r for r in st if r["family"] == "random" and r["n"] == n]
        sc[h] = dict(ok=acc(s, "v2")[0], of=len(s), bar=bar, testable=(n == 4 or len(s) >= BARS["H4_min_stopped_5"]), r_ok=acc(s, "rule_r")[0])
    maj = max(d, len(rs) - d)
    sc["H5"] = dict(v2=acc(rs, "v2")[0], majority=maj, of=len(rs), margin_bar=BARS["H5_margin_over_majority"])
    ss = [r for r in st if r["family"] != "random"]
    sc["H6"] = dict(ok=acc(ss, "v2")[0], of=len(ss), bar=BARS["H6_accuracy_structured"], testable=len(ss) >= BARS["H6_min_stopped_structured"])
    nostop = [r for r in valid if r["stop"] is None]
    sc["C1"] = dict(ok=sum(1 for r in nostop if not r["disagree"]), of=len(nostop))
    sc["C2"] = dict(ok=acc(rs, "shuffled")[0], of=len(rs), max_bar=BARS["C2_shuffled_accuracy_max"])
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    rc, scs = laws.random_cases(), laws.structured_cases()
    if a.quick:
        for c in (rc[5], rc[6]):
            r = run_case(c)
            print(f"{r['family']} n={r['n']} i={r['i']} stop_position={r['stop']} disagree={r['disagree']} v2={r.get('v2')}")
        return
    cases = rc + scs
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
