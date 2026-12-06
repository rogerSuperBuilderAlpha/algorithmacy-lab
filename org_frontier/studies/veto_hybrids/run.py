"""Veto-plus-quorum votes at five parties: strongest-part ratio against the generalized R.

Run from the repo root:
  python org_frontier/studies/veto_hybrids/run.py --quick   # CI: prints R for the six rules (no PyPhi), ~5 s
  python org_frontier/studies/veto_hybrids/run.py --write   # full run: 12 six-node cases
Hypotheses are fixed in hypotheses.md before this script existed.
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

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.weighted_ratio_law.run import law, read  # noqa: E402

HYPOTHESES_COMMIT = "00c7b535a28d10adf4b5f705325a36ee12637d21"
RULES = {
    "V1": ((4, 1, 1, 1, 1), 5),
    "V2": ((3, 1, 1, 1, 1), 5),
    "V3": ((2, 1, 1, 1, 1), 5),
    "AND5": ((1, 1, 1, 1, 1), 5),
    "D1": ((3, 3, 1, 1, 1), 7),
    "D2": ((2, 2, 1, 1, 1), 6),
}
ETAS = (0.05, 0.2)
CASES = [(name, e) for name in RULES for e in ETAS]
REL = 1e-6


def run_case(case):
    name, e = case
    w, q = RULES[name]
    x = read((q, e), weights=w)
    x["form"] = name
    return x


def rel_eq(a, b):
    return abs(a - b) <= REL * max(abs(b), 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if args.quick:
        for name, (w, q) in RULES.items():
            print(f"{name} weights={','.join(map(str, w))} q={q} W={sum(w)} law R={law(w, q)}")
        return
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    with Pool(min(len(CASES), os.cpu_count() or 1)) as pool:
        rows = pool.map(run_case, CASES, chunksize=1)
    g = {(x["form"], x["e"]): x for x in rows}
    for x in sorted(rows, key=lambda r: (r["form"], r["e"])):
        ratio = "-" if x["ratio"] is None else f"{x['ratio']:.6f}"
        print(f"{x['form']:<5} e={x['e']:<4} whole={x['whole_phi']:.6f} top={x['top_phi']:.6f} ratio={ratio} "
              f"law={x['law']} ties={','.join(x['ties']) if len(x['ties']) <= 6 else str(len(x['ties'])) + ' subsets'} "
              f"full_in_top={'Y' if x['full_in_ties'] else 'N'}")
    v, d = ("V1", "V2", "V3"), ("D1", "D2")
    scores = {
        "H1": all(g[("AND5", e)]["ratio"] is not None and rel_eq(g[("AND5", e)]["ratio"], 1)
                  and g[("AND5", e)]["full_in_ties"] for e in ETAS),
        "H2": all(g[(n, e)]["ratio"] is not None and not rel_eq(g[(n, e)]["ratio"], g[(n, e)]["law"])
                  for n in v for e in ETAS),
        "H3": all(g[(n, e)]["ties"] == ["SP1"] for n in v for e in ETAS),
        "H4": all(g[(n, 0.05)]["ratio"] is not None and g[(n, 0.2)]["ratio"] is not None
                  and g[(n, 0.05)]["ratio"] > g[(n, 0.2)]["ratio"] for n in v),
        "H5": all(g[(n, e)]["ties"] == ["SP1P2"] for n in d for e in ETAS),
        "H6": all(g[(n, e)]["ratio"] is not None and not rel_eq(g[(n, e)]["ratio"], g[(n, e)]["law"])
                  for n in d for e in ETAS),
        "H7": all(x["whole_phi"] > 1e-9 for x in rows),
    }
    scores = {k: "SUPPORTED" if ok else "REFUTED" for k, ok in scores.items()}
    print(scores)
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, scores=scores,
            rows=sorted(rows, key=lambda r: (r["form"], r["e"]))), indent=1) + "\n")


if __name__ == "__main__":
    main()
