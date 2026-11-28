"""PyPhi's specified states and system phi against the tie rule in laws.py.

Run from the repo root: python org_frontier/studies/specified_state_ties/run.py [--quick] [--write] [--jobs N]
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
from pyphi import new_big_phi, utils  # noqa: E402
from pyphi.direction import Direction  # noqa: E402

from org_frontier.studies.specified_state_ties.laws import cell_key, cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]
QUICK = [(3, 3, 0.12, 0.15, (1, 1, 0, 1)), (3, 3, 0.12, 0.15, (1, 1, 1, 1))]


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_cell(cell):
    m, k, p, q, x = cell
    n = m + 1
    sub = pyphi.Subsystem(build(m, k, p, q).network, x, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    spec = new_big_phi.system_intrinsic_information(sub)
    row = dict(m=m, k=k, p=p, q=q, x=sb(x), phi=float(sia.phi),
               reported=bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None)
    pr = PRED[cell_key(*cell)]
    for name, d in (("c", Direction.CAUSE), ("e", Direction.EFFECT)):
        st = spec[d]
        floats = {}
        for s in utils.all_states(n):
            floats[sb(s)] = float(sub.intrinsic_information(d, sub.node_indices, sub.node_indices, states=[s]).intrinsic_information)
        top = max(floats.values())
        first_exact = next(sb(s) for s in utils.all_states(n) if floats[sb(s)] == top)
        row[f"{name}_star"] = sb(st.state)
        row[f"{name}_ties"] = [sb(t.state) for t in st.ties]
        row[f"{name}_first_exact"] = first_exact
        tied = pr["tied_c"] if name == "c" else pr["tied_e"]
        row[f"{name}_float_tied"] = {s: floats[s] for s in tied}
        row[f"{name}_float_pick"] = floats[sb(st.state)]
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

    for r in rows:
        x = tuple(int(c) for c in r["x"])
        key = cell_key(r["m"], r["k"], r["p"], r["q"], x)
        pr = PRED[key]
        rec("H1", r["c_star"] in pr["tied_c"] and r["e_star"] in pr["tied_e"], key + f" pick=({r['c_star']},{r['e_star']}) tied_c={pr['tied_c']} tied_e={pr['tied_e']}")
        rec("H2c", r["c_star"] == r["c_first_exact"], key + f" pick={r['c_star']} first_exact={r['c_first_exact']}")
        rec("H2e", r["e_star"] == r["e_first_exact"], key + f" pick={r['e_star']} first_exact={r['e_first_exact']}")
        hit = r["c_star"] == pr["c_star"]
        if pr["n_tied_c"] > 1:
            rec("H3", hit, key + f" pick={r['c_star']} pred={pr['c_star']}")
            if not hit:
                gap = r["c_float_pick"] - r["c_float_tied"][pr["c_star"]]
                rec("H4", 0 < gap < 1e-12 and len(r["c_ties"]) == 1, key + f" gap={gap:.3e} exact_ties={r['c_ties']}")
        rec("H5", abs(r["phi"] - pr["phi"]) <= 1e-6, key + f" obs={r['phi']:.6f} pred={pr['phi']:.6f}")
        if hit:
            rec("H6", abs(r["phi"] - pr["phi"]) <= 1e-6 and (pr["short_circuit"] or r["reported"] in pr["reported"]), key + f" obs={r['phi']:.6f} pred={pr['phi']:.6f}")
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
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} x={sb(cell[4])} phi obs={r['phi']:.6f} pred={pr['phi']:.6f} cause state obs={r['c_star']} pred={pr['c_star']}")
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
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
