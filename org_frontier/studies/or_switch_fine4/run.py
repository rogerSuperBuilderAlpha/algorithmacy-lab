"""OR4, OR5 and OR6 quiet-state switch points to 0.0001, and the steps of 1/x (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/or_switch_fine4/run.py --quick   # CI: OR4 at x = 0.3208 and 0.3209, quiet and target, seconds
  python org_frontier/studies/or_switch_fine4/run.py --write   # full run (OR6 about 150 s per state per point)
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
HYPOTHESES_COMMIT = "3bdb096a031bede0a7f00fcff1f6209861ae9831"
REL = 1e-9
START = {4: 0.3200, 5: 0.2910, 6: 0.2670}
GRID = {n: [round(START[n] + 0.0001 * i, 4) for i in range(11)] for n in START}
S2, S3 = 0.409062, 0.357990  # bisected in or2_switch_test (post-hoc part)


def build(n, x):
    tpm = noisy_tpm((1,) * n, 1, x, 0.0)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def phi_state(net, n, st):
    return float(new_big_phi.sia(pyphi.Subsystem(net, tuple(st), tuple(range(n + 1)))).phi)


def two_state(case):
    n, x, which = case
    _, net = build(n, x)
    st = (0,) * (n + 1) if which == "quiet" else (0,) + (1,) * n
    return dict(n=n, x=x, which=which, phi=phi_state(net, n, st))


def full_point(case):
    n, x = case
    tpm, net = build(n, x)
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = phi_state(net, n, st)
    best = max(out, key=lambda s: out[s])
    quiet = "0" * (n + 1)
    return dict(n=n, x=x, whole_phi=out[best], strongest=best, quiet_phi=out[quiet],
                quiet_is_strongest=bool(out[quiet] >= out[best] - REL * abs(out[best])), states=out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for x in (0.3208, 0.3209):
            q, t = two_state((4, x, "quiet")), two_state((4, x, "target"))
            print(f"OR4 x={x} quiet={q['phi']:.6f} target={t['phi']:.6f}")
        return
    tasks = [(n, x, w) for n in (6, 5, 4) for x in GRID[n] for w in ("quiet", "target")]
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(two_state, tasks, chunksize=1)
    phi = {}
    for r in rows:
        phi.setdefault((r["n"], r["x"]), {})[r["which"]] = r["phi"]
    quiet = {n: {x: phi[(n, x)]["quiet"] for x in GRID[n]} for n in START}
    target = {n: {x: phi[(n, x)]["target"] for x in GRID[n]} for n in START}
    switched = {n: {x: target[n][x] > quiet[n][x] for x in GRID[n]} for n in START}
    sw, before, at = {}, {}, {}
    for n in START:
        xs = GRID[n]
        first = next((x for x in xs if switched[n][x]), None)
        sw[n] = first
        if first is not None and xs.index(first) > 0:
            i = xs.index(first)
            before[n], at[n] = quiet[n][xs[i - 1]], quiet[n][first]
        else:
            before[n] = at[n] = None
    # full-state check at the two bracketing points for n = 4
    full = {}
    if sw[4] is not None and GRID[4].index(sw[4]) > 0:
        pair = [GRID[4][GRID[4].index(sw[4]) - 1], sw[4]]
        with Pool(2) as pool:
            for r in pool.map(full_point, [(4, x) for x in pair]):
                full[r["x"]] = r
    noreturn = {n: sw[n] is not None and all(switched[n][x] == (x >= sw[n]) for x in GRID[n]) for n in START}
    ends = {n: (not switched[n][GRID[n][0]]) and switched[n][GRID[n][-1]] for n in START}
    S, NT, R = "SUPPORTED", "NOT TESTED", "REFUTED"
    steps = None
    if all(sw[n] is not None for n in START):
        s = {2: S2, 3: S3, 4: sw[4], 5: sw[5], 6: sw[6]}
        steps = {f"{n}->{n + 1}": 1 / s[n + 1] - 1 / s[n] for n in (2, 3, 4, 5)}
    dvals = list(steps.values()) if steps else None
    scores = {
        "H1": ((NT if sw[4] is None else (S if 0.3203 - 1e-9 <= sw[4] <= 0.3207 + 1e-9 else R)), f"OR4 first switched grid point {sw[4]} (box 0.3203 to 0.3207)"),
        "H2": ((NT if any(v is None for v in before.values()) else (S if all(before[n] > 0.1 and at[n] < 0 for n in START) else R)), f"quiet phi before -> at the switch: {{n: (before[n], at[n]) for n in START}}".replace("{n: (before[n], at[n]) for n in START}", str({n: (before[n], at[n]) for n in START}))),
        "H3": ((NT if dvals is None else (S if all(dvals[i] > dvals[i + 1] for i in range(3)) else R)), f"steps of 1/x {steps}"),
        "H4": ((NT if dvals is None else (S if 0.295 <= dvals[3] <= 0.315 else R)), f"5->6 step {None if dvals is None else dvals[3]} (box 0.295 to 0.315)"),
        "H5": ((NT if not full else (S if all(full[x]["quiet_is_strongest"] == (not switched[4][x]) for x in full) else R)), f"full-state quiet-is-strongest at the bracketing points {{x: full[x]['quiet_is_strongest'] for x in full}}".replace("{x: full[x]['quiet_is_strongest'] for x in full}", str({x: full[x]["quiet_is_strongest"] for x in full}))),
        "H6": (S if all(noreturn.values()) else R, f"no-return by n {noreturn}"),
        "H7": (S if all(ends.values()) else R, f"first point not switched and last switched, by n: {ends}"),
    }
    for n in (4, 5, 6):
        print(f"OR{n} switch={sw[n]}")
        for x in GRID[n]:
            print(f"  x={x} quiet={quiet[n][x]:.9f} target={target[n][x]:.9f}")
    for k, (ok, c) in scores.items():
        print(k, ok, c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ok for k, (ok, _) in scores.items()}, counts={k: c for k, (_, c) in scores.items()},
            switch=sw, steps_of_inverse=steps, quiet_before_switch=before, quiet_at_switch=at,
            quiet_phi={str(n): {str(x): v for x, v in d.items()} for n, d in quiet.items()},
            target_phi={str(n): {str(x): v for x, v in d.items()} for n, d in target.items()},
            full_runs_or4={str(x): v for x, v in full.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
