"""Test the table formula for the all-off joint-cut step (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/joint_cut_00000/run.py --quick   # CI: printed predictions plus a MAJ3 control point, seconds
  python org_frontier/studies/joint_cut_00000/run.py --write   # full run; Phi values cached under /workspace/votes_scratch/cache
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
from org_frontier.studies.joint_cut_00000.derivation import CASES, predict_case  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "829f9662d1667b634eeffe7d5261b57b08affbc8"
CACHE = Path("/workspace/votes_scratch/cache")
TOL = 1e-6
SLACK = 1e-7
W, Q = (3, 1, 1, 1), 4
ST = (0, 0, 0, 0, 0)
WEIGHT1_ROWS = {2, 3, 4}
CASE_NAMES = ("C10", "C15", "C20", "C40")


def state_phi(eta, eps):
    tpm = noisy_tpm(W, Q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    s = new_big_phi.sia(pyphi.Subsystem(net, ST, tuple(range(len(W) + 1))))
    p = s.partition
    rows = [i for i, r in enumerate(p.cut_matrix(len(W) + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
    return (float(s.phi), getattr(p, "num_parts", None), rows)


def run_case(name):
    pred = predict_case(name)
    eta = pred["eta"]
    lo, hi = pred["window"]
    path = CACHE / f"joint_cut_00000_{name}.json"
    cache = json.loads(path.read_text()) if path.exists() else {}

    def val(eps):
        key = repr(round(eps, 12))
        if key not in cache:
            cache[key] = state_phi(eta, eps)
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cache))
        return cache[key]

    a, b = val(lo), val(hi)
    out = dict(
        case=name, eta=eta, state="00000",
        predicted=pred["eps"], zeros_class=pred["zeros_class"], ones_class=pred["ones_class"],
        window=[lo, hi], a=a[0], b=b[0],
        ratio=b[0] / a[0] if a[0] > 0 else None,
        mip_window_lo=dict(num_parts=a[1], rows=a[2]),
        mip_window_hi=dict(num_parts=b[1], rows=b[2]),
    )
    # MIP-type change: 4-part on the left, 5-part on the right
    if not (a[1] == 4 and b[1] == 5):
        out["mip_change_in_window"] = False
        return out
    out["mip_change_in_window"] = True
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if val(m)[1] >= 5:
            hi = m
        else:
            lo = m
    vlo, vhi = val(lo), val(hi)
    out.update(
        bracket=[lo, hi], bracket_values=[vlo[0], vhi[0]],
        jump_factor=vhi[0] / vlo[0] if vlo[0] > 0 else None,
        mip_below=dict(num_parts=vlo[1], rows=vlo[2]),
        mip_above=dict(num_parts=vhi[1], rows=vhi[2]),
    )
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def _fmt(o):
    if o.get("mip_change_in_window"):
        return (
            f"{o['case']}: bracket ({o['bracket'][0]:.10f}, {o['bracket'][1]:.10f}], "
            f"jump {o['jump_factor']:.5f}, pred {o['predicted']:.10f}"
        )
    return (
        f"{o['case']}: no MIP-type change in window "
        f"(lo parts={o['mip_window_lo']['num_parts']}, hi parts={o['mip_window_hi']['num_parts']}, ratio {o['ratio']})"
    )


def in_bracket(value, o):
    if not o.get("mip_change_in_window"):
        return False
    lo, hi = o["bracket"]
    return (lo - SLACK) <= value <= (hi + SLACK)


def jump43(o):
    return o.get("mip_change_in_window") and o.get("jump_factor") and abs(o["jump_factor"] / (4 / 3) - 1) <= 0.02


def mip_ok(o):
    if not o.get("mip_change_in_window"):
        return False
    bl, ab = o["mip_below"], o["mip_above"]
    return (
        bl["num_parts"] == 4 and set(bl["rows"]) == WEIGHT1_ROWS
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
        for name in CASE_NAMES:
            p = predict_case(name)
            print(
                f"{p['case']} eta={p['eta']} state=00000 "
                f"pred={p['eps']:.10f} window=({p['window'][0]:.4f}, {p['window'][1]:.4f}]"
            )
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole((1, 1, 1), 2, 0.25, 0.43):.6f}")
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    with Pool(4) as pool:
        ctl = pool.map(_ctl, [0.4165, 0.4168])
        print("control MAJ4 eta=0.25:", ctl, "stored 0.019033, 0.075863", flush=True)
        if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        cases = {name: o for name, o in zip(CASE_NAMES, pool.map(run_case, CASE_NAMES))}
    for name in CASE_NAMES:
        print(_fmt(cases[name]), flush=True)

    def pos_and_jump(name):
        o = cases[name]
        return jump43(o) and in_bracket(o["predicted"], o), _fmt(o)

    S = {
        "H1": pos_and_jump("C10"),
        "H2": pos_and_jump("C15"),
        "H3": pos_and_jump("C20"),
        "H4": pos_and_jump("C40"),
        "H5": (
            all(mip_ok(cases[n]) for n in CASE_NAMES),
            {n: (cases[n].get("mip_below"), cases[n].get("mip_above")) for n in CASE_NAMES},
        ),
    }
    res = dict(
        pyphi=version("pyphi"),
        hypotheses_commit=HYPOTHESES_COMMIT,
        control=dict(measured=ctl, stored=[0.019033, 0.075863]),
        cases=cases,
    )
    res["scores"] = {
        k: ("SUPPORTED" if v[0] else "REFUTED", v[1] if isinstance(v[1], str) else v[1])
        for k, v in S.items()
    }
    res["counts"] = {x: sum(1 for v in res["scores"].values() if v[0] == x) for x in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    print("counts", res["counts"], flush=True)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
