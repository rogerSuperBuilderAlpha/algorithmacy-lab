"""Score other_quotas_early_stop (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/other_quotas_early_stop/run.py --quick
  python org_frontier/studies/other_quotas_early_stop/run.py --write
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
from org_frontier.studies.other_quotas_early_stop.derivation import (  # noqa: E402
    CASE_NAMES,
    FAMILY,
    FAMILY_SIX_ONE,
    N,
    N_PARTS,
    POS_ISO_151,
    POS_ISO_152,
    W,
    predict_case,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "5cec69ede88fa88856918e058a1fcc55594b485e"
CACHE = Path("/workspace/votes_scratch/cache")
TOL = 1e-9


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
    path = CACHE / f"other_quotas_early_stop_{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    tpm = noisy_tpm(W, pred["Q"], pred["eta"], pred["eps"])
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    sub = pyphi.Subsystem(net, pred["st"], tuple(range(N)))
    sysst = new_big_phi.system_intrinsic_information(sub)
    pulled = [0]

    def gen():
        for p in parts:
            pulled[0] += 1
            yield p

    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    mip = pack(s, s.partition, stop_pos)
    family = {str(pos): pack(evaluate_partition(parts[pos], sub, sysst), parts[pos]) for pos in FAMILY}
    iso151 = pack(evaluate_partition(parts[POS_ISO_151], sub, sysst), parts[POS_ISO_151])
    iso152 = pack(evaluate_partition(parts[POS_ISO_152], sub, sysst), parts[POS_ISO_152])
    best_i, best_nphi, best_phi, n_seen, ties = None, None, None, 0, 0
    for i, part in enumerate(parts):
        ev = evaluate_partition(part, sub, sysst)
        cm = np.array(part.cut_matrix(N), dtype=int)
        ones = int(cm.sum())
        nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
        n_seen += 1
        if best_nphi is None or nphi < best_nphi - 1e-15:
            best_i, best_nphi, best_phi, ties = i, nphi, float(ev.phi), 1
        elif abs(nphi - best_nphi) <= 1e-15:
            ties += 1
    cheapest_iso = iso151 if iso151["nphi"] <= iso152["nphi"] else iso152
    out = dict(
        case=name,
        Q=pred["Q"],
        eta=pred["eta"],
        eps=pred["eps"],
        state="11110",
        expected_ratio=pred["ratio"],
        mip=mip,
        family=family,
        isolate_151=iso151,
        isolate_152=iso152,
        walk=dict(n=n_seen, min_pos=best_i, min_nphi=best_nphi, min_phi=best_phi, n_at_min=ties),
        later_isolate_cheaper=bool(cheapest_iso["nphi"] < mip["nphi"] - 1e-15),
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    print(f"  {name} Q={pred['Q']} stop={stop_pos} phi={mip['phi']:.12f} min_pos={best_i} later_iso={out['later_isolate_cheaper']}", flush=True)
    return out


def family_matches(o):
    expected = o["expected_ratio"]
    return all(
        rec.get("cause_ratio") is not None and abs(rec["cause_ratio"] - expected) <= TOL
        for rec in o["family"].values()
    )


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
            print(f"{p['case']} 11110 Q={p['Q']} eta={p['eta']} eps={p['eps']}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    labels = labels_for(len(W))
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    if len(parts) != N_PARTS:
        raise SystemExit(f"expected {N_PARTS} partitions, got {len(parts)}")
    cases = {name: run_case(name, parts) for name in CASE_NAMES}

    def all8(pred):
        return all(pred(cases[n]) for n in CASE_NAMES)

    ok1 = all8(family_matches)
    ok2 = all8(lambda o: o["mip"]["phi"] < 0)
    ok3 = all8(lambda o: o["later_isolate_cheaper"])
    ok4 = all8(lambda o: o["walk"]["min_pos"] in (POS_ISO_151, POS_ISO_152) and o["walk"]["n_at_min"] == 1 and o["walk"]["n"] == N_PARTS)
    ok5 = all8(lambda o: o["mip"]["stop_pos"] in FAMILY_SIX_ONE)
    scores = {
        "H1": ["SUPPORTED" if ok1 else "REFUTED", {n: {k: cases[n]["family"][k]["cause_ratio"] for k in cases[n]["family"]} for n in CASE_NAMES}],
        "H2": ["SUPPORTED" if ok2 else "REFUTED", {n: cases[n]["mip"]["phi"] for n in CASE_NAMES}],
        "H3": ["SUPPORTED" if ok3 else "REFUTED", {n: dict(mip=cases[n]["mip"]["nphi"], iso151=cases[n]["isolate_151"]["nphi"], iso152=cases[n]["isolate_152"]["nphi"]) for n in CASE_NAMES}],
        "H4": ["SUPPORTED" if ok4 else "REFUTED", {n: cases[n]["walk"] for n in CASE_NAMES}],
        "H5": ["SUPPORTED" if ok5 else "REFUTED", {n: cases[n]["mip"]["stop_pos"] for n in CASE_NAMES}],
    }
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
    out = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), cases=cases, scores=scores, counts=counts)
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}), indent=1))


if __name__ == "__main__":
    main()

