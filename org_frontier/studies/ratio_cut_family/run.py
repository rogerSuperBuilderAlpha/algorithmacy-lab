"""Score ratio_cut_family (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/ratio_cut_family/run.py --quick
  python org_frontier/studies/ratio_cut_family/run.py --write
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
from org_frontier.studies.ratio_cut_family.derivation import (  # noqa: E402
    CASE_NAMES,
    N,
    N_PARTS,
    ONES_CLASS,
    predict_case,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "4b38a880975482f3d407c8112d0d47b44faf5cf8"
CACHE = Path("/workspace/votes_scratch/cache")
TOL = 1e-9
PHI_TOL = 1e-12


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
        cause_ratio=measured_cause_ratio(ev),
    )
    if stop_pos is not None:
        rec["stop_pos"] = stop_pos
    return rec


def run_case(name, parts):
    pred = predict_case(name)
    path = CACHE / f"ratio_cut_family_{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    tpm = noisy_tpm(pred["W"], pred["Q"], pred["eta"], pred["eps"])
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(pred["W"])))
    sub = pyphi.Subsystem(net, pred["st"], tuple(range(N)))
    sysst = new_big_phi.system_intrinsic_information(sub)
    family = {}
    for pos in pred["family"]:
        ev = evaluate_partition(parts[pos], sub, sysst)
        family[str(pos)] = pack(ev, parts[pos])
    pulled = [0]

    def gen():
        for p in parts:
            pulled[0] += 1
            yield p

    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    out = dict(
        case=name,
        W=list(pred["W"]),
        Q=pred["Q"],
        state=pred["state"],
        eta=pred["eta"],
        eps=pred["eps"],
        expected_ratio=pred["ratio"],
        family=family,
        mip=pack(s, s.partition, stop_pos),
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    print(f"  {name} stop={stop_pos} phi={out['mip']['phi']:.12f} family_ok={all(abs(v['cause_ratio']-pred['ratio'])<=TOL for v in family.values())}", flush=True)
    return out


def family_matches(o):
    expected = o["expected_ratio"]
    return all(
        rec.get("cause_ratio") is not None and abs(rec["cause_ratio"] - expected) <= TOL
        for rec in o["family"].values()
    )


def same_raw_phi(o):
    phis = [rec["phi"] for rec in o["family"].values()]
    return max(phis) - min(phis) <= PHI_TOL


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
            print(f"{p['case']} {p['state']} W={p['W']} Q={p['Q']} eta={p['eta']} eps={p['eps']} family={list(p['family'])}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    labels = labels_for(4)
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    if len(parts) != N_PARTS:
        raise SystemExit(f"expected {N_PARTS} partitions, got {len(parts)}")
    cases = {name: run_case(name, parts) for name in CASE_NAMES}
    ok1 = all(family_matches(cases[n]) for n in ("C20a", "C20b"))
    ok2 = family_matches(cases["F20a"])
    ok3 = family_matches(cases["W20a"])
    ok4 = family_matches(cases["H20a"])
    ok5 = all(same_raw_phi(cases[n]) for n in ONES_CLASS)
    scores = {
        "H1": ["SUPPORTED" if ok1 else "REFUTED", {n: cases[n]["family"] for n in ("C20a", "C20b")}],
        "H2": ["SUPPORTED" if ok2 else "REFUTED", cases["F20a"]["family"]],
        "H3": ["SUPPORTED" if ok3 else "REFUTED", cases["W20a"]["family"]],
        "H4": ["SUPPORTED" if ok4 else "REFUTED", cases["H20a"]["family"]],
        "H5": ["SUPPORTED" if ok5 else "REFUTED", {n: [cases[n]["family"][k]["phi"] for k in cases[n]["family"]] for n in ONES_CLASS}],
    }
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
    out = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), cases=cases, scores=scores, counts=counts)
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}), indent=1))


if __name__ == "__main__":
    main()

