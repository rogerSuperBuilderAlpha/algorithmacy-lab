"""Position 1 of PyPhi's list of cuts: the cut that severs only the people-to-hub links, read out of PyPhi against the closed form in laws.py.

Run from the repo root: python org_frontier/studies/position_one_proof/run.py [--quick] [--write] [--jobs N]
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
from pyphi.direction import Direction  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from org_frontier.studies.position_one_proof.laws import cell_key, cells, control_cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())
QUICK = [(3, 2, 0.25, 0.20, (1, 1, 0, 1)), (3, 2, 0.5, 0.20, (1, 1, 0, 1))]


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_cell(cell):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE))
    state = new_big_phi.system_intrinsic_information(sub)
    cut1 = bits(parts[1].cut_matrix(n))
    expected = [[0] * n for _ in range(n)]
    for i in range(1, n):
        expected[i][0] = 1
    expected_cut1 = "".join(str(v) for row in expected for v in row)
    r1 = evaluate_partition(parts[1], sub, state)
    pulled = []

    def counting():
        for pt in parts:
            pulled.append(1)
            yield pt

    sia = new_big_phi.sia(sub, partitions=counting(), system_state=state)
    return dict(key=cell_key(*cell), m=m, p=p, cut1_is_people_to_hub=(cut1 == expected_cut1), cut1=cut1,
                c_star=sb(state[Direction.CAUSE].state), e_star=sb(state[Direction.EFFECT].state),
                phi1=float(r1.phi), positive=bool(r1), pulled=len(pulled), n_cuts=len(parts), phi=float(sia.phi))


def score(rows, ctl_rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        pr = PRED["cells"][r["key"]]
        x = tuple(int(c) for c in r["key"].split(",")[-1])
        k = int(r["key"].split(",")[1])
        t_c = int(sum(int(v) for v in r["c_star"][1:]) >= k)
        rec("H1", r["e_star"] == pr["e_star"] and t_c == x[0] and int(r["c_star"][0]) in pr["c0_majority"], f"{r['key']} c*={r['c_star']} e*={r['e_star']} pred_e*={pr['e_star']} maj={pr['c0_majority']}")
        rec("H2", r["positive"] and r["phi1"] > 0, f"{r['key']} phi1={r['phi1']:.3e}")
        rec("H3", abs(r["phi1"] - pr["phi1"]) <= 1e-6, f"{r['key']} obs={r['phi1']:.8f} pred={pr['phi1']:.8f}")
        rec("H4", r["pulled"] != 2, f"{r['key']} pulled={r['pulled']}")
        rec("cut1 is the people-to-hub cut", r["cut1_is_people_to_hub"], r["key"])
    for r in ctl_rows:
        rec("C1", abs(r["phi1"]) <= 1e-9, f"{r['key']} phi1={r['phi1']:.3e}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in QUICK:
            r = run_cell(cell)
            pr = (PRED["cells"] if cell[2] != 0.5 else PRED["control"])[cell_key(*cell)]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sb(cell[4])} phi at position 1 obs={r['phi1']:.6f} pred={pr['phi1']:.6f}")
        return
    cs, cc = cells(), control_cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_cell, cs + cc, chunksize=4))
    else:
        res = [run_cell(c) for c in cs + cc]
    rows, ctl = res[: len(cs)], res[len(cs):]
    sc, miss = score(rows, ctl)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows, control=ctl), separators=(",", ":")))


if __name__ == "__main__":
    main()
