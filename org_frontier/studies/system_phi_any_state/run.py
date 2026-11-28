"""PyPhi's full system analysis of a threshold hub in every present state against the first-principles prediction in laws.py.

Run from the repo root: python org_frontier/studies/system_phi_any_state/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.studies.system_phi_any_state.laws import cell_key, cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]
QUICK = [(3, 3, 0.07, 0.2, (1, 1, 1, 1)), (3, 3, 0.07, 0.2, (1, 1, 0, 1))]


def sbits(s):
    return "".join(str(int(v)) for v in s)


def run_cell(cell, full_min=True):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    st = getattr(sia, "system_state", None)
    row = dict(m=m, k=k, p=p, q=q, x=sbits(x), phi=float(sia.phi), normalized_phi=float(sia.normalized_phi),
               reported=bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None,
               c_star=sbits(st.cause.state) if st is not None else None, e_star=sbits(st.effect.state) if st is not None else None,
               cause=None if getattr(sia, "cause", None) is None else float(sia.cause.phi),
               effect=None if getattr(sia, "effect", None) is None else float(sia.effect.phi))
    pr = PRED[cell_key(*cell)]
    if full_min and pr["clean"] and pr.get("stopped"):
        best = None
        for pt in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
            s = new_big_phi.evaluate_partition(pt, sub, st)
            key = (float(s.normalized_phi), -float(s.phi))
            if best is None or key < best:
                best = key
        row["global_min_score"] = best[0]
        row["global_min_phi"] = -best[1]
    return row


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    by = {}
    for r in rows:
        x = tuple(int(c) for c in r["x"])
        key = cell_key(r["m"], r["k"], r["p"], r["q"], x)
        pr = PRED[key]
        by[key] = (r, pr)
        lab = key + f" obs={r['phi']:.6f} pred={pr['phi']:.6f}"
        if not pr["clean"]:
            rec("H6", abs(r["phi"] - pr["phi"]) <= 1e-6, lab)
            continue
        rec("H1", r["c_star"] == pr["c_star"] and r["e_star"] == pr["e_star"], key + f" obs=({r['c_star']},{r['e_star']}) pred=({pr['c_star']},{pr['e_star']})")
        rec("H2", abs(r["phi"] - pr["phi"]) <= 1e-6, lab)
        rec("H3", r["reported"] in pr.get("tied", []), key + f" obs={r['reported']} pred={pr.get('tied')}")
        if pr.get("stopped") and abs(pr["full_min_score"] - pr["score"]) > 1e-9:
            rec("H4", r["normalized_phi"] > r["global_min_score"] + 1e-9, key + f" reported={r['normalized_phi']:.6f} global={r['global_min_score']:.6f}")
    for key, (r, pr) in by.items():
        if not pr["clean"]:
            continue
        m, k, p, q, xs = key.split(",")
        dual = f"{m},{int(m) + 1 - int(k)},{p},{q},{''.join('1' if c == '0' else '0' for c in xs)}"
        if dual in by:
            rec("H5", abs(r["phi"] - by[dual][0]["phi"]) <= 1e-9, f"{key} vs {dual}: {r['phi']:.9f} {by[dual][0]['phi']:.9f}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in QUICK:
            r = run_cell(cell, full_min=False)
            pr = PRED[cell_key(*cell)]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sbits(cell[4])} phi obs={r['phi']:.6f} pred={pr['phi']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:8]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
