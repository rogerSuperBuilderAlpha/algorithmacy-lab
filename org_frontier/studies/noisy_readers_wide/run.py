"""Heavy noise on the readers of the learner: e = 0.3 and 0.5 in the noisy_readers model.

Run from the repo root: python org_frontier/studies/noisy_readers_wide/run.py [--quick] [--write]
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
from org_frontier.studies.noisy_readers.run import CELLS, PAIRS, RATES, VARIANTS, phi_at, read, show  # noqa: E402

ES = (0.3, 0.5)
CONTROL_E = 0.1
CONTROL = {("or", (3, 1), 0.1): 0.0057823642, ("or", (2, 1), 0.1): 0.022762, ("and", (2, 1), 0.1): 0.010431,
           ("and", (3, 1), 0.1): 0.000486}
QUICK = (((2, 1), 0.1, "and", 0.3, (0, 0, 0, 0, 0)), ((2, 1), 0.1, "or", 0.5, (0, 0, 0, 0, 0)))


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
    jobs = [(p, r, v, e) for v in VARIANTS for e in (CONTROL_E,) + ES for p, r in CELLS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["variant"], x["e"], (x["qc"], x["qt"]), x["r"]): x["whole_phi"] for x in done}
    for (v, p, r), val in CONTROL.items():
        if abs(g[(v, CONTROL_E, p, r)] - val) > 1e-6:
            raise SystemExit(f"C2 control failed: {v} e=0.1 {p} r={r}")
    print("C2 e = 0.1 reproduces noisy_readers (four r = 0.1 cells): PASS")
    rows = [x for x in done if x["e"] in ES]
    # e = 0.2 values come from noisy_readers/results.json
    prev = {(x["variant"], (x["qc"], x["qt"]), x["r"]): x["whole_phi"]
            for x in json.loads((ROOT / "org_frontier/studies/noisy_readers/results/results.json").read_text())["rows"] if x["e"] == 0.2}
    scores = {
        "H1": all(abs(g[("or", e, (3, 1), 0.1)] - 0.0057823642) <= 1e-6 for e in ES),
        "H2": g[("and", 0.5, (2, 1), 0.1)] > g[("and", 0.3, (2, 1), 0.1)] > 0.015000,
        "H3": g[("or", 0.5, (2, 1), 0.1)] < g[("or", 0.3, (2, 1), 0.1)] < 0.022626,
        "H4": all(g[(v, e, p, 0.0)] <= PHI_EPS for v in VARIANTS for e in ES for p in PAIRS),
        "H5": sum(x["top_ties"] == ["L"] for x in rows) <= 8,
        "H6": g[("and", 0.5, (3, 1), 0.1)] > 0.000554,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("L alone in top:", sum(x["top_ties"] == ["L"] for x in rows), "of", len(rows))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            e02_values={f"{k[0]} {k[1]} r={k[2]}": v for k, v in prev.items()},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
