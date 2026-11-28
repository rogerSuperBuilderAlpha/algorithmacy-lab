"""Up-step-only finder for R3 and R4 at eta = 0.03, 0.07, 0.33, 0.49 (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/r3r4_upstep_finder/run.py --quick   # CI: R3 at eta = 0.33, eps = 0.4660 and 0.4670, seconds
  python org_frontier/studies/r3r4_upstep_finder/run.py --write   # full run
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
from org_frontier.studies.maj3_other_rules.run import RULES, whole  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "d8127f129b4ab7c9927589f686d5256a3e8b40f8"
ETAS = (0.03, 0.07, 0.33, 0.49)
GRID = [round(0.4 + 0.0005 * i, 4) for i in range(200)]
UP = 1.05
TOL = 1e-6
STORED = (0.4642856, 0.4642862)


def formula(eta):
    return 0.5 - eta * (1 - 2 * eta) / (4 - 2 * eta)


def _w(a):
    rule, eta, eps = a
    w, q = RULES[rule]
    return whole(w, q, eta, eps)


def bisect(eta, lo, hi, flo, fhi):
    mid = (flo * fhi) ** 0.5
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if _w(("R3", eta, m)) > mid:
            hi = m
        else:
            lo = m
    return lo, hi


def _b(a):
    return bisect(*a)


def finder(pool, eta):
    vals = pool.map(_w, [("R3", eta, e) for e in GRID])
    ups = [(GRID[i], GRID[i + 1], vals[i], vals[i + 1]) for i in range(len(GRID) - 1) if vals[i] > 0 and vals[i + 1] / vals[i] > UP]
    brs = pool.map(_b, [(eta, a, b, fa, fb) for a, b, fa, fb in ups])
    return vals, [dict(pair=[a, b], values=[fa, fb], ratio=fb / fa, bracket=list(br)) for (a, b, fa, fb), br in zip(ups, brs)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eps in (0.466, 0.467):
            print(f"R3 eta=0.33 eps={eps} whole={_w(('R3', 0.33, eps)):.6f}")
        return
    out = {}
    with Pool(8) as pool:
        v25, u25 = finder(pool, 0.25)
        print("control eta=0.25 up-steps", [(u["pair"], u["bracket"]) for u in u25], flush=True)
        ctl_ok = any(abs(u["bracket"][0] - STORED[0]) <= 2e-6 and abs(u["bracket"][1] - STORED[1]) <= 2e-6 for u in u25)
        if not ctl_ok:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        for eta in ETAS:
            vals, ups = finder(pool, eta)
            pts = [(eps, ) for eps in GRID[::10]] + [(b,) for u in ups for b in u["bracket"]]
            r4 = pool.map(_w, [("R4", eta, p[0]) for p in pts])
            r3 = pool.map(_w, [("R3", eta, p[0]) for p in pts])
            worst = max(abs(a - b) for a, b in zip(r3, r4))
            out[str(eta)] = dict(formula=formula(eta), grid_values=dict(zip(map(str, GRID), vals)), ups=ups, r3_r4_points=len(pts), r3_r4_worst=worst)
            print(eta, "formula", round(formula(eta), 7), [(u["bracket"], round(u["ratio"], 3)) for u in ups], "R3-R4", worst, flush=True)
    S = {}
    for h, eta in (("H1", 0.03), ("H2", 0.07), ("H3", 0.33), ("H4", 0.49)):
        e = out[str(eta)]
        hit = [u for u in e["ups"] if u["bracket"][0] - 2e-6 <= e["formula"] <= u["bracket"][1] + 2e-6]
        S[h] = (bool(hit), f"eta={eta}: formula {e['formula']:.7f}; up-steps " + ", ".join(f"({u['bracket'][0]:.7f}, {u['bracket'][1]:.7f}) ratio {u['ratio']:.3f}" for u in e["ups"]))
    n_ups = {eta: len(out[str(eta)]["ups"]) for eta in (0.03, 0.07, 0.33)}
    S["H5"] = (all(n == 1 for n in n_ups.values()), f"up-steps found: {n_ups}")
    worst = max(e["r3_r4_worst"] for e in out.values())
    npts = sum(e["r3_r4_points"] for e in out.values())
    S["H6"] = (worst <= 1e-9, f"{npts} compared points, largest R3-R4 difference {worst:.2e}")
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(up_steps=u25, stored=STORED), etas=out)
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
