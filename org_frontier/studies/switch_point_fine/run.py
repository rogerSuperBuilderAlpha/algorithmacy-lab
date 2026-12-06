"""Quiet-state switch point to 0.001 (see hypotheses.md, committed before this script ran).

Run from the repo root:
  python org_frontier/studies/switch_point_fine/run.py --quick   # CI: OR3 at x = 0.357 and 0.359, two states, ~10 s
  python org_frontier/studies/switch_point_fine/run.py --write   # full run (OR6 ~150 s per state per point)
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
PREV = ROOT / "org_frontier" / "studies" / "swap_switch_point" / "results" / "results.json"
HYPOTHESES_COMMIT = "d563b2bbdc1d7b0ed7f3155a3045ab5a4656211f"
REL = 1e-9
LOW = {3: 0.355, 4: 0.320, 5: 0.290, 6: 0.265}  # previous grid: quiet state strongest here
HIGH = {3: 0.360, 4: 0.325, 5: 0.295, 6: 0.270}  # previous grid: first switched point
GRID = {n: [round(LOW[n] + 0.001 * i, 3) for i in range(1, 5)] for n in LOW}
BOX = {3: (0.357, 0.359), 4: (0.322, 0.324), 5: (0.292, 0.294), 6: (0.267, 0.269)}


def build(n, x):
    tpm = noisy_tpm((1,) * n, 1, x, 0.0)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def phi_state(net, n, st):
    return float(new_big_phi.sia(pyphi.Subsystem(net, tuple(st), tuple(range(n + 1)))).phi)


def full_point(case):
    n, x = case
    tpm, net = build(n, x)
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = phi_state(net, n, st)
    best = max(out, key=lambda s: out[s])
    quiet, target = "0" * (n + 1), "0" + "1" * n
    return dict(n=n, x=x, whole_phi=out[best], strongest=best, quiet_phi=out[quiet], target_phi=out[target],
                quiet_is_strongest=bool(out[quiet] >= out[best] - REL * abs(out[best])), states=out)


def two_state(case):
    n, x, which = case
    _, net = build(n, x)
    st = (0,) * (n + 1) if which == "quiet" else (0,) + (1,) * n
    return dict(n=n, x=x, which=which, phi=phi_state(net, n, st))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for x in (0.357, 0.359):
            q, t = two_state((3, x, "quiet")), two_state((3, x, "target"))
            print(f"OR3 x={x} quiet={q['phi']:.6f} target={t['phi']:.6f}")
        return
    prev = json.loads(PREV.read_text())
    tasks6 = [(6, x, w) for x in GRID[6] for w in ("quiet", "target")]
    tasks = [(n, x) for n in (5, 4, 3) for x in GRID[n]]
    with Pool(os.cpu_count() or 1) as pool:
        r6 = pool.map_async(two_state, tasks6, chunksize=1)
        rf = pool.map_async(full_point, tasks, chunksize=1)
        rows6, rowsf = r6.get(), rf.get()
    full = {(r["n"], r["x"]): r for r in rowsf}
    six = {}
    for r in rows6:
        six.setdefault(r["x"], {})[r["which"]] = r["phi"]
    quiet_phi, target_phi, switched, switched2 = {}, {}, {}, {}
    for n in (3, 4, 5):
        quiet_phi[n] = {x: full[(n, x)]["quiet_phi"] for x in GRID[n]}
        target_phi[n] = {x: full[(n, x)]["target_phi"] for x in GRID[n]}
        switched[n] = {x: not full[(n, x)]["quiet_is_strongest"] for x in GRID[n]}
        switched2[n] = {x: full[(n, x)]["target_phi"] > full[(n, x)]["quiet_phi"] for x in GRID[n]}
    quiet_phi[6] = {x: six[x]["quiet"] for x in GRID[6]}
    target_phi[6] = {x: six[x]["target"] for x in GRID[6]}
    switched[6] = switched2[6] = {x: six[x]["target"] > six[x]["quiet"] for x in GRID[6]}
    sw, sw2, before_phi, after_phi = {}, {}, {}, {}
    for n in (3, 4, 5, 6):
        xs = GRID[n] + [HIGH[n]]
        flag = [switched[n].get(x, True) for x in xs]
        flag2 = [switched2[n].get(x, True) for x in xs]
        sw[n] = xs[flag.index(True)]
        sw2[n] = xs[flag2.index(True)]
        i = xs.index(sw[n])
        qprev = prev["quiet_phi"][str(n)]
        qb = quiet_phi[n][xs[i - 1]] if i > 0 else qprev[str(LOW[n])]
        qa = quiet_phi[n][sw[n]] if sw[n] in quiet_phi[n] else qprev[str(HIGH[n])]
        before_phi[n], after_phi[n] = qb, qa
    noreturn = {n: all(switched[n][x] == (x >= sw[n]) for x in GRID[n]) for n in (3, 4, 5, 6)}
    gaps = [round(sw[3] - sw[4], 3), round(sw[4] - sw[5], 3), round(sw[5] - sw[6], 3)]
    d1, d2 = round(gaps[0] - gaps[1], 3), round(gaps[1] - gaps[2], 3)
    scores = {
        "H1": (all(BOX[n][0] - 1e-9 <= sw[n] <= BOX[n][1] + 1e-9 for n in BOX), "; ".join(f"OR{n} {sw[n]} (box {BOX[n]})" for n in BOX)),
        "H2": (all(before_phi[n] > 0.1 and after_phi[n] < 0 for n in sw), "; ".join(f"OR{n} {before_phi[n]:.4f} -> {after_phi[n]:.4f}" for n in sw)),
        "H3": (0.003 - 1e-9 <= d1 <= 0.007 + 1e-9 and 0.003 - 1e-9 <= d2 <= 0.007 + 1e-9, f"gaps {gaps}; second differences {d1}, {d2}"),
        "H4": (sw[3] > sw[4] > sw[5] > sw[6] and gaps[0] > gaps[1] > gaps[2], f"switch {sw}, gaps {gaps}"),
        "H5": (all(noreturn.values()), f"no-return by n {noreturn}"),
        "H6": (sw[3] == sw2[3] and sw[4] == sw2[4], f"full {sw[3]}, {sw[4]}; two-state {sw2[3]}, {sw2[4]}"),
    }
    for n in (3, 4, 5, 6):
        print(f"OR{n} switch={sw[n]}")
        for x in GRID[n]:
            print(f"  x={x} quiet={quiet_phi[n][x]:.9f} target={target_phi[n][x]:.9f}" + (f" strongest={full[(n, x)]['strongest']}" if n < 6 else ""))
    for k, (ok, c) in scores.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()}, switch=sw, switch_two_state=sw2, gaps=gaps, second_differences=[d1, d2],
            quiet_before_switch=before_phi, quiet_at_switch=after_phi,
            quiet_phi={str(n): {str(x): v for x, v in d.items()} for n, d in quiet_phi.items()},
            target_phi={str(n): {str(x): v for x, v in d.items()} for n, d in target_phi.items()},
            full_runs=[full[k] for k in sorted(full)], six_party_two_state={str(x): v for x, v in six.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
