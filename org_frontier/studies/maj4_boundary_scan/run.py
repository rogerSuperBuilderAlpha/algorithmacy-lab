"""Where is the whole-Phi up-step of MAJ4 (weights (1,1,1,1), quota 3) in the flip noise eps at eta = 0.25 and 0.30? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj4_boundary_scan/run.py --quick   # CI: MAJ4 quota 3 at eta = 0.25 across the step, seconds
  python org_frontier/studies/maj4_boundary_scan/run.py --write   # full run (a few minutes)
"""
import argparse
import json
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "15aceb0a0111304c5ce4bc55d8d9e11c258aa5eb"
W4 = (1, 1, 1, 1)
ETAS = (0.25, 0.30)
GRID = [round(0.4 + 0.0025 * i, 4) for i in range(40)]
UP, TOL = 1.05, 1e-6
QUICK = ("0.4165", "0.4168")


def _w(a):
    q, eta, eps = a
    return whole(W4, q, eta, eps)


def _b(a):
    q, eta, lo, hi, flo, fhi = a
    mid = (flo * fhi) ** 0.5
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if _w((q, eta, m)) > mid:
            hi = m
        else:
            lo = m
    return lo, hi


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eps in (float(QUICK[0]), float(QUICK[1])):
            print(f"MAJ4 q=3 eta=0.25 eps={eps} whole={_w((3, 0.25, eps)):.6f}")
        return
    c = whole((1, 1, 1), 2, 0.25, 0.43)
    print(f"control MAJ3 eta=0.25 eps=0.43 {c:.6f} (stored 0.025077)")
    if abs(c - 0.025077) > 1e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    out = {}
    with Pool(8) as pool:
        v3 = {eta: pool.map(_w, [(3, eta, e) for e in GRID]) for eta in ETAS}
        v2 = pool.map(_w, [(2, 0.25, e) for e in GRID])
        for eta in ETAS:
            vals = v3[eta]
            ups = [(GRID[i], GRID[i + 1], vals[i], vals[i + 1]) for i in range(len(GRID) - 1) if vals[i] > 0 and vals[i + 1] / vals[i] > UP]
            brs = pool.map(_b, [(3, eta, a, b, fa, fb) for a, b, fa, fb in ups])
            out[str(eta)] = dict(grid_values=dict(zip(map(str, GRID), vals)),
                                 ups=[dict(pair=[a, b], values=[fa, fb], ratio=fb / fa, bracket=list(br)) for (a, b, fa, fb), br in zip(ups, brs)])
            print(eta, [(u["bracket"], round(u["ratio"], 3)) for u in out[str(eta)]["ups"]], flush=True)
        pts = [b for u in out["0.25"]["ups"] for b in u["bracket"]]
        d3 = pool.map(_w, [(3, 0.25, p) for p in pts])
        d2 = pool.map(_w, [(2, 0.25, p) for p in pts])
    worst = max([abs(a - b) for a, b in zip(v3[0.25], v2)] + [abs(a - b) for a, b in zip(d3, d2)])
    npts = len(GRID) + len(pts)
    S = {}
    firsts = {}
    scored = {}
    for eta in ETAS:
        scored[eta] = [u for u in out[str(eta)]["ups"] if u["pair"][1] <= 0.480 + 1e-9]
        firsts[eta] = scored[eta][0] if scored[eta] else None
    S["H1"] = (all(scored[e] for e in ETAS), f"up-steps with eps <= 0.480: " + ", ".join(f"eta={e}: {len(scored[e])}" for e in ETAS))
    S["H2"] = (all(len(scored[e]) == 1 for e in ETAS), "counts " + ", ".join(f"eta={e}: {len(scored[e])}" for e in ETAS))
    for h, eta, lo_b, hi_b in (("H3", 0.25, 0.4375, 0.46875), ("H4", 0.30, 0.44, 0.46625)):
        u = firsts[eta]
        if u is None:
            S[h] = (False, f"eta={eta}: no up-step")
        else:
            S[h] = (lo_b < u["bracket"][0] and u["bracket"][1] < hi_b, f"eta={eta}: bracket ({u['bracket'][0]:.7f}, {u['bracket'][1]:.7f}] against ({lo_b}, {hi_b})")
    S["H5"] = (worst <= 1e-9, f"{npts} compared points, largest quota-2 vs quota-3 difference {worst:.2e}")
    ok6 = {eta: v3[eta][-1] < v3[eta][0] for eta in ETAS}
    S["H6"] = (all(ok6.values()), ", ".join(f"eta={e}: {v3[e][0]:.6f} at 0.4000, {v3[e][-1]:.6f} at 0.4975" for e in ETAS))
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(maj3=c), etas=out, q2_eta025=dict(zip(map(str, GRID), v2)), worst_q2_q3=worst)
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
