"""Prospective test of the MAJ3 boundary eps* = 0.5 - 0.5*eta + eta^2 (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/maj3_boundary_test/run.py --quick   # CI: two MAJ3 points at eta = 0.25, seconds
  python org_frontier/studies/maj3_boundary_test/run.py --write   # full run (a few minutes)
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
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "9b2f0bdcc579df98f0cf8f494b89cd3778812445"
JUMP = 1.5
TOL = 1e-6
ETAS = (0.15, 0.25, 0.30)
EPS_GRID = [round(0.400 + 0.005 * i, 3) for i in range(17)]
ETA_GRID_44 = [round(0.280 + 0.005 * i, 3) for i in range(13)]
ETA_GRID_43 = [round(0.10 + 0.01 * i, 2) for i in range(31)]


def formula(eta):
    return 0.5 - 0.5 * eta + eta * eta


def whole(eta, eps):
    tpm = noisy_tpm((1, 1, 1), 2, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(3))
    best = None
    for index in reachable_states(tpm, 4):
        st = tuple((index >> i) & 1 for i in range(4))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
        best = v if best is None or v > best else best
    return best


def _w(case):
    return whole(*case)


def steps(xs, vals):
    """Neighbouring pairs whose ratio is above JUMP (up) or below 1/JUMP (down): (x_lo, x_hi, ratio)."""
    out = []
    for i in range(len(xs) - 1):
        a, b = vals[i], vals[i + 1]
        if a > 0 and b > 0 and (b / a > JUMP or b / a < 1 / JUMP):
            out.append((xs[i], xs[i + 1], b / a))
    return out


def bisect(fn, lo, hi):
    """Bisect on whether fn(x) is above the geometric mean of fn at the two ends; returns the final bracket."""
    flo, fhi = fn(lo), fn(hi)
    mid_val = (flo * fhi) ** 0.5
    lo_high = flo > mid_val
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if (fn(m) > mid_val) == lo_high:
            lo = m
        else:
            hi = m
    return lo, hi


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eps in (0.43, 0.445):
            print(f"MAJ3 eta=0.25 eps={eps} whole={whole(0.25, eps):.6f}")
        return
    c15, c20 = whole(0.15, 0.44), whole(0.20, 0.44)
    print(f"control eta=0.15 eps=0.44 whole={c15:.6f} (stored 0.022776); eta=0.20 whole={c20:.6f} (stored 0.073984)")
    if abs(c15 - 0.022776) > 1e-6 or abs(c20 - 0.073984) > 1e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    with Pool(os.cpu_count() or 1) as pool:
        eps_vals = {eta: pool.map(_w, [(eta, e) for e in EPS_GRID]) for eta in ETAS}
        eta44_vals = pool.map(_w, [(h, 0.44) for h in ETA_GRID_44])
        eta43_vals = pool.map(_w, [(h, 0.43) for h in ETA_GRID_43])
    res = {"pyphi": version("pyphi"), "phi_eps": PHI_EPS, "hypotheses_commit": HYPOTHESES_COMMIT, "control": {"eta0.15_eps0.44": c15, "eta0.20_eps0.44": c20}}
    eps_found = {}
    for eta in ETAS:
        st = steps(EPS_GRID, eps_vals[eta])
        entry = {"formula": formula(eta), "grid": dict(zip(map(str, EPS_GRID), eps_vals[eta])), "steps": st}
        if len(st) >= 1:
            lo, hi = bisect(lambda e: whole(eta, e), st[0][0], st[0][1])
            entry["bracket"] = [lo, hi]
            entry["mid"] = (lo + hi) / 2
        eps_found[str(eta)] = entry
        print(f"eta={eta}: steps={[(a, b, round(r, 4)) for a, b, r in st]} bracket={entry.get('bracket')} formula={formula(eta):.6f}", flush=True)
    res["eps_steps"] = eps_found
    st44 = steps(ETA_GRID_44, eta44_vals)
    e44 = {"grid": dict(zip(map(str, ETA_GRID_44), eta44_vals)), "steps": st44}
    down = [s for s in st44 if s[2] < 1]
    if down:
        lo, hi = bisect(lambda h: whole(h, 0.44), down[0][0], down[0][1])
        e44["bracket"] = [lo, hi]
        e44["mid"] = (lo + hi) / 2
    res["eta_steps_eps0.44"] = e44
    st43 = steps(ETA_GRID_43, eta43_vals)
    res["eta_steps_eps0.43"] = {"grid": dict(zip(map(str, ETA_GRID_43), eta43_vals)), "steps": st43}
    print("eps=0.44 eta steps:", [(a, b, round(r, 4)) for a, b, r in st44], e44.get("bracket"))
    print("eps=0.43 eta steps:", st43)

    S = {}
    for name, eta, tol in (("H1", 0.25, 5e-4), ("H2", 0.15, 5e-4), ("H3", 0.30, 5e-4)):
        e = eps_found[str(eta)]
        S[name] = ("NOT TESTED (no step found)", None) if "mid" not in e else (abs(e["mid"] - e["formula"]) < tol, f"eta={eta}: measured {e['mid']:.7f}, formula {e['formula']:.7f}")
    if all("mid" in eps_found[str(h)] for h in ETAS):
        diffs = {h: abs(eps_found[str(h)]["mid"] - eps_found[str(h)]["formula"]) for h in ETAS}
        S["H4"] = (all(d < 1e-4 for d in diffs.values()), f"|measured - formula| = {diffs}")
    else:
        S["H4"] = ("NOT TESTED (no step found)", None)
    ok5 = all(len(eps_found[str(h)]["steps"]) == 1 and eps_found[str(h)]["steps"][0][2] > 1 and 2 <= eps_found[str(h)]["steps"][0][2] <= 4 for h in ETAS)
    S["H5"] = (ok5, {str(h): [round(s[2], 4) for s in eps_found[str(h)]["steps"]] for h in ETAS})
    S["H6"] = ("NOT TESTED (no drop found)", None) if "mid" not in e44 else (abs(e44["mid"] - 0.30) < 1e-4, f"drop at eta={e44['mid']:.7f}")
    S["H7"] = (len(st43) == 0, f"{len(st43)} pairs outside 1/1.5 .. 1.5 at eps=0.43")
    res["scores"] = {k: (("SUPPORTED" if v[0] is True else "REFUTED" if v[0] is False else v[0]), v[1]) for k, v in S.items()}
    for k, v in res["scores"].items():
        print(k, v[0], v[1])
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
