"""Triangle with an exclusive party on every platform (m = 3, n = 7).

Run from the repo root: python org_frontier/studies/triangle_m3/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on triangle_exclusive, mutual_core and platform_triangle.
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

PAIRS = [("AND", "AND"), ("OR", "OR"), ("OR", "XOR")]
M = 3


def job(args):
    m, op, sh = args
    rules, labels = te.system(m, op, sh)
    return dict(m=m, op=op, shared=sh, variant=f"m{m}", **mc.analyse(rules, labels))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    prior = {(r["op"], r["shared"]): r for r in json.loads((ROOT / "org_frontier/studies/platform_triangle/results/results.json").read_text())["rows"]
             if r["k"] == 3 and r["wiring"] == "triangle"}
    base = [job((0, o, s)) for o, s in PAIRS]
    bad = [(x["op"], x["shared"]) for x in base if abs(x["whole_phi"] - prior[(x["op"], x["shared"])]["whole_phi"]) > 1e-6
           or abs(x["top"] - prior[(x["op"], x["shared"])]["top"]) > 1e-6]
    if bad:
        raise SystemExit(f"control failed: m=0 differs from platform_triangle k=3 for {bad}")
    print("C1 m=0 reproduces platform_triangle k=3 (whole Φ and top φ): PASS", flush=True)
    if args.quick:
        return QUICK_HOOK(args)
    with Pool(args.procs) as pool:
        rows = pool.map(job, [(M, o, s) for o, s in PAIRS], chunksize=1)
    for x in rows:
        mc.show(x)
    g = {(x["op"], x["shared"]): x for x in rows}
    a, o, x_ = g[("AND", "AND")], g[("OR", "OR")], g[("OR", "XOR")]
    scores = {
        "H1": abs(a["whole_phi"] - 2.0) < 1e-6,
        "H2": abs(a["top"] - 12.0) < 1e-6 and "P1P2P3A" in a["pooled_ties"],
        "H3": abs(o["whole_phi"] - a["whole_phi"]) < 1e-6 and abs(o["top"] - a["top"]) < 1e-6,
        "H4": abs(x_["whole_phi"] - 4.0) < 1e-6,
        "H5": abs(x_["top"] - 6.0) < 1e-6 and "P1P2P3" in x_["pooled_ties"],
        "H6": not any(r["full_bound"] for r in rows),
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


def quick(args):
    """CI subset: AND/AND m = 3 in the all-ones state: full group 3.0 and P1P2P3A 12.0 (the states where the full run found them)."""
    import pyphi
    from pyphi import new_big_phi
    from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules
    rules, labels = te.system(M, "AND", "AND")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    for name, nodes in (("P1P2P3A", (0, 1, 2, 3)), ("full group", tuple(range(n)))):
        phi = float(new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, nodes)).phi)
        print(f"AND AND m3 all-ones {name} φ={phi:.6f}", flush=True)


QUICK_HOOK = quick


if __name__ == "__main__":
    main()
