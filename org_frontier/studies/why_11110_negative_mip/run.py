"""Score why_11110_negative_mip (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/why_11110_negative_mip/run.py --quick
  python org_frontier/studies/why_11110_negative_mip/run.py --write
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
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402
from org_frontier.studies.why_11110_negative_mip.derivation import CASES, N, POS_ISOLATE, POS_MIP, ST, W, Q, predict_case  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "2e3b37c2f4dfc3bd044dc8d3757d61958d278761"
CACHE = Path("/workspace/votes_scratch/cache")
CASE_NAMES = ("A10a", "A10b", "A30a", "A30b")
MIP_CM = np.array(
    [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]],
    dtype=int,
)
ISO_CM = np.array(
    [[0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]],
    dtype=int,
)


def cause_ratio(ev):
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
    rows = [i for i, row in enumerate(cm) if row.any()]
    nphi = float(getattr(s, "normalized_phi", float(s.phi) * (1 / ones if ones else 0)))
    return dict(
        phi=float(s.phi),
        nphi=nphi,
        num_parts=getattr(p, "num_parts", None),
        ones=ones,
        rows=rows,
        parts=list(getattr(p, "parts", ())),
        cm=cm.astype(int).tolist(),
        stop_pos=stop_pos,
        cause_ratio=cause_ratio(s),
        cause_phi=float(s.cause.phi) if getattr(s, "cause", None) is not None else None,
        effect_phi=float(s.effect.phi) if getattr(s, "effect", None) is not None else None,
    )


def pack_ev(ev, part):
    cm = np.array(part.cut_matrix(N), dtype=int)
    ones = int(cm.sum())
    nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
    return dict(phi=float(ev.phi), nphi=nphi, ones=ones, rows=[i for i, r in enumerate(cm) if r.any()], cause_ratio=cause_ratio(ev))


def run_case(name):
    pred = predict_case(name)
    eta, eps, st = pred["eta"], pred["eps"], pred["st"]
    path = CACHE / f"why_11110_negative_mip_{name}.json"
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
    iso_part = GeneralSetPartition(tuple(range(N)), ISO_CM, set_partition=[(0, 1, 2, 3), (4,)], node_labels=labels)
    iso = pack_ev(evaluate_partition(iso_part, sub, sysst), iso_part)
    out = dict(
        case=name,
        eta=eta,
        eps=eps,
        state="11110",
        predicted_pos=POS_MIP,
        isolate_pos=POS_ISOLATE,
        mip=mip,
        isolate=iso,
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    return out


def mip_matches(o):
    m = o["mip"]
    return (
        m["stop_pos"] == POS_MIP
        and m["num_parts"] == 2
        and m["ones"] == 6
        and m["rows"] == [0, 1, 2]
        and m["cm"] == MIP_CM.tolist()
        and m["phi"] < 0
    )


def h5_ok(cases):
    for n in CASE_NAMES:
        o = cases[n]
        if not (o["mip"]["cause_ratio"] is not None and o["mip"]["cause_ratio"] < 1):
            return False
        if not (o["isolate"]["nphi"] < o["mip"]["nphi"]):
            return False
    return True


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
            print(f"{p['case']} 11110 eta={p['eta']} eps={p['eps']} pos={p['pos_mip']}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    cases = {name: run_case(name) for name in CASE_NAMES}
    scores = {}
    for hyp, name in (("H1", "A10a"), ("H2", "A10b"), ("H3", "A30a"), ("H4", "A30b")):
        o = cases[name]
        ok = mip_matches(o)
        scores[hyp] = [
            "SUPPORTED" if ok else "REFUTED",
            f"{name}: stop={o['mip']['stop_pos']} parts={o['mip']['num_parts']} rows={o['mip']['rows']} ones={o['mip']['ones']} phi={o['mip']['phi']:.9f}",
        ]
    ok5 = h5_ok(cases)
    scores["H5"] = [
        "SUPPORTED" if ok5 else "REFUTED",
        {n: dict(cause_ratio=cases[n]["mip"]["cause_ratio"], mip_nphi=cases[n]["mip"]["nphi"], iso_nphi=cases[n]["isolate"]["nphi"]) for n in CASE_NAMES},
    ]
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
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
