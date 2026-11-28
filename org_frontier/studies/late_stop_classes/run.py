"""Which cells make PyPhi's walk over cuts stop late or never: PyPhi's stop position against laws.py.

Run from the repo root: python org_frontier/studies/late_stop_classes/run.py [--quick] [--write] [--jobs N]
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
from pyphi.new_big_phi import system_partitions  # noqa: E402

from org_frontier.studies.late_stop_classes.laws import cell_key, cells, control_cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())
QUICK = [(3, 2, 0.35, 0.22, (1, 1, 0, 0)), (3, 1, 0.18, 0.40, (0, 0, 0, 0))]


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_cell(cell):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE))
    state = new_big_phi.system_intrinsic_information(sub)
    pulled = []

    def counting():
        for pt in parts:
            pulled.append(1)
            yield pt

    sia = new_big_phi.sia(sub, partitions=counting(), system_state=state)
    phi = float(sia.phi)
    if len(pulled) < len(parts):
        stop = len(pulled) - 1
    else:
        stop = None if phi > 1e-9 else len(parts) - 1
    return dict(key=cell_key(*cell), pulled=len(pulled), n_cuts=len(parts), stop=stop, phi=phi)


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
        rec("H1", (r["stop"] is None) == pr["tight"], f"{r['key']} stop={r['stop']} tight={pr['tight']}")
        if r["stop"] is not None and r["stop"] > 8:
            rec("H2", pr["late_class"], f"{r['key']} stop={r['stop']}")
        rec("H3", r["stop"] == pr["stop_index"], f"{r['key']} obs={r['stop']} pred={pr['stop_index']}")
        po = r["stop"] is not None and r["stop"] > 8
        pp = pr["stop_index"] is not None and pr["stop_index"] > 8
        if po or pp:
            rec("H4", po and pp and r["stop"] == pr["stop_index"], f"{r['key']} obs={r['stop']} pred={pr['stop_index']}")
    for r in ctl_rows:
        rec("C1", r["stop"] in (0, 1), f"{r['key']} stop={r['stop']}")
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
            pr = PRED["cells"][cell_key(*cell)]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sb(cell[4])} stop obs={r['stop']} pred={pr['stop_index']}")
        return
    cs, cc = cells(), control_cells()
    cells_all = cs + cc
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_cell, cells_all, chunksize=2))
    else:
        res = [run_cell(c) for c in cells_all]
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
