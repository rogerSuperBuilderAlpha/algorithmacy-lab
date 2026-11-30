"""Score f1_g222_census (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/f1_g222_census/run.py --quick
  python org_frontier/studies/f1_g222_census/run.py --write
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
from org_frontier.studies.f1_g222_census.derivation import (  # noqa: E402
    EPS,
    ETA,
    F1,
    F1_ONE_LIGHT,
    G,
    G_CLASS,
    G_ONE_LIGHT,
    all_f1_states,
    st_of,
)
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "75ce56ce28ffc6828d7757955b3f24f758edcee9"
CACHE = Path("/workspace/votes_scratch/cache")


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


def pack(ev, part, n, stop_pos=None):
    cm = np.array(part.cut_matrix(n), dtype=int)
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


def run_state(tag, state, spec, parts, net):
    path = CACHE / f"f1_g222_census_{tag}_{state}.json"
    if path.exists():
        return json.loads(path.read_text())
    n = spec["N"]
    st = st_of(state)
    sub = pyphi.Subsystem(net, st, tuple(range(n)))
    pulled = [0]

    def gen():
        for p in parts:
            pulled[0] += 1
            yield p

    sysst = new_big_phi.system_intrinsic_information(sub)
    s = new_big_phi.sia(sub, partitions=gen(), system_state=sysst)
    stop_pos = pulled[0] - 1
    mip = pack(s, s.partition, n, stop_pos)
    best_i, best_nphi, best_phi, n_seen, ties = None, None, None, 0, 0
    for i, part in enumerate(parts):
        ev = evaluate_partition(part, sub, sysst)
        cm = np.array(part.cut_matrix(n), dtype=int)
        ones = int(cm.sum())
        nphi = float(getattr(ev, "normalized_phi", float(ev.phi) * (1 / ones if ones else 0)))
        n_seen += 1
        if best_nphi is None or nphi < best_nphi - 1e-15:
            best_i, best_nphi, best_phi, ties = i, nphi, float(ev.phi), 1
        elif abs(nphi - best_nphi) <= 1e-15:
            ties += 1
    out = dict(
        tag=tag,
        state=state,
        eta=ETA,
        eps=EPS,
        mip=mip,
        walk=dict(n=n_seen, min_pos=best_i, min_nphi=best_nphi, min_phi=best_phi, n_at_min=ties),
        later_cheaper=bool(best_nphi is not None and best_nphi < mip["nphi"] - 1e-15),
        hypotheses_commit=HYPOTHESES_COMMIT,
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    print(f"  {tag} {state} stop={mip['stop_pos']} phi={mip['phi']:.12f} min_pos={best_i} min_nphi={best_nphi:.12f} later={out['later_cheaper']}", flush=True)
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
        print(f"f1_g222_census F1 n=32 G_class=8 eta={ETA} eps={EPS} one_light_f1=11110,11101 one_light_g=111110,111101")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")

    tpm_f1 = noisy_tpm(F1["W"], F1["Q"], ETA, EPS)
    net_f1 = pyphi.Network(tpm_f1, cm=cm_numeric(tpm_f1), node_labels=labels_for(len(F1["W"])))
    parts_f1 = list(new_big_phi.system_partitions(tuple(range(F1["N"])), node_labels=labels_for(len(F1["W"]))))
    if len(parts_f1) != F1["n_parts"]:
        raise SystemExit(f"F1 expected {F1['n_parts']} partitions, got {len(parts_f1)}")
    f1_cases = {st: run_state("F1", st, F1, parts_f1, net_f1) for st in all_f1_states()}

    tpm_g = noisy_tpm(G["W"], G["Q"], ETA, EPS)
    net_g = pyphi.Network(tpm_g, cm=cm_numeric(tpm_g), node_labels=labels_for(len(G["W"])))
    parts_g = list(new_big_phi.system_partitions(tuple(range(G["N"])), node_labels=labels_for(len(G["W"]))))
    if len(parts_g) != G["n_parts"]:
        raise SystemExit(f"G expected {G['n_parts']} partitions, got {len(parts_g)}")
    g_cases = {st: run_state("G", st, G, parts_g, net_g) for st in G_CLASS}

    f1_neg = [s for s, o in f1_cases.items() if o["mip"]["phi"] < 0]
    ok1 = bool(f1_neg) and all(f1_cases[s]["later_cheaper"] for s in f1_neg)
    ok2 = all(f1_cases[s]["mip"]["phi"] < 0 and f1_cases[s]["later_cheaper"] for s in F1_ONE_LIGHT)
    ok3 = f1_cases["11111"]["mip"]["phi"] >= 0 and f1_cases["00000"]["mip"]["phi"] >= 0
    ok4 = all(g_cases[s]["mip"]["phi"] < 0 and g_cases[s]["later_cheaper"] for s in G_ONE_LIGHT)
    ok5 = g_cases["111111"]["mip"]["phi"] >= 0 and g_cases["000000"]["mip"]["phi"] >= 0
    scores = {
        "H1": ["SUPPORTED" if ok1 else "REFUTED", dict(n_negative=len(f1_neg), states=f1_neg, later={s: f1_cases[s]["later_cheaper"] for s in f1_neg})],
        "H2": ["SUPPORTED" if ok2 else "REFUTED", {s: dict(phi=f1_cases[s]["mip"]["phi"], later=f1_cases[s]["later_cheaper"], stop=f1_cases[s]["mip"]["stop_pos"]) for s in F1_ONE_LIGHT}],
        "H3": ["SUPPORTED" if ok3 else "REFUTED", {s: dict(phi=f1_cases[s]["mip"]["phi"], stop=f1_cases[s]["mip"]["stop_pos"]) for s in ("11111", "00000")}],
        "H4": ["SUPPORTED" if ok4 else "REFUTED", {s: dict(phi=g_cases[s]["mip"]["phi"], later=g_cases[s]["later_cheaper"], stop=g_cases[s]["mip"]["stop_pos"]) for s in G_ONE_LIGHT}],
        "H5": ["SUPPORTED" if ok5 else "REFUTED", {s: dict(phi=g_cases[s]["mip"]["phi"], stop=g_cases[s]["mip"]["stop_pos"]) for s in ("111111", "000000")}],
    }
    counts = dict(SUPPORTED=sum(1 for v in scores.values() if v[0] == "SUPPORTED"), REFUTED=sum(1 for v in scores.values() if v[0] == "REFUTED"))
    out = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), eta=ETA, eps=EPS, f1=f1_cases, g=g_cases, scores=scores, counts=counts)
    dest = HERE / "results"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(dict(counts=counts, scores={k: v[0] for k, v in scores.items()}, f1_n_negative=len(f1_neg)), indent=1))


if __name__ == "__main__":
    main()

