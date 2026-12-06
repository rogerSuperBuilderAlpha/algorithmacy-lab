"""Prospective test of eps* = 0.5 - eta(1-2eta)/(n-1) for MAJ5 at eta = 0.15 and 0.30 (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj5_formula_test/run.py --quick   # CI: the two predicted values and the MAJ3 control, seconds
  python org_frontier/studies/maj5_formula_test/run.py --write   # full run (about 40 minutes: MAJ5 costs about 130 s per point)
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
HYPOTHESES_COMMIT = "2a88246ea116875c68fdf5ee83b72fc77fdf06da"
W5, Q5 = (1, 1, 1, 1, 1), 3
ETAS = (0.15, 0.30)
HALF = 0.004
SECTIONS, ROUNDS = 8, 4
CONTROL = ((0.465, 0.0032757), (0.470, 0.0152096))


def formula(eta, n=5):
    return 0.5 - eta * (1 - 2 * eta) / (n - 1)


def _w(a):
    eta, eps = a
    return whole(W5, Q5, eta, eps)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eta in ETAS:
            print(f"MAJ5 eta={eta} predicted eps*={formula(eta):.5f}")
        print(f"MAJ3 eta=0.25 eps=0.43 whole={whole((1, 1, 1), 2, 0.25, 0.43):.6f}")
        return
    jobs = [(0.25, e) for e, _ in CONTROL]
    for eta in ETAS:
        jobs += [(eta, formula(eta) - HALF), (eta, formula(eta) + HALF)]
    with Pool(8) as pool:
        vs = pool.map(_w, jobs)
        ctl = dict(zip((e for e, _ in CONTROL), vs[:2]))
        print("control", ctl, "stored", dict(CONTROL), flush=True)
        if any(abs(ctl[e] - s) > 1e-6 for e, s in CONTROL):
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        state = {}
        for i, eta in enumerate(ETAS):
            a, b = vs[2 + 2 * i], vs[3 + 2 * i]
            st = dict(eta=eta, eps_star=formula(eta), window=[formula(eta) - HALF, formula(eta) + HALF], a=a, b=b, ratio=b / a if a > 0 else None)
            st["passes"] = bool(a > 0 and b / a > 1.5)
            if st["passes"]:
                st.update(lo=st["window"][0], hi=st["window"][1], level=(a * b) ** 0.5, log=[])
            state[eta] = st
            print("window", eta, st["window"], a, b, st["ratio"], flush=True)
        for _ in range(ROUNDS):
            jobs, owners = [], []
            for eta, st in state.items():
                if st["passes"]:
                    for k in range(SECTIONS):
                        jobs.append((eta, st["lo"] + (st["hi"] - st["lo"]) * (k + 1) / (SECTIONS + 1)))
                        owners.append(eta)
            if not jobs:
                break
            vals = pool.map(_w, jobs)
            for eta, st in state.items():
                if not st["passes"]:
                    continue
                pts = [(j[1], v) for j, v, o in zip(jobs, vals, owners) if o == eta]
                st["log"].append(pts)
                lo, hi = st["lo"], st["hi"]
                for p, v in pts:  # whole Phi is below the level at the low end and above it at the high end
                    if v < st["level"]:
                        lo = p
                    else:
                        hi = p
                        break
                st["lo"], st["hi"] = lo, hi
                print("round", eta, lo, hi, flush=True)
    S = {}
    for h, eta in (("H1", 0.15), ("H2", 0.30)):
        st = state[eta]
        S[h] = (st["passes"], f"eta={eta}: window ({st['window'][0]:.5f}, {st['window'][1]:.5f}) ends {st['a']:.6f} and {st['b']:.6f}, ratio {st['ratio']:.3f}")
    for h, eta in (("H3", 0.15), ("H4", 0.30)):
        st = state[eta]
        if st["passes"]:
            ok = st["lo"] - 2e-6 <= st["eps_star"] <= st["hi"] + 2e-6
            S[h] = (ok, f"eta={eta}: predicted {st['eps_star']:.5f}; bracket ({st['lo']:.7f}, {st['hi']:.7f}]")
        else:
            S[h] = (False, f"eta={eta}: no up-step in the window, so no bracket")
    S["H5"] = (all(st["passes"] and st["ratio"] > 2 for st in state.values()), "ratios " + ", ".join(f"{eta}: {st['ratio']:.3f}" for eta, st in state.items()))
    res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=ctl,
               state={str(k): {kk: vv for kk, vv in v.items()} for k, v in state.items()})
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
