"""Where exactly does the quiet state stop being the strongest state? (see hypotheses.md, committed before this script ran)

Run from the repo root:
  python org_frontier/studies/swap_switch_point/run.py --quick   # CI: OR3 at x = 0.350 and 0.375, two states, ~10 s
  python org_frontier/studies/swap_switch_point/run.py --write   # full run (OR6 takes ~150 s per state per point)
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
HYPOTHESES_COMMIT = "6feeb104a70a40892da8d8e0175081bdbe393143"
REL = 1e-9
GRID = {3: [round(0.350 + 0.005 * i, 3) for i in range(6)], 4: [round(0.300 + 0.005 * i, 3) for i in range(6)],
        5: [round(0.275 + 0.005 * i, 3) for i in range(6)], 6: [round(0.240 + 0.005 * i, 3) for i in range(13)]}
H1_BOX = {3: (0.355, 0.370), 4: (0.305, 0.320), 5: (0.280, 0.295)}
H2_BOX = (0.265, 0.285)


def build(n, x):
    tpm = noisy_tpm((1,) * n, 1, x, 0.0)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def phi_state(net, n, st):
    return float(new_big_phi.sia(pyphi.Subsystem(net, tuple(st), tuple(range(n + 1)))).phi)


def full_point(case):
    """All reachable states for n = 3, 4, 5."""
    n, x = case
    tpm, net = build(n, x)
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = phi_state(net, n, st)
    best_state = max(out, key=lambda s: out[s])
    quiet, target = "0" * (n + 1), "0" + "1" * n
    return dict(n=n, x=x, kind="full", whole_phi=out[best_state], strongest=best_state, quiet_phi=out[quiet], target_phi=out[target],
                quiet_is_strongest=bool(out[quiet] >= out[best_state] - REL * abs(out[best_state])), states=out)


def two_state(case):
    n, x, which = case
    _, net = build(n, x)
    st = (0,) * (n + 1) if which == "quiet" else (0,) + (1,) * n
    return dict(n=n, x=x, which=which, phi=phi_state(net, n, st))


def first_switch(rows, key):
    """rows: list of (x, quiet_not_strongest bool) sorted by x."""
    for x, flag in rows:
        if flag:
            return x
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for x in (0.350, 0.375):
            q, t = two_state((3, x, "quiet")), two_state((3, x, "target"))
            print(f"OR3 x={x} quiet={q['phi']:.6f} target={t['phi']:.6f}")
        return
    tasks6 = [(6, x, w) for x in GRID[6] for w in ("quiet", "target")]
    tasks345 = [(n, x) for n in (5, 4, 3) for x in GRID[n]]
    with Pool(os.cpu_count() or 1) as pool:
        r6 = pool.map_async(two_state, tasks6, chunksize=1)
        r345 = pool.map_async(full_point, tasks345, chunksize=1)
        rows6, rows345 = r6.get(), r345.get()
    full = {(r["n"], r["x"]): r for r in rows345}
    six = {}
    for r in rows6:
        six.setdefault(r["x"], {})[r["which"]] = r["phi"]
    sw, sw2 = {}, {}
    quiet_phi, target_phi = {}, {}
    for n in (3, 4, 5):
        sw[n] = first_switch([(x, not full[(n, x)]["quiet_is_strongest"]) for x in GRID[n]], None)
        sw2[n] = first_switch([(x, full[(n, x)]["target_phi"] > full[(n, x)]["quiet_phi"]) for x in GRID[n]], None)
        quiet_phi[n] = {x: full[(n, x)]["quiet_phi"] for x in GRID[n]}
        target_phi[n] = {x: full[(n, x)]["target_phi"] for x in GRID[n]}
    sw[6] = sw2[6] = first_switch([(x, six[x]["target"] > six[x]["quiet"]) for x in GRID[6]], None)
    quiet_phi[6] = {x: six[x]["quiet"] for x in GRID[6]}
    target_phi[6] = {x: six[x]["target"] for x in GRID[6]}

    def jump_ok(n):
        xs = GRID[n]
        s = sw[n]
        if s is None or xs.index(s) == 0:
            return False
        before, after = xs[xs.index(s) - 1], s
        return quiet_phi[n][before] > 0.1 and quiet_phi[n][after] < 0

    h5_per = {}
    for n in (3, 4, 5):
        ok = 0
        for x in GRID[n]:
            r = full[(n, x)]
            if sw[n] is not None and x < sw[n]:
                ok += r["quiet_is_strongest"]
            elif sw[n] is not None:
                ok += (r["strongest"] == "0" + "1" * n)
        h5_per[n] = ok
    scores = {
        "H1": (all(sw[n] is not None and H1_BOX[n][0] - 1e-9 <= sw[n] <= H1_BOX[n][1] + 1e-9 for n in (3, 4, 5)),
               "; ".join(f"OR{n} {sw[n]} (box {H1_BOX[n]})" for n in (3, 4, 5))),
        "H2": (sw[6] is not None and H2_BOX[0] - 1e-9 <= sw[6] <= H2_BOX[1] + 1e-9, f"OR6 {sw[6]} (box {H2_BOX})"),
        "H3": (all(sw[n] is not None for n in (3, 4, 5, 6)) and sw[3] > sw[4] > sw[5] > sw[6] and
               (sw[3] - sw[4]) > (sw[4] - sw[5]) > (sw[5] - sw[6]), f"switch {sw}, gaps {[round(sw[a] - sw[b], 3) for a, b in ((3, 4), (4, 5), (5, 6)) if sw[a] and sw[b]]}"),
        "H4": (all(jump_ok(n) for n in (3, 4, 5, 6)), f"jump_ok {[jump_ok(n) for n in (3, 4, 5, 6)]}"),
        "H5": (all(h5_per[n] == 6 for n in (3, 4, 5)), f"consistent grid points per n {h5_per} (of 6 each)"),
        "H6": (all(sw[n] == sw2[n] for n in (3, 4, 5)), f"full {[sw[n] for n in (3, 4, 5)]} two-state {[sw2[n] for n in (3, 4, 5)]}"),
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
            counts={k: c for k, (_, c) in scores.items()}, switch=sw, switch_two_state=sw2,
            quiet_phi={str(n): {str(x): v for x, v in d.items()} for n, d in quiet_phi.items()},
            target_phi={str(n): {str(x): v for x, v in d.items()} for n, d in target_phi.items()},
            full_runs=[full[k] for k in sorted(full)], six_party_two_state={str(x): v for x, v in six.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
