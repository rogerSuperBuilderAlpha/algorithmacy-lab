"""The shared flip against its own coin-off baseline: part A re-scores shared_flip (2,1) data; part B runs (3,1).

Run from the repo root: python org_frontier/studies/shared_flip_fair/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. If a control fails the run stops without scoring.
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
from org_frontier.studies.shared_flip import run as sf  # noqa: E402

ST = (0, 0, 0, 0, 1, 0)
TOL = 1e-6


ST0 = (0, 0, 0, 0, 0, 0)


def controls():
    sf.PAIR = (2, 1)
    return dict(L_and=sf.phi_at("and", 0.0, ST0, (4,)), L_or=sf.phi_at("or", 0.0, ST0, (4,)),
                WIRE=sf.phi_at("and", 0.0, ST, (0, 1, 2)))


def job(args):
    variant, e = args
    sf.PAIR = (3, 1)
    return sf.read(variant, e)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = controls()
    want = dict(L_and=1.0, L_or=1.0, WIRE=0.2906019)
    for k, w in want.items():
        print(f"control {k}: {ctl[k]:.7f} vs {w}: {'PASS' if abs(ctl[k] - w) <= TOL else 'FAIL'}", flush=True)
    failed = [k for k, w in want.items() if abs(ctl[k] - w) > TOL]
    out = Path(__file__).with_name("results")
    if failed:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), stopped="control failed",
                                                              control=ctl, failed=failed), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {failed}; nothing scored (as pre-registered)")
    if args.quick:  # CI: the two controls only (narrower than the full run)
        print(f"Land {ctl['L_and']:.7f} Lor {ctl['L_or']:.7f} WIRE {ctl['WIRE']:.7f}")
        return
    # Part A: re-score of shared_flip (2,1) results, data already seen
    old = json.loads((ROOT / "org_frontier/studies/shared_flip/results/results.json").read_text())
    top = {(r["variant"], r["e"]): r["top"] for r in old["rows"]}
    a = dict(
        A1=abs(top[("and", 0.1)] - top[("and", 0.0)]) <= 1e-9 and abs(top[("and", 0.3)] - top[("and", 0.0)]) <= 1e-9,
        A2=top[("or", 0.1)] > top[("or", 0.0)] and top[("or", 0.3)] > top[("or", 0.0)],
        A2_delta=top[("or", 0.1)] - top[("or", 0.0)])
    print("part A", {k: (v if k == "A2_delta" else ("SUPPORTED" if v else "REFUTED")) for k, v in a.items()}, flush=True)
    # Part B: (3,1), 6 cases
    from multiprocessing import Pool
    jobs = [(v, e) for v in ("and", "or") for e in (0.0, 0.1, 0.3)]
    with Pool(3) as pool:
        done = pool.map(job, jobs)
    g = {(x["variant"], x["e"]): x for x in done}
    for x in done:
        ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 4 else f"{len(x['top_ties'])} subsets"
        print(f"(3,1) {x['variant']:<3} e={x['e']:<4} whole={x['whole_phi']:.6f} top={x['top']:.6f} ties={ties or '-'}", flush=True)
    scores = {
        "H1": all(abs(g[("and", e)]["top"] - g[("and", 0.0)]["top"]) <= 1e-9 for e in (0.1, 0.3)),
        "H2": all(g[("and", e)]["top_ties"] == ["L"] for e in (0.0, 0.1, 0.3)),
        "H3": abs(g[("or", 0.1)]["top"] - g[("or", 0.3)]["top"]) <= 1e-9,
        "H4": g[("or", 0.1)]["top"] - g[("or", 0.0)]["top"] > 1e-6,
        "H5": all(x["whole_phi"] <= PHI_EPS for x in done),
        "H6": all(g[("or", e)]["top_ties"] == ["SP1P2P3"] for e in (0.1, 0.3)),
        "H7": abs(g[("or", 0.1)]["top"] - 1.854569) <= 1e-6,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, control=ctl, part_A=a,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()}, rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
