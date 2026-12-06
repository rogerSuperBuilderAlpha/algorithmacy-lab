"""Noise on the learner's own update: L' is flipped with probability g (readers exact).

Run from the repo root: python org_frontier/studies/noisy_learner/run.py [--quick] [--write]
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
from org_frontier.studies.noisy_readers import run as base  # noqa: E402

GS = (0.05, 0.1, 0.2)
PAIRS = ((3, 1), (2, 1))
VARIANTS = ("and", "or")
CELLS = base.CELLS
QUICK = (((2, 1), 0.1, "or", 0.1, (0, 0, 0, 0, 0)), ((2, 1), 0.1, "or", 0.2, (0, 0, 0, 0, 0)))
_orig = base.learner_tpm


def noisy_learner_tpm(qc, qt, r, variant, g):
    """Readers exact (e = 0); the learner's new value is flipped with probability g."""
    tpm = _orig(qc, qt, r, variant, 0.0)
    tpm[:, 4] = tpm[:, 4] * (1 - g) + (1 - tpm[:, 4]) * g
    return tpm


base.learner_tpm = noisy_learner_tpm  # `read` and `phi_at` look the function up at call time


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group phi in one state of two cases (narrower than the full run)
        for pair, r, v, g, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r={r} {v} g={g} state={''.join(map(str, st))} full-group phi={base.phi_at(pair, r, v, g, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = [(p, r, v, g) for v in VARIANTS for g in (0.0,) + GS for p, r in CELLS]
    with Pool(3) as pool:
        done = pool.starmap(base.read, jobs)
    for x in done:
        base.show(x)
    w = {(x["variant"], x["e"], (x["qc"], x["qt"]), x["r"]): x["whole_phi"] for x in done}  # "e" holds g here
    want = {"or": (0.0, 0.0, 0.005782, 0.022785), "and": (0.0, 0.0, 0.0, 0.0)}
    for v, vals in want.items():
        for (p, r), val in zip(CELLS, vals):
            if abs(w[(v, 0.0, p, r)] - val) > 1e-6:
                raise SystemExit(f"C2 control failed: {v} g=0 {p} r={r}")
    print("C2 g = 0 reproduces reader_mixes or+or+or and and+and+and: PASS")
    rows = [x for x in done if x["e"] > 0]
    scores = {
        "H1": all(w[("and", g, p, 0.0)] <= PHI_EPS for g in GS for p in PAIRS),
        "H2": all(w[("and", g, p, 0.1)] > PHI_EPS for g in GS for p in PAIRS),
        "H3": abs(w[("or", 0.1, (3, 1), 0.1)] - 0.0057823642) > 1e-6,
        "H4": w[("or", 0.1, (2, 1), 0.1)] < 0.022785,
        "H5": w[("or", 0.2, (2, 1), 0.1)] <= w[("or", 0.05, (2, 1), 0.1)],
        "H6": sum(x["top_ties"] == ["L"] for x in rows) <= 10,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("L alone in top:", sum(x["top_ties"] == ["L"] for x in rows), "of", len(rows))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        rows_out = [dict(x, g=x.pop("e")) for x in done]
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=rows_out), indent=1) + "\n")


if __name__ == "__main__":
    main()
