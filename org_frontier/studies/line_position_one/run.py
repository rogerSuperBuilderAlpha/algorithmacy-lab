"""Why line networks stop at position 0 or 1: PyPhi against the derivation in hypotheses.md.

Run from the repo root: python org_frontier/studies/line_position_one/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the pre-registration commit), before this ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from itertools import islice
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from org_frontier.studies.line_position_one import laws  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
Z = 1e-9


def sb(s):
    return "".join(str(int(v)) for v in s)


def make(cell):
    n = cell["n"]
    if cell["kind"] == "line":
        tpm = laws.line_tpm(n, cell["q"])
    elif cell["kind"] == "hub_half":
        tpm = laws.hub_tpm(cell["m"], cell["k"], cell["p"], cell["q"])
    else:
        tpm = cell["tpm"]
    net = pyphi.Network(np.array(tpm), cm=np.ones((n, n), dtype=int), node_labels=tuple(f"n{i}" for i in range(n)))
    return pyphi.Subsystem(net, tuple(cell["state"]), tuple(range(n)))


def run_cell(cell):
    n = cell["n"]
    sub = make(cell)
    st = new_big_phi.system_intrinsic_information(sub)
    gen = lambda: system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)  # noqa: E731
    p0, p1 = list(islice(gen(), 2))
    want = np.zeros((n, n), dtype=int)
    want[1:, 0] = 1
    cut1_ok = bool(np.array_equal(np.array(p1.cut_matrix(n)), want))
    phi0 = float(evaluate_partition(p0, sub, st).phi)
    phi1 = float(evaluate_partition(p1, sub, st).phi)
    out = dict(kind=cell["kind"], n=n, state=sb(cell["state"]), phi0=phi0, phi1=phi1, cut1_ok=cut1_ok)
    for key in ("q", "i", "m", "k", "p"):
        if key in cell:
            out[key] = cell[key]
    c = st.cause.state
    out["c0"] = int(c[0])
    if cell["kind"] != "dep":
        pulled = []

        def counting():
            for pt in gen():
                pulled.append(1)
                yield pt

        sia = new_big_phi.sia(sub, partitions=counting(), system_state=st)
        out["pulled"] = len(pulled)
        out["stop"] = len(pulled) - 1
    return out


def score(res):
    sc = {}
    line = [r for r in res if r["kind"] == "line"]
    sc["H1"] = dict(ok=sum(abs(r["phi1"]) < Z and r["cut1_ok"] for r in line), of=len(line))
    sc["H2"] = dict(ok=sum(r["stop"] in (0, 1) for r in line), of=len(line))

    def h3(r):
        x0, x1, c0 = int(r["state"][0]), int(r["state"][1]), r["c0"]
        return (r["phi0"] < -Z) if c0 != x1 else (r["phi0"] > Z)

    sc["H3"] = dict(ok=sum(h3(r) for r in line), of=len(line))
    eq = [r for r in line if r["state"][0] == r["state"][1]]
    sc["H4"] = dict(ok=sum(r["stop"] == 1 for r in eq), of=len(eq))
    ind = [r for r in res if r["kind"] == "indep"]
    hub = [r for r in res if r["kind"] == "hub_half"]
    sc["H5"] = dict(indep_ok=sum(abs(r["phi1"]) < Z and r["stop"] in (0, 1) and r["cut1_ok"] for r in ind), indep_of=len(ind), hub_ok=sum(abs(r["phi1"]) < Z for r in hub), hub_of=len(hub))
    dep = [r for r in res if r["kind"] == "dep"]
    sc["C1"] = dict(nonzero=sum(abs(r["phi1"]) > Z for r in dep), of=len(dep), min_nonzero=int(0.99 * len(dep) + 0.9999), cut1_ok=sum(r["cut1_ok"] for r in dep))
    ne = [r for r in line if r["state"][0] != r["state"][1]]
    sc["not_predicted"] = dict(unequal_cells=len(ne), stop0=sum(r["stop"] == 0 for r in ne), c0_equals_x0=sum(r["c0"] == int(r["state"][0]) for r in ne))
    sc["line_stop_counts"] = {str(n): dict(stop0=sum(r["stop"] == 0 for r in line if r["n"] == n), stop1=sum(r["stop"] == 1 for r in line if r["n"] == n)) for n in laws.LINE_SIZES}
    return sc


QUICK = [dict(kind="line", n=3, q=0.22, state=(0, 1, 0)), dict(kind="line", n=4, q=0.08, state=(1, 1, 0, 1))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for c in QUICK:
            r = run_cell(c)
            print(f"line n={c['n']} q={c['q']} x={r['state']} stop={r['stop']} phi_pos1={'zero' if abs(r['phi1']) < Z else 'nonzero'} c0={r['c0']}")
        return
    cells = laws.line_cells() + laws.hub_cells() + laws.random_cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_cell, cells, chunksize=4))
    else:
        res = [run_cell(c) for c in cells]
    sc = score(res)
    print(json.dumps(sc, indent=1))
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, rows=res), separators=(",", ":")))


if __name__ == "__main__":
    main()
