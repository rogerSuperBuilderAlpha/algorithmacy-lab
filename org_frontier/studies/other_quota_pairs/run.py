"""Other quota pairs for the noisy readers (r = 0.1): whole Φ for "and" and "or" readers at e = 0.0, 0.1, 0.5, 0.9.

Run from the repo root: python org_frontier/studies/other_quota_pairs/run.py [--quick] [--write]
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

NEW = ((3, 2), (1, 2), (1, 3), (2, 3), (1, 1), (2, 2), (3, 3))
OLD = ((3, 1), (2, 1))
ES = (0.0, 0.1, 0.5, 0.9)
VARIANTS = ("and", "or")
STORED = [ROOT / f"org_frontier/studies/{s}/results/results.json"
          for s in ("noisy_readers", "noisy_readers_wide", "noisy_readers_beyond")]
QUICK = (((3, 2), "or", 0.0, (1, 0, 0, 0, 0)), ((1, 2), "or", 0.0, (0, 0, 0, 0, 0)))


def stored():
    out = {}
    for p in STORED:
        for x in json.loads(p.read_text())["rows"]:
            if x["r"] == 0.1 and x["e"] in ES:
                out[(x["variant"], (x["qc"], x["qt"]), x["e"])] = x["whole_phi"]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group phi in one state of two cases (narrower than the full run)
        for pair, v, e, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r=0.1 {v} e={e} state={''.join(map(str, st))} full-group phi={phi_at(pair, 0.1, v, e, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = [(p, 0.1, v, e) for p in OLD + NEW for v in VARIANTS for e in ES]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["variant"], (x["qc"], x["qt"]), x["e"]): x["whole_phi"] for x in done}
    ref = stored()
    ctl = [(k, ref[k]) for k in ref if k[1] in OLD]
    assert len(ctl) == 16, len(ctl)
    for k, v in ctl:
        if abs(g[k] - v) > 1e-6:
            raise SystemExit(f"CONTROL failed: {k}: got {g[k]:.9f}, stored {v:.9f}")
    print("CONTROLS (16 old-pair cells reproduce stored values to 1e-6): PASS")
    new = [x for x in done if (x["qc"], x["qt"]) in NEW]
    scores = {
        "H1": all(g[("or", p, 0.0)] > PHI_EPS for p in ((1, 1), (2, 2), (3, 3))),
        "H2": all(g[("and", p, 0.0)] <= PHI_EPS for p in NEW),
        "H3": 0.003 <= g[("or", (3, 2), 0.0)] <= 0.03,
        "H4": max(x["whole_phi"] for x in new) < 0.2,
        "H5": sum(g[("or", p, 0.9)] > PHI_EPS for p in NEW) >= 5,
        "H6": all(g[("or", (3, 2), e)] > PHI_EPS for e in ES),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("max new whole phi:", max(x["whole_phi"] for x in new))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            whole_phi={f"{v} ({p[0]},{p[1]})": {str(e): g[(v, p, e)] for e in ES} for p in OLD + NEW for v in VARIANTS},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
