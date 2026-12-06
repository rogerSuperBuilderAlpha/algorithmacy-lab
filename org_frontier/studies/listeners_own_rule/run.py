"""Listeners with a rule of their own on the mismatched triangle (k = 3, AND/OR, m = 1, 2, 3; Ei' = AND/OR(Pi, A)).

Run from the repo root: python org_frontier/studies/listeners_own_rule/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on triangle_exclusive and listeners_mismatch.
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
from org_frontier.studies.mutual_core import run as mc  # noqa: E402
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402
from org_frontier.studies.triangle_exclusive import run as te  # noqa: E402

K = 3
COPY = 0.19264507794239583


def system(m, lrule):
    """k = 3 AND/OR triangle plus listeners E1..Em; Ei' = lrule(Pi, A); Pi also reads Ei."""
    labels = ("P1", "P2", "P3", "A") + tuple(f"E{i + 1}" for i in range(m))
    a = 3
    rules = []
    for i in range(K):
        reads = [a] + [j for j in range(K) if j != i] + ([4 + i] if i < m else [])
        rules.append((lambda r: lambda s: pt.OPS["AND"]([s[x] for x in r]))(reads))
    rules.append(lambda s: pt.SH["OR"]([s[x] for x in range(K)]))
    for i in range(m):
        rules.append((lambda i: lambda s: pt.OPS[lrule]([s[i], s[a]]))(i))
    return rules, labels


def job(args):
    m, lrule = args
    rules, labels = system(m, lrule)
    return dict(m=m, op="AND", shared="OR", listener_rule=lrule, variant=f"m{m}{lrule[0]}", **mc.analyse(rules, labels))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    rules, labels = te.system(1, "AND", "OR")
    c = mc.analyse(rules, labels)
    if abs(c["whole_phi"] - COPY) > 1e-9 or abs(c["top"] - 6.0) > 1e-6:
        raise SystemExit(f"control failed: copy-listener m=1 AND/OR whole {c['whole_phi']} top {c['top']}")
    print("C1 copy-listener m=1 AND/OR reproduces 0.192645 / 6.0: PASS", flush=True)
    systems = [(1, "AND")] if args.quick else [(m, r) for m in (1, 2, 3) for r in ("AND", "OR")]
    with Pool(args.procs) as pool:
        rows = pool.map(job, systems, chunksize=1)
    for x in rows:
        mc.show(x)
    if args.quick:
        return
    g = {(x["m"], x["listener_rule"]): x for x in rows}
    scores = {
        "H1": any(abs(x["whole_phi"] - COPY) > 1e-6 for x in rows),
        "H2": all(abs(x["top"] - 6.0) < 1e-6 and "P1P2P3" in x["pooled_ties"] for x in rows),
        "H3": all(x["whole_phi"] > 1e-6 for x in rows),
        "H4": all(abs(g[(m, "AND")]["whole_phi"] - g[(m, "OR")]["whole_phi"]) < 1e-6 for m in (1, 2, 3)),
        "H5": all(g[(3, r)]["whole_phi"] <= 12.0 + 1e-6 for r in ("AND", "OR")),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
