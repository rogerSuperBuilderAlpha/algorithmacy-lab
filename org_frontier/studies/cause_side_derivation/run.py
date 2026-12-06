"""Cause side of 'raw φ = cut count': forward cause probability, specified states, AND/AND all-zeros and OR/OR all-ones.

Run from the repo root: python org_frontier/studies/cause_side_derivation/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses per-partition scoring from cut_ties and cut_count_derivation.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

MATCHED = [("AND", "AND", 1), ("OR", "OR", 0)]
OTHER = [("AND", "AND", 0), ("OR", "OR", 1)]


def scalar(rep):
    a = np.asarray(rep, dtype=float)
    return float(a.reshape(())) if a.size == 1 else None


def ev(p):
    sub, n = ct._G["sub"], len(ct._G["labels"])
    e = new_big_phi.evaluate_partition(p, sub, ct._G["state"])
    cm = p.cut_matrix(n)
    return dict(pairs=int(cm.sum()), phi=float(e.phi), cause=float(e.cause.phi), effect=float(e.effect.phi),
                cut_in=[int(cm[:, j].sum()) for j in range(n)],
                c_unpart=scalar(e.cause.repertoire), c_part=scalar(e.cause.partitioned_repertoire))


def study(k, op, sh, bit, procs):
    sub, labels, n = ct.build(k, "complete", op, sh, bit)
    ct.init(k, "complete", op, sh, bit)
    ss = ct._G["state"]
    cs, es = tuple(ss[Direction.CAUSE].state), tuple(ss[Direction.EFFECT].state)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=ct.init, initargs=(k, "complete", op, sh, bit)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    close = lambda a, b: a is not None and abs(a - b) < PHI_EPS  # noqa: E731
    chosen = new_big_phi.sia(sub)
    q = 1 - 2.0 ** -(n - 1)
    form = lambda r: -sum(math.log2(q) for c in r["cut_in"] if c == n - 1)  # noqa: E731
    return dict(op=op, shared=sh, k=k, n=n, state=bit, n_partitions=len(rows), cause_state_is_current=cs == (bit,) * n,
                effect_state_is_current=es == (bit,) * n,
                n_c_unpart_one=sum(close(r["c_unpart"], 1.0) for r in rows),
                n_c_part_pow=sum(close(r["c_part"], 2.0 ** -r["pairs"]) for r in rows),
                n_cause_eq_effect=sum(close(r["cause"], r["effect"]) for r in rows),
                n_effect_formula=sum(close(r["effect"], form(r)) for r in rows),
                n_raw_ne_count=sum(not close(r["phi"], r["pairs"]) for r in rows),
                reported_phi=float(chosen.phi))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = study(3, "AND", "AND", 1, args.procs)
    ok = c["n_partitions"] == 150 and abs(c["reported_phi"] - 12.0) < 1e-6 and c["n_raw_ne_count"] == 0
    print(f"C1 k=3 complete AND/AND all-ones: {c['n_partitions'] - c['n_raw_ne_count']} of {c['n_partitions']} partitions have raw φ = cut count, "
          f"reported φ={c['reported_phi']:.6f}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    matched, other = [], []
    for op, sh, bit in MATCHED:
        for k in (2, 3, 4, 5):
            r = study(k, op, sh, bit, args.procs)
            matched.append(r)
            print(f"{op}/{sh} k={k} partitions={r['n_partitions']} states=current:{r['cause_state_is_current']}/{r['effect_state_is_current']} "
                  f"c_unpart=1:{r['n_c_unpart_one']} c_part=2^-count:{r['n_c_part_pow']}", flush=True)
    for op, sh, bit in OTHER:
        for k in (2, 3, 4):
            r = study(k, op, sh, bit, args.procs)
            other.append(r)
            print(f"{op}/{sh} state={bit} k={k} partitions={r['n_partitions']} states=current:{r['cause_state_is_current']}/{r['effect_state_is_current']} "
                  f"cause=effect:{r['n_cause_eq_effect']} effect=formula:{r['n_effect_formula']} raw!=count:{r['n_raw_ne_count']}", flush=True)
    andz = [r for r in other if r["op"] == "AND"]
    orone = [r for r in other if r["op"] == "OR"]
    st = lambda rs: all(r["cause_state_is_current"] and r["effect_state_is_current"] for r in rs)  # noqa: E731
    full = lambda key, rs: all(r[key] == r["n_partitions"] for r in rs)  # noqa: E731
    scores = {
        "H1": st(matched) and full("n_c_unpart_one", matched) and full("n_c_part_pow", matched),
        "H2": st(andz) and full("n_cause_eq_effect", andz),
        "H3": st(orone) and full("n_cause_eq_effect", orone) and all(r["n_raw_ne_count"] >= 1 for r in orone),
        "H4": full("n_effect_formula", orone),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, matched=matched, other=other), indent=1) + "\n")


if __name__ == "__main__":
    main()
