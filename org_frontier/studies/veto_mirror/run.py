"""Mirror of the veto votes at five parties (see hypotheses.md, fixed before this script existed).

Run from the repo root:
  python org_frontier/studies/veto_mirror/run.py --quick   # CI: prints R of each rule and its mirror (no PyPhi), ~5 s
  python org_frontier/studies/veto_mirror/run.py --write   # full run: 12 six-node cases, compared with veto_hybrids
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
from org_frontier.studies.veto_hybrids.run import RULES  # noqa: E402
from org_frontier.studies.weighted_ratio_law.run import law, read  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "588419922bbeb10701c77760fd24f67cc8046a6b"
REL = 1e-6
ETAS = (0.05, 0.2)
MIRROR = {name: (w, sum(w) - q + 1) for name, (w, q) in RULES.items()}
CASES = [(name, e) for name in MIRROR for e in ETAS]


def run_case(case):
    name, e = case
    w, q = MIRROR[name]
    x = read((q, e), weights=w)
    x["form"] = name + "m"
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
            mw, mq = MIRROR[name]
            print(f"{name} q={q} R={law(w, q)} mirror q={mq} R={law(mw, mq)}")
        return
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    orig = {(r["form"], r["e"]): r for r in json.load(open(ROOT / "org_frontier/studies/veto_hybrids/results/results.json"))["rows"]}
    with Pool(min(len(CASES), os.cpu_count() or 1)) as pool:
        rows = pool.map(run_case, CASES, chunksize=1)
    cmp = []
    for x in sorted(rows, key=lambda r: (r["form"], r["e"])):
        o = orig[(x["form"][:-1], x["e"])]
        c = dict(form=x["form"], e=x["e"], whole_mirror=x["whole_phi"], whole_orig=o["whole_phi"],
                 top_mirror=x["top_phi"], top_orig=o["top_phi"], ties_mirror=x["ties"], ties_orig=o["ties"],
                 ratio_mirror=x["ratio"], ratio_orig=o["ratio"], R_mirror=x["law"], R_orig=o["law"],
                 whole_same=rel_eq(x["whole_phi"], o["whole_phi"]), top_same=rel_eq(x["top_phi"], o["top_phi"]),
                 ties_same=sorted(x["ties"]) == sorted(o["ties"]), full_in_ties=x["full_in_ties"],
                 top_state_mirror=x["top_state"], top_state_orig=o["top_state"], seconds=x["seconds"])
        cmp.append(c)
        print(f"{c['form']:<5} e={c['e']:<4} whole={c['whole_mirror']:.6f} (orig {c['whole_orig']:.6f}) top={c['top_mirror']:.6f} "
              f"(orig {c['top_orig']:.6f}) ties={','.join(c['ties_mirror']) if len(c['ties_mirror']) <= 6 else str(len(c['ties_mirror'])) + ' subsets'} "
              f"same: whole={c['whole_same']} top={c['top_same']} ties={c['ties_same']} {c['seconds']}s")
    scores = {
        "H1": all(c["whole_same"] for c in cmp),
        "H2": all(c["top_same"] for c in cmp),
        "H3": all(c["ties_same"] for c in cmp),
        "H4": all(law(*MIRROR[n]) == law(*RULES[n]) for n in RULES),
        "H5": all(c["ratio_mirror"] is not None and rel_eq(c["ratio_mirror"], 1) and c["full_in_ties"] for c in cmp if c["form"] == "AND5m"),
        "H6": all(c["seconds"] <= 900 for c in cmp),
    }
    counts = dict(whole=sum(c["whole_same"] for c in cmp), top=sum(c["top_same"] for c in cmp),
                  ties=sum(c["ties_same"] for c in cmp), cases=len(cmp))
    print(counts)
    print({k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()})
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, rel_tol=REL,
            scores={k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()}, counts=counts, rows=cmp,
            mirror_rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
