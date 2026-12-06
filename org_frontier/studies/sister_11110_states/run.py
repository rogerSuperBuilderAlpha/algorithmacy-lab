"""Score sister_11110_states (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/sister_11110_states/run.py --quick
  python org_frontier/studies/sister_11110_states/run.py --write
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
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402
from pyphi.new_big_phi import evaluate_partition  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.sister_11110_states.derivation import (  # noqa: E402
    CASES,
    N,
    POS_24,
    POS_45,
    POS_301,
    W,
    Q,
    predict_case,
)
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "6a520691ff1a2ee56d12cf5c4a1122e64db07cc6"
CACHE = Path("/workspace/votes_scratch/cache")
CASE_NAMES = ("A10", "A30", "B10", "B30")
CM24 = np.array(
    [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]],
    dtype=int,
)
CM45 = np.array(
    [[0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]],
    dtype=int,
)
CM301 = np.array(
    [[0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 0, 0, 1, 0]],
    dtype=int,
)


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
    )


def pack_ev(ev, part):
    cm = np.array(part.cut_matrix(N), dtype=int)
    ones = int(cm.sum())
    nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
    return dict(phi=float(ev.phi), nphi=nphi, ones=ones, rows=[i for i, r in enumerate(cm) if r.any()])


def run_case(name):
    pred = predict_case(name)
    eta, eps, st = pred["eta"], pred["eps"], pred["st"]
    path = CACHE / f"sister_11110_states_{name}.json"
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
    iso_cm = CM301 if pred["state"] == "11101" else CM45
    iso_sp = [(0, 1, 2, 4), (3,)] if pred["state"] == "11101" else [(2,), (0, 1, 3, 4)]
    iso_part = GeneralSetPartition(tuple(range(N)), iso_cm, set_partition=iso_sp, node_labels=labels)
    iso = pack_ev(evaluate_partition(iso_part, sub, sysst), iso_part)
    out = dict(
        case=name,
        eta=eta,
        eps=eps,
        state=pred["state"],
        predicted_pos=pred["pred_pos"],
        isolate_pos=pred["iso_pos"],
        mip=mip,
        isolate=iso,
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def matches_cm(mip, want):
    return np.array_equal(np.array(mip["cm"], dtype=int), want)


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
            print(f"{p['case']} {p['state']} eta={p['eta']} eps={p['eps']} pos={p['pred_pos']}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    cases = {name: run_case(name) for name in CASE_NAMES}
    scores = {}
    for hyp, name, pos, cm in (
        ("H1", "A10", POS_24, CM24),
        ("H2", "A30", POS_24, CM24),
        ("H3", "B10", POS_45, CM45),
        ("H4", "B30", POS_45, CM45),
    ):
        o = cases[name]
        mip = o["mip"]
        ok = mip["stop_pos"] == pos and matches_cm(mip, cm) and mip["phi"] < 0
        if name in ("B10", "B30"):
            ok = ok and mip["stop_pos"] != POS_24
        scores[hyp] = [
            "SUPPORTED" if ok else "REFUTED",
            f"{name}: stop={mip['stop_pos']} phi={mip['phi']:.9f} parts={mip['parts']}",
        ]
    ok5 = True
    msgs = {}
    for name in ("A10", "A30"):
        o = cases[name]
        cheaper = o["isolate"]["nphi"] < o["mip"]["nphi"]
        ok5 = ok5 and cheaper
        msgs[name] = f"isolate nphi {o['isolate']['nphi']:.9f} < reported {o['mip']['nphi']:.9f}"
    scores["H5"] = ["SUPPORTED" if ok5 else "REFUTED", msgs]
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
