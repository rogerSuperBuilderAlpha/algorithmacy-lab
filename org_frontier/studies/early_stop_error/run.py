"""Score early_stop_error (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/early_stop_error/run.py --quick
  python org_frontier/studies/early_stop_error/run.py --write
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
from org_frontier.studies.early_stop_error.derivation import (  # noqa: E402
    EPS,
    ETA,
    LARGEST,
    N,
    N_PARTS,
    ONE_LIGHT_OFF,
    Q,
    W,
    ZERO_ERROR,
    all_states,
    st_of,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "2de4286b6e662f7cb9d2d4f13379c864223cfce7"
CACHE = Path("/workspace/votes_scratch/cache")
ISO_POS = {"11110": 152, "11101": 301, "11011": 45}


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


def run_state(state, parts, net):
    path = CACHE / f"early_stop_error_{state}.json"
    if path.exists():
        return json.loads(path.read_text())
    st = st_of(state)
    sub = pyphi.Subsystem(net, st, tuple(range(N)))
    pulled = [0]

    def gen():
        for p in parts:
            pulled[0] += 1
            yield p

    sysst = new_big_phi.system_intrinsic_information(sub)
    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    mip = pack(s, s.partition, stop_pos)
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
    err = float(mip["nphi"] - best_nphi)
    out = dict(
        state=state,
        eta=ETA,
        eps=EPS,
        mip=mip,
        walk=dict(n=n_seen, min_pos=best_i, min_nphi=best_nphi, min_phi=best_phi, n_at_min=ties),
        error=err,
        later_cheaper=bool(best_nphi is not None and best_nphi < mip["nphi"] - 1e-15),
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    print(f"  {state} stop={mip['stop_pos']} phi={mip['phi']:.12f} min_pos={best_i} min_nphi={best_nphi:.12f} err={err:.12f}", flush=True)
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
        print(f"early_stop_error (3,1,1,1) q=4 eta={ETA} eps={EPS} n_states=32 one_light_off=11110,11101,11011")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    tpm = noisy_tpm(W, Q, ETA, EPS)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels_for(len(W))))
    if len(parts) != N_PARTS:
        raise SystemExit(f"expected {N_PARTS} partitions, got {len(parts)}")
    cases = {st: run_state(st, parts, net) for st in all_states()}

    neg = [s for s, o in cases.items() if o["mip"]["phi"] < 0]
    ok1 = all(cases[s]["error"] > 1e-15 for s in neg) and all(abs(cases[s]["error"]) <= 1e-15 for s in ZERO_ERROR)
    errs_ol = [cases[s]["error"] for s in ONE_LIGHT_OFF]
    ok2 = max(errs_ol) - min(errs_ol) <= 1e-12
    other_max = max(cases[s]["error"] for s in cases if s not in LARGEST)
    ok3 = abs(cases["01000"]["error"] - cases["11000"]["error"]) <= 1e-12 and cases["01000"]["error"] > other_max + 1e-12
    ok4 = all(
        cases[s]["walk"]["min_pos"] == ISO_POS[s] and cases[s]["walk"]["n_at_min"] == 1
        for s in ONE_LIGHT_OFF
    )
    pos_errs = [cases[s]["error"] for s in cases if cases[s]["error"] > 1e-15]
    ok5 = bool(pos_errs) and max(pos_errs) > 2 * min(pos_errs)
    scores = {
        "H1": ["SUPPORTED" if ok1 else "REFUTED", dict(n_negative=len(neg), zero={s: cases[s]["error"] for s in ZERO_ERROR}, pos_ok={s: cases[s]["error"] > 1e-15 for s in neg})],
        "H2": ["SUPPORTED" if ok2 else "REFUTED", {s: cases[s]["error"] for s in ONE_LIGHT_OFF}],
        "H3": ["SUPPORTED" if ok3 else "REFUTED", dict(e01000=cases["01000"]["error"], e11000=cases["11000"]["error"], max_other=other_max)],
        "H4": ["SUPPORTED" if ok4 else "REFUTED", {s: dict(min_pos=cases[s]["walk"]["min_pos"], expected=ISO_POS[s], n_at_min=cases[s]["walk"]["n_at_min"], error=cases[s]["error"]) for s in ONE_LIGHT_OFF}],
        "H5": ["SUPPORTED" if ok5 else "REFUTED", dict(max=max(pos_errs) if pos_errs else None, min_pos=min(pos_errs) if pos_errs else None)],
    }
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
    out = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), eta=ETA, eps=EPS, cases=cases, scores=scores, counts=counts)
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}), indent=1))


if __name__ == "__main__":
    main()

