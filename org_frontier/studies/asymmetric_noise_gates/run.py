"""asymmetric_noise_gates: the #1419 party-noise grid on AND, OR, XOR and MAJ mediators, exact IIT-4.0.

python -m org_frontier.studies.asymmetric_noise_gates.run            # full run (256 cells), print
python -m org_frontier.studies.asymmetric_noise_gates.run --write    # also save results/results.json
python -m org_frontier.studies.asymmetric_noise_gates.run --quick    # control cells only
Hypotheses fixed in hypotheses.md (commit 2256b56b) before this file existed.
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.asymmetric_noise_gates._core import analyze, tpm_from_probs

LABELS = ("W", "S", "C")
GRID = (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5)
ROWS = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4)
TOL = 1e-9
GATES = {
    "AND": lambda x: x[0] & x[2],
    "OR": lambda x: x[0] | x[2],
    "XOR": lambda x: x[0] ^ x[2],
    "MAJ": lambda x: int(x[0] + x[1] + x[2] >= 2),
}


def noisy(f, eta):
    return lambda x: (1 - 2 * eta) * f(x) + eta


def cell(gate, ew, ec):
    probs = [noisy(lambda x: x[1], ew), GATES[gate], noisy(lambda x: x[1], ec)]
    r = analyze(tpm_from_probs(probs), LABELS)
    r.update(gate=gate, eta_W=ew, eta_C=ec)
    print(f"{gate} eta_W={ew:.2f} eta_C={ec:.2f} whole={r['whole_phi']:.6f} (state {r['whole_state']}) "
          f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}", flush=True)
    return r


def ridge(res, gate):
    ok, report = True, []
    for w in ROWS:
        vals = {c: res[(gate, w, c)]["whole_phi"] for c in GRID if c < 0.5}
        best = max(vals.values())
        on = vals[w] >= best - TOL
        argmax = [c for c, v in vals.items() if v >= best - TOL]
        report.append(f"row {w}: diag {vals[w]:.6f} max {best:.6f} at eta_C={argmax}")
        ok &= on
    return ok, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    res = {}
    for ew, ec in [(0.0, 0.0), (0.05, 0.05), (0.0, 0.05)]:
        res[("AND", ew, ec)] = cell("AND", ew, ec)
    c1 = (abs(res[("AND", 0.0, 0.0)]["whole_phi"] - 2.0) < 1e-6
          and abs(res[("AND", 0.05, 0.05)]["whole_phi"] - 1.671429) < 1e-6
          and abs(res[("AND", 0.0, 0.05)]["whole_phi"] - 0.879699) < 1e-6)
    print(f"C1 AND anchors from #1419: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    if a.quick:
        for g in ("OR", "XOR"):
            res[(g, 0.0, 0.0)] = cell(g, 0.0, 0.0)
        print("(quick: controls only; hypotheses are scored on the full run)")
        return
    for g in GATES:
        for ew in GRID:
            for ec in GRID:
                if (g, ew, ec) not in res:
                    res[(g, ew, ec)] = cell(g, ew, ec)
    h = {}
    d1 = max(max(abs(res[("OR", w, c)]["whole_phi"] - res[("AND", w, c)]["whole_phi"]),
                 abs(res[("OR", w, c)]["core_phi"] - res[("AND", w, c)]["core_phi"])) for w in GRID for c in GRID)
    print(f"H1 largest |OR - AND| (whole or core): {d1:.3e}")
    h["H1"] = d1 <= TOL
    d2 = max(max(abs(res[(g, w, c)]["whole_phi"] - res[(g, c, w)]["whole_phi"]),
                 abs(res[(g, w, c)]["core_phi"] - res[(g, c, w)]["core_phi"]))
             for g in ("XOR", "MAJ") for w in GRID for c in GRID)
    print(f"H2 largest mirror gap (XOR, MAJ): {d2:.3e}")
    h["H2"] = d2 <= TOL
    h["H3"] = all(r["whole_phi"] < TOL for (g, w, c), r in res.items() if 0.5 in (w, c))
    for g in ("AND", "XOR", "MAJ"):
        ok, rep = ridge(res, g)
        print(f"ridge {g}: {'on diagonal in every row' if ok else 'OFF diagonal in some row'}")
        for line in rep:
            print("   ", line)
        if g == "XOR":
            h["H4"] = ok
        if g == "MAJ":
            h["H5"] = ok
    pos = [k for k, r in res.items() if k[0] == "XOR" and r["whole_phi"] > TOL]
    print(f"XOR noiseless whole={res[('XOR', 0.0, 0.0)]['whole_phi']:.6f}; XOR cells with whole > 0: {len(pos)} of 64")
    h["H6"] = res[("XOR", 0.0, 0.0)]["whole_phi"] < TOL and len(pos) > 0
    for g in GATES:
        rises = sum(1 for w in GRID for c1_, c2_ in zip(GRID, GRID[1:])
                    if res[(g, w, c2_)]["whole_phi"] > res[(g, w, c1_)]["whole_phi"] + TOL)
        triads = sum(1 for (gg, w, c), r in res.items() if gg == g and r["core"] == "W+S+C")
        mx = max((r["whole_phi"], k[1], k[2]) for k, r in res.items() if k[0] == g)
        print(f"post hoc {g}: rises along eta_C {rises}; cells with core W+S+C {triads} of 64; "
              f"max whole {mx[0]:.6f} at ({mx[1]}, {mx[2]})")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
