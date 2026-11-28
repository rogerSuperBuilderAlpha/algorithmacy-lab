"""Where PyPhi's walk over cuts stops, read out of PyPhi, against the closed form in laws.py.

Run from the repo root: python org_frontier/studies/early_stop_rule/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
`new_big_phi.sia` receives the cuts as a generator that counts how many cuts it pulls; PyPhi stops pulling when it stops.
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
from pyphi.new_big_phi import system_partitions  # noqa: E402

from org_frontier.studies.early_stop_rule.laws import cell_key, cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]
QUICK = [(3, 3, 0.1, 0.3, (1, 1, 0, 1)), (3, 1, 0.1, 0.3, (1, 1, 1, 1))]


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_cell(cell):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE))
    pulled = []

    def counting():
        for pt in parts:
            pulled.append(1)
            yield pt

    state = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, partitions=counting(), system_state=state)
    n_pulled = len(pulled)
    part = getattr(sia, "partition", None)
    phi = float(sia.phi)
    if n_pulled == 0:
        stop = None  # short circuit before any cut
    elif n_pulled < len(parts):
        stop = n_pulled - 1
    else:
        stop = None if phi > 1e-9 else n_pulled - 1  # all cuts pulled: never stopped (every cut positive) or stopped at the last cut
    return dict(key=cell_key(*cell), m=m, n_cuts=len(parts), pulled=n_pulled, stop_index=stop, phi=phi,
                reported=bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None)


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        pr = PRED[r["key"]]
        rec("H1", r["stop_index"] == pr["stop_index"], f"{r['key']} obs={r['stop_index']} pred={pr['stop_index']}")
        rec("H2", r["stop_index"] != 1, f"{r['key']} obs={r['stop_index']}")
        rec("H3", (r["phi"] > 1e-9) == (pr["stop_index"] is None and not pr["short_circuit"]), f"{r['key']} phi={r['phi']:.6g} pred_stop={pr['stop_index']}")
        rec("H4", r["stop_index"] is not None and r["stop_index"] <= 8, f"{r['key']} obs={r['stop_index']}")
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
            pr = PRED[cell_key(*cell)]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sb(cell[4])} pulled={r['pulled']}/{r['n_cuts']} stop obs={r['stop_index']} pred={pr['stop_index']} phi={r['phi']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs, chunksize=4))
    else:
        rows = [run_cell(c) for c in cs]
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
