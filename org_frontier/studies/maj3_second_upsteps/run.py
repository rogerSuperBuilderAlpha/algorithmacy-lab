"""Does MAJ3 have a second up-step in the flip noise, and is its first up-step a factor of 3? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj3_second_upsteps/run.py --quick   # CI: MAJ3 at eta = 0.27, eps = 0.4375 and 0.4385, seconds
  python org_frontier/studies/maj3_second_upsteps/run.py --write   # full run (partial results are cached under /workspace/votes_scratch/cache so a restart resumes)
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
HYPOTHESES_COMMIT = "fdf96a140df4c48d0180507bebf45a13db72e273"
CACHE = Path("/workspace/votes_scratch/cache/maj3_second_upsteps.json")
W, Q = (1, 1, 1), 2
ETAS = (0.08, 0.18, 0.27, 0.38, 0.44)
GRID = [round(0.4 + 0.0025 * i, 4) for i in range(40)]
UP = 1.05
TOL = 1e-6


def formula(eta):
    return 0.5 - eta * (1 - 2 * eta) / 2


def _w(a):
    eta, eps = a
    return whole(W, Q, eta, eps)


def load():
    return json.loads(CACHE.read_text()) if CACHE.exists() else {}


def save(c):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(c))


def bisect(a):
    eta, lo, hi, flo, fhi = a
    mid = (flo * fhi) ** 0.5
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if _w((eta, m)) > mid:
            hi = m
        else:
            lo = m
    return lo, hi


def finder(pool, eta, cache):
    key = f"grid_{eta}"
    if key not in cache:
        cache[key] = pool.map(_w, [(eta, e) for e in GRID])
        save(cache)
    vals = cache[key]
    ups = [(GRID[i], GRID[i + 1], vals[i], vals[i + 1]) for i in range(len(GRID) - 1) if vals[i] > 0 and vals[i + 1] / vals[i] > UP]
    bk = f"brackets_{eta}"
    if bk not in cache:
        cache[bk] = pool.map(bisect, [(eta, a, b, fa, fb) for a, b, fa, fb in ups])
        save(cache)
    brs = cache[bk]
    ends = f"ends_{eta}"
    if ends not in cache:
        pts = [(eta, x) for br in brs for x in br]
        cache[ends] = pool.map(_w, pts)
        save(cache)
    ev = cache[ends]
    out = []
    for i, ((a, b, fa, fb), br) in enumerate(zip(ups, brs)):
        lo_v, hi_v = ev[2 * i], ev[2 * i + 1]
        out.append(dict(pair=[a, b], values=[fa, fb], ratio=fb / fa, bracket=list(br), bracket_values=[lo_v, hi_v], jump_factor=hi_v / lo_v))
    return vals, out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eps in (0.4375, 0.4385):
            print(f"MAJ3 eta=0.27 eps={eps} whole={_w((0.27, eps)):.6f}")
        return
    cache = load()
    with Pool(8) as pool:
        if "control" not in cache:
            cache["control"] = pool.map(_w, [(0.25, 0.43), (0.25, 0.445)])
            save(cache)
        c1, c2 = cache["control"]
        print(f"control MAJ3 eta=0.25: eps=0.43 {c1:.6f} (stored 0.025077); eps=0.445 {c2:.6f} (stored 0.062869)", flush=True)
        if abs(c1 - 0.025077) > 1e-6 or abs(c2 - 0.062869) > 1e-6:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        out = {}
        for eta in ETAS:
            vals, ups = finder(pool, eta, cache)
            out[str(eta)] = dict(formula=formula(eta), grid_values=dict(zip(map(str, GRID), vals)), ups=ups)
            print(eta, "formula", round(formula(eta), 7), [(u["bracket"], round(u["ratio"], 3), round(u["jump_factor"], 4)) for u in ups], flush=True)
    S = {}
    miss = []
    for eta in ETAS:
        e = out[str(eta)]
        if not any(u["bracket"][0] - 2e-6 <= e["formula"] <= u["bracket"][1] + 2e-6 for u in e["ups"][:1]):
            miss.append(eta)
    S["H1"] = (not miss, "first up-step bracket contains the formula at every eta" if not miss else f"missed at eta {miss}")
    counts = {eta: len(out[str(eta)]["ups"]) for eta in ETAS}
    S["H2"] = (all(n == 1 for n in counts.values()), f"up-steps found: {counts}")
    jf = {eta: (out[str(eta)]["ups"][0]["jump_factor"] if out[str(eta)]["ups"] else None) for eta in ETAS}
    S["H3"] = (not miss and all(v is not None and 2.91 <= v <= 3.09 for v in jf.values()), "jump factors " + ", ".join(f"{k}: {v:.4f}" for k, v in jf.items() if v))
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(measured=[c1, c2], stored=[0.025077, 0.062869]), etas=out)
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
