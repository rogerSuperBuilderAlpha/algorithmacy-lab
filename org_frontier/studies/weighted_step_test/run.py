"""Test the least-pivotal-party step formula on four-party weighted rules (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/weighted_step_test/run.py --quick   # CI: the predictions for the six cases and a MAJ3 control point, seconds
  python org_frontier/studies/weighted_step_test/run.py --write   # full run; every Phi value is cached under /workspace/votes_scratch/cache so a restart resumes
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

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402
from org_frontier.studies.weighted_step_test.derivation import least_pivotal, step  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "1cc1919aa7450f04b645f72dd50f5f82914151ab"
CACHE = Path("/workspace/votes_scratch/cache")
HALF = 1e-4
TOL = 1e-6
# name: (weights, quota, eta, class, window ratio threshold)
CASES = {
    "E1": ((2, 1, 1, 1), 3, 0.15, "ones", 2.0), "E2": ((2, 1, 1, 1), 4, 0.30, "ones", 2.0),
    "F1": ((2, 2, 1, 1), 4, 0.15, "ones", 2.0), "F2": ((3, 1, 1, 1), 4, 0.30, "ones", 2.0),
    "Z1": ((2, 1, 1, 1), 4, 0.30, "zeros", 1.02), "Z2": ((2, 2, 1, 1), 4, 0.15, "zeros", 1.02),
}
ONES = ("E1", "E2", "F1", "F2")


def predicted(case):
    w, q, eta, cls, _ = CASES[case]
    return step(w, q, eta, cls)


def whole_mip(w, q, eta, eps):
    """whole Phi plus the partition type of the state that sets it: (phi, num_parts, rows with cut connections)."""
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best = None
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1))))
        v = float(s.phi)
        if best is None or v > best[0]:
            p = s.partition
            if hasattr(p, "num_parts"):
                rows = [i for i, r in enumerate(p.cut_matrix(n + 1)) if any(r)]
                best = (v, int(p.num_parts), rows, list(st))
            else:
                best = (v, None, None, list(st))
    return best


def run_case(case):
    w, q, eta, cls, thr = CASES[case]
    ps = predicted(case)
    path = CACHE / f"weighted_step_test_{case}.json"
    cache = json.loads(path.read_text()) if path.exists() else {}

    def val(eps):
        key = repr(round(eps, 12))
        if key not in cache:
            cache[key] = whole_mip(w, q, eta, eps)
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cache))
        return cache[key]

    lo, hi = ps - HALF, ps + HALF
    a, b = val(lo), val(hi)
    out = dict(case=case, weights=list(w), quota=q, eta=eta, cls=cls, predicted=ps, least_pivotal_parties=least_pivotal(w, q, eta, cls),
               window=[lo, hi], a=a[0], b=b[0], ratio=b[0] / a[0] if a[0] > 0 else None, threshold=thr)
    if not (a[0] > 0 and b[0] / a[0] > thr):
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
               mip_below=dict(num_parts=vlo[1], rows=vlo[2], state=vlo[3]), mip_above=dict(num_parts=vhi[1], rows=vhi[2], state=vhi[3]))
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def _fmt(o):
    if o["upstep_in_window"]:
        return f"{o['case']}: bracket ({o['bracket'][0]:.7f}, {o['bracket'][1]:.7f}] vs predicted {o['predicted']:.7f}"
    return f"{o['case']}: no up-step in window around {o['predicted']:.7f} (ratio {o['ratio']:.3f})"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for c in CASES:
            w, q, eta, cls, _ = CASES[c]
            print(f"{c} w={'-'.join(map(str, w))} q={q} eta={eta} {cls} predicted eps*={predicted(c):.7f}")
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
        print(_fmt(o), "jump", o.get("jump_factor"), flush=True)

    def contains(o):
        return o["upstep_in_window"] and o["bracket"][0] - TOL <= o["predicted"] <= o["bracket"][1] + TOL

    S = {}
    S["H1"] = (all(contains(R[c]) for c in ("E1", "E2")), "; ".join(_fmt(R[c]) for c in ("E1", "E2")))
    S["H2"] = (all(contains(R[c]) for c in ("F1", "F2")), "; ".join(_fmt(R[c]) for c in ("F1", "F2")))
    jf = {c: (R[c]["jump_factor"] if R[c]["upstep_in_window"] else None) for c in ONES}
    S["H3"] = (all(v is not None and abs(v / 4 - 1) <= 0.02 for v in jf.values()), "jump factors " + ", ".join(f"{c}: {v:.4f}" if v else f"{c}: none" for c, v in jf.items()))

    def mip_ok(c):
        o = R[c]
        if not o["upstep_in_window"]:
            return False
        below, above = o["mip_below"], o["mip_above"]
        return (below["num_parts"] == 2 and len(below["rows"]) == 1 and below["rows"][0] - 1 in o["least_pivotal_parties"]
                and above["num_parts"] == 5)
    S["H4"] = (all(mip_ok(c) for c in ONES), "; ".join(f"{c}: below {R[c]['mip_below']} above {R[c]['mip_above']} least-pivotal {R[c]['least_pivotal_parties']}" if R[c]["upstep_in_window"] else f"{c}: no up-step" for c in ONES))
    S["H5"] = (all(contains(R[c]) for c in ("Z1", "Z2")), "; ".join(_fmt(R[c]) for c in ("Z1", "Z2")))
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=ctl, stored=[0.019033, 0.075863]), cases=R)
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {x: sum(1 for v in res["scores"].values() if v[0] == x) for x in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
