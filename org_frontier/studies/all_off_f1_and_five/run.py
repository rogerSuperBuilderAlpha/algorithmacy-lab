"""Score all_off_f1_and_five (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/all_off_f1_and_five/run.py --quick
  python org_frontier/studies/all_off_f1_and_five/run.py --write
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
from org_frontier.studies.all_off_f1_and_five.derivation import CASES, predict_case  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import whole_mip  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "348e5b8c7c1b691136305346b924d5063aa227fe"
CACHE = Path("/workspace/votes_scratch/cache")
TOL = 1e-6
SLACK = 1e-7
CASE_NAMES = ("F15", "F30", "G20", "G30")
F_LIGHT = {3, 4}
G_LIGHT = {4, 5}


def state_phi(w, q, eta, eps, st):
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(w)))
    s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(len(w) + 1))))
    p = s.partition
    rows = [i for i, r in enumerate(p.cut_matrix(len(w) + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
    return (float(s.phi), getattr(p, "num_parts", None), rows)


def val_fn(w, q, eta, st, cache_path):
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}

    def val(eps):
        key = repr(round(float(eps), 12))
        if key not in cache:
            cache[key] = state_phi(w, q, eta, eps, st)
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache))
        rec = cache[key]
        return rec[0], rec[1], rec[2]

    return val


def run_case(name):
    pred = predict_case(name)
    w, q, eta, st = pred["w"], pred["q"], pred["eta"], pred["st"]
    lo, hi = pred["window"]
    path = CACHE / f"all_off_f1_and_five_{name}.json"
    val = val_fn(w, q, eta, st, path)
    a, b = val(lo), val(hi)
    out = dict(
        case=name,
        eta=eta,
        state="".join(str(x) for x in st),
        predicted=pred["eps"],
        ones_class=pred["ones_class"],
        two_light_eps=pred["two_light_eps"],
        window=[lo, hi],
        a=a[0],
        b=b[0],
        ratio=(b[0] / a[0]) if a[0] > 0 else None,
        mip_window_lo=dict(num_parts=a[1], rows=a[2]),
        mip_window_hi=dict(num_parts=b[1], rows=b[2]),
        jump_expected=pred["jump"],
    )
    type_lo, type_hi = (a[1], tuple(a[2]) if a[2] is not None else None), (b[1], tuple(b[2]) if b[2] is not None else None)
    if type_lo == type_hi:
        out["mip_change_in_window"] = False
        return out
    out["mip_change_in_window"] = True
    left, right = lo, hi
    while right - left > TOL:
        m = (left + right) / 2
        vm = val(m)
        if (vm[1], tuple(vm[2]) if vm[2] is not None else None) == type_lo:
            left = m
        else:
            right = m
    vlo, vhi = val(left), val(right)
    out.update(
        bracket=[left, right],
        bracket_values=[vlo[0], vhi[0]],
        jump_factor=(vhi[0] / vlo[0]) if vlo[0] > 0 else None,
        mip_below=dict(num_parts=vlo[1], rows=vlo[2]),
        mip_above=dict(num_parts=vhi[1], rows=vhi[2]),
    )
    return out


def _ctl(eps):
    return whole_mip((1, 1, 1, 1), 3, 0.25, eps)[0]


def in_bracket(eps, lo, hi):
    return (lo - SLACK) <= eps <= (hi + SLACK)


def step_ok(o, jump):
    if not o.get("mip_change_in_window"):
        return False
    if o.get("jump_factor") is None or abs(o["jump_factor"] / jump - 1) > 0.02:
        return False
    lo, hi = o["bracket"]
    if not in_bracket(o["predicted"], lo, hi):
        return False
    if in_bracket(o["ones_class"], lo, hi):
        return False
    return True


def mip_ok(name, o):
    if not o.get("mip_change_in_window"):
        return False
    bl, ab = o["mip_below"], o["mip_above"]
    if name in ("F15", "F30"):
        return bl["num_parts"] == 2 and bl["rows"] is not None and len(bl["rows"]) == 1 and bl["rows"][0] in F_LIGHT and ab["num_parts"] == 5
    return bl["num_parts"] == 2 and bl["rows"] is not None and len(bl["rows"]) == 1 and bl["rows"][0] in G_LIGHT and ab["num_parts"] == 6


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
                f"{p['case']} all-off eta={p['eta']} "
                f"pred={p['eps']:.10f} ones={p['ones_class']:.10f} "
                f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
            )
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole_mip((1, 1, 1), 2, 0.25, 0.43)[0]:.6f}")
        return
    if not args.write:
        raise SystemExit("pass --quick or --write")
    ctl = [_ctl(0.4165), _ctl(0.4168)]
    if abs(ctl[0] - 0.019033) > 1e-6 or abs(ctl[1] - 0.075863) > 1e-6:
        raise SystemExit(f"control failed: {ctl}")
    with Pool(2) as pool:
        rows = pool.map(run_case, CASE_NAMES)
    cases = {o["case"]: o for o in rows}
    scores = {}
    for hyp, name in (("H1", "F15"), ("H2", "F30"), ("H3", "G20"), ("H4", "G30")):
        o = cases[name]
        ok = step_ok(o, o["jump_expected"])
        if o.get("mip_change_in_window"):
            msg = f"{name}: bracket ({o['bracket'][0]:.10f}, {o['bracket'][1]:.10f}], jump {o['jump_factor']:.5f}, pred {o['predicted']:.10f}, ones {o['ones_class']:.10f}"
        else:
            msg = f"{name}: no MIP-type change in window (lo parts={o['mip_window_lo']['num_parts']}, hi parts={o['mip_window_hi']['num_parts']}, ratio {o['ratio']})"
        scores[hyp] = ["SUPPORTED" if ok else "REFUTED", msg]
    ok5 = all(mip_ok(n, cases[n]) for n in CASE_NAMES)
    scores["H5"] = [
        "SUPPORTED" if ok5 else "REFUTED",
        {n: (cases[n].get("mip_below"), cases[n].get("mip_above")) for n in CASE_NAMES},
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
