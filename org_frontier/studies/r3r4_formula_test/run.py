"""Does the candidate step formula eps* = 0.5 - eta(1-2eta)/(4-2eta) hold for R3 and R4 at eta = 0.05, 0.12, 0.45? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/r3r4_formula_test/run.py --quick   # CI: R3 at eta = 0.45, eps = 0.485 and 0.486, seconds
  python org_frontier/studies/r3r4_formula_test/run.py --write   # full run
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
HYPOTHESES_COMMIT = "4db1be2c26299186cb42e8ad5346c62036b78a77"
ETAS = (0.05, 0.12, 0.45)
TOL = 1e-6
STORED_BRACKET = (0.4642853, 0.4642859)


def formula(eta):
    return 0.5 - eta * (1 - 2 * eta) / (4 - 2 * eta)


def bisect(fn, lo, hi):
    flo, fhi = fn(lo), fn(hi)
    mid = (flo * fhi) ** 0.5
    lo_high = flo > mid
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if (fn(m) > mid) == lo_high:
            lo = m
        else:
            hi = m
    return lo, hi


def _w(case):
    return whole(*case)


def case_run(rule, eta, ep=None):
    w, q = RULES[rule]
    es = formula(eta) if ep is None else ep
    pts = {off: whole(w, q, eta, es + off) for off in (-0.01, -0.002, 0.002, 0.01)}
    lo, hi = bisect(lambda e: whole(w, q, eta, e), es - 0.01, es + 0.01)
    return dict(rule=rule, eta=eta, eps_star=es, bracket=[lo, hi], points={str(k): v for k, v in pts.items()})


def _c(args):
    return case_run(*args)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        w, q = RULES["R3"]
        for eps in (0.485, 0.486):
            print(f"R3 eta=0.45 eps={eps} whole={whole(w, q, 0.45, eps):.6f}")
        return
    ctl = case_run("R3", 0.25, 0.4642856)
    print("control R3 eta=0.25 bracket", ctl["bracket"], "stored", STORED_BRACKET)
    if abs(ctl["bracket"][0] - STORED_BRACKET[0]) > 2e-6 or abs(ctl["bracket"][1] - STORED_BRACKET[1]) > 2e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    jobs = [(r, eta) for r in ("R3", "R4") for eta in ETAS]
    with Pool(6) as pool:
        out = pool.map(_c, jobs)
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=ctl, cases=out)
    S = {}
    contain = {}
    for c in out:
        lo, hi = c["bracket"]
        contain[(c["rule"], c["eta"])] = lo - TOL <= c["eps_star"] <= hi + TOL
    for h, eta in (("H1", 0.05), ("H2", 0.12), ("H3", 0.45)):
        ok = [contain[(r, eta)] for r in ("R3", "R4")]
        S[h] = (all(ok), f"eta={eta}: formula {formula(eta):.7f}; brackets " + "; ".join(f"{c['rule']} ({c['bracket'][0]:.7f}, {c['bracket'][1]:.7f})" for c in out if c["eta"] == eta) + f"; contained {sum(ok)} of 2")
    ratios = [(c["rule"], c["eta"], c["points"]["0.002"] / c["points"]["-0.002"]) for c in out]
    S["H4"] = (all(r > 1.3 or r < 1 / 1.3 for _, _, r in ratios), "ratios " + ", ".join(f"{a} {b}: {r:.4f}" for a, b, r in ratios))
    S["H5"] = (all(r > 1 for _, _, r in ratios), f"{sum(1 for _, _, r in ratios if r > 1)} of 6 go up")
    same = 0
    tot = 0
    for eta in ETAS:
        a = next(c for c in out if c["rule"] == "R3" and c["eta"] == eta)
        b = next(c for c in out if c["rule"] == "R4" and c["eta"] == eta)
        for k in a["points"]:
            tot += 1
            same += abs(a["points"][k] - b["points"][k]) <= 1e-9
    S["H6"] = (same == tot, f"{same} of {tot} points equal to 1e-9")
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in res["scores"].items():
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
