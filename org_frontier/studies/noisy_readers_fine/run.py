"""Finer flip probabilities between 0.7 and 0.9 for the readers of the learner (noisy_readers model, r = 0.1).

Run from the repo root: python org_frontier/studies/noisy_readers_fine/run.py [--quick] [--write]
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

ES = (0.75, 0.80, 0.85)
PAIRS = ((3, 1), (2, 1))
VARIANTS = ("and", "or")
WIDE = ROOT / "org_frontier/studies/noisy_readers_beyond/results/results.json"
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
    jobs = [(p, 0.1, v, e) for v in VARIANTS for e in (0.9,) + ES for p in PAIRS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["variant"], x["e"], (x["qc"], x["qt"])): x["whole_phi"] for x in done}
    wide = {(x["variant"], x["e"], (x["qc"], x["qt"])): x["whole_phi"]
            for x in json.loads(WIDE.read_text())["rows"] if x["r"] == 0.1 and x["e"] in (0.7, 0.9)}
    for k, v in wide.items():
        if k[1] == 0.9 and abs(g[k] - v) > 1e-6:
            raise SystemExit(f"C2 control failed: {k}")
    print("C2 e = 0.9 reproduces noisy_readers_beyond (four r = 0.1 cells): PASS")
    grid = (0.7,) + ES + (0.9,)

    def series(v, p):
        return [wide[(v, e, p)] if e in (0.7, 0.9) else g[(v, e, p)] for e in grid]

    rows = [x for x in done if x["e"] in ES]
    scores = {
        "H1": all(g[("or", 0.75, p)] <= PHI_EPS for p in PAIRS),
        "H2": all(g[("or", 0.85, p)] > PHI_EPS for p in PAIRS),
        "H3": all(g[("or", e, p)] <= wide[("or", 0.9, p)] + 1e-6 for e in (0.80, 0.85) for p in PAIRS),
        "H4": all(abs(g[("and", e, (2, 1))] - 0.025460564) <= 1e-6 for e in ES),
        "H5": all(a < b for a, b in zip(series("and", (3, 1)), series("and", (3, 1))[1:])),
        "H6": sum(x["top_ties"] == ["L"] for x in rows) <= 6,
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
            series={f"{v} {p}": dict(zip(map(str, grid), series(v, p))) for v in VARIANTS for p in PAIRS},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
