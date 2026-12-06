"""Private listeners on the four-platform mismatched triangle (AND/OR and OR/AND, m = 1, 2).

Run from the repo root: python org_frontier/studies/listeners_k4/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on triangle_exclusive and platform_triangle.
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

PAIRS = [("AND", "OR"), ("OR", "AND")]
K = 4
BARE = 0.09310940439148145


def system(m, op, sh):
    """Complete triangle k = 4 plus private listeners E1..Em (Ei copies Pi; Pi also reads Ei)."""
    labels = tuple(f"P{i + 1}" for i in range(K)) + ("A",) + tuple(f"E{i + 1}" for i in range(m))
    a = K
    rules = []
    for i in range(K):
        reads = [a] + [j for j in range(K) if j != i] + ([K + 1 + i] if i < m else [])
        rules.append((lambda r: lambda s: pt.OPS[op]([s[x] for x in r]))(reads))
    rules.append(lambda s: pt.SH[sh]([s[x] for x in range(K)]))
    for i in range(m):
        rules.append((lambda i: lambda s: s[i])(i))
    return rules, labels


def job(args):
    m, op, sh = args
    rules, labels = system(m, op, sh)
    return dict(m=m, op=op, shared=sh, variant=f"m{m}", **mc.analyse(rules, labels))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    prior = {(r["op"], r["shared"]): r for r in json.loads((ROOT / "org_frontier/studies/platform_triangle/results/results.json").read_text())["rows"]
             if r["k"] == K and r["wiring"] == "triangle"}
    base = [job((0, o, s)) for o, s in PAIRS]
    bad = [(x["op"], x["shared"]) for x in base if abs(x["whole_phi"] - prior[(x["op"], x["shared"])]["whole_phi"]) > 1e-6
           or abs(x["top"] - prior[(x["op"], x["shared"])]["top"]) > 1e-6]
    if bad:
        raise SystemExit(f"control failed: m=0 differs from platform_triangle k=4 for {bad}")
    print("C1 m=0 reproduces platform_triangle k=4 (whole Φ and top φ): PASS", flush=True)
    systems = [(1, "AND", "OR")] if args.quick else [(m, o, s) for m in (1, 2) for o, s in PAIRS]
    with Pool(args.procs) as pool:
        rows = pool.map(job, systems, chunksize=1)
    for x in rows:
        mc.show(x)
    if args.quick:
        return
    g = {(x["m"], x["op"], x["shared"]): x for x in rows}
    scores = {
        "H1": all(abs(x["whole_phi"] - BARE) < 1e-6 for x in rows),
        "H2": all(abs(x["top"] - 12.0) < 1e-6 and "P1P2P3P4" in x["pooled_ties"] for x in rows),
        "H3": all(abs(g[(m, "AND", "OR")][k] - g[(m, "OR", "AND")][k]) < 1e-6 for m in (1, 2) for k in ("whole_phi", "top")),
        "H4": all("E" not in x["pooled_ties"] for x in rows),
        "H5": all(x["whole_phi"] > 1e-6 for x in rows),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            baseline=base, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
