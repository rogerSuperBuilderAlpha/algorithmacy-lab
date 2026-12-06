"""OR6 quiet-state switch to better than 1e-6, by parallel sectioning (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/or6_bisect/run.py --quick   # CI: OR5 quiet state at x = 0.29164 and 0.29165, seconds
  python org_frontier/studies/or6_bisect/run.py --write   # full run (three rounds of 7 OR6 points, about 150 s per point per round)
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

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.or_switch_fine4.run import build, phi_state  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "6f6a2e80e5712dfcb0e8c03fde0b835a3c07f997"
LO0, HI0 = 0.2679, 0.2680
STORED = {0.2679: 0.5081890549144839, 0.2680: -0.18469650752004174}
S5, D3, D4, R3, R2 = 0.2916480, 0.323537, 0.311875, 0.964, 0.928  # from or_switch_fine4 post-hoc (bisected)
ROUNDS = 3
PARTS = 8


def quiet(case):
    n, x = case
    _, net = build(n, x)
    return float(phi_state(net, n, (0,) * (n + 1)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for x in (0.29164, 0.29165):
            print(f"OR5 x={x} quiet={quiet((5, x)):.6f}")
        return
    with Pool(8) as pool:
        ctrl = pool.map(quiet, [(6, LO0), (6, HI0)])
        print(f"control OR6 quiet at 0.2679 = {ctrl[0]:.9f} (stored {STORED[0.2679]:.9f}); at 0.2680 = {ctrl[1]:.9f} (stored {STORED[0.2680]:.9f})", flush=True)
        if abs(ctrl[0] - STORED[0.2679]) > 1e-6 or abs(ctrl[1] - STORED[0.2680]) > 1e-6:
            raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
        lo, hi = LO0, HI0
        probes = []
        monotone = True
        for r in range(ROUNDS):
            xs = [lo + (hi - lo) * k / PARTS for k in range(1, PARTS)]
            vals = pool.map(quiet, [(6, x) for x in xs])
            probes.append(dict(round=r + 1, x=xs, quiet=vals))
            flags = ["before" if v > 0.1 else "after" if v < 0 else "between" for v in vals]
            first_after = next((i for i, f in enumerate(flags) if f != "before"), len(flags))
            if any(f != "before" for f in flags[:first_after]) or any(f != "after" for f in flags[first_after:]):
                monotone = False
            new_lo = xs[first_after - 1] if first_after > 0 else lo
            new_hi = xs[first_after] if first_after < len(xs) else hi
            lo, hi = new_lo, new_hi
            print(f"round {r + 1}: flags={flags} -> bracket ({lo:.9f}, {hi:.9f}]", flush=True)
    # end bracket probes: values at the final lo and hi
    allp = {x: v for p in probes for x, v in zip(p["x"], p["quiet"])}
    q_lo, q_hi = allp.get(lo, ctrl[0]), allp.get(hi, ctrl[1])
    s6 = hi
    d5 = 1 / s6 - 1 / S5
    ratio = d5 / D4
    res = dict(pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, control=dict(q_0_2679=ctrl[0], q_0_2680=ctrl[1]),
               probes=probes, bracket=[lo, hi], quiet_at_lo=q_lo, quiet_at_hi=q_hi, d5=d5, d5_over_d4=ratio)
    S = {}
    S["H1"] = ((lo + hi) / 2 > 0.26795, f"bracket ({lo:.9f}, {hi:.9f}], cell fraction {((lo + hi) / 2 - LO0) / (HI0 - LO0):.4f}")
    S["H2"] = (monotone, "all probes before > 0.1 or after < 0, one transition per round" if monotone else "a probe was between 0 and 0.1 or the order was not monotone")
    S["H3"] = (abs(q_lo - STORED[0.2679]) < 0.003 and abs(q_hi - STORED[0.2680]) < 0.003, f"quiet at lo {q_lo:.6f}, at hi {q_hi:.6f}")
    S["H4"] = (0.3025 <= d5 <= 0.3040, f"d5 = {d5:.6f}")
    S["H5"] = (R3 < ratio < 1, f"d5/d4 = {ratio:.6f} vs d4/d3 = {R3}")
    S["H6"] = (ratio - R3 < R3 - R2, f"d5/d4 - d4/d3 = {ratio - R3:.6f} vs {R3 - R2:.3f}")
    S["H7"] = (hi - lo < 1e-6, f"width {hi - lo:.3e}")
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in res["scores"].items():
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
