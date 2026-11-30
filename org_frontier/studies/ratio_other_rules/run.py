"""Score ratio_other_rules (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/ratio_other_rules/run.py --quick
  python org_frontier/studies/ratio_other_rules/run.py --write
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.ratio_other_rules.derivation import (  # noqa: E402
    CASES,
    N,
    POS_24,
    POS_ISOLATE,
    predict_case,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "c2af2705ecac713362a3202652db706e207cc264"
CACHE = Path("/workspace/votes_scratch/cache")
S_NAMES = ("S15a", "S15b", "S25a", "S25b")
R_NAMES = ("R15", "R30")
CASE_NAMES = S_NAMES + R_NAMES
RATIO_TOL = 1e-9


def measured_cause_ratio(ev):
    c = getattr(ev, "cause", None)
    if c is None or not hasattr(c, "repertoire"):
        return None
    r = np.asarray(c.repertoire).ravel()
    pr = np.asarray(c.partitioned_repertoire).ravel()
    prep = float(pr[int(r.argmax())])
    if prep <= 0:
        return None
    return float(r.max()) / prep


def pack(ev, part, stop_pos=None):
    cm = np.array(part.cut_matrix(N), dtype=int)
    ones = int(cm.sum())
    nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
    rec = dict(
        phi=float(ev.phi),
        nphi=nphi,
        num_parts=getattr(part, "num_parts", None),
        ones=ones,
        rows=[i for i, row in enumerate(cm) if row.any()],
        parts=list(getattr(part, "parts", ())),
        cm=cm.astype(int).tolist(),
        cause_ratio=measured_cause_ratio(ev),
    )
    if stop_pos is not None:
        rec["stop_pos"] = stop_pos
    return rec


def run_case(name):
    pred = predict_case(name)
    eta, eps, st, w, q = pred["eta"], pred["eps"], pred["st"], pred["w"], pred["q"]
    path = CACHE / f"ratio_other_rules_{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(w)))
    sub = pyphi.Subsystem(net, st, tuple(range(N)))
    labels = sub.node_labels
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    pulled = [0]

    def gen():
        for p in parts:
            pulled[0] += 1
            yield p

    sysst = new_big_phi.system_intrinsic_information(sub)
    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    mip = pack(s, s.partition, stop_pos)
    ev24 = evaluate_partition(parts[POS_24], sub, sysst)
    rec24 = pack(ev24, parts[POS_24])
    walk = None
    if pred["kind"] == "S":
        best_i, best_nphi, best_phi, n_parts, ties = None, None, None, 0, 0
        for i, part in enumerate(parts):
            ev = evaluate_partition(part, sub, sysst)
            cm = np.array(part.cut_matrix(N), dtype=int)
            ones = int(cm.sum())
            nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
            n_parts += 1
            if best_nphi is None or nphi < best_nphi - 1e-15:
                best_i, best_nphi, best_phi, ties = i, nphi, float(ev.phi), 1
            elif abs(nphi - best_nphi) <= 1e-15:
                ties += 1
        walk = dict(n=n_parts, min_pos=best_i, min_nphi=best_nphi, min_phi=best_phi, n_at_min=ties)
    out = dict(
        case=name,
        kind=pred["kind"],
        w=list(w),
        q=q,
        eta=eta,
        eps=eps,
        state=pred["state"],
        predicted_ratio=pred["ratio"],
        measured_ratio=rec24["cause_ratio"],
        ratio_abs_diff=(None if rec24["cause_ratio"] is None else abs(rec24["cause_ratio"] - pred["ratio"])),
        mip=mip,
        pos24=rec24,
        walk=walk,
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for name in CASE_NAMES:
            p = predict_case(name)
            print(f"{p['case']} {p['state']} w={p['w']} eta={p['eta']} eps={p['eps']} pos=24 ratio={p['ratio']:.10f}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    cases = {name: run_case(name) for name in CASE_NAMES}

    def all_s(pred):
        return all(pred(cases[n]) for n in S_NAMES)

    ok1 = all_s(lambda o: o["mip"]["stop_pos"] == POS_24 and o["measured_ratio"] is not None and o["ratio_abs_diff"] is not None and o["ratio_abs_diff"] <= RATIO_TOL)
    scores = {"H1": ["SUPPORTED" if ok1 else "REFUTED", {n: dict(stop=cases[n]["mip"]["stop_pos"], ratio=cases[n]["measured_ratio"], pred=cases[n]["predicted_ratio"], diff=cases[n]["ratio_abs_diff"]) for n in S_NAMES}]}
    ok2 = all_s(lambda o: o["mip"]["phi"] < 0)
    scores["H2"] = ["SUPPORTED" if ok2 else "REFUTED", {n: cases[n]["mip"]["phi"] for n in S_NAMES}]
    ok3 = all_s(lambda o: o["walk"]["min_pos"] == POS_ISOLATE and o["walk"]["n_at_min"] == 1 and o["walk"]["n"] == 1061)
    scores["H3"] = ["SUPPORTED" if ok3 else "REFUTED", {n: cases[n]["walk"] for n in S_NAMES}]
    for hyp, name in (("H4", "R15"), ("H5", "R30")):
        o = cases[name]
        ok = o["measured_ratio"] is not None and o["ratio_abs_diff"] is not None and o["ratio_abs_diff"] <= RATIO_TOL
        scores[hyp] = ["SUPPORTED" if ok else "REFUTED", dict(ratio=o["measured_ratio"], pred=o["predicted_ratio"], diff=o["ratio_abs_diff"], stop=o["mip"]["stop_pos"], phi=o["mip"]["phi"])]
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
    out = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), cases=cases, scores=scores, counts=counts)
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}), indent=1))


if __name__ == "__main__":
    main()
