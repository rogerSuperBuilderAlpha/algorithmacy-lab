"""Score cause_ratio_pos24 (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/cause_ratio_pos24/run.py --quick
  python org_frontier/studies/cause_ratio_pos24/run.py --write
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
from org_frontier.studies.cause_ratio_pos24.derivation import (  # noqa: E402
    CASES,
    N,
    POS_ISOLATE,
    POS_MIP,
    ST,
    W,
    Q,
    cause_ratio as predicted_ratio,
    predict_case,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "14d79364487ce17976ebfbcc643b21401b6e1b00"
CACHE = Path("/workspace/votes_scratch/cache")
CASE_NAMES = ("C15a", "C15b", "C25a", "C25b")
RATIO_TOL = 1e-9
CM24 = np.array(
    [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]],
    dtype=int,
)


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


def pack_sia(s, stop_pos):
    p = s.partition
    cm = np.array(p.cut_matrix(N), dtype=int)
    ones = int(cm.sum())
    nphi = float(getattr(s, "normalized_phi", float(s.phi) * (1 / ones if ones else 0)))
    return dict(
        phi=float(s.phi),
        nphi=nphi,
        num_parts=getattr(p, "num_parts", None),
        ones=ones,
        rows=[i for i, row in enumerate(cm) if row.any()],
        parts=list(getattr(p, "parts", ())),
        cm=cm.astype(int).tolist(),
        stop_pos=stop_pos,
        cause_ratio=measured_cause_ratio(s),
    )


def run_case(name):
    pred = predict_case(name)
    eta, eps, st = pred["eta"], pred["eps"], pred["st"]
    path = CACHE / f"cause_ratio_pos24_{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    tpm = noisy_tpm(W, Q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    sub = pyphi.Subsystem(net, st, tuple(range(N)))
    labels = sub.node_labels
    pulled = [0]

    def gen():
        for p in new_big_phi.system_partitions(tuple(range(N)), node_labels=labels):
            pulled[0] += 1
            yield p

    sysst = new_big_phi.system_intrinsic_information(sub)
    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    mip = pack_sia(s, stop_pos)
    # full walk of all configured cuts (true minimum)
    best_i, best_nphi, best_phi, n_parts = None, None, None, 0
    ties = 0
    for i, part in enumerate(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels)):
        ev = evaluate_partition(part, sub, sysst)
        cm = np.array(part.cut_matrix(N), dtype=int)
        ones = int(cm.sum())
        nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
        n_parts += 1
        if best_nphi is None or nphi < best_nphi - 1e-15:
            best_i, best_nphi, best_phi, ties = i, nphi, float(ev.phi), 1
        elif abs(nphi - best_nphi) <= 1e-15:
            ties += 1
    out = dict(
        case=name,
        eta=eta,
        eps=eps,
        state="11110",
        predicted_ratio=pred["ratio"],
        measured_ratio=mip["cause_ratio"],
        ratio_abs_diff=(None if mip["cause_ratio"] is None else abs(mip["cause_ratio"] - pred["ratio"])),
        mip=mip,
        walk=dict(n=n_parts, min_pos=best_i, min_nphi=best_nphi, min_phi=best_phi, n_at_min=ties),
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
            print(f"{p['case']} 11110 eta={p['eta']} eps={p['eps']} pos=24 ratio={p['ratio']:.10f}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    cases = {name: run_case(name) for name in CASE_NAMES}
    scores = {}
    for hyp, name in (("H1", "C15a"), ("H2", "C15b"), ("H3", "C25a"), ("H4", "C25b")):
        o = cases[name]
        mip = o["mip"]
        ok = (
            mip["stop_pos"] == POS_MIP
            and o["measured_ratio"] is not None
            and o["ratio_abs_diff"] is not None
            and o["ratio_abs_diff"] <= RATIO_TOL
            and mip["phi"] < 0
        )
        scores[hyp] = [
            "SUPPORTED" if ok else "REFUTED",
            f"{name}: stop={mip['stop_pos']} ratio={o['measured_ratio']} pred={o['predicted_ratio']} diff={o['ratio_abs_diff']} phi={mip['phi']:.9f}",
        ]
    ok5 = all(
        cases[n]["walk"]["min_pos"] == POS_ISOLATE and cases[n]["walk"]["n_at_min"] == 1 and cases[n]["walk"]["n"] == 1061
        for n in CASE_NAMES
    )
    scores["H5"] = [
        "SUPPORTED" if ok5 else "REFUTED",
        {n: cases[n]["walk"] for n in CASE_NAMES},
    ]
    counts = dict(
        SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"),
        REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"),
    )
    out = dict(
        pyphi=version("pyphi"),
        hypotheses_commit=HYPOTHESES_COMMIT,
        control=dict(measured=ctl, stored=[0.019033, 0.075863]),
        cases=cases,
        scores=scores,
        counts=counts,
    )
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}), indent=1))


if __name__ == "__main__":
    main()
