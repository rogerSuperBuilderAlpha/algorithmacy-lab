"""Platform triangle: k platforms that all read each other (or a ring) plus one shared party.

Run from the repo root: python org_frontier/studies/platform_triangle/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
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

PAIRS = mc.PAIRS
SH = {"AND": lambda v: int(all(v)), "OR": lambda v: int(any(v)), "XOR": lambda v: sum(v) % 2}
OPS = {"AND": lambda v: int(all(v)), "OR": lambda v: int(any(v))}
QUICK = [("AND", "AND"), ("OR", "XOR")]


def system(k, wiring, op, sh):
    labels = tuple(f"P{i + 1}" for i in range(k)) + ("A",)
    a = k
    rules = []
    for i in range(k):
        reads = [a] + ([j for j in range(k) if j != i] if wiring == "triangle" else [(i + 1) % k])
        rules.append((lambda r: lambda s: OPS[op]([s[x] for x in r]))(reads))
    rules.append(lambda s: SH[sh]([s[x] for x in range(k)]))
    return rules, labels


def job(args):
    k, wiring, op, sh = args
    rules, labels = system(k, wiring, op, sh)
    return dict(k=k, wiring=wiring, op=op, shared=sh, variant=f"{wiring}{k}", **mc.analyse(rules, labels))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    prior = {(r["op"], r["shared"]): r for r in json.loads((ROOT / "org_frontier/studies/mutual_core/results/results.json").read_text())["rows"]
             if r["variant"] == "core"}
    pairs = QUICK if args.quick else PAIRS
    ctl = [job((2, "triangle", o, s)) for o, s in pairs]
    bad = [(x["op"], x["shared"]) for x in ctl if abs(x["whole_phi"] - prior[(x["op"], x["shared"])]["whole_phi"]) > 1e-6
           or abs(x["top"] - prior[(x["op"], x["shared"])]["top"]) > 1e-6]
    if bad:
        raise SystemExit(f"control failed: k=2 triangle differs from mutual_core core for {bad}")
    print("C1 k=2 triangle reproduces mutual_core core (whole Φ and top φ): PASS")
    ks = (3,) if args.quick else (3, 4)
    jobs = [(k, w, o, s) for k in ks for w in ("triangle", "ring") for o, s in pairs]
    with Pool(args.procs) as pool:
        rows = pool.map(job, jobs, chunksize=1)
    for x in rows:
        mc.show(dict(x, op=x["op"], shared=x["shared"]))
    if args.quick:
        return
    g = {(x["k"], x["wiring"], x["op"], x["shared"]): x for x in rows}
    t3 = lambda o, s: g[(3, "triangle", o, s)]
    scores = {
        "H1": t3("AND", "AND")["whole_phi"] > 6.0 + 1e-6,
        "H2": all(abs(g[(k, "triangle", "OR", "OR")]["whole_phi"] - g[(k, "triangle", "AND", "AND")]["whole_phi"]) < 1e-6 for k in (3, 4)),
        "H3": t3("AND", "AND")["full_bound"] and t3("OR", "OR")["full_bound"],
        "H4": g[(3, "ring", "AND", "AND")]["whole_phi"] < t3("AND", "AND")["whole_phi"] - 1e-6,
        "H5": sum(1 for o, s in PAIRS if t3(o, s)["whole_phi"] > 1e-6) >= 4,
        "H6": g[(4, "triangle", "AND", "AND")]["whole_phi"] >= t3("AND", "AND")["whole_phi"] - 1e-6,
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
