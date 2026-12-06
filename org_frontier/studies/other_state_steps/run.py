"""Bisect per-state steps of (3,1,1,1) q=4 in states 01111, 10000 and 00000 (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/other_state_steps/run.py --quick   # CI: the predictions and a MAJ3 control point, seconds
  python org_frontier/studies/other_state_steps/run.py --write   # full run; every Phi value is cached under /workspace/votes_scratch/cache so a restart resumes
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
HYPOTHESES_COMMIT = "edb5bd4381381881696374bd8055a95821fb2a0e"
CACHE = Path("/workspace/votes_scratch/cache")
HALF = 1e-4
TOL = 1e-6
W, Q = (3, 1, 1, 1), 4
# name: (eta, state bits as (S, p1, p2, p3, p4), class)
CASES = {
    "A15": (0.15, (0, 1, 1, 1, 1), "ones"),
    "A40": (0.40, (0, 1, 1, 1, 1), "ones"),
    "B40": (0.40, (1, 0, 0, 0, 0), "ones"),
    "B15-ones": (0.15, (1, 0, 0, 0, 0), "ones"),
    "B15-zeros": (0.15, (1, 0, 0, 0, 0), "zeros"),
    "C15": (0.15, (0, 0, 0, 0, 0), "zeros"),
    "C30": (0.30, (0, 0, 0, 0, 0), "zeros"),
    "C40": (0.40, (0, 0, 0, 0, 0), "zeros"),
}


def predicted(case):
    eta, _st, cls = CASES[case]
    return step(W, Q, eta, cls)


def state_phi(eta, eps, st):
    """Phi of one state: (phi, num_parts, rows with cut connections)."""
    tpm = noisy_tpm(W, Q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(len(W) + 1))))
    p = s.partition
    rows = [i for i, r in enumerate(p.cut_matrix(len(W) + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
    return (float(s.phi), getattr(p, "num_parts", None), rows)


def run_case(case):
    eta, st, cls = CASES[case]
    ps = predicted(case)
    path = CACHE / f"other_state_steps_{case}.json"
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
    out = dict(
        case=case, eta=eta, state="".join(map(str, st)), cls=cls, predicted=ps,
        least_pivotal_parties=least_pivotal(W, Q, eta, cls),
        window=[lo, hi], a=a[0], b=b[0], ratio=b[0] / a[0] if a[0] > 0 else None,
        mip_window_lo=dict(num_parts=a[1], rows=a[2]),
        mip_window_hi=dict(num_parts=b[1], rows=b[2]),
    )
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
    out.update(
        bracket=[lo, hi], bracket_values=[vlo[0], vhi[0]], jump_factor=vhi[0] / vlo[0],
        mip_below=dict(num_parts=vlo[1], rows=vlo[2]),
        mip_above=dict(num_parts=vhi[1], rows=vhi[2]),
    )
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def _fmt(o):
    if o.get("upstep_in_window"):
        return (
            f"{o['case']}: bracket ({o['bracket'][0]:.7f}, {o['bracket'][1]:.7f}] "
            f"vs predicted {o['predicted']:.7f}, jump {o['jump_factor']:.5f}"
        )
    return f"{o['case']}: no up-step in window around {o['predicted']:.7f} (ratio {o['ratio']})"


def contains(o):
    return o.get("upstep_in_window") and o["bracket"][0] - TOL <= o["predicted"] <= o["bracket"][1] + TOL


def jump4(o):
    return o.get("upstep_in_window") and abs(o["jump_factor"] / 4 - 1) <= 0.02


def mip_ok(o):
    if not o.get("upstep_in_window"):
        return False
    bl, ab = o["mip_below"], o["mip_above"]
    return (
        bl["num_parts"] == 2 and len(bl["rows"]) == 1
        and bl["rows"][0] - 1 in o["least_pivotal_parties"]
        and ab["num_parts"] == 5
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for c, (eta, st, cls) in CASES.items():
            print(f"{c} eta={eta:.2f} state={''.join(map(str, st))} class={cls} predicted eps*={predicted(c):.7f}")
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

    S = {}
    h1_cases = ("A15", "A40")
    S["H1"] = (
        all(contains(R[c]) and jump4(R[c]) and mip_ok(R[c]) for c in h1_cases),
        "; ".join(_fmt(R[c]) + (f" mip_below={R[c].get('mip_below')} mip_above={R[c].get('mip_above')}" if R[c].get("upstep_in_window") else "") for c in h1_cases),
    )
    S["H2"] = (
        contains(R["B40"]) and jump4(R["B40"]) and mip_ok(R["B40"]),
        _fmt(R["B40"]) + (f" mip_below={R['B40'].get('mip_below')} mip_above={R['B40'].get('mip_above')}" if R["B40"].get("upstep_in_window") else ""),
    )
    S["H3"] = (
        not R["B15-ones"]["upstep_in_window"],
        _fmt(R["B15-ones"]) + f" mip_window_lo={R['B15-ones']['mip_window_lo']} mip_window_hi={R['B15-ones']['mip_window_hi']}",
    )
    S["H4"] = (
        contains(R["B15-zeros"]) and jump4(R["B15-zeros"]),
        _fmt(R["B15-zeros"]),
    )
    h5_cases = ("C15", "C30", "C40")
    S["H5"] = (
        all(contains(R[c]) and jump4(R[c]) for c in h5_cases),
        "; ".join(_fmt(R[c]) for c in h5_cases),
    )
    res = dict(
        pyphi=version("pyphi"),
        hypotheses_commit=HYPOTHESES_COMMIT,
        control=dict(measured=ctl, stored=[0.019033, 0.075863]),
        cases=R,
    )
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {x: sum(1 for v in res["scores"].values() if v[0] == x) for x in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    print("counts", res["counts"], flush=True)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
