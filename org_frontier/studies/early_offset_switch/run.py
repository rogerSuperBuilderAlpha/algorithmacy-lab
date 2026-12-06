"""Test the early-offset switches of states 01111 and 10000 at four new eta (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/early_offset_switch/run.py --quick   # CI: printed predictions plus a MAJ3 control point, seconds
  python org_frontier/studies/early_offset_switch/run.py --write   # full run; Phi values cached under /workspace/votes_scratch/cache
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
from org_frontier.studies.early_offset_switch.derivation import CASES, predict_case  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "c55832c1d58e3fd3a3118d61734814e19485a5bc"
CACHE = Path("/workspace/votes_scratch/cache")
TOL = 1e-6
SLACK = 1e-7
W, Q = (3, 1, 1, 1), 4
WEIGHT1_ROWS = {2, 3, 4}
CASE_NAMES = ("A17", "A18", "B206", "B212")
JUMP = 4


def state_phi(eta, eps, st):
    tpm = noisy_tpm(W, Q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(W)))
    s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(len(W) + 1))))
    p = s.partition
    rows = [i for i, r in enumerate(p.cut_matrix(len(W) + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
    return (float(s.phi), getattr(p, "num_parts", None), rows)


def run_case(name):
    pred = predict_case(name)
    eta, st = pred["eta"], pred["st"]
    lo, hi = pred["window"]
    path = CACHE / f"early_offset_switch_{name}.json"
    cache = json.loads(path.read_text()) if path.exists() else {}

    def val(eps):
        key = repr(round(eps, 12))
        if key not in cache:
            cache[key] = state_phi(eta, eps, st)
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cache))
        return cache[key]

    a, b = val(lo), val(hi)
    out = dict(
        case=name, eta=eta, state="".join(map(str, st)),
        predicted=pred["eps"], ones_class=pred["ones_class"],
        window=[lo, hi], a=a[0], b=b[0],
        ratio=b[0] / a[0] if a[0] > 0 else None,
        mip_window_lo=dict(num_parts=a[1], rows=a[2]),
        mip_window_hi=dict(num_parts=b[1], rows=b[2]),
    )
    if not (a[1] == 2 and b[1] == 5):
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
            f"jump {o['jump_factor']:.5f}, pred {o['predicted']:.10f}, ones {o['ones_class']:.10f}"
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


def jump_ok(o):
    return o.get("mip_change_in_window") and o.get("jump_factor") and abs(o["jump_factor"] / JUMP - 1) <= 0.02


def mip_ok(o):
    if not o.get("mip_change_in_window"):
        return False
    bl, ab = o["mip_below"], o["mip_above"]
    return (
        bl["num_parts"] == 2 and len(bl["rows"]) == 1 and bl["rows"][0] in WEIGHT1_ROWS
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
                f"{p['case']} {p['state']} eta={p['eta']} "
                f"pred={p['eps']:.10f} ones={p['ones_class']:.10f} "
                f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
            )
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole((1, 1, 1), 2, 0.25, 0.43):.6f}")
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    with Pool(3) as pool:
        ctl = pool.map(_ctl, [0.4165, 0.4168])
        print("control MAJ4 eta=0.25:", ctl, "stored 0.019033, 0.075863", flush=True)
        if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        cases = {name: o for name, o in zip(CASE_NAMES, pool.map(run_case, CASE_NAMES))}
    for name in CASE_NAMES:
        print(_fmt(cases[name]), flush=True)

    def pos_and_jump(name, exclude_ones=False):
        o = cases[name]
        ok = jump_ok(o) and in_bracket(o["predicted"], o)
        if exclude_ones:
            ok = ok and not in_bracket(o["ones_class"], o)
        return ok, _fmt(o)

    S = {
        "H1": pos_and_jump("A17", exclude_ones=True),
        "H2": pos_and_jump("A18", exclude_ones=False),
        "H3": pos_and_jump("B206", exclude_ones=True),
        "H4": pos_and_jump("B212", exclude_ones=False),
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
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1] if isinstance(v[1], str) else json.dumps(v[1], default=str)) for k, v in S.items()}
    res["scores"]["H5"] = ("SUPPORTED" if S["H5"][0] else "REFUTED", S["H5"][1])
    res["counts"] = {x: sum(1 for v in res["scores"].values() if v[0] == x) for x in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    print("counts", res["counts"], flush=True)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
