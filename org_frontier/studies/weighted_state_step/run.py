"""Bisect the per-state step of the weighted rule (3,1,1,1) q=4 in the all-on state (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/weighted_state_step/run.py --quick   # CI: the predictions and a MAJ3 control point, seconds
  python org_frontier/studies/weighted_state_step/run.py --write   # full run; every Phi value is cached under /workspace/votes_scratch/cache so a restart resumes
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402
from org_frontier.studies.weighted_step_test.derivation import least_pivotal, step  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "aba8c3e9c3538f0bbb76d70441d7e84cd7c33619"
CACHE = Path("/workspace/votes_scratch/cache")
HALF = 1e-4
TOL = 1e-6
W, Q = (3, 1, 1, 1), 4
# name: (eta, state bits as (S, p1, p2, p3, p4))
CASES = {
    "G1": (0.30, (1, 1, 1, 1, 1)), "G2": (0.15, (1, 1, 1, 1, 1)), "G3": (0.40, (1, 1, 1, 1, 1)),
    "G1b-01111": (0.30, (0, 1, 1, 1, 1)), "G1b-10000": (0.30, (1, 0, 0, 0, 0)),
}


def predicted(case):
    return step(W, Q, CASES[case][0], "ones")


def state_phi(eta, eps, st):
    """Phi of one state: (phi, num_parts, rows with cut connections)."""
    tpm = noisy_tpm(W, Q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(len(W) + 1))))
    p = s.partition
    rows = [i for i, r in enumerate(p.cut_matrix(len(W) + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
    return (float(s.phi), getattr(p, "num_parts", None), rows)


def run_case(case):
    eta, st = CASES[case]
    ps = predicted(case)
    path = CACHE / f"weighted_state_step_{case}.json"
    cache = json.loads(path.read_text()) if path.exists() else {}

    def val(eps):
        key = repr(round(eps, 12))
        if key not in cache:
            cache[key] = state_phi(eta, eps, st)
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cache))
        return cache[key]

    lo, hi = ps - HALF, ps + HALF
    a, b = val(lo), val(hi)
    out = dict(case=case, eta=eta, state="".join(map(str, st)), predicted=ps, least_pivotal_parties=least_pivotal(W, Q, eta, "ones"),
               window=[lo, hi], a=a[0], b=b[0], ratio=b[0] / a[0] if a[0] > 0 else None)
    if not (a[0] > 0 and b[0] / a[0] > 2.0):
        out["upstep_in_window"] = False
        return out
    out["upstep_in_window"] = True
    level = (a[0] * b[0]) ** 0.5
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if val(m)[0] > level:
            hi = m
        else:
            lo = m
    vlo, vhi = val(lo), val(hi)
    out.update(bracket=[lo, hi], bracket_values=[vlo[0], vhi[0]], jump_factor=vhi[0] / vlo[0],
               mip_below=dict(num_parts=vlo[1], rows=vlo[2]), mip_above=dict(num_parts=vhi[1], rows=vhi[2]))
    return out


def whole_at(args):
    eta, eps = args
    return whole_mip(W, Q, eta, eps)[0]


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def _fmt(o):
    if o["upstep_in_window"]:
        return f"{o['case']}: bracket ({o['bracket'][0]:.7f}, {o['bracket'][1]:.7f}] vs predicted {o['predicted']:.7f}, jump {o['jump_factor']:.5f}"
    return f"{o['case']}: no up-step in window around {o['predicted']:.7f} (ratio {o['ratio']})"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for c in CASES:
            eta, st = CASES[c]
            print(f"{c} eta={eta} state={''.join(map(str, st))} predicted eps*={predicted(c):.7f}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole((1, 1, 1), 2, 0.25, 0.43):.6f}")
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    with Pool(6) as pool:
        ctl = pool.map(_ctl, [0.4165, 0.4168])
        print("control MAJ4 eta=0.25:", ctl, "stored 0.019033, 0.075863", flush=True)
        if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        outs = pool.map(run_case, list(CASES))
        R = {o["case"]: o for o in outs}
        for o in outs:
            print(_fmt(o), flush=True)
        pts = [(R[c]["eta"], R[c]["bracket"][k]) for c in ("G1", "G2", "G3") if R[c]["upstep_in_window"] for k in (0, 1)]
        wv = pool.map(whole_at, pts)
    wholes = {}
    for (eta, eps), v in zip(pts, wv):
        wholes.setdefault(str(eta), []).append(v)

    def contains(o):
        return o["upstep_in_window"] and o["bracket"][0] - TOL <= o["predicted"] <= o["bracket"][1] + TOL

    main_cases = ("G1", "G2", "G3")
    S = {}
    S["H1"] = (all(contains(R[c]) for c in main_cases), "; ".join(_fmt(R[c]) for c in main_cases))
    S["H2"] = (all(R[c]["upstep_in_window"] and abs(R[c]["jump_factor"] / 4 - 1) <= 0.02 for c in main_cases),
               "jump factors " + ", ".join(f"{c}: {R[c]['jump_factor']:.5f}" if R[c]["upstep_in_window"] else f"{c}: none" for c in main_cases))

    def mip_ok(c):
        o = R[c]
        if not o["upstep_in_window"]:
            return False
        bl, ab = o["mip_below"], o["mip_above"]
        return bl["num_parts"] == 2 and len(bl["rows"]) == 1 and bl["rows"][0] - 1 in o["least_pivotal_parties"] and ab["num_parts"] == 5
    S["H3"] = (all(mip_ok(c) for c in main_cases), "; ".join(f"{c}: below {R[c]['mip_below']} above {R[c]['mip_above']}" if R[c]["upstep_in_window"] else f"{c}: none" for c in main_cases))
    S["H4"] = (all(contains(R[c]) for c in ("G1b-01111", "G1b-10000")), "; ".join(_fmt(R[c]) for c in ("G1b-01111", "G1b-10000")))
    vis = {e: (v[1] / v[0] if v[0] > 0 else None) for e, v in wholes.items()}
    S["H5"] = (any(r is not None and r > 2.0 for e, r in vis.items() if e in ("0.15", "0.4")), "whole Phi ratio across the bracket by eta: " + ", ".join(f"{e}: {r:.4f}" for e, r in vis.items() if r))
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), cases=R, whole_phi_at_bracket_ends=wholes)
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {x: sum(1 for v in res["scores"].values() if v[0] == x) for x in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
