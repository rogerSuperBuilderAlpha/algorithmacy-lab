"""Whole Φ of the "or" readers (noisy_readers model, r = 0.1) on a 0.01 grid of flip probabilities 0.75 to 0.90.

Run from the repo root: python org_frontier/studies/or_switch_on_grid/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import phi_at, read, show  # noqa: E402

GRID = tuple(round(0.75 + 0.01 * i, 2) for i in range(16))
PAIRS = ((3, 1), (2, 1))
CONTROL = {  # whole Φ of "or", r = 0.1, from noisy_readers_fine / noisy_readers_beyond (6 places)
    ((3, 1), 0.75): 0.0, ((3, 1), 0.80): 0.000561, ((3, 1), 0.85): 0.000524, ((3, 1), 0.90): 0.000489,
    ((2, 1), 0.75): 0.0, ((2, 1), 0.80): 0.0, ((2, 1), 0.85): 0.017006, ((2, 1), 0.90): 0.010443,
}
QUICK = (((2, 1), 0.1, "or", 0.85, (0, 1, 1, 1, 0)), ((3, 1), 0.1, "or", 0.80, (0, 1, 1, 1, 0)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group phi in one state of two cases (narrower than the full run)
        for pair, r, v, e, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r={r} {v} e={e} state={''.join(map(str, st))} full-group phi={phi_at(pair, r, v, e, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = [(p, 0.1, "or", e) for e in GRID for p in PAIRS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {((x["qc"], x["qt"]), x["e"]): x["whole_phi"] for x in done}
    for k, v in CONTROL.items():
        if abs(g[k] - v) > 1e-6:
            raise SystemExit(f"CONTROL failed: {k}: got {g[k]:.9f}, expected {v}")
    print("CONTROLS (8 grid points reproduce earlier studies to 1e-6): PASS")
    on = {p: [e for e in GRID if g[(p, e)] > PHI_EPS] for p in PAIRS}
    first = {p: (on[p][0] if on[p] else None) for p in PAIRS}
    ser = {p: [g[(p, e)] for e in GRID] for p in PAIRS}
    best = {p: GRID[max(range(len(GRID)), key=lambda i: ser[p][i])] for p in PAIRS}

    def contiguous(p):
        return on[p] == [e for e in GRID if e >= first[p]] if on[p] else False

    def peak_state_ok(p):
        for x in done:
            if (x["qc"], x["qt"]) == p and x["whole_phi"] > PHI_EPS:
                s = max(x["states"], key=lambda s: s["full_phi"])
                if s["state"] != [0, 1, 1, 1, 0]:
                    return False
        return True

    s31 = ser[(3, 1)]
    i0 = GRID.index(first[(3, 1)]) if first[(3, 1)] is not None else None
    scores = {
        "H1": first[(3, 1)] in (0.76, 0.77, 0.78),
        "H2": first[(2, 1)] in (0.82, 0.83, 0.84),
        "H3": i0 is not None and all(s31[i + 1] <= s31[i] + 1e-9 for i in range(i0, len(GRID) - 1)),
        "H4": best[(2, 1)] in (0.84, 0.85, 0.86),
        "H5": all(contiguous(p) for p in PAIRS),
        "H6": all(peak_state_ok(p) for p in PAIRS),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("first on:", first, "| argmax:", best)
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            first_on={str(p): first[p] for p in PAIRS}, argmax={str(p): best[p] for p in PAIRS},
            series={str(p): dict(zip(map(str, GRID), ser[p])) for p in PAIRS},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
