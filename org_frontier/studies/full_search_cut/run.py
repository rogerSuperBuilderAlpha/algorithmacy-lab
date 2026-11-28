"""Full search over every cut against the cut PyPhi reports (threshold hubs and random networks).

Run from the repo root: python org_frontier/studies/full_search_cut/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
For every network the system state comes from `new_big_phi.system_intrinsic_information`; every cut is evaluated with PyPhi's own
`new_big_phi.evaluate_partition`; the FULL SEARCH takes the smallest (normalized phi, -phi) over all cuts; PyPhi's answer is `new_big_phi.sia`.
As a check on this script, the PyPhi walk (stop at the first cut with phi not positive) is replayed on the same cut values and compared with `sia`.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, sia_minimization_key, system_partitions  # noqa: E402

from org_frontier.studies.full_search_cut.laws import cell_key, cells, random_cases  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]
QUICK = [(3, 3, 0.12, 0.15, (1, 1, 0, 1)), (3, 3, 0.12, 0.15, (1, 1, 1, 1))]
TOL = 1e-9


def sb(s):
    return "".join(str(int(v)) for v in s)


def analyse(sub, n):
    state = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, system_state=state)
    rows = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        r = evaluate_partition(part, sub, state)
        # row = (phi, normalized phi, cut bits, counts as positive, PyPhi's own comparison key)
        rows.append((float(r.phi), float(r.normalized_phi), bits(part.cut_matrix(n)), bool(r), sia_minimization_key(r)))
    best = min(rows, key=lambda r: r[4])
    full_tied = [r[2] for r in rows if abs(r[1] - best[1]) <= TOL and abs(r[0] - best[0]) <= TOL]
    stop = next((i for i, r in enumerate(rows) if not r[3]), None)
    seen = rows if stop is None else rows[: stop + 1]
    replay = min(seen, key=lambda r: r[4])
    part = getattr(sia, "partition", None)
    rep_cut = bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None
    rep_phi = float(sia.phi)
    rep_score = next((r[1] for r in rows if r[2] == rep_cut), 0.0) if rep_cut else 0.0
    return dict(n_cuts=len(rows), full_score=best[1], full_phi=best[0], full_cut=best[2], full_tied=full_tied,
                pyphi_phi=rep_phi, pyphi_score=rep_score, pyphi_cut=rep_cut, stop_index=stop,
                replay_ok=abs(replay[0] - rep_phi) <= TOL and (rep_cut is None or replay[2] == rep_cut),
                c_star=sb(state[Direction.CAUSE].state), e_star=sb(state[Direction.EFFECT].state))


def run_hub(cell):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    return dict(part="A", key=cell_key(*cell), m=m, k=k, p=p, q=q, x=sb(x), **analyse(sub, n))


def run_random(case):
    n = case["n"]
    net = pyphi.Network(np.array(case["tpm"]), cm=np.ones((n, n), dtype=int), node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, tuple(case["state"]), tuple(range(n)))
    return dict(part="B", n=n, i=case["i"], x=sb(case["state"]), **analyse(sub, n))


def run_task(t):
    return run_hub(t[1]) if t[0] == "A" else run_random(t[1])


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    A = [r for r in rows if r["part"] == "A"]
    B = [r for r in rows if r["part"] == "B"]
    counts = {}
    for r in A:
        pr = PRED[r["key"]]
        rec("H1", abs(r["full_score"] - pr["full_score"]) <= 1e-6, f"{r['key']} obs={r['full_score']:.6f} pred={pr['full_score']:.6f}")
        rec("H2", r["full_cut"] in pr["full_cuts"], f"{r['key']} obs={r['full_cut']} pred={pr['full_cuts']}")
        # a note on the tied-cut set: PyPhi's first minimum is `full_cut`; observed tied set is r['full_tied']
        gap = r["pyphi_score"] - r["full_score"]
        counts.setdefault("differs", []).append(gap > TOL)
        counts.setdefault("trap", []).append(abs(r["pyphi_phi"]) <= TOL and r["full_phi"] < -TOL)
        if r["pyphi_phi"] > TOL:
            rec("H5", abs(r["full_phi"] - r["pyphi_phi"]) <= TOL and r["pyphi_cut"] in r["full_tied"], f"{r['key']} pyphi={r['pyphi_phi']:.6f} full={r['full_phi']:.6f}")
        else:
            rec("H5", r["full_phi"] <= TOL, f"{r['key']} pyphi={r['pyphi_phi']:.6f} full={r['full_phi']:.6f}")
        if r["full_phi"] <= TOL:
            rec("H6", r["pyphi_phi"] <= TOL, f"{r['key']} pyphi={r['pyphi_phi']:.6f} full={r['full_phi']:.6f}")
    nd, nt = sum(counts["differs"]), sum(counts["trap"])
    sc["H3"] = [nd, len(A)]
    sc["H4"] = [nt, len(A)]
    if not 300 <= nd <= 332:
        miss.setdefault("H3", []).append(f"count {nd} outside 300..332")
    if not 45 <= nt <= 55:
        miss.setdefault("H4", []).append(f"count {nt} outside 45..55")
    dis = 0
    for r in B:
        pos = r["pyphi_phi"] > TOL
        if pos:
            rec("R1", abs(r["full_phi"] - r["pyphi_phi"]) <= TOL and r["pyphi_cut"] in r["full_tied"], f"n={r['n']} i={r['i']} pyphi={r['pyphi_phi']:.6f} full={r['full_phi']:.6f}")
        rec("R2", r["full_score"] <= r["pyphi_score"] + TOL, f"n={r['n']} i={r['i']} full={r['full_score']:.6f} pyphi={r['pyphi_score']:.6f}")
        d = r["pyphi_score"] - r["full_score"] > TOL
        if d:
            dis += 1
            rec("R4", not pos, f"n={r['n']} i={r['i']} pyphi_phi={r['pyphi_phi']:.6f}")
    sc["R3"] = [dis, len(B)]
    if B and not 0.02 * len(B) <= dis <= 0.40 * len(B):
        miss.setdefault("R3", []).append(f"count {dis} outside {0.02 * len(B):.0f}..{0.40 * len(B):.0f}")
    sc["replay"] = [sum(1 for r in rows if r["replay_ok"]), len(rows)]
    return sc, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in QUICK:
            r = run_hub(cell)
            pr = PRED[cell_key(*cell)]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sb(cell[4])} full score obs={r['full_score']:.6f} pred={pr['full_score']:.6f} pyphi phi obs={r['pyphi_phi']:.6f} pred={pr['pyphi_phi']:.6f}")
        return
    tasks = [("A", c) for c in cells()] + [("B", c) for c in random_cases()]
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_task, tasks, chunksize=4))
    else:
        rows = [run_task(t) for t in tasks]
    sc, miss = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
